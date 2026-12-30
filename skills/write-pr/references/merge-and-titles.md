# 머지 방식과 PR 제목 규칙

PR 제목은 저장소의 머지 방식에 따라 리뷰용 임시 제목이 될 수도, 기본 브랜치에 영구히 남는 커밋 메시지가 될 수도 있다.

## 1. 저장소의 머지 방식 확인하기

1. `CONTRIBUTING.md`, 저장소 설정, PR 제목 린트 워크플로우(`semantic-pull-request`, `commitlint` 등)를 먼저 본다.
2. 최근 기본 브랜치 기록(`git log -n 15 --oneline`)으로 확인한다.
   - `feat(auth): refresh expired token (#142)` 형태 → **스쿼시 머지(Squash and merge)**
   - `Merge pull request #142 from ...` 형태 → **머지 커밋(Merge commit)**
   - 개별 작업 커밋이 선형으로 쌓임 → **리베이스(Rebase and merge)**
3. 확인하기 어렵고 린트 규칙도 없으면 사용자에게 짧게 묻거나, 스쿼시 머지에서도 바로 쓸 수 있는 Conventional Commits 형식을 기본안으로 제안한다.

## 2. 머지 방식에 따라 다루기

- **스쿼시 머지(Squash and merge)**: PR 제목이 최종 커밋 메시지가 되므로 저장소 커밋 규칙(없으면 Conventional Commits 1.0.0)을 그대로 따른다. GitHub 스쿼시 머지 때 PR 번호 `(#PR)`가 자동으로 붙는 저장소에서는 제목 끝에 겹쳐 쓰지 않고, 이슈 연결은 본문(`Closes #123`)에 적는다.
- **머지 커밋 / 리베이스(Merge commit / Rebase and merge)**: PR 제목은 리뷰어와 릴리즈 노트가 읽기 쉽게 쓰고, `git log <base>..HEAD`에 `wip`나 `fix typo` 같은 임시 커밋이 남아 있으면 머지하기 전에 정리해야 하는지 짚어 준다.
