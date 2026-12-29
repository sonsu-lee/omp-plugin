---
name: git-conventions
description: "Determine branch names, atomic commit splits, stacked PR branch topology, and commit message drafts aligned with the repository's existing rules and merge strategy. Use this skill when the user asks how to name a branch, organize or split commits, set up stacked PR branches, or draft commit messages. Do not use for writing PR descriptions, issue tickets, or code reviews."
metadata:
  version: "0.2.1"
---

# 브랜치 · 커밋 원칙 가이드

브랜치와 커밋을 정리하는 이유는 형식 때문이 아니라 **변경 이유를 추적하고 문제 시 안전하게 되돌리기 위해서**다. 추상적인 규격보다 대상 저장소의 실제 관례와 머지 전략에 맞추는 것이 우선한다.

## 1. 저장소 기존 규칙을 먼저 확인한다

기본값을 적용하기 전에 `CONTRIBUTING.md`, `.gitmessage`, `commitlint`/CI 설정, 트래커(Linear·Jira) 자동 브랜치 형식, 최근 `git log -n 15 --oneline`·`git branch -a`를 먼저 확인한다. **기존 규칙이 확인되면 아래 기본값보다 항상 우선한다.**

## 2. 커밋 분리와 머지 전략 연계

- **원자적 분리 (Small CLs 정합)**: 하나의 커밋에는 하나의 논리적 변경만 담는다. 구조적 리팩터링(이동·리네임)은 기능·버그 수정과 분리하고, 관련 테스트는 해당 동작을 바꾸는 커밋에 함께 넣는다(누락 테스트 보강이나 테스트 인프라 변경만 별도 커밋으로 뺀다).
- **Squash and merge 저장소**: 최종적으로 PR 제목·본문이 기본 브랜치 커밋이 된다. 작업 중 로컬 `wip` 커밋을 억지로 리베이스해 다듬는 데 시간을 쓰지 말고, 최종 PR 제목과 본문 품질에 집중한다.
- **Merge commit / Rebase 저장소**: 개별 커밋이 히스토리에 남으므로 머지 전에 임시 커밋을 정리하고 각 커밋의 완결성을 맞춘다.
- **기본 메시지 형식 *(저장소 규칙 부재 시)***: Conventional Commits 1.0.0을 따르되, 본문에는 파일 나열이 아니라 **왜 바꿨는지(Why)**만 적는다(제목으로 자명하면 본문 생략). 언어는 저장소의 기존 커밋 언어를 따른다.

## 3. 브랜치명과 Stacked PR 운용

- **브랜치명 잠정 기본값 *(저장소·트래커 규칙 부재 시)***: 업계 단일 표준이 없으므로 규칙이 없을 때만 `<type>/<ticket-id>-<short-kebab>`(티켓 없으면 `<type>/<short-kebab>`)을 제안한다.
- **Stacked PR 분기**: 한 PR에 담기에는 크고 순서 의존성이 있는 변경(예: 선행 리팩터링 → 스키마/인터페이스 → 구현 → 플래그)만 스태킹한다. 독립 작업은 스태킹하지 말고 기본 브랜치에서 병렬로 분기한다.
- **스택 도구 우선, 수동 폴백**: 환경이나 저장소에 스택 도구(GitHub 네이티브 `gh stack`의 `init`/`add`/`submit`/`sync`/`rebase`, 또는 `gt`/Graphite, `gs`/git-spice, `jj`)가 감지되면 **해당 도구의 브랜치·base 관리와 동기화 방식을 우선 따른다**. 도구가 없을 때만 수동으로 직전 부모 브랜치에서 분기하고, 부모 PR이 머지된 뒤(특히 Squash 머지 후) `git rebase --onto`로 자식 브랜치를 정리하고 PR의 base 브랜치를 변경한다.

## 4. 하네스 중립 원칙

이 스킬은 브랜치명·분리 기준·메시지 초안만 다루며 특정 `git commit`/`git push` 실행 방식을 강제하지 않는다. 실제 git 조작은 사용자 요청 시 현재 실행 환경의 기본 워크플로우를 따른다.
