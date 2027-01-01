---
name: research
description: "Find out a fact that a decision depends on, such as how a library, tool, API, or service behaves in a given version, and report it with its source and what could not be confirmed. Use this skill when the user asks to research, compare, or check something outside the codebase, such as '이거 지원하는지 조사해줘' or 'is this still true in v5?', or when another skill needs such a fact before asking or planning. Do not use for finding code in the current repository, for diagnosing a bug, or for researching a company."
---

# 조사하기

결정에 필요한 사실을 찾아 근거와 함께 알린다. 결정은 사용자가 한다.

- 무엇을 정하려는 조사인지 먼저 적는다. 쓰는 버전을, 새로 고르는 것이면 최신 안정 버전을 기준으로 삼는다.
- 블로그, 검색 요약, 메모리는 단서로만 쓰고 그 버전의 문서나 소스까지 따라간다. 서로 다르면 실행 결과, 소스, 문서 순으로 믿는다.
- 동작은 되도록 로컬이나 테스트 환경에서 실행해서 확인한다. 찾은 명령과 스크립트는 먼저 읽는다. 결제, 삭제, 메시지 발송처럼 실제로 영향을 주거나, 비밀 값이 필요하거나, 무엇을 하는지 알 수 없으면 실행하지 않고 그렇게 적는다.
- 답을 찾으면 폐기, 변경, 알려진 버그처럼 뒤집을 근거를 한 번 찾아보고, 없으면 끝낸다. 답을 찾지 못했으면 방법을 바꿔 두 번까지만 더 찾고, 확인하지 못했다고 적는다.
- 조사를 맡겼더라도 결론을 바꾸는 근거는 직접 확인한다.
- 결과는 이슈 초안, 계획, 답변 가운데 쓸 곳에 적고, 파일은 사용자가 원할 때만 만든다.
- 다시 쓸 도구의 변화는 확인한 버전과 링크를 붙여 메모리에도 남긴다. 공개된 내용이고 여러 프로젝트에 해당하면, 지원할 때 공유로 남긴다. 다른 사람도 보는 저장소면 먼저 확인받는다. plan 모드에서는 계획에만 적는다.
