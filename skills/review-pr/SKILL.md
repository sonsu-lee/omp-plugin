---
name: review-pr
description: "Review a pull request diff for goal alignment, defects, risk, and Small CLs split opportunities, and draft structured feedback using Conventional Comments. Use this skill when the user asks to review a PR, inspect a branch diff for feedback, check someone else's changes, or prepare review comments. Do not use for writing a PR description, drafting an issue ticket, or directly editing code."
metadata:
  version: "0.2.1"
---

# Pull Request 리뷰 가이드

코드 리뷰의 목적은 취향 검사가 아니라 **변경이 의도한 문제를 안전하게 해결하는지 판단하고, 작성자가 바로 행동할 수 있는 피드백으로 머지 결정을 돕는 것**이다. 리뷰 언어와 체크리스트는 대상 저장소의 기존 관례·도메인 가이드를 최우선으로 따른다.

## 1. 리뷰 진행 순서

### 큰 그림부터 확인한다
1. **PR 설명과 Diff의 정합성**: PR이 주장하는 동기(Why)·목적(Goal)·범위와 실제 diff가 일치하는지 먼저 대조한다. **본문에 언급되지 않은 동작 변경, 부수효과, 설정·권한 변경**이 숨어 있으면 최우선으로 짚는다.
2. **Stacked PR 및 크기 점검**: Stacked PR이라면 `main`이 아니라 **직전 부모 브랜치 대비 증분**에 집중한다. 반대로 리팩터링과 기능·버그 수정이 뒤섞여 리뷰를 방해하거나 과도하게 크다면, 세부 지적보다 분할·스태킹 필요성을 먼저 판단한다(파일 전체 삭제·신뢰할 수 있는 자동 리팩터링은 예외).
3. **티켓 제약의 합리적 해석**: 연결된 티켓의 세부 구현 지시와 다르더라도, 핵심 **목표 상태(Outcome)와 필수 불변조건**을 더 잘 충족한다면 문자 그대로 되돌리라고 요구하지 않는다.

### 핵심 로직과 리스크에 집중한다
포맷팅·단순 리네임·자동 생성 파일은 빠르게 넘기고, **경계·실패 경로, 공개 API·스키마·권한 호환성, 변경된 동작의 테스트 누락, 롤백·민감 정보 노출 리스크**에 시간을 쓴다.

## 2. 코멘트 구조화 (Conventional Comments)

모든 개별 코멘트에 의도와 차단 여부가 바로 드러나는 라벨을 붙인다.

| 라벨 | 기준 | 머지 차단 |
| --- | --- | --- |
| `blocking` | 버그, 숨은 동작 변경, 보안·데이터 손실 위험, 필수 계약 위반, 치명적 테스트 누락 | **예** |
| `suggestion` | 더 나은 설계·가독성·성능 개선 제안 | 아니오 |
| `question` | 코드만으로 의도나 전제가 불분명할 때 확인 요청 | 확인 필요 |
| `nit` | 사소한 표현·네이밍 개선(작성자 판단에 위임) | 아니오 |
| `praise` | 유지할 만한 좋은 설계·테스트를 짧게 짚을 때 | 아니오 |

- `blocking`과 `suggestion`은 반드시 **위치(`path:line`) · 근거와 영향 · 구체적 대안** 3요소를 갖춘다.
- 추측이나 취향을 결함처럼 단정하지 않고 `question`으로 묻는다. 같은 패턴의 반복 지적은 대표 위치 한 곳에 묶는다.

## 3. 출력 형식과 발행의 분리

```markdown
## 리뷰 요약
- **판정**: Approve / Comment / Request Changes
- **핵심 판단**: (1~3문장 — 목적 정합성, 가장 큰 리스크 또는 승인 근거)

## 코멘트
- **[blocking]** `path/to/file.ts:42` — ...
- **[suggestion]** `path/to/file.ts:88` — ...
```

기본 결과물은 검토용 **리뷰 초안**이며, 실제 PR 리뷰 제출·코멘트 등록은 사용자 승인 후 현재 환경의 도구로 실행한다.
