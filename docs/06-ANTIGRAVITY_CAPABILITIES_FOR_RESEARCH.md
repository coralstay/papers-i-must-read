---
title: 06-ANTIGRAVITY_CAPABILITIES_FOR_RESEARCH
description: 실험 1·2 및 3-깊이 문헌 검증·이론·실증 연구 수행에 필요한 Google Antigravity 기능별 매핑과 Why·How·Verify·Limit 설계 분석
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 6. 이 연구 프로그램을 수행하기 위해 필요한 Google Antigravity 기능 분석

> [← 저장소 대문으로 돌아가기](../README.md) · [5. 이론·수식 연구 보고서](./05-THEORETICAL_RESEARCH_SE_CONTROLLED_AGENTS.md)

본 문서는 *\"이 대규모 문헌 검증, 36개 저장소 분석, 이론·수식 연구, 그리고 향후 실험 1·2 대조 검증을 수행할 때 Google Antigravity의 어떤 기능이 필요한가?\"*에 대해, Google Antigravity 공식 문서(`antigravity.google`)와 내장 가이드 기준으로 **실제 존재하는 기능만** 추려 `Why · How · Verify · Limit` 프레임워크로 정리한 안내서입니다.

---

## 1. 왜 Antigravity의 특정 기능 조합이 필요한가 (`Why`)

단일 채팅 창에서 대화형 에이전트 1개만 호출하는 기존 방식은 본 연구가 요구하는 4가지 조건을 구조적으로 충족하지 못합니다.
1. **문맥 창 오염과 규모 병목**: 36개 저장소 전수 조사 + 454건 기인용 문헌 수확 + 8개 트랙 3-깊이 논문 수집 + 독립 감사를 단일 대화에 몰아넣으면 문맥 부패(Laban 외, *ICLR 2026 Oral*)로 후반부 정확도가 급락합니다.
2. **자기 검증의 순환 편향**: 논문을 수집한 동일 문맥이 자기 인용을 검증하면 환각된 `DOI`·수치·판본 혼용을 놓칩니다(실제로 본 작업에서 독립 감사 에이전트 8기가 27건의 서지·수치 오류와 1건의 범위 이탈을 적발했습니다).
3. **실험 1·2의 결정론적 제어·계측 요구**: 훅 차단, 샌드박스 격리, 관찰자 효과 없는 매 턴 실행 로그(`transcript.jsonl`), 재현 가능한 다중 조건(`Prompt-Only` vs `Hooks` vs `Typed-CLI`) 반복 실행(`pass^3`)은 플랫폼 차원의 훅·샌드박스·프로그래밍 가능 소프트웨어 개발 키트(Software Development Kit) 없이는 수동 반복이 불가능합니다.
4. **이론·수식 추론과 대량 병렬 처리의 역할 분리**: 수식 정식화·증명 검토에는 깊은 추론 모델이 필요하고, 수십 개 저장소·논문 배치 스캔에는 빠른 병렬 오케스트레이션이 필요합니다.

---

## 2. 연구 단계별 필수 Antigravity 기능 매핑 (`How · Verify · Limit`)

