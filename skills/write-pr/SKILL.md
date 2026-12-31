---
name: write-pr
description: "Draft or refresh a reviewer-focused pull request title and description aligned with Google Small CLs, stacked PR workflows, repository merge strategies, and deterministic git diff verification. Use this skill whenever the user asks to write a PR description, fill out a PR template, prepare a branch or stacked PR for review, split an oversized PR, or update a PR body after rework—even if they only say 'open a PR' or 'put this up for review'. Do not use for writing issue tickets, reviewing someone else's PR, or standalone commit messages."
compatibility: "Requires git and Python 3; publishing requires an authenticated gh CLI."
---

# PR 쓰기

PR 본문은 **diff만 봐서는 알 수 없는 맥락**을 리뷰어에게 가장 짧게 전하는 글이다. 읽는 사람이 왜 만들었는지, 무엇이 달라지는지, 어디를 어떤 순서로 봐야 하는지 바로 알 수 있어야 한다.

## 원칙

- **저장소 규칙, 템플릿, 언어를 먼저 따른다.**
  - PR 작성 규칙(`AGENTS.md`, `CONTRIBUTING.md`, 자체 스킬 등)이 있으면 먼저 따르고, 이 스킬은 다루지 않는 부분만 보탠다.
  - PR 템플릿(`.github/PULL_REQUEST_TEMPLATE.md`, `.github/PULL_REQUEST_TEMPLATE/`, `docs/`, 루트)이 있으면 그 제목 순서와 지시를 이 스킬보다 우선한다. 안내 주석과 질문은 답변으로 바꾸고, 해당 없는 항목은 비워 두지 않고 고려했음이 드러나게 한 줄("DB 스키마 변경 없음")로 적는다.
  - 언어는 이 저장소의 기존 PR을 따르되, 사용자가 정하면 그 언어로 쓴다.
- **이슈의 세부 지시보다 원하는 결과와 제약을 따른다.** 연결된 이슈가 있으면 문구를 그대로 따르기보다 의도를 본다.
  - 이슈가 원하는 결과와 깨지면 안 되는 것(보안, 데이터 정합성, 외부 계약)은 반드시 지킨다.
  - 더 나은 구현을 위해 이슈의 세부 구현 지시에서 벗어났다면 조용히 넘기지 않고, 어떤 지시에서 왜 벗어났는지 PR 본문에 한 줄로 적는다.

## 1. 실제 diff와 규모 확인하기

초안을 쓰기 전에 현재 브랜치의 커밋과 최종 diff를 직접 본다. 커밋 메시지는 실제 코드와 어긋날 수 있으므로 확인 없이 옮기지 않는다.

1. 변경 규모와 구조는 [Small CLs와 스택 PR 기준](references/small-cls-and-diagrams.md)으로 본다.
   - 리팩터링과 기능 추가나 버그 수정이 뒤섞였거나 서로 다른 관심사가 여러 개 들어 있으면, 본문을 길게 쓰기 전에 **PR을 나누거나 스택 PR로 전환할지** 먼저 제안한다.
   - 로직을 바꿨는데 테스트가 빠졌거나 새 API를 호출하는 코드가 없는지도 함께 본다.
2. **스택 PR이면** 직전 부모 브랜치를 먼저 확인한다.
   - `gh stack`, `gt`, `gs`, `jj` 같은 스택 도구가 있으면 그 도구로 현재 스택과 직전 부모 브랜치를 확인하고(`gh stack view` 등), 없으면 직전 부모 브랜치를 직접 찾는다.
   - diff 확인과 뒤의 스크립트 대조는 `main`이 아니라 항상 **직전 부모 브랜치** 기준으로 해 이번 PR의 변경만 다룬다.

## 2. 머지 방식에 맞춰 PR 제목 정하기

저장소의 머지 방식이 확실하지 않거나 스쿼시 머지를 쓴다면 [머지 방식과 PR 제목 규칙](references/merge-and-titles.md)을 먼저 읽는다.

- **스쿼시 머지**: PR 제목이 기본 브랜치의 최종 커밋 메시지가 된다. 저장소의 커밋 규칙(Conventional Commits 등), 길이 제한, 이슈 번호 형식을 제목에 맞춘다.
- **머지 커밋이나 리베이스**: PR 제목은 리뷰어와 릴리즈 노트가 읽기 쉽게 쓰고, 개별 커밋 메시지도 정리해야 하는지 함께 본다.

## 3. 읽는 사람이 바로 이해하게 쓰기

쓰기 전에 [예시](references/examples.md)를 읽는다. 저장소 템플릿이 있으면 그 제목을 따른다. 없으면 제목을 고정하지 않고, 아래에서 이 PR에 필요한 것만 순서대로 쓴다. 이전 PR에서는 언어와 말투만 따르고 소제목 구성은 베끼지 않는다.

