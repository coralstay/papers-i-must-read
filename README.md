---
title: must-read-papers
description: 세계 최상위 연구 세미나 기준 AI 코딩 에이전트·에이전트 운영체제·소프트웨어 공학 제어 필독 정본(8대 기둥 48편), 19대 개발 방법론·실무 하네스(affaan-m/ECC 포함)·11개 기업 사례 및 20개 저장소 적대적 감사 원장
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 내가 반드시 읽어야 할 페이퍼들 (`must-read-papers`)

**세계 최상위 연구 세미나 기준 8대 기둥 · 48편 무중복 필독 정본 · 19대 소프트웨어 공학 방법론 · 실무 하네스(`affaan-m/ECC` 포함) & 11개 글로벌 기업 사례 · 20개 저장소 적대적 감사 원장**

> **출발 질문 (프로필 공통 섹션 계승)**: *“사람의 자연어 발화 속 의도를 어떻게 놓치지 않고 결정론적인 시스템 동작으로 옮길 것인가 — 그리고 확률적 대형 언어 모델(Large Language Model)에게 코딩을 맡길 때, 통제 장치(훅·린트·격리)·소프트웨어 공학 방법론·표준 명령줄 인터페이스(Command-Line Interface) 중 어디까지를 결정론적으로 강제해야 실제 품질과 효율이 극대화되는가?”*
>
> **품질 기준**: 국내 석·박사 개론 수준이 아니라 **세계 최상위 연구 세미나(MIT · CMU · UC Berkeley · ETH Zurich · Google DeepMind 및 `Nature Machine Intelligence` · `NeurIPS` · `ICLR` · `ICML` · `USENIX NSDI` · `IEEE SaTML` · `ICSE` · `ACM FSE` · `ACM POPL` · `ACL` 기준)**로 중복·군살·유사 수학·허위 인용을 전량 제거했다.

---

## 1. `coralstay` 실험 아키텍처의 학술적 정체성 명명 (What Are We Actually Building?)

*"소프트웨어 팩토리와 `doctree`를 참고하는 이 방식, 그리고 여러 명령줄 도구를 대형 언어 모델에 주는 방식이 컴퓨터공학·소프트웨어공학 학계에서 정확히 무엇인가?"*에 대한 명확한 분류다.

