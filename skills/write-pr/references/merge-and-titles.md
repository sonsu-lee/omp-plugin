# 머지 방식과 PR 제목 규칙

PR 제목은 저장소의 머지 전략에 따라 리뷰용 임시 제목이 될 수도, 기본 브랜치에 영구히 남는 커밋 메시지가 될 수도 있다.

## 1. 저장소의 머지 전략 확인

1. `CONTRIBUTING.md`, 저장소 설정, PR 제목 린트 워크플로우(`semantic-pull-request`, `commitlint` 등)를 먼저 확인한다.
2. 최근 기본 브랜치 히스토리(`git log -n 15 --oneline`)로 판별한다.
   - `feat(auth): refresh expired token (#142)` 패턴 → **Squash and merge**
   - `Merge pull request #142 from ...` 패턴 → **Merge commit**
   - 개별 작업 커밋이 선형으로 쌓임 → **Rebase and merge**
3. 확인이 어렵고 린트 규칙도 없다면 사용자에게 짧게 확인하거나, Squash와도 호환되는 Conventional Commits 형식을 기본안으로 제안한다.

## 2. 머지 방식별 처리

- **Squash and merge**: PR 제목이 곧 최종 커밋 메시지가 되므로 저장소 커밋 컨벤션(없으면 Conventional Commits 1.0.0)을 엄격히 따른다. GitHub Squash 머지 시 PR 번호 `(#PR)`가 자동 부착되는 저장소에서는 제목 끝 중복 표기를 피하고, 이슈 연결은 본문(`Closes #123`)으로 처리한다.
- **Merge commit / Rebase and merge**: PR 제목은 리뷰어와 릴리즈 노트 가독성 중심으로 작성하고, `git log <base>..HEAD`에 `wip`·`fix typo` 같은 임시 커밋이 남아 있으면 머지 전 정리가 필요한지 짚어 준다.
