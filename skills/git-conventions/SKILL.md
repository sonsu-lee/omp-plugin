---
name: git-conventions
description: "Determine branch names, atomic commit splits, stacked PR branch topology, and commit message drafts aligned with the repository's existing rules and merge strategy. Use this skill when the user asks how to name a branch, organize or split commits, set up stacked PR branches, or draft commit messages. Do not use for writing PR descriptions, issue tickets, or code reviews."
---

# 브랜치와 커밋 정하기

브랜치와 커밋을 정리하는 이유는 형식 때문이 아니라 바꾼 이유를 따라가고, 문제가 생겼을 때 안전하게 되돌리기 위해서다. 정해진 틀보다 이 저장소의 규칙과 머지 방식을 먼저 따른다.

## 1. 저장소 규칙 먼저 보기

기본값을 쓰기 전에 `CONTRIBUTING.md`, `.gitmessage`, `commitlint`나 CI 설정, 트래커(Linear, Jira)의 자동 브랜치 형식, 최근 `git log -n 15 --oneline`과 `git branch -a`를 먼저 본다. **저장소 규칙이 있으면 아래 기본값보다 항상 우선한다.**

## 2. 커밋 나누기와 메시지 쓰기

- **한 커밋에 한 가지 변경**: 하나의 커밋에는 논리적인 변경 하나만 담는다. 파일 이동이나 이름 바꾸기 같은 구조 리팩터링은 기능 추가나 버그 수정과 나누고, 관련 테스트는 동작을 바꾸는 커밋에 함께 넣는다. 빠져 있던 테스트 보강이나 테스트 도구 변경만 별도 커밋으로 뺀다.
- **스쿼시 머지(Squash and merge) 저장소**: PR 제목과 본문이 기본 브랜치의 커밋이 된다. 작업 중 만든 `wip` 커밋을 억지로 리베이스해 다듬지 말고, 최종 PR 제목과 본문에 집중한다.
- **머지 커밋이나 리베이스(Merge commit / Rebase) 저장소**: 개별 커밋이 기록에 남으므로 머지하기 전에 임시 커밋을 정리하고, 커밋마다 완결되게 맞춘다.
- **규칙이 없을 때의 커밋 메시지**: Conventional Commits 1.0.0을 따른다. 본문에는 바꾼 파일 목록이 아니라 **왜 바꿨는지**만 적고, 제목만으로 충분하면 쓰지 않는다. 언어는 이 저장소의 기존 커밋을 따른다.

## 3. 브랜치 이름과 스택 PR

- **규칙이 없을 때의 브랜치 이름**: 정해진 표준이 없으므로 저장소나 트래커 규칙이 없을 때만 `<type>/<issue-id>-<short-kebab>`을 쓴다. 이슈 번호가 없으면 `<type>/<short-kebab>`으로 짓는다.
- **스택 PR을 쓸 때**: 한 PR에 담기에는 크고 앞선 변경에 기대는 작업(예: 선행 리팩터링 → 동작하는 기능 조각 → 기능 플래그 켜기)만 스택으로 나눈다. 서로 관련 없는 작업은 스택으로 쌓지 말고 기본 브랜치에서 따로 분기한다.
- **스택 도구가 있을 때와 없을 때**: `gh stack`, `gt`, `gs`, `jj` 같은 스택 도구가 있으면 그 도구의 방식을 따르고, 없을 때만 직전 부모 브랜치에서 직접 분기한다.
- **부모 PR이 머지되거나 리베이스됐을 때**: 옛 부모 커밋은 부모 브랜치의 지금 끝이 아니라 이 브랜치가 실제로 갈라져 나온 커밋이다. 새 base는 부모가 머지됐으면 부모의 base 브랜치, 리베이스만 됐으면 갱신된 부모 브랜치다.
  - 옛 부모 커밋은 `git log`에서 이 PR의 첫 커밋을 찾아 그 바로 앞 커밋으로 정한다. `git merge-base`는 부모가 리베이스되거나 스쿼시 머지되면 더 오래된 커밋을 돌려주므로 쓰지 않는다. 어디부터 이 PR의 커밋인지 확실하지 않으면 묻는다.
  - 옛 부모 커밋이 새 base에 있으면(`git merge-base --is-ancestor <옛 부모 커밋> <새 base>`) 커밋은 옮기지 않는다. 없으면 `git rebase --onto <새 base> <옛 부모 커밋>`으로 이 PR의 커밋만 옮긴다.
  - 부모가 머지됐을 때만 PR의 base를 새 base로 바꾼다.
