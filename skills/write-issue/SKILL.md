---
name: write-issue
description: "Draft or refine an issue ticket for GitHub Issues, Linear, Jira, or other trackers around the problem, a checkable proposal, and the constraints that must hold. Use this skill whenever the user asks to create, file, rewrite, or structure a bug report, feature request, chore, or tech-debt ticket, or to split planned work into issues and PRs—even if they only share raw notes, error logs, or a rough problem statement. Do not use for splitting existing code or an open PR, PR descriptions, code reviews, PRDs, or ADRs."
---

# 이슈 쓰기

이슈는 구현 설계서가 아니다. **무엇이 문제이고 무엇이 달라져야 하는지**를 합의하는 글이다. 구현 방법과 설계 선택은 코드를 본 뒤 PR에서 다룬다.

## 원칙

- **저장소 규칙과 언어를 먼저 따른다.** 저장소나 트래커에 이슈 템플릿(`.github/ISSUE_TEMPLATE/` 등), 라벨 체계, 작성 규칙이 있으면 이 스킬보다 우선한다. 언어는 이 저장소의 기존 이슈를 따르되, 사용자가 정하면 그 언어로 쓴다.
- **정해지지 않은 결과나 제약은 지어내지 않는다.** plan 모드나 `develop` 작업 중에 쓰는 초안이면 `grill`을 부르지 않고 이슈에 질문으로 남긴다. 그 밖에는 `grill` 스킬로 먼저 정하고, 사용자가 미룬 것만 질문으로 남긴다. 이미 분명하면 바로 쓴다.
- **구현 지시 대신 결과와 제약을 남긴다.** 이슈에 내부 구현 방식이나 금지 조항("X 방식은 절대 쓰지 마라")을 넣으면 구현하는 사람이나 에이전트가 그대로 따르려다 코드와 PR 전체가 어그러진다.
  - 확인할 수 있는 결과(보통 1~3개)와 깨지면 안 되는 것(보안, 데이터 정합성, 호환성, 운영 규칙)을 이유와 함께 적는다. 결과가 더 많으면 목적이 둘 이상 섞였는지 본다.
  - 글을 줄이거나 다시 쓸 때도 **제약은 하나도 빠뜨리지 않는다.** "같은 규칙을 쓴다"처럼 뭉뚱그리면 무엇을 지켜야 하는지 알 수 없다.
  - 사용자가 구현 지시(특정 자료구조 사용, 문법 금지 등)를 넣어 달라고 하면 본문에 넣지 않되 **조용히 빼지도 않는다.** 초안 아래에 그 지시를 그대로 적고, 결과로 바꿔 넣을지 뺄지 제안해 확인받는다. 설명을 듣고도 넣기를 원하면 넣는다.

## 1. 나눌 수 있는지 먼저 보기

목적이 다른 일이 섞여 있으면, 초안을 쓰기 전에 이슈를 어떻게 나눌지 먼저 제안한다.

목적이 같으면 크더라도 이슈 하나로 둔다. 한 PR로 리뷰하기 어려우면 하나만 머지해도 동작하는 단위로 PR을 나눠 이슈 맨 아래에 적는다. 이슈도 PR도 화면, API, DB처럼 층으로 나누지 않는다.

```markdown
PR 목록
1. 만료된 토큰을 감지해 알린다
2. 만료된 토큰을 자동으로 갱신한다. 1번에 기댐
3. 만료 시각을 계정 화면에 보여 준다
```

PR마다 결과와 기대는 PR만 적는다. 브랜치와 base는 구현할 때 정하고, 진행 상황은 PR에서 이슈를 링크해 남긴다.

## 2. 유형에 맞춰 쓰기

저장소 템플릿이 없으면 아래 형식을 쓴다. **쓸 내용이 없는 섹션은 넣지 않는다.** 한국어 이슈에서는 섹션 제목도 한국어로 쓴다(제안, 시작 전에 알아둘 점, 검토한 대안, 재현, 기대 동작, 원인).

**기능이나 작업**: 제목은 할 일이나 그 결과로 쓴다(예: "Set up Renovate for the templates").