| `coralstay` 실험 축 | 학술 문헌에서의 정확한 정식 명칭 (Paradigm Name) | 핵심 직계 논문 · 원전 (본 저장소 정본) | 산업계 수렴 지점 (2025–2026) |
| :--- | :--- | :--- | :--- |
| **`freeride` + `doctree` + `Apache Lucene BM25`** | **실행 가능한 지식 코드화(Executable Knowledge-as-Code) + 정본 문서 기반 코드 검색 증강(Documentation-Grounded Code RAG) + 실행 검증 스킬 라이브러리(Verification-Grounded Skill Library)** | McIlroy(1968) -> `DocPrompting`(ICLR '23) -> `Voyager`(TMLR '24, `EC-28`) -> `CodeRAG-Bench`(NAACL '25, `EC-29`) -> `S-Code Verified Experience`(`EC-30`) | OpenAI `docs/` 점진적 공개 정본, Uber 3,600+ 검증 스킬 저장소 |
| **`coralstay-software-factory` (`Sigkill Foundry` + `agile-hooks` + `agent-orchestrator` + `enclave-ssh-queue`)** | **소프트웨어 팩토리(Software Factory) + 충돌 전용 역할 격리 에이전트 운영체제 / 하네스 공학(Crash-Only Role-Isolated Agent OS & Harness Engineering)** | Cusumano(1989, `EC-27`) · Candea & Fox(2003, `EC-13`) · `AIOS`(COLM '25, `EC-07`) · `Agentix`(NSDI '26, `EC-08`) · `AgentSpec`(ICSE '26, `EC-14`) · `Sandlock`(`EC-11`) · `CAID`(COLM '26, `EC-04`) | Birgitta Böckeler 2×2 계산적 가이드/센서, Anthropic(2026) 독립 평가자 + 깨끗한 문맥 초기화, Stripe `Blueprints`, Geoffrey Huntley `Ralph Wiggum` |
| **실험 2 (`~/githubs/bin` 77종 CLI + 36종 와이어 타입 + 파이프 합성 + `cli-matrix`)** | **타입 기반 컴포넌트 도구 합성(Typed Component-Based Tool Synthesis) + 에이전트-컴퓨터 인터페이스(Agent-Computer Interface) + 적응형 명령줄 제어 평면(Bounded CLI Control Plane)** | `SyPet`(ACM POPL '17, `EC-31`) · `SWE-agent`(NeurIPS '24, `EC-32`) · `CodeAct`(ICML '24, `EC-33`) · `ToolScope`(ACL '26, `EC-35`) · Meta `How Many Tools`(`EC-36`) · `MCP vs CLI`(`EC-37`) | Netflix Paved Road / Spotify Golden Paths(Platform Engineering), Uber 온디맨드 CLI 게이트웨이(50k–70k 토큰 제거), `affaan-m/ECC` `<80` 도구 경고 |

---

## 2. 설계 결정 (`Why · How · Verify · Limit`)

| 항목 | 내용 |
| :--- | :--- |
| **1. 왜 필요한가 (`Why`)** | v1 저장소(123편 · 2.35MB)는 중복 논지, 2건의 카탈로그 중복, 1MB 초대형 자동 덤프, 원 저장소에서 유입된 10종의 허위·환각 식별자, 이론 초고의 유사 수학 오류(`MRP-02`), 주제 이탈 벤더 문서(`docs/06`)가 혼재해 있었고, 에이전트 운영체제(`Agent OS`)·19대 소프트웨어 공학 방법론·기업 프로덕션 사례·장기 코드 부채 기둥이 빠져 있었다. |
| **2. 어떻게 동작하는가 (`How`)** | **입력(`In`)**: `~/githubs` 36개 저장소(`*.bak` 완전 배제) + 8대 학술 기둥 웹 검증 + 19대 SE 방법론 + 실무자 하네스(`affaan-m/ECC` 외 8종) + 글로벌 기업 11곳 1차 원문. **처리**: 단일 논지 1편 원칙으로 123편 -> **48편 무중복 정본**으로 압축하고, 20개 저장소 42건 적대적 감사 원장을 별도 격리했으며, 수학 정리와 반증 가능한 경험 가설을 분리했다. **출력(`Out`)**: 4편의 고밀도 연구 문서(`docs/01~04`) + 2종의 정화된 `JSON` 단일 정본(`catalog/`). |
| **3. 무엇으로 확인하는가 (`Verify`)** | (1) `catalog/essential-canon.json` 48편 전수 독립 검증(동료 심사/원전 **32편 [66.7%]** + 명시 태그 최전선 프리프린트 **16편 [33.3%]**, 중복 **0건**, 허위 식별자 **0건**); (2) v1 27건 + 신규 5대 기둥 19건 + 방법론 3건 메타데이터 정정 전량 반영; (3) `source-header lint --strict`, `gitleaks`, `JSON` 스키마·중복·금지 식별자·상대 링크 자동 검증 전량 통과. |
| **4. 적용 경계 및 한계 (`Limit`)** | 저작권 보호를 위해 논문 원문 PDF는 포함하지 않는다. `docs/03`에 기록된 타 저장소(10여 곳)의 허위 인용 삭제·루브릭 수정 목록은 각 저장소 확인 후 외과적으로 적용할 대상이며, `docs/04`의 4대 경험 가설(`H1~H4`)은 향후 실험 1·2 정식 대조 실행을 통해 반증·확정해야 한다. |

---

## 3. 문서 구성 및 읽기 안내 (4편 핵심 문서 + 2종 `JSON` 정본)

| # | 문서 / 정본 데이터 | 핵심 내용 | 규모 · 검증 상태 |
| :---: | :--- | :--- | :--- |
| **01** | **[세계 최상위 핵심 필독 정본 (8대 기둥 · 48편)](./docs/01-ESSENTIAL_CANON_TOP_TIER.md)** | 다중 에이전트 한계(P1) · 에이전트 운영체제(P2) · 결정론 제어/오라클(P3) · SE 방법론 실증(P4) · 소프트웨어 팩토리/스킬 라이브러리(P5) · CLI 도구 스케일링(P6) · 문맥/명세/캐시(P7) · 장기 부채/리뷰 병목/벤치마크 착시(P8) | **48편 무중복** (동료 심사 32 · 프리프린트 16) · [`catalog/essential-canon.json`](./catalog/essential-canon.json) |
| **02** | **[19대 SE 방법론 · 실무 하네스(`affaan-m/ECC`) · 11개 기업 사례](./docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md)** | `UP/RUP`·`XP`·`Scrum`·`Kanban`·`Waterfall`·`V-Model`·`Spiral`·`Cleanroom`·`DDD`·`BDD`·`SDD`·`DbC`·`MDE`·`DevOps`·`SRE`·`TBD`·`Shape Up` 전수 대조 + 5대 연구 공백 + **[`affaan-m/ECC`](https://github.com/affaan-m/ECC) 심층 비교** + Stripe·OpenAI·Anthropic·Google·Meta·Airbnb·Spotify·Ramp·Uber·Coinbase·Amazon 실측 | 19대 방법론 · 5대 포스트-애자일 · 9종 실무 하네스 · 11개 기업 1차 원문 검증 |
| **03** | **[적대적 인용 · 방법론 감사 및 문서 정리 원장](./docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md)** | `must-read-papers` 자가 감사·즉시 삭제 내역(`MRP-01~05`), 10종 허위 식별자 격리 블랙리스트, 타 저장소 20곳 42건 판정표(`DELETE`/`FIX`/`NARROW`/`KEEP`), 정화된 36개 저장소 출발 질문 색인 | **20개 저장소 · 42건 감사** · [`catalog/adversarial-audit-ledger.json`](./catalog/adversarial-audit-ledger.json) |
| **04** | **[이론 토대 · 반증 가능한 실험 가설 · 세계 최전선 미해결 과제](./docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md)** | v1 유사 수학 정정 고지, 수학적으로 건전한 5대 정식화만 보존, 실험 1·2 반증 가능 가설 `H1~H4`, `experiment-rubric.md` `pass^3`·구성 오염 교정안, MIT/CMU/Berkeley/ETH 기준 냉정 평가 및 6대 미해결 과제 | 건전 수식 **5종** · 반증 가능 가설 **4종** · 미해결 과제 **6선** |

---

## 4. 먼저 읽어야 할 최우선 핵심 12선 (Global Top-Tier Starter Pack)

48편 정본 가운데 실험 1·2의 이론·시스템·실증 뼈대를 가장 빠르게 관통하는 12편을 권장 읽기 순서로 추렸다.

| 순서 | ID | 문헌 (저자 · 연도 · 게재처 · 식별자) | 이 1편으로 확정되는 핵심 원리 |
| :---: | :---: | :--- | :--- |
| **1** | `EC-01` | **Kim et al. (2026)**, *Nature Machine Intelligence* (`DOI:10.1038/s42256-026-01268-y`; `arXiv:2512.08296`) | 180구성 실증: 단일 능력 ~45% 포화, 순차 과제 `-39%~-70%` 악화, 독립형 `17.2x` vs 중앙형 `4.4x` 오류 증폭 |
| **2** | `EC-03` | **Choi et al. (2025)**, *NeurIPS 2025 Spotlight* (`arXiv:2508.17536`) | 외부 오라클 없는 다중 에이전트 토론은 마팅게일(평균 상승 불가)임을 수학 증명 |
| **3** | `EC-07` | **Mei et al. (2025)**, *COLM 2025* (`arXiv:2403.16971`) | `AIOS`: LLM·문맥·메모리·도구 스케줄링을 커널 계층으로 분리한 에이전트 운영체제 원형 (`EC-08 Agentix` NSDI '26 연계) |
| **4** | `EC-10` | **Debenedetti et al. (2026)**, *IEEE SaTML 2026* (`DOI:10.1109/SaTML68715.2026.00040`) | `CaMeL`: 특권 제어 모델과 격리 데이터 모델 분리로 프롬프트 인젝션을 설계 수준에서 차단 (`EC-11 Sandlock` 커널 격리 연계) |
| **5** | `EC-15` | **Gloaguen et al. (2026)**, *ETH Zurich Preprint* (`arXiv:2602.11988`) | 장문 `AGENTS.md`는 추론 토큰 `+20%+` 증가 대 성공률 정체/하락 — 산문 과적재 반증 |
| **6** | `EC-16` | **Chen & Lin (2026)**, *Ohio State Univ. Preprint* (`arXiv:2606.15549`) | 터미널 문자열 거부 목록 훅의 `69%~98.6%` 우회 취약성 실증 — 커널 격리·허용 목록 필수 근거 |
| **7** | `EC-18` | **Foster, Harman et al. (2025)**, *ACM FSE Companion 2025* (`DOI:10.1145/3696630.3728544`) | Meta `ACH`: 10,795 클래스 변이 유도 테스트 `73%` 수용 — 단순 커버리지를 넘는 비순환 변이 오라클 산업 실증 |
| **8** | `EC-23` | **Alonso, Yovine & Braberman (2026)**, *Preprint* (`arXiv:2603.17973`) | `TDAD`: 프롬프트 TDD는 회귀율 `9.94%` 악화 vs 의존성 그래프 영향 도구는 회귀 `-70%`·해결률 `24%->32%` |
| **9** | `EC-29` | **Wang et al. (2025)**, *Findings of NAACL 2025* (`DOI:10.18653/v1/2025.findings-naacl.176`) | `CodeRAG-Bench`: 정본 문서 검색이 `ODEX-hard +20.3~40.1%`, `SWE-bench-Lite +27.4%` 견인(`doctree` 근거) |
| **10** | `EC-36` | **Meta Platforms (2026)**, *Preprint* (`arXiv:2605.24660`) | 도구 수 스케일링 법칙: 과다 도구 사전 주입 붕괴 vs 적응형 `~7`개 후보 선별 우위 (`EC-35 ToolScope`, `EC-37 MCP vs CLI` 연계) |
| **11** | `EC-38` | **Laban et al. (2026)**, *ICLR 2026 Oral* (`arXiv:2505.06120`) | 다중 턴 대화 `-39%` 평균 성능 붕괴 실증 — 프로세스 경계 깨끗한 문맥 초기화(`EC-13 Crash-Only`, `EC-40` 캐시 상충 연계) |
| **12** | `EC-43` | **Becker et al. (2025)**, *METR RCT Preprint* (`arXiv:2507.09089`) | 성숙 저장소 숙련자 `+19%` 소요 시간 증가(체감 `-20%` 착각) — 검증 세금과 객관 계측 필수성 (`EC-46 SWE-Bench Illusion`, `EC-48 Naur` 연계) |
