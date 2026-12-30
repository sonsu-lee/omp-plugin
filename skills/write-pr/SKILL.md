---
name: write-pr
description: "Draft or refresh a reviewer-focused pull request title and description aligned with Google Small CLs, stacked PR workflows, repository merge strategies, and deterministic git diff verification. Use this skill whenever the user asks to write a PR description, fill out a PR template, prepare a branch or stacked PR for review, split an oversized PR, or update a PR body after rework—even if they only say 'open a PR' or 'put this up for review'. Do not use for writing issue tickets, reviewing someone else's PR, or standalone commit messages."
compatibility: "Requires git and Python 3; publishing requires an authenticated gh CLI."
---

# Pull Request 작성 · 검증 가이드

PR 설명의 역할은 **diff만 봐서는 알 수 없는 맥락**을 리뷰어에게 가장 짧은 경로로 전달하는 것이다. 리뷰어가 본문을 읽고 **① 왜 작업했는가 ② 목적이 무엇인가 ③ 무엇을 해결하는가 ④ 어디를 어떤 순서로 봐야 하는가**를 즉시 파악할 수 있어야 한다.

## 먼저 확인할 원칙

### 1. 저장소의 자체 지침, 템플릿, 언어를 우선한다
대상 저장소에 자체 PR 작성 스킬이나 `AGENTS.md`·`CONTRIBUTING.md`의 PR 지침이 있으면 그것을 먼저 따르고, 이 스킬은 거기서 다루지 않는 부분만 보완한다. 저장소에 PR 템플릿(`.github/PULL_REQUEST_TEMPLATE.md`, `.github/PULL_REQUEST_TEMPLATE/`, `docs/`, 루트 경로)이 있으면 그 헤딩 순서와 지시를 이 스킬보다 우선한다. 템플릿의 안내 주석과 질문 문구는 답변으로 대체하고, 해당 없는 섹션은 비워 두지 않고 고려했음이 드러나는 한 줄("DB 스키마 변경 없음")로 처리한다. 산출물 언어는 해당 저장소의 기존 PR 언어를 따르되, 사용자가 언어를 명시하면 그 언어를 따른다.

### 2. 티켓의 세부 지시보다 목표 상태와 불변조건을 따른다
연결된 이슈 티켓이 있을 때는 문구를 기계적으로 복종하지 않고 아래 기준으로 해석한다.
- 티켓의 **목표 상태(Outcome)와 필수 불변조건**(보안, 데이터 정합성, 외부 계약)은 반드시 충족한다.
- 티켓에 적힌 단발성 세부 구현 지시는 문자 그대로가 아니라 **의도 기준**으로 해석한다.
- 더 나은 구현을 위해 티켓의 세부 지시에서 벗어났다면 조용히 넘기지 않고, PR 본문에 **어떤 지시에서 왜 벗어났는지 한 줄로 명시**한다.

## 작성 절차

### 1단계. 사실 수집과 Small CLs · Stacked PR 진단
초안을 쓰기 전에 현재 브랜치의 커밋 본문과 최종 diff를 직접 확인한다. 커밋 메시지의 주장은 실제 코드와 어긋날 수 있으므로 확인 없이 옮기지 않는다.

1. 변경 규모와 구조를 [Small CLs 및 Stacked PR 가이드](references/small-cls-and-diagrams.md) 기준으로 진단한다.
   - 리팩터링과 기능·버그 수정이 뒤섞였거나 독립 관심사가 여러 개 들어 있으면, 본문을 길게 쓰기 전에 **PR 분할 또는 Stacked PR 전환 가능성**을 먼저 제안한다.
   - 로직 변경에 관련 테스트가 빠졌거나 새 API의 사용처가 없는지도 함께 확인한다.
