# omp-plugin

요청이나 이슈를 받아 구현하고 draft PR로 올리는 [omp](https://omp.sh) 플러그인입니다.

```text
/dev issue://204
```

이 한 줄로 구현과 리뷰, 검증을 거쳐 draft PR을 올리고 첫 CI 결과까지 확인합니다. 머지는 사람이 합니다.

## 설치

```bash
omp plugin install github:sonsu-lee/omp-plugin
```

[단독 실행 파일](https://omp.sh/docs/install)로 설치한 omp와 `git`, 로그인된 [`gh`](https://cli.github.com)가 필요합니다. macOS에서만 확인했습니다.

## 사용법

| 커맨드 | 언제 | 하는 일 |
| --- | --- | --- |
| [`/dev`](#dev) | 작업을 시작할 때 | 구현해서 draft PR을 올리고 첫 CI까지 확인 |
| [`/pr`](#pr) | 올린 PR에 리뷰, 충돌, CI 실패가 생겼을 때 | 한 번에 모아 처리 |
| [`/clean`](#clean) | 머지한 뒤 | 머지된 PR의 worktree와 로컬 브랜치 정리 |
| [`/bugs`](#bugs) | 이미 있는 코드가 미덥지 않을 때 | 버그 후보를 찾아 검증 |

무엇을 만들지 아직 정하지 않았으면 "이런 기능을 생각 중인데 같이 정리하자"처럼 말하면 됩니다. 결정할 것을 질문으로 정하고, 필요한 사실은 조사합니다. 이슈로 남길 일이면 이어서 초안을 쓰고, 크면 이슈와 PR을 어떻게 나눌지도 보여 줍니다.

### `/dev`

```text
/dev issue://204
/dev 검색 결과를 최신순으로도 볼 수 있게 해줘
/dev 결제 모듈 리팩터링, 커밋까지만
/dev
```

아무것도 적지 않으면 지금까지 대화에서 합의한 내용으로 시작합니다. 커맨드 없이 "issue://204 작업해서 PR 올려줘"라고 해도 됩니다.

- **큰 작업은 PR을 나눕니다.** 한 PR로 리뷰하기 어려우면 나눌 PR의 목록을 보여 주고 멈춥니다. 확인하면 목록을 이슈에 적고, 이슈마다 worktree 하나에서 PR을 차례로 만듭니다. PR 하나를 마칠 때마다 멈추고 다음 명령을 알려 줍니다.
- **방법이 여럿이면 계획부터 승인받습니다.** 에이전트가 plan 모드로 바꿔 계획을 보여 줍니다. 할 일이 분명하면 바로 만듭니다. 계획을 먼저 보고 싶으면 "계획부터 세워줘"라고 하면 됩니다.
- **다른 목적의 일은 섞지 않습니다.** 작업 중에 발견하면 이슈 초안으로 보여 주고, 확인을 받은 뒤에 올립니다.
- **본인 저장소의 PR은 묻지 않고 draft로 올립니다.**

### `/pr`

```text
/pr 42
```

충돌, 리뷰 댓글, 이 PR 때문에 생긴 CI 실패를 한 번에 처리합니다. 번호를 적지 않으면 현재 브랜치의 PR이 대상입니다. 처리할 것이 없으면 건너뛰고 머지하면 됩니다.

### `/clean`

```text
/clean
```

현재 저장소에서 머지된 PR의 worktree와 로컬 브랜치를 모두 찾아 지웁니다. 커밋하지 않은 변경 사항이나 올리지 않은 커밋이 있으면 지우지 않고 이유를 알립니다.

### `/bugs`

```text
/bugs src/payment
```

버그 후보를 넓게 찾은 뒤, 영향이 큰 최대 15개를 하나씩 반박해 봅니다. 확인된 버그와 검증하지 않은 후보를 나누어 보고하며, 코드는 고치지 않습니다.

## 스킬

커맨드 없이 말로 요청해도 상황에 맞는 스킬이 쓰입니다.

| 스킬 | 하는 일 |
| --- | --- |
| [`develop`](skills/develop/SKILL.md) | 요청이나 이슈에서 draft PR까지 진행. 개발 원칙도 여기에 있음 |
| [`finish-pr`](skills/finish-pr/SKILL.md) | 올린 PR의 충돌, 리뷰, CI 처리 |
| [`clean-merged`](skills/clean-merged/SKILL.md) | 머지된 PR의 worktree와 로컬 브랜치 정리 |
| [`find-bugs`](skills/find-bugs/SKILL.md) | 이미 있는 코드에서 버그 찾기 |
| [`simplify-code`](skills/simplify-code/SKILL.md) | 필요 없는 코드 덜어내기 |
| [`grill`](skills/grill/SKILL.md) | 무엇을 만들지 질문으로 정하기 |
| [`research`](skills/research/SKILL.md) | 결정에 필요한 사실을 1차 자료에서 확인 |
| [`write-issue`](skills/write-issue/SKILL.md) | 이슈 초안 작성, 이슈와 PR 나누기 |
| [`write-pr`](skills/write-pr/SKILL.md) | PR 제목과 본문 작성 |
| [`git-conventions`](skills/git-conventions/SKILL.md) | 브랜치 이름과 커밋 나누기 |
| [`review-pr`](skills/review-pr/SKILL.md) | 다른 사람의 PR 리뷰 |
| [`design-ui`](skills/design-ui/SKILL.md) | 화면 디자인 |
| [`review-ui`](skills/review-ui/SKILL.md) | 화면 검토 |

스킬 말고도 세 가지가 함께 설치됩니다.

- [`bug-judge`](agents/bug-judge.md): `find-bugs`가 찾은 후보를 반박하는 읽기 전용 에이전트입니다. `modelRoles`의 `review` 모델을 쓰고, 없으면 `slow`를 씁니다.
- [`readable-top`](rules/readable-top.md): 모든 세션에 적용되는 코드 작성 규칙입니다.
- [`start-plan`](extensions/start-plan.ts): 계획이 필요할 때 에이전트가 plan 모드로 바꾸는 도구입니다. 대화형 터미널에서만 쓸 수 있습니다. 잘못 켜지면 `Alt+Shift+P`로 끕니다.

## 개발

저장소를 클론해 연결하면 고친 내용을 바로 써 볼 수 있습니다.

```bash
git clone https://github.com/sonsu-lee/omp-plugin.git
omp plugin link ./omp-plugin
```

무엇을 넣고 뺄지는 이렇게 정합니다.

- 실제 작업에서 같은 불편을 두 번 겪었을 때만 추가하고, 쓰지 않는 기능은 지웁니다.
- omp가 이미 하는 것은 적지 않습니다. 기본 지침은 `/context`에서, 내장 규칙은 `omp ttsr list`에서 볼 수 있습니다.
- 되풀이되는 특정한 실수는 스킬에 적기 전에 [`/omfg` 규칙](https://omp.sh/docs/ttsr)이나 테스트로 막을 수 있는지 확인합니다.
- `/dev`의 동작을 바꾸는 문장은 변경 전후로 같은 과제를 시켜 보고, 나아진 것이 없으면 넣지 않습니다.
- `readable-top`은 세 줄을 넘기지 않습니다. 길어지면 다른 지시가 묻힙니다.
- 기계로 잡을 수 있는 것은 린트에, 특정 프로젝트의 규칙은 그 저장소에 둡니다.
- 리뷰 도구는 정하지 않습니다. 사용자의 `AGENTS.md`나 프로젝트 규칙을 따릅니다.

## 라이선스

[MIT](LICENSE)

`grill`은 Matt Pocock의 [`grilling`](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)([MIT](https://github.com/mattpocock/skills/blob/main/LICENSE), Copyright (c) 2026 Matt Pocock)을 바탕으로 고쳐 썼습니다.
