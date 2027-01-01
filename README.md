# omp-plugin

요청이나 이슈를 받아 구현하고 draft PR로 올리는 개발 흐름을 담은 [omp](https://omp.sh) 플러그인입니다.

```text
/dev issue://204
/dev 검색 결과를 최신순으로도 볼 수 있게 해줘
/dev 결제 모듈 리팩터링, 커밋까지만
/dev
/pr 42
/clean
/bugs src/payment
```

| 커맨드 | 언제 | 하는 일 |
| --- | --- | --- |
| `/dev` | 작업을 시작할 때 | 구현해서 draft PR을 올리고 첫 CI까지 확인 |
| `/pr` | 올린 PR에 리뷰, 충돌, CI 실패가 생겼을 때 | 한 번에 모아 처리 |
| `/clean` | 머지한 뒤 | 머지된 PR의 worktree와 로컬 브랜치를 모두 찾아 정리 |
| `/bugs` | 이미 있는 코드가 미덥지 않을 때 | 버그 후보를 넓게 찾아 영향이 큰 15개까지 검증하고, 나머지는 미검증으로 구분 |

`/dev`에 아무것도 적지 않으면 지금까지 대화에서 합의한 내용으로 시작합니다. 커맨드 없이 "issue://204 작업해서 PR 올려줘"라고 해도 됩니다. 리뷰나 충돌이 없으면 `/pr`은 건너뛰고 머지하면 됩니다.

한 PR로 리뷰하기 어려운 작업이면 `/dev`가 나눌 PR의 목록을 보여 주고 멈춥니다. 확인하면 목록을 이슈에 댓글로 남기고, PR마다 worktree와 [Tern](https://stencil.so/tern) 탭을 하나씩 열어 진행합니다. 앞 PR에 기대는 PR의 탭은 앞 PR이 첫 CI를 통과한 뒤에 열립니다. Tern이 아니면 직접 실행할 명령을 알려 줍니다.

이슈는 목적이 다를 때만 나눕니다. 작업하다 다른 목적의 일이 나오면 지금 PR에 섞지 않고 이슈 초안으로 보여 줍니다.

`/clean`은 커밋하지 않은 변경이나 올리지 않은 커밋이 있으면 지우지 않고 이유를 알립니다.

머지는 사람이 합니다. 이슈는 확인을 받고 올리고, 본인 저장소의 PR은 draft로 바로 올립니다.

## 설치

```bash
omp plugin link ~/dev/projects/omp-plugin
```

`git`과 `gh`가 필요합니다. 스크립트는 단독 실행 파일로 설치한 omp에 들어 있는 Bun으로 실행하며, macOS에서만 확인했습니다.

## 구성

| 스킬 | 하는 일 |
| --- | --- |
| `develop` | 요청이나 이슈에서 draft PR까지 진행. 개발 원칙도 여기에 있음 |
| `finish-pr` | 올린 PR의 충돌, 리뷰, CI 처리 |
| `clean-merged` | 머지된 PR의 worktree와 로컬 브랜치 정리 |
| `simplify-code` | 필요 없는 코드 덜어내기 |
| `write-issue` | 이슈 초안 작성 |
| `write-pr` | PR 제목과 본문 작성 |
| `git-conventions` | 브랜치 이름과 커밋 나누기 |
| `review-pr` | 다른 사람의 PR 리뷰 |
| `find-bugs` | 이미 있는 코드에서 버그 찾기 |
| `design-ui` | 화면 디자인 |
| `review-ui` | 화면 검토 |

`agents/bug-judge.md`는 `find-bugs`가 찾은 후보를 반박하는 읽기 전용 에이전트입니다. `modelRoles`의 `review` 모델을 쓰고, 없으면 `slow`를 씁니다. 후보는 omp에 들어 있는 `scout`가 찾습니다.

`rules/readable-top.md`는 모든 세션에 적용됩니다. 길어지면 다른 지시가 묻히므로 세 줄을 넘기지 않습니다.

## 고칠 때

- 같은 불편이 실제 작업에서 두 번 나왔을 때만 추가합니다.
- omp가 이미 하는 것은 적지 않습니다. 기본 지침은 `/context`에서, 내장 규칙은 `omp ttsr list`에서 볼 수 있습니다.
- 되풀이되는 특정한 실수는 스킬에 적기 전에 `/omfg` 규칙이나 테스트로 막을 수 있는지 봅니다.
- `/dev`의 동작을 바꾸는 문장은 같은 과제를 전후로 시켜 보고, 나아진 것이 없으면 넣지 않습니다.
- 쓰지 않는 기능은 지웁니다.
- 기계로 잡을 수 있는 것은 린트에, 특정 프로젝트의 규칙은 그 저장소에 둡니다.
- 리뷰 도구는 정하지 않습니다. 사용자의 `AGENTS.md`나 프로젝트 규칙을 따릅니다.

## 참고한 것

원칙의 문장은 새로 썼고, 생각은 아래에서 가져왔습니다.

- [pstack](https://github.com/cursor/plugins/tree/main/pstack): MIT License, Copyright (c) 2026 Lauren Tan
- [ponytail](https://github.com/DietrichGebert/ponytail)
- [mattpocock/skills](https://github.com/mattpocock/skills)
- [안 봐도 뻔한 우선순위 큐처럼](https://saengmotmi.netlify.app/article/i-dont-read-priority-queues/)
- [코딩하는 기술사](https://www.youtube.com/@codingpe): 아키텍처를 정하는 순서

실무 사례의 출처는 `skills/develop/references/cases.md`의 항목마다 있습니다.