| 연구 단계 | 필요한 Antigravity 기능 | 어떻게 동작하는가 (`How`) | 무엇으로 확인하는가 (`Verify`) | 대가 및 적용 한계 (`Limit`) |
| :--- | :--- | :--- | :--- | :--- |
| **① 대규모 전수 조사 · 3-깊이 문헌 수집 · 독립 교차 감사** | **동적 워크플로 (`run_workflow`)** + **읽기 전용 리서치 서브에이전트 (`research` / `invoke_subagent`)** | Python 워크플로 스크립트가 `phase()`, `parallel()`, `pipeline()`, `agent(..., schema=...)` 프리미티브로 수십 개 에이전트를 병렬·단계별 오케스트레이션하고, 각 에이전트가 엄격한 `JSON Schema`로 `finish` 결과를 반환합니다. 수집 단계와 감사 단계를 별도 `phase`의 새 문맥으로 물리 분리해 자기검증 편향을 차단합니다. | 본 저장소 구축 실증: 3개 워크플로 총 **30개 병렬 에이전트**(36개 저장소 조사 9기 + 기존 인용 수확 5기 + 3-깊이 수집 8기 + 독립 감사 8기)가 스키마 위반 0건으로 완료되었고 감사 단계에서 27건 정정·1건 제외를 적발했습니다. | `parallel()` 내 1개 에이전트가 실패하면 전체 호출이 취소되므로 배치 분할과 명확한 `schema` 설계가 필요하며, 워크플로 내부에서는 사용자에게 중간 승인을 물을 수 없습니다. |
| **② 깊은 이론 · 수식 유도 · 증명 검토** | **플래그십 추론 모델 (`Gemini 4 Neon` 높은/최대 사고 수준 또는 `Gemini 4 Carbon`)** 및 **`Orchestrator` 모드** | 복잡한 수학적 정식화·명제 검증·아키텍처 종합에는 `Gemini 4 Neon`(`High`/`Extra` 사고 수준) 또는 `Gemini 4 Carbon`을 사용하고, 계획 수립과 빠른 병렬 실행을 분리할 때는 플래너+고속 실행기(`Gemini 4 Hydrogen`) 조합인 `Orchestrator`를 활용합니다. | 수식 유도 일관성, 원전 정리 조건(예: Ashby $V_O \ge V_D - V_R$, Skalse 정리 1 동치 조건) 일치 여부, 반증 기준의 논리적 완결성 검토. | 최상위 추론 모델(`Gemini 4 Neon`·`Carbon`)은 유료 플랜(Google AI Pro·Ultra, Gemini for business Team Standard·Premium, Workspace/GCP Pay-As-You-Go, Gemini Enterprise)에서 제공되며 무료·체험 계정에서는 제한됩니다. |
| **③ 실험 1(통제 훅 vs 프롬프트) 구현 및 제어** | **규칙 (`Rules` / `AGENTS.md`)** + **스킬 (`Skills` / `SKILL.md`)** + **플러그인 (`Plugins`)** + **런타임 훅 (`Hooks`: `InspectHook` · `DecideHook` · `TransformHook`)** | `.agents/rules/*.md`와 `AGENTS.md`는 프롬프트 기반 대조군(`Prompt-Only`) 역할을, `.agents/hooks.json` 및 SDK 훅(`PreToolCallDecideHook` 등 차단 게이트 `DecideHook`, 읽기 전용 로깅 `InspectHook`, 출력 변환 `TransformHook`)은 결정론적 통제군(`Hooks-Strict`) 역할을 담당합니다. `Plugins`로 규칙·스킬·훅·MCP 서버를 단일 패키지로 묶어 대조군/실험군 전환을 재현합니다. | `settlebook`·`media-orchestrator`·`canary-rollout-lab`의 `.agents/hooks.json`이 금지 편집·`--no-verify`·`main` 직접 푸시를 실행 전 차단하는 단위 회귀 테스트로 확인. | 문자열 기반 `DecideHook`만으로는 셸 우회(`Denylist Fragility`, `arXiv:2606.15549`)를 100% 막지 못하므로 아래 터미널 샌드박스 및 원격 브랜치 보호와 반드시 병행해야 합니다. |
| **④ 실험 1·2 격리 실행 및 안전 경계** | **터미널 샌드박스 (`Terminal Sandbox`)** + **권한 정책 (`Permissions` / `Allowlist·Denylist`)** + **서브에이전트 워크트리 격리 (`workspace="branch"` / `"share"`)** | 운영체제 수준 샌드박스(`RunCommandConfig(enable_sandbox=True)`)로 네트워크와 워크스페이스 외부 접근을 차단하고, 병렬 편집 에이전트에는 `workspace="branch"` 또는 `"share"`로 독립 작업 사본을 부여해 상호 오염을 방지합니다. | 샌드박스 내부에서 외부 네트워크·비허용 경로 쓰기가 즉시 거부되고, `branch`/`share` 격리 워크스페이스가 종료 시 자동 정리됨을 확인. | `branch`/`share` 워크스페이스는 에이전트 종료 시 삭제되므로 반드시 커밋·패치 반환으로 결과를 회수해야 하며, 네트워크나 하드웨어 키 접근이 필요한 단일 단계만 예외 승인이 필요합니다. |
| **⑤ 실험 2(명령줄 제어 평면 vs MCP) 계측 및 무관찰자 효과 수집** | **Antigravity 명령줄 인터페이스 (`agy` CLI)** + **트랜스크립트 원장 (`transcript.jsonl`)** + **모델 컨텍스트 프로토콜 (`MCP`)** | 터미널 네이티브 환경(`agy`)에서 동일한 작업을 (a) `~/githubs/bin` 표준 명령줄 도구 전용, (b) 자유 셸, (c) `MCP` 서버 연동 조건으로 실행한 뒤, Antigravity가 자동 기록하는 `transcript.jsonl`을 `cli-matrix capture`로 사후 파싱해 관찰자 효과 없이 `Turn × Tool` 매트릭스를 추출합니다. | `engineering-baselines/docs/pilot-matrix-sample.md`에서 실제 Antigravity 57턴 `transcript.jsonl`을 무수정 파싱해 `1,901회` 호출·`89.7%` 준수율을 재현 검증 완료. | 오래된 대용량 도구 출력은 메모리에서 정리(`CLEARED`)될 수 있으므로 완전 원시 분석에는 `transcript_full.jsonl`을 참조해야 합니다. |
| **⑥ 대규모 대조 실험 자동화 (`10쌍 × 4암 × pass^3`)** | **Antigravity Python 소프트웨어 개발 키트 (`google-antigravity` Python SDK)** + **대화 관리 응용 프로그래밍 인터페이스 (`Conversations API`)** + **예약 작업 (`Scheduled Tasks`)** | 수동 채팅 대신 `google-antigravity` Python SDK(`Agent`, `LocalAgentConfig`, `CapabilitiesConfig`, `response.thoughts`, `response.tool_calls` 스트리밍)로 동일 과제 쌍을 `Prompt-Only`, `Hooks-Strict`, `Typed-CLI-Only`, `Hybrid` 설정별로 헤드리스 반복 실행(`k=3`)하고 토큰·도구 호출·사고 궤적을 자동 기록합니다. | 4개 실험군 × $k=3$ 반복 실행 결과(`NDJSON` + `SHA-256`)가 사람 개입 없이 재현 가능하게 수집되는지 자동 파이프라인으로 검증. | 헤드리스 대량 반복 실행은 토큰·API 비용이 누적되므로 반드시 `BudgetGuard` 비용 상한과 소규모 파일럿 승인 게이트를 선행해야 합니다. |
| **⑦ 병렬 구현·적대적 검증 협업 (선택적 고급 모드)** | **스웜 모드 (`/swarm` — 사용자 명시 호출 시)** + **Antigravity App 보조 패널 (`Artifacts`, `Files Changed`, `Swarm Board`)** | 사용자가 `/swarm`을 명시적으로 호출하면 코디네이터가 공유 보드 위에서 독립 작업 공간(`workspace="share"`)을 가진 작성자 에이전트와 적대적 검증자 에이전트를 조율합니다. | 적대적 검증자가 작성자의 산출물을 독립 검토하고 테스트 통과 후에만 메인 작업 트리에 통합됨을 확인. | 김유빈 외(2026) 및 명제 5가 경고하듯, **하나의 강결합 태스크에 여러 에이전트를 넣으면 역효과**가 나므로, 파일 결합이 끊어진 독립 모듈 분할 작업이나 작성-검증 분리 용도로만 선별 사용해야 합니다. |