2. **Stacked PR인 경우** 환경에 스택 도구(GitHub 네이티브 `gh stack`, `gt`/Graphite, `gs`/git-spice 등)가 감지되면 그 도구로 현재 스택 구조와 직전 부모 브랜치를 확인한다(`gh stack view` 등). 도구가 없으면 수동으로 직전 부모 브랜치를 확인한다. diff 수집과 뒤의 스크립트 검증은 항상 `main`이 아니라 **직전 부모 PR 브랜치** 기준으로 수행해 현재 슬라이스의 변경만 다룬다.

### 2단계. 머지 방식에 맞춰 PR 제목을 정한다
저장소의 머지 전략이 불명확하거나 Squash 머지를 쓴다면 [머지 방식과 PR 제목 규칙](references/merge-and-titles.md)을 먼저 읽는다.

- **Squash and merge**: PR 제목이 곧 기본 브랜치의 최종 커밋 메시지가 되므로 저장소 커밋 컨벤션(Conventional Commits 등), 길이 제한, 이슈 번호 형식을 제목에 엄격히 맞춘다.
- **Merge commit / Rebase**: PR 제목은 리뷰어와 릴리즈 노트 가독성 중심으로 작성하고, 개별 커밋 메시지의 정리 필요성도 함께 살핀다.

### 3단계. 리뷰어 중심으로 본문을 작성한다
저장소 템플릿이 없으면 아래 제목과 순서를 그대로 쓴다. 해당하는 내용이 없는 제목은 빼고, 다른 `##` 제목은 만들지 않는다. 영어로 쓰는 저장소에서는 괄호 안의 제목을 쓴다. 오타·설정 1~2곳 같은 **소규모 변경(S)**은 제목 없이 1문단으로 축약한다.

1. **요약** *(제목 없이 첫 1~3문장)*: 이 변경이 **무엇을 해결하고 왜 필요한지, 목적이 무엇인지**를 평어로 쓴다. 첫 단락만으로 리뷰어가 "내가 봐야 할 PR인지" 판단할 수 있어야 한다. 연결된 이슈가 있으면 한 번만 링크하고, 이슈 번호를 추측해 지어내지 않는다. `Closes #123`은 이슈의 결과와 제약을 모두 만족할 때만 쓴다. 남은 것이 있으면 `Refs #123`으로 적고 무엇이 남았는지 밝힌다.
2. **`## 스택`** (`## Stack`) *(Stacked PR일 때만)*: [Small CLs 및 Stacked PR 가이드](references/small-cls-and-diagrams.md)의 "스택 도구 우선"에 따라 PR 목록이나 하위 PR과의 경계를 적는다.
3. **`## 먼저 볼 곳`** (`## Where to start`) *(중·대형 PR이나 리스크 변경 시)*: [먼저 볼 곳 작성법](references/review-guide.md)을 참고해, 우리가 정한 제한·순서·실패 처리가 있는 코드와 판단을 구하는 지점을 최대 3개 적는다. 읽지 않아도 되는 부분은 이유와 함께 한 줄로 적는다.
4. **`## 변경 내용`** (`## Changes`): diff만으로는 드러나지 않는 동작 변경·부수효과·권한/API/스키마 영향을 적는다. 데이터 흐름, 상태 전이, 컴포넌트 경계, 실행 순서가 바뀌는 작업에만 **Mermaid 구조도**(기존 동작 변경이면 Before/After)를 추가한다. 출력·진단 메시지·런타임 동작이 바뀌면 실제로 실행한 Input/Before/After 예시를 넣고, 리팩터링·최적화처럼 출력이 그대로여야 하는 변경이면 무엇이 같아야 하고 어떻게 비교했는지 적는다([동작 변경 증거 작성법](references/behavior-evidence.md)).
5. **`## 직접 정한 것`** (`## Decisions`): 요청에 없어서 직접 정한 것, 버린 대안, 티켓의 세부 지시에서 벗어난 것을 이유와 함께 한 줄씩 적는다. 나중에 이유를 모르고 되돌릴 만한 아키텍처 결정은 별도 문서 대신 상황, 검토한 것, 결정, 감수할 것을 한 줄씩 적는다.
6. **`## 확인한 것`** (`## Verification`): CI가 확인하는 린트, 타입 검사, 테스트는 적지 않는다. CI로 알 수 없는 것 가운데 실제로 실행한 명령어와 관찰 결과만 기록하고, 없으면 섹션을 뺀다. 머지 판단에 필요한데 실행하지 못한 것은 이유와 확인할 명령을 적는다. 템플릿 체크박스는 실행한 것만 `[x]`로 두고, 나머지는 `[ ]` 옆에 이유를 붙인다.
7. **`## 리스크와 롤백`** (`## Risks and rollback`) *(운영 영향이 있을 때만)*: 영향 범위(blast radius), 피처 플래그나 revert 가능 여부, 마이그레이션 같은 비가역 작업 유무를 적는다.

