---
name: simplify-code
description: "Write or rewrite code so that every line earns its place, without losing behavior that matters. Use this skill before you create or change a CI workflow, a shell script, or release automation, including when you port one from another repository, and when the user says code is messy, overbuilt, or looks machine-written, or asks to simplify it. Do not use for formatting, renaming, or finding bugs."
---

# 코드 덜어내기

모든 줄에 "이 줄이 없으면 무엇이 잘못되는가"를 묻는다. 답이 없으면 지운다.

## 1. 필요한 일인지 먼저 보기

- 코드를 쓰기 전에 무엇을 해결하려는 요청인지, 이미 있는 기능이나 도구로 처리할 수 있는지 확인한다.
- 요청받은 동작 자체가 필요 없어 보이면 마음대로 빼지 않고 먼저 묻는다. 빼면 무엇이 달라지는지와 추천안을 함께 적고, 여러 개면 한 번에 묻는다.
- 물을 수 없으면 요청대로 만들고, 필요 없어 보인 이유를 결과에 적는다.
- 겉으로 드러나는 동작이 그대로라면 묻지 않고 지운다.

## 2. 덧대지 말고 다시 짜기

- 덧대어 복잡해진 코드는 억지로 다듬지 않는다. 바꾸기 전 원본에서 다시 시작해 필요한 것만 더한다.
- 다른 저장소의 코드는 구조만 참고한다. 그곳의 사정에 맞춰 넣은 처리까지 옮기지 않는다.

## 3. 덜어내기

- 요청에 들어 있는 동작은 덜어내지 않는다. 참고하라고 제시한 코드가 사용자에게 제공하는 동작도 요청에 포함된다.
- 기본값과 같은 옵션이나 일어나지 않는 상황에 대한 처리는 지운다.
- 뒤에서 호출하는 도구가 이미 거부하는 것은 다시 검사하지 않는다. 실제로 거부하는지는 문서나 소스로 확인한다.
- 값은 쓰는 곳에서 읽는다. 넘기려고 변환하고 있다면 읽는 위치가 잘못된 것이다.
- 주석은 코드만 봐서는 알 수 없는 이유만 남긴다.
- 바깥에서 들어온 입력의 검증, 데이터 손실 방지, 보안, 접근성은 줄이지 않는다.
- 판단이 갈리면 [지울 코드와 남길 코드](references/patterns.md)의 예시와 비교한다.

## 4. 읽히게 쓰기

- 값을 구하는 부분과 내보내는 부분(출력, 파일, API 호출)을 빈 줄로 나눈다.
- 구조가 있는 데이터는 `sed`나 정규식 대신 파서(`jq`, `yq`)로 읽는다.
- 한 줄에 몰아넣은 코드는 짧아도 단순한 것이 아니다.

## 5. 지운 것 되짚기

- 지운 조건마다 원래 막던 상황을 적고, 지금은 무엇이 막는지 답한다.
- 삭제, 결제, 배포처럼 되돌릴 수 없는 동작은 실제 대상에 실행하지 않는다. 임시 저장소나 테스트 환경에서 끝까지 실행하고, 그런 환경이 없으면 dry-run으로 확인한다. 실패 후 재시도할 때뿐 아니라 상관없는 변경이 들어온 경우도 본다.
- 그렇게 확인할 수 없는 부분은 확인하지 못했다고 밝힌다.
- 동작이 달라졌으면 결과를 알릴 때 먼저 밝힌다.
