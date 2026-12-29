#!/usr/bin/env python3
"""Deterministically cross-check a PR description draft against the branch git diff.

Zero external dependencies (Python 3 standard library only). Prints JSON to stdout.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

KNOWN_EXTENSIONS = {
    "c", "cc", "cfg", "cjs", "clj", "cmake", "conf", "cpp", "cs", "css", "csv",
    "dart", "dockerfile", "env", "ex", "exs", "go", "gql", "gradle", "graphql",
    "groovy", "h", "hcl", "hh", "hpp", "hs", "htm", "html", "ini", "java",
    "js", "json", "jsonc", "jsonl", "jsx", "kt", "kts", "less", "lock", "lua",
    "m", "md", "mdx", "mjs", "mk", "mm", "mts", "nix", "php", "pl", "pm",
    "prisma", "properties", "proto", "ps1", "py", "r", "rb", "rs", "sass",
    "scala", "scss", "sh", "sql", "svelte", "swift", "tf", "tfvars", "toml",
    "ts", "tsx", "txt", "vue", "xml", "yaml", "yml", "zig", "zsh",
}

KNOWN_FILENAMES = {
    "Dockerfile", "Makefile", "Justfile", "Gemfile", "Procfile", "Brewfile",
    "README", "LICENSE", "CHANGELOG", "CODEOWNERS", ".gitignore", ".gitattributes",
    ".editorconfig", ".env.example",
}

SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("github_pat", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("github_fine_grained_pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("api_secret_key", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}\b")),
    ("private_key_block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
]

BACKTICK_RE = re.compile(r"`([^`\n]+)`")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
CHECKBOX_RE = re.compile(r"^\s*[-*+]\s+\[([ xX])\]\s*(.*)$")
LINE_SUFFIX_RE = re.compile(r":\d+(?:-\d+)?(?::\d+)?$")


def run_git(repo: Path, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-c", "core.quotePath=false", *args],
        cwd=str(repo),
        capture_output=True,
        text=True,
        check=False,
    )


def detect_base(repo: Path) -> str | None:
    sym = run_git(repo, ["symbolic-ref", "--quiet", "--short", "refs/remotes/origin/HEAD"])
    if sym.returncode == 0 and sym.stdout.strip():
        return sym.stdout.strip()
    for candidate in ("main", "master", "origin/main", "origin/master"):
        check = run_git(repo, ["rev-parse", "--verify", "--quiet", candidate])
        if check.returncode == 0:
            return candidate
    return None


def strip_fenced_code_blocks(text: str) -> str:
    lines: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in text.splitlines():
        stripped = line.lstrip()
        m = re.match(r"^(`{3,}|~{3,})", stripped)
        if m:
            marker = m.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len and stripped[len(marker):].strip() == "":
                in_fence = False
            lines.append("")
            continue
        lines.append("" if in_fence else line)
    return "\n".join(lines)


def looks_like_file_path(raw: str) -> str | None:
    token = raw.strip()
    if not token or any(ch.isspace() for ch in token):
        return None
    if token.startswith(("-", "http://", "https://", "mailto:", "#", "@", "$", "!")):
        return None
    if "://" in token:
        return None
    if any(ch in token for ch in ("*", "?", "<", ">", "|", "\"", "'", "{", "}")):
        return None
    if token.startswith("/"):
        return None

    token = LINE_SUFFIX_RE.sub("", token)
    token = token.split("#", 1)[0].split("?", 1)[0]
    while token.startswith("./"):
        token = token[2:]
    if not token or token in (".", "..") or token.startswith("../"):
        return None

    is_dir = token.endswith("/")
    cleaned = token.rstrip("/")
    if not cleaned:
        return None

    parts = cleaned.split("/")
    base = parts[-1]

    if is_dir:
        # Accept directory paths with at least one slash or simple identifier like "src/"
        if re.fullmatch(r"[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)*", cleaned):
            return cleaned + "/"
        return None

    if base in KNOWN_FILENAMES:
        return cleaned

    if "." in base and not base.startswith("."):
        ext = base.rsplit(".", 1)[1].lower()
        if ext in KNOWN_EXTENSIONS:
            # Exclude bare version-like strings such as v1.0.0 or 0.1.0
            if re.fullmatch(r"v?\d+(?:\.\d+)+", cleaned):
                return None
            return cleaned

    if "/" in cleaned:
        # Multi-segment relative path like src/auth/token or .github/workflows/ci.yml
        if all(re.fullmatch(r"[A-Za-z0-9._@-]+", p) for p in parts):
            # Avoid matching ratios/choices like "Before/After", "GitHub/Linear", "S/M/L"
            has_lower_or_dot = any(
                p.startswith(".") or "." in p or p in {
                    "src", "lib", "app", "apps", "pkg", "pkgs", "packages", "cmd",
                    "internal", "tests", "test", "spec", "docs", "scripts", "config",
                    "skills", "references", "assets", "components", "services", "api",
                    "web", "server", "client", "infra", "migrations", "db", "bin",
                }
                for p in parts
            )
            if has_lower_or_dot:
                return cleaned

    return None


def extract_mentioned_paths(body: str) -> list[str]:
    prose = strip_fenced_code_blocks(body)
    found: list[str] = []
    seen: set[str] = set()

    for pattern in (BACKTICK_RE, MD_LINK_RE):
        for match in pattern.finditer(prose):
            candidate = looks_like_file_path(match.group(1))
            if candidate and candidate not in seen:
                seen.add(candidate)
                found.append(candidate)

    return found


def extract_checkboxes(body: str) -> tuple[list[str], list[str]]:
    prose = strip_fenced_code_blocks(body)
    checked: list[str] = []
    unchecked: list[str] = []
    for line in prose.splitlines():
        m = CHECKBOX_RE.match(line)
        if not m:
            continue
        mark, label = m.group(1), m.group(2).strip()
        if mark.lower() == "x":
            checked.append(label)
        else:
            unchecked.append(label)
    return checked, unchecked


def scan_secrets(body: str) -> list[dict[str, Any]]:
    warnings: list[dict[str, Any]] = []
    for idx, line in enumerate(body.splitlines(), start=1):
        for name, pat in SECRET_PATTERNS:
            m = pat.search(line)
            if m:
                val = m.group(0)
                preview = val[:6] + "…" + val[-3:] if len(val) > 12 else val[:4] + "…"
                warnings.append({"kind": name, "line": idx, "preview": preview})
    return warnings


def parse_diff(repo: Path, base: str, head: str) -> dict[str, Any]:
    diff_range = f"{base}...{head}"
    status_proc = run_git(repo, ["diff", "--name-status", diff_range])
    if status_proc.returncode != 0:
        raise RuntimeError(status_proc.stderr.strip() or f"git diff failed for {diff_range}")

    numstat_proc = run_git(repo, ["diff", "--numstat", diff_range])
    if numstat_proc.returncode != 0:
        raise RuntimeError(numstat_proc.stderr.strip() or f"git diff --numstat failed for {diff_range}")

    files: list[dict[str, Any]] = []
    old_to_new: dict[str, str] = {}
    deleted_paths: set[str] = set()

    for line in status_proc.stdout.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        code = parts[0]
        if code.startswith(("R", "C")) and len(parts) >= 3:
            old_path, new_path = parts[1], parts[2]
            files.append({"status": code, "path": new_path, "old_path": old_path})
            old_to_new[old_path] = new_path
        elif len(parts) >= 2:
            path = parts[1]
            files.append({"status": code, "path": path})
            if code == "D":
                deleted_paths.add(path)

    stats_by_path: dict[str, tuple[int, int, bool]] = {}
    total_ins = 0
    total_del = 0
    effective_lines = 0

    for line in numstat_proc.stdout.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) < 3:
            continue
        ins_raw, del_raw = parts[0], parts[1]
        # For renames in numstat, git may output "old => new" or separate tabs with -z;
        # normalize last tab segment as path.
        path_field = parts[-1]
        if " => " in path_field:
            # Handle "{a => b}/c" or "a => b"
            m = re.match(r"^(.*)\{[^}]* => ([^}]*)\}(.*)$", path_field)
            if m:
                path_key = f"{m.group(1)}{m.group(2)}{m.group(3)}".replace("//", "/")
            else:
                path_key = path_field.split(" => ", 1)[1]
        else:
            path_key = path_field

        binary = ins_raw == "-" or del_raw == "-"
        ins = 0 if binary else int(ins_raw)
        dels = 0 if binary else int(del_raw)
        total_ins += ins
        total_del += dels
        stats_by_path[path_key] = (ins, dels, binary)

        if path_key in deleted_paths:
            # Google Small CLs: deleting an entire file counts as ~1 line of review cost.
            effective_lines += 1
        elif binary:
            effective_lines += 1
        else:
            effective_lines += ins + dels

    for entry in files:
        ins, dels, binary = stats_by_path.get(entry["path"], (0, 0, False))
        entry["insertions"] = ins
        entry["deletions"] = dels
        if binary:
            entry["binary"] = True

    return {
        "range": diff_range,
        "files": files,
        "old_to_new": old_to_new,
        "deleted_files_count": len(deleted_paths),
        "insertions": total_ins,
        "deletions": total_del,
        "effective_lines": effective_lines,
    }


def path_matches_changed(mentioned: str, changed_paths: list[str], old_paths: set[str]) -> bool:
    all_targets = list(changed_paths) + list(old_paths)
    if mentioned.endswith("/"):
        prefix = mentioned
        return any(p.startswith(prefix) or f"/{prefix}" in p for p in all_targets)

    for target in all_targets:
        if target == mentioned:
            return True
        if target.endswith("/" + mentioned):
            return True
        if target.startswith(mentioned + "/"):
            return True
    return False


def area_key(path: str) -> str:
    parts = path.split("/")
    if len(parts) <= 1:
        return "(root)"
    if len(parts) == 2:
        return parts[0] + "/"
    return "/".join(parts[:2]) + "/"


def size_hint(files_changed: int, effective_lines: int) -> str:
    if effective_lines > 1000 or files_changed > 25:
        return "oversized_check"
    if effective_lines > 300 or files_changed > 12:
        return "L"
    if effective_lines > 40 or files_changed > 3:
        return "M"
    return "S"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Cross-check a PR description draft against git diff and Small CLs thresholds.",
    )
    p.add_argument("--repo", default=".", help="Path to git repository (default: current directory)")
    p.add_argument("--base", default=None, help="Base branch or ref (auto-detected if omitted)")
    p.add_argument("--head", default="HEAD", help="Head ref to compare (default: HEAD)")
    p.add_argument(
        "--body",
        required=True,
        help="Path to PR body markdown file, or '-' to read from stdin",
    )
    p.add_argument(
        "--strict",
        action="store_true",
        help="Exit with code 1 if mentioned_not_in_diff or secret_warnings is non-empty",
    )
    return p


def main() -> int:
    args = build_parser().parse_args()
    repo = Path(args.repo).resolve()

    check_git = run_git(repo, ["rev-parse", "--is-inside-work-tree"])
    if check_git.returncode != 0:
        print(json.dumps({"error": f"Not a git repository: {repo}"}, ensure_ascii=False), file=sys.stderr)
        return 2

    base = args.base or detect_base(repo)
    if not base:
        print(
            json.dumps(
                {"error": "Could not auto-detect base branch; pass --base explicitly."},
                ensure_ascii=False,
            ),
            file=sys.stderr,
        )
        return 2

    if args.body == "-":
        body = sys.stdin.read()
    else:
        body_path = Path(args.body)
        if not body_path.is_file():
            print(json.dumps({"error": f"PR body file not found: {body_path}"}, ensure_ascii=False), file=sys.stderr)
            return 2
        body = body_path.read_text(encoding="utf-8")

    try:
        diff = parse_diff(repo, base, args.head)
    except RuntimeError as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2

    changed_paths = [f["path"] for f in diff["files"]]
    old_paths = set(diff["old_to_new"].keys())

    mentioned = extract_mentioned_paths(body)
    mentioned_in_diff: list[str] = []
    mentioned_not_in_diff: list[str] = []

    for m in mentioned:
        if path_matches_changed(m, changed_paths, old_paths):
            mentioned_in_diff.append(m)
        else:
            mentioned_not_in_diff.append(m)

    unmentioned_files = [
        p for p in changed_paths
        if not any(path_matches_changed(m, [p], set()) for m in mentioned_in_diff)
    ]

    area_counts: dict[str, int] = {}
    for p in unmentioned_files:
        k = area_key(p)
        area_counts[k] = area_counts.get(k, 0) + 1

    checked_boxes, unchecked_boxes = extract_checkboxes(body)
    secret_warnings = scan_secrets(body)

    files_changed = len(changed_paths)
    hint = size_hint(files_changed, diff["effective_lines"])

    has_issues = bool(mentioned_not_in_diff or secret_warnings or hint == "oversized_check")
    report: dict[str, Any] = {
        "status": "needs_review" if has_issues else "ok",
        "diff_range": diff["range"],
        "small_cls": {
            "files_changed": files_changed,
            "insertions": diff["insertions"],
            "deletions": diff["deletions"],
            "deleted_files_count": diff["deleted_files_count"],
            "effective_lines": diff["effective_lines"],
            "size_hint": hint,
        },
        "path_alignment": {
            "mentioned_in_diff": mentioned_in_diff,
            "mentioned_not_in_diff": mentioned_not_in_diff,
            "unmentioned_changed_files": unmentioned_files,
            "unmentioned_areas": dict(sorted(area_counts.items())),
        },
        "checkboxes": {
            "checked": checked_boxes,
            "unchecked": unchecked_boxes,
        },
        "secret_warnings": secret_warnings,
    }

    print(json.dumps(report, ensure_ascii=False, indent=2))

    if args.strict and (mentioned_not_in_diff or secret_warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