### 4단계. Diff 정합성을 스크립트로 검증한다
초안을 작성하거나 갱신한 뒤, 본문이 실제 `git diff`와 일치하는지 아래 스크립트로 교차 검증한다.

```bash
python3 <이 스킬 폴더>/scripts/check_pr_diff.py --base <base-or-parent-branch> --body <draft-file>
```

(`--body -`로 표준 입력을 전달할 수 있으며, 일반 PR에서 `--base`를 생략하면 기본 브랜치를 자동 탐지한다.)

출력 JSON에서 아래 항목을 확인해 해소한다.
- `path_alignment.mentioned_not_in_diff`: 본문에 적었지만 실제 diff에 없는 경로(오래된 설명, 오타, 중간 커밋 잔재)를 수정한다.
- `path_alignment.unmentioned_areas`, `path_alignment.unmentioned_changed_files`: diff에 있는 주요 동작·설정·스키마 변경 중 본문에서 누락된 영역이 없는지 점검한다.
- `checkboxes.checked`: 체크 표시(`- [x]`)된 항목이 모두 실제로 실행·확인된 사실인지 재확인한다.
- `secret_warnings`: 토큰·키·민감 문자열이 본문에 섞였다면 즉시 제거한다.
- `small_cls.size_hint`: `oversized_check`이면 분할·Stacked PR 전환 가능성 또는 예외 사유를 안내한다.

스크립트를 실행할 수 없는 환경이라면 `git diff --name-status <base>...HEAD`와 동일한 항목을 직접 대조한다.

### 5단계. Cut 패스와 재작업 갱신
- **Cut 패스**: 리뷰어의 의사결정에 기여하지 않는 문장을 덜어낸다. 한계와 검증은 머지 여부를 바꿀 수 있는 것만 본문에 남기고, 나머지는 사용자에게 하는 보고에만 적는다. 같은 사실을 두 섹션에 적지 않는다. diff 나열, 테스트 이름 목록, 브랜치 작업 히스토리("처음엔 A로 했다가 리뷰 후 B로 바꿈"), 자화자찬("robust/clean"), 에이전트 서명을 지운다.
- **재작업(Rework / force-push) 갱신**: 리뷰 반영이나 리베이스로 브랜치가 바뀌면 하단에 수정 로그를 쌓지 않고 **현재 diff 기준으로 본문 전체를 최신화**한 뒤 4단계 검증을 다시 통과시킨다.

## 초안과 발행의 분리
- 설명만 요청하면 **PR 제목과 본문 초안**을 보여 준다. 분할·스태킹 제안이나 정합성 경고가 있으면 상단에 짧게 덧붙인다.
- PR을 올려 달라고 하면 본인 저장소에는 확인을 기다리지 않고 **draft로** 올린다(`gh pr create --draft`, 스택이면 스택 도구의 draft 옵션).
- 다른 사람의 저장소에는 draft라도 상대에게 바로 보이므로, 초안을 보여 주고 승인받은 뒤 올린다.
- ready 전환과 머지는 사용자가 요청할 때만 한다.