---

## 3. 지금 당장 권장하는 Antigravity 활용 조합 (추천안)

1. **이론·문헌 확장 단계 (현재 단계)**: **`agy` CLI + `Gemini 4 Neon` (`Extra` 사고 수준) + `run_workflow` (`research` 병렬 수집 + 독립 감사 배치)**
   - 이유: 본 작업에서 증명되었듯, 30개 에이전트 규모의 수집·검증을 단일 스키마 계약으로 완결하면서도 자기검증 편향을 구조적으로 차단할 수 있습니다.
2. **실험 1·2 본 대조 실험 단계 (다음 단계)**: **`google-antigravity` Python SDK + Antigravity `Hooks`(`DecideHook`/`InspectHook`) + `Terminal Sandbox` + `cli-matrix`(`transcript.jsonl` 사후 수집)**
   - 이유: `pass^3` 반복 신뢰성과 `Prompt-Only` 대 `Hooks-Strict` 대 `Typed-CLI-Only` 3자 비교는 대화형 수동 프롬프트로는 통제 변수 고정이 불가능하므로, SDK 기반 헤드리스 하네스로 실험 조건을 코드화해야 동료 심사 수준의 재현성을 확보할 수 있습니다.
3. **권장 슬래시 명령어(사용자 직접 호출)**:
   - 장기·야간 대규모 대조 실험이나 심층 검증을 끝까지 완주할 때: `/goal` 또는 `/boost`
   - 본 실험 설계의 세부 분기점을 사전 인터뷰로 확정할 때: `/plan` 또는 `/grill-me`
   - 독립 모듈 병렬 구현 + 적대적 검증 팀을 가동할 때: `/swarm` (단, 파일 결합이 분리된 과제에 한정)
