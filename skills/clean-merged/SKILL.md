---
name: clean-merged
description: "Remove the worktrees and local branches of pull requests that are already merged in the current repository, and keep anything that still holds unpublished work. Use this skill when the user runs /clean or asks to tidy up after merging, such as '머지된 브랜치 정리해줘' or 'clean up merged worktrees'. Do not use for handling reviews, conflicts, or CI on an open pull request, for deleting remote branches, or for branches whose pull request was closed without merging."
compatibility: "Requires git and an authenticated gh CLI."
---

# 머지된 작업 정리하기

현재 저장소에서 PR이 머지된 worktree와 로컬 브랜치를 지운다. 지워도 잃는 것이 없는지 확인한 것만 지우므로 하나씩 묻지 않는다. 원격 브랜치는 그대로 둔다.

## 1. 머지된 브랜치 찾기

```bash
git for-each-ref refs/heads --format='%(objectname) %(refname:short) %(worktreepath)' |
while read -r commit branch path; do
  gh pr list --state merged --head "$branch" --json number,headRefOid --jq \
    ".[] | \"#\(.number) \(if .headRefOid == \"$commit\" then \"같음\" else \"다름\" end) $commit $branch $path\"" < /dev/null
done
```

`같음`은 로컬 브랜치의 마지막 커밋이 머지된 PR의 마지막 커밋과 같다는 뜻이다. 한 브랜치에 PR이 여러 개면 하나라도 `같음`이면 된다. `다름`만 있으면 올리지 않은 커밋이 있을 수 있으므로 남긴다.

## 2. 남길 것 고르기

`같음`이어도 하나라도 해당하면 남긴다.

- 기본 브랜치이거나, 메인 worktree 또는 지금 있는 worktree에서 쓰고 있다.
- `git -C <경로> status --porcelain --ignored`에 커밋하지 않은 변경이나, `.env`처럼 다시 만들 수 없는 무시된 파일이 있다. `node_modules`나 빌드 결과는 괜찮다. 명령이 실패해도 남긴다.
- 다른 세션이나 개발 서버가 그 폴더나 하위 폴더에서 실행 중이다. `lsof -d cwd -Fcn`에 나온 경로로 확인한다.
- 이 브랜치에서 나갔거나 이 브랜치를 base로 쓰는 열린 PR이 있다.

## 3. 지우기

확인하는 동안 다른 세션이 커밋했을 수 있으므로, 지우기 직전마다 브랜치가 1단계에서 확인한 커밋 그대로인지 다시 본다.

```bash
test "$(git rev-parse refs/heads/<브랜치>)" = <커밋> && git worktree remove <경로>
test "$(git rev-parse refs/heads/<브랜치>)" = <커밋> && git branch -D <브랜치>
```

커밋이 달라졌거나 Git이 거부하면 우회하지 않고 남긴다. worktree를 지우지 못했으면 브랜치도 지우지 않는다. 스쿼시 머지된 브랜치는 `-d`가 거부하므로 `-D`를 쓴다.

## 4. 알리기

지운 것과 남긴 것을 PR 번호와 함께 적고, 남긴 것에는 이유를 붙인다. 지울 것이 없으면 그렇게만 알린다.
