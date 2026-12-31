---
name: find-bugs
description: "Find bugs in code that already exists by having scouts search widely and a stronger model try to disprove the 15 highest-impact candidates, then report confirmed bugs separately from unverified candidates. Use this skill when the user runs /bugs or asks to hunt for bugs in a folder, file, or module, such as '이 폴더에서 버그 찾아줘' or 'look for bugs in src/payment'. Do not use for reviewing a diff, commit, or pull request, for finding the cause of a bug the user already described, or for fixing bugs."
---

# 이미 있는 코드에서 버그 찾기

`scout`가 후보를 넓게 찾고, `bug-judge`가 영향이 큰 15개까지 하나씩 반박한다. 확인된 버그와 검증하지 않은 후보를 나눠 보고한다. 코드는 고치지 않고 이슈도 올리지 않는다.

## 1. 범위 나누기

받은 경로에서 `git ls-files --cached --others --exclude-standard`로 파일을 모은다. 테스트, 생성된 파일, 잠금 파일은 뺀다. 테스트는 의도를 확인할 때만 읽는다. 남은 파일이 없으면 알리고 멈춘다.

같이 읽어야 이해되는 파일끼리 묶고, 한 묶음은 800줄 안팎으로 한다. 묶음이 6개를 넘으면 시작하기 전에 어느 묶음부터 볼지 묻는다.

## 2. 후보 찾기

`task` 한 번에 묶음마다 `scout`를 하나씩 띄운다. 각 작업에는 다음을 적는다.

- 저장소의 절대 경로와 맡은 파일. 맡은 파일은 길면 나눠서라도 처음부터 끝까지 읽고, 호출하는 쪽과 불러 쓰는 쪽은 필요한 만큼 읽는다.
- 프로젝트의 `AGENTS.md`가 있으면 먼저 읽으라는 지시. 서브에이전트에는 이 파일이 자동으로 전달되지 않는다.
- 이 코드가 하는 일 한두 문장
- 찾을 것: 잘못된 결과, 데이터 손실, 멈춤, 삼킨 오류, 동시에 실행될 때의 문제. 스타일, 이름, 성능 취향, 빠진 테스트는 뺀다.
- 후보마다 적을 것: `path:line`과 그 줄의 코드, 문제가 생기는 구체적인 입력이나 상태, 그때 나오는 잘못된 결과
- 확신이 없어도 구체적인 입력을 댈 수 있으면 낸다. 댈 수 없으면 내지 않는다. 하나도 없으면 없다고 답한다.
- 끝까지 읽은 파일의 목록, 그러지 못한 파일과 이유

## 3. 후보 추리기

원인이 같은 후보는 합친다. 적힌 줄을 열어 코드가 다르면 같은 파일에서 찾아 위치를 바로잡는다. 그 코드가 없거나 입력이 구체적이지 않으면 버린다. 맞는지는 여기서 판단하지 않는다.

## 4. 반박하기

영향이 큰 순서로 15개까지만 `bug-judge` 하나에 넘긴다. 데이터 손실, 명령 전체의 실패, 잘못된 결과, 표시 문제 순서다. 나머지는 검증하지 않고 따로 남긴다. 검증하는 모델의 한도를 아끼고, 읽을 수 있는 양만 보고하기 위해서다. 저장소의 절대 경로, `AGENTS.md`를 먼저 읽으라는 지시, 후보마다 위치, 입력, 결과를 넘긴다. 내 의견이나 몇 명이 찾았는지는 적지 않는다. 남은 후보가 없으면 건너뛴다. 판정이 돌아오지 않은 후보는 검증하지 않은 후보로 옮긴다.

## 5. 보고하기

- **확인된 버그**를 영향이 큰 순서로 적는다. 버그마다 위치, 생기는 조건, 사용자가 겪는 일, 가장 작은 고칠 방법을 적는다.
- **불명**은 따로 모아 무엇을 하면 알 수 있는지 적는다.
- **검증하지 않은 후보**는 위치와 결과를 한 줄씩만 적는다. 원하면 이어서 검증한다고 알린다.
- 마지막에 본 파일 수와 합친 뒤의 후보, 버림, 확인, 기각, 불명, 미검증의 수를 적는다. 끝까지 보지 못한 파일이 있으면 이유와 함께 알린다. `scout`의 답에 없는 파일도 보지 못한 것으로 센다.

고치려면 버그를 골라 `/dev`로 넘기라고 안내한다.
