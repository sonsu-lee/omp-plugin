// 병렬 패치를 합치기 전. 담당 밖 파일이나 잠근 파일이 바뀌면 실패한다.
//   BUN_BE_BUN=1 omp --config=/dev/null check-patch.ts --base <기준 커밋> --owned <경로> --locked <경로> <패치 파일>
// PR을 올리기 전. 다시 볼 변경을 표시만 한다.
//   BUN_BE_BUN=1 omp --config=/dev/null check-patch.ts --base <PR base>
// --owned와 --locked는 여러 번 쓸 수 있고, 저장소 루트 기준의 git pathspec이다.
// --config=/dev/null이 없으면 작업 중인 프로젝트의 bunfig.toml에 있는 preload가 먼저 실행된다.

import { execFileSync } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { parseArgs } from 'node:util';

const TEST_FILE = /[._](test|spec)\.|(^|\/)(tests?|__tests__|e2e)\//;
const DOC_FILE = /\.mdx?$/;
const DEPENDENCY_FILE = /(^|\/)(package\.json|Cargo\.toml|pyproject\.toml|go\.mod)$/;
const PUBLIC_LINE = /^-\s*(export|pub)\b/;
const SKIPPED_TEST = /^\+.*(\.(skip|only|todo)\b|\bx(it|describe)\(|#\[ignore|mark\.skip)/;
const REMOVED_ASSERTION = /^-.*\b(expect|assert\w*!?)\s*[.(]/;

function git(args: string[], env = process.env) {
  return execFileSync('git', args, { cwd: root, encoding: 'utf8', env, maxBuffer: Infinity });
}

function findViolations(base: string, patch: string, owned: string[], locked: string[]) {
  // 패치를 임시 인덱스에 적용해 비교하면 이름을 바꾸거나 지운 파일도 빠지지 않는다.
  const dir = mkdtempSync(join(tmpdir(), 'check-patch-'));
  const env = { ...process.env, GIT_INDEX_FILE: join(dir, 'index') };
  const changed = (paths: string[]) =>
    git(['diff', '--cached', '--name-only', '--no-renames', '-z', base, '--', ...paths], env)
      .split('\0')
      .filter(Boolean);

  try {
    git(['read-tree', base], env);
    // 잠근 경로에 오타가 있으면 아무것도 막지 못하므로 여기서 실패하게 한다.
    git(['ls-files', '--error-unmatch', '--', ...locked], env);
    git(['apply', '--cached', patch], env);

    const lockedFiles = changed(locked);
    const allowed = new Set([...changed(owned), ...lockedFiles]);
    return {
      '잠근 파일이 바뀜': lockedFiles,
      '담당 밖 파일이 바뀜': changed([]).filter((file) => !allowed.has(file)),
    };
  } finally {
    rmSync(dir, { recursive: true });
  }
}

function findNotices(base: string) {
  const diff = git([
    '-c',
    'core.quotePath=false',
    'diff',
    '--no-ext-diff',
    '--no-color',
    '--default-prefix',
    '--find-renames',
    '--unified=0',
    `${base}...HEAD`,
  ]);
  const files = diff
    .split(/^diff --git /m)
    .slice(1)
    .map((block) => {
      const [header, ...hunks] = block.split(/^@@/m);
      return {
        path: header.match(/ b\/(.*)$/m)![1],
        added: /^new file/m.test(header),
        deleted: /^deleted file/m.test(header),
        lines: hunks.flatMap((hunk) => hunk.split('\n').slice(1)),
      };
    });
  const tests = files.filter((file) => TEST_FILE.test(file.path));
  const sources = files.filter((file) => !TEST_FILE.test(file.path));
  const paths = (list: typeof files) => list.map((file) => file.path);
  const lines = (list: typeof files, pattern: RegExp) =>
    list.flatMap((file) =>
      file.lines.filter((line) => pattern.test(line)).map((line) => `${file.path}: ${line}`),
    );

  return {
    '커밋하지 않은 변경': git(['status', '--porcelain']).split('\n').filter(Boolean),
    '바뀌거나 없어진 공개 선언': lines(sources, PUBLIC_LINE),
    '새 테스트 파일': paths(tests.filter((file) => file.added)),
    '새 문서': paths(sources.filter((file) => file.added && DOC_FILE.test(file.path))),
    '바뀐 의존성 파일': paths(files.filter((file) => DEPENDENCY_FILE.test(file.path))),
    '지운 테스트 파일': paths(tests.filter((file) => file.deleted)),
    '건너뛰게 한 테스트': lines(tests, SKIPPED_TEST),
    '바뀌거나 없어진 검증문': lines(
      tests.filter((file) => !file.deleted),
      REMOVED_ASSERTION,
    ),
  };
}

function print(sections: Record<string, string[]>) {
  const found = Object.entries(sections).filter(([, items]) => items.length > 0);
  for (const [title, items] of found) console.log(`${title}\n  ${items.join('\n  ')}`);
  return found.length > 0;
}

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    base: { type: 'string' },
    owned: { type: 'string', multiple: true },
    locked: { type: 'string', multiple: true },
  },
});
const { base, owned, locked } = values;
const [patch] = positionals;
if (!base) throw new Error('--base가 필요합니다.');

const root = execFileSync('git', ['rev-parse', '--show-toplevel'], { encoding: 'utf8' }).trim();

if (patch) {
  if (!owned || !locked) throw new Error('패치를 확인하려면 --owned와 --locked가 필요합니다.');
  const violated = print(findViolations(base, resolve(patch), owned, locked));
  if (!violated) console.log('통과');
  process.exitCode = violated ? 1 : 0;
} else {
  if (owned || locked) throw new Error('확인할 패치 파일이 필요합니다.');
  if (!print(findNotices(base))) console.log('표시할 변경 없음');
}