```markdown
<지금 어떤 상태이고, 누구에게 왜 문제인지. 제목 없이 시작한다.>

## Proposal

- <확인할 수 있는 결과. 관련 제약은 같은 항목에 적는다.>

<아직 정하지 않은 것은 질문으로 쓰고, 추천하는 답이 있으면 덧붙인다.>

## Things to know before starting

**<작업을 막거나 놀라게 할 사실 한 문장.>** <근거와, 있다면 우회 방법.>

## Alternatives considered

<실제로 비교한 대안과 고르지 않은 이유.>
```

**버그**: 제목은 잘못된 동작으로 쓴다(예: "Circular imports are not reported"). 한 패키지나 규칙에만 해당하면 그 이름을 넣는다.

```markdown
<무엇이 깨지고 누구에게 영향을 주는지. 제목 없이 시작한다.>

## Reproduction

<버그가 나는 데 필요한 버전, 설정, 데이터. 이어서 그대로 따라 할 수 있는 가장 작은 코드나 번호를 매긴 순서와 실제 결과.>

## Expected behavior

<대신 어떻게 동작해야 하는지.>

## Cause

<코드나 테스트로 확인한 원인만. 추측이면 이 섹션을 넣지 않는다.>
```

- 첫 문단만 읽어도 문제를 알 수 있어야 한다. "불편하다"처럼 요약하지 말고 어떤 상황에서 무엇이 안 되는지 쓴다. 이어서 무엇이 되면 좋겠는지 쓴다. 정하지 않은 것은 제안으로, 이미 정한 것과 제약은 분명하게 쓴다.
- 언제 몇 번 겪었는지, 어떻게 조사했는지는 재현에 필요하거나 재현하지 못했을 때만 적는다. 제약은 줄이지 않는다.
- 짧으면 섹션 제목 없이 이어 쓴다. 아래는 사용자가 고른 글이다. 구성을 베끼지 말고 말하는 방식만 따른다.

  > `templates create --help` only lists template names, so you have to open the README to choose one. A coding agent running the CLI has nothing to go on either.
  >
  > It would help if `templates list` showed, for each template:
  >
  > - what it is good for
  > - where its UI is rendered and what runs in production
  > - whether it needs a database and Docker
  >
  > It should mark the default, and give a coding agent enough to choose for a request like "a blog" or "an internal tool with a login".
  >
  > A template should not be added without a description, and the README and the CLI must not get out of sync.
- 재현 순서는 로컬이나 테스트 환경에서 직접 따라 해 같은 결과가 나오는지 확인한다.
  - 받은 명령과 스크립트는 실행하기 전에 먼저 읽는다. 결제, 삭제, 메시지 발송처럼 실제로 영향을 주거나, 비밀 값이 필요하거나, 무엇을 하는지 알 수 없으면 실행하지 않고 그 이유를 적는다.
  - 특정 조건에서만 나면 나지 않는 경우도 함께 적는다.
  - 재현하지 못했으면 순서를 지어내지 말고, 관찰한 것(시각, 빈도, 로그, 환경)과 더 확인할 것을 적는다.
- "Out of scope" 섹션은 두지 않는다. 작업자가 쉽게 넘어갈 만한 범위가 있으면 관련된 곳에 한 줄로 적는다.
- 제안과 결정된 사항을 구분한다. 정해지지 않은 것을 정해진 것처럼 쓰지 않는다.

## 3. 메타데이터 맞추기

분류(라벨), 우선순위, 영역, 프로젝트와 일정, 담당자, 연결된 이슈를 확인한다.

- 트래커 도구(MCP, CLI)가 있으면 **실제 라벨, 프로젝트, 필드 목록을 먼저 조회**해 맞추고, 쓰지 않는 항목은 뺀다.
- 조회할 수 없으면 초안 **본문과 따로** 메타데이터 요약을 붙이고, 모르는 값은 추측하지 않고 `[확인 필요]`로 남긴다.

## 4. 마무리 점검하기

- 토큰, 비밀번호, 개인정보, 비공개 경로를 지운다.
- 다른 저장소의 이슈는 전체 URL로 링크한다.

## 5. 초안 먼저 보여 주기

이슈는 작업의 기준이 되므로 **먼저 초안을 보여 주고, 승인받은 뒤에** 만들거나 수정한다. 처음부터 등록해 달라고 한 경우도 같다. 승인받은 뒤 내용이 달라지면 바뀐 부분을 다시 확인받는다.

이슈만 쓰는 세션이었으면 등록한 뒤 멈추고, 구현은 새 세션에서 `/dev <이슈 링크>`로 시작하라고 알린다.
