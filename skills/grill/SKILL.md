---
name: grill
description: "Settle what to build by asking the user about the decisions that change the outcome, in rounds and with a recommended answer for each, before an issue or any code is written. Use this skill when the user says 'grill me', asks to think an idea through, or brings a request whose result or constraints are still open, such as '이런 기능 어떨까' or '뭘 만들지 같이 정리하자'. Do not use in plan mode, for a clear bug or a fully specified change, for a request to carry through to a PR such as /dev, or for deciding how to implement something already settled."
---

# 질문으로 정하기

결과나 제약이 달라지는 결정을 사용자와 함께 끝낸다.

- 그런 결정은 알아서 정하지 않고 묻는다. 사실은 직접 찾고, 코드 밖의 사실은 `research` 스킬로 확인한다.
- 지금 답할 수 있는 것을 추천하는 답과 함께 `ask`로 한 번에 묻고, 그 답으로 새로 생긴 결정을 다시 묻는다. 남은 결정이 없으면 끝낸다.
- 말로 정하기 어려우면 시제품을 만들지 묻는다.
- 이슈로 남길 일이면 같은 세션에서 `write-issue` 스킬로 이어 가 초안으로 확인받는다. 아니면 정한 것과 미룬 것을 정리해 알린다.