1. **첫 문단**: 어떤 상황에서 무엇이 안 됐고, 그래서 무엇을 어떻게 바꿨는지 제목 없이 쓴다. "맞지 않는 곳을 고쳤다"처럼 요약하지 말고 실제로 겪은 일을 적는다. 새 기능처럼 겪은 문제가 없으면 지어내지 말고 지금 할 수 없는 일이나 바꾸는 이유를 쓴다. 이것만 읽어도 왜 만든 PR인지 알 수 있어야 하고, 충분하면 여기서 끝낸다.
   - 연결된 이슈가 있으면 한 번만 링크하고 번호를 추측하지 않는다. 이슈의 결과와 제약을 모두 만족할 때만 `Closes #123`을 쓰고, 남은 것이 있으면 `Refs #123`과 남은 일을 적는다.
   - 스택 PR이면 바로 아래에 [스택의 순서](references/small-cls-and-diagrams.md#스택-도구가-있을-때와-없을-때)를 적는다.
2. **달라진 결과**: 설명을 늘리는 대신 전후 차이를 구체적으로 보여 준다([작성법](references/behavior-evidence.md)).
   - 출력이나 동작이 바뀌면 같은 입력의 전후 결과를 코드나 표로 보여 준다. 인터페이스가 바뀌면 쓰는 쪽의 코드를 넣는다.
   - **버그 수정이면 읽는 사람이 그대로 따라 할 수 있는 [재현 경로](references/behavior-evidence.md#버그의-재현-경로)를 적고**, 같은 경로가 이제 어떻게 되는지 보여 준다.
   - 출력이 그대로여야 하는 변경이면 무엇이 같아야 하고 어떻게 비교했는지 적는다.
   - 호출 순서, 상태, 모듈 경계가 바뀔 때만 Mermaid 구조도를 넣는다.
3. **이렇게 한 이유**: 방향을 정한 이유, 버린 대안, 요청에 없어서 직접 정한 것, 이슈의 지시에서 벗어난 것을 적는다. diff를 보면 아는 변경은 나열하지 않는다. 나중에 이유를 모르고 되돌릴 만한 아키텍처 결정은 상황, 검토한 것, 결정, 감수할 것을 한 줄씩 적는다.
4. **리뷰어가 알아야 할 것**: 큰 PR이면 [먼저 볼 곳](references/review-guide.md), 호환성이나 권한에 주는 영향, 머지한 뒤 할 일, 되돌리는 방법.

**소제목**은 따로 찾아 읽을 내용이 있을 때만, 보통 세 개까지 붙인다. "Git과 pnpm을 다르게 확인하는 이유", "머지한 뒤 할 일"처럼 그 안의 내용을 말하는 이름을 쓴다. "요약", "변경 내용", "검증"처럼 어느 PR에나 붙는 이름은 쓰지 않는다.

**작업한 과정은 본문에 넣지 않고 사용자에게 따로 알린다.** 몇 번 시험했는지, 무엇으로 확인했는지, 시험의 한계가 여기에 든다. 아래는 머지 판단에 필요하므로 관련된 문단에 한두 문장으로 남긴다.

- 머지하면 문제가 될 위험. 삭제, 데이터, 권한, 호환성에서 실행하거나 증명하지 못한 것도 위험이다. `develop` 스킬이 PR에 적으라고 한 것은 빼지 않는다.
- [작성법](references/behavior-evidence.md)이 적으라고 한 비교 결과와, 재현하거나 비교하지 못했다는 사실

템플릿의 체크박스는 실행한 것만 `[x]`로 두고, 나머지는 `[ ]` 옆에 이유를 붙인다.

## 4. 불필요한 문장 덜어내기

- 문장마다 지워 보고, 리뷰어의 머지 판단이 달라지지 않으면 뺀다. 지켜야 할 조건, 머지하면 문제가 될 위험, 머지한 뒤 할 일은 남긴다.
- 같은 사실을 두 곳에 적지 않는다. diff 나열, 테스트 이름 목록, 브랜치 작업 경과("처음엔 A로 했다가 리뷰 후 B로 바꿈"), 자화자찬("robust/clean"), 에이전트 서명을 지운다.

## 5. 스크립트로 diff 대조하기

초안을 쓰거나 고친 뒤, 본문이 실제 `git diff`와 맞는지 아래 스크립트로 대조한다.

```bash
python3 <이 스킬 폴더>/scripts/check_pr_diff.py --base <base-or-parent-branch> --body <draft-file>
```

`--body -`로 표준 입력을 넘길 수 있고, 일반 PR에서 `--base`를 빼면 기본 브랜치를 자동으로 찾는다.

출력 JSON에서 아래 항목을 보고 어긋난 곳을 고친다.

- `path_alignment.mentioned_not_in_diff`: 본문에 적었지만 실제 diff에 없는 경로(오래된 설명, 오타, 중간 커밋 잔재)를 고친다.
- `path_alignment.unmentioned_areas`, `path_alignment.unmentioned_changed_files`: diff에 있는 주요 동작, 설정, 스키마 변경 가운데 본문에서 빠진 영역이 없는지 본다.
- `checkboxes.checked`: `[x]`로 표시한 항목이 모두 실제로 실행해 확인한 사실인지 다시 본다.
- `secret_warnings`: 토큰, 키, 민감 문자열이 섞였다면 바로 지운다.
- `small_cls.size_hint`: `oversized_check`이면 나누거나 스택 PR로 바꿀지, 아니면 예외 이유를 적을지 안내한다.

스크립트를 실행할 수 없으면 `git diff --name-status <base>...HEAD`와 같은 항목을 직접 대조한다.

리뷰 반영이나 리베이스로 브랜치가 바뀌면 아래에 수정 이력을 쌓지 않는다. **현재 diff 기준으로 본문 전체를 다시 맞춘 뒤** 4번과 5번을 다시 거친다.

## 6. 초안 보여 주기와 PR 올리기

- 설명만 요청하면 **PR 제목과 본문 초안**을 보여 준다. 분할이나 스택 PR 제안, 대조 경고가 있으면 맨 위에 짧게 덧붙인다.
- PR을 올려 달라고 하면 본인 저장소에는 확인을 기다리지 않고 **draft로** 올린다(`gh pr create --draft`, 스택이면 스택 도구의 draft 옵션).
- 다른 사람의 저장소에는 draft라도 상대에게 바로 보이므로, 초안을 보여 주고 승인받은 뒤 올린다.
- ready 전환과 머지는 사용자가 요청할 때만 한다.
