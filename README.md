---
title: must-read-papers
description: AI로 개발하기 실험 1·실험 2 공통 필독 논문·고전 원전·에세이 3-깊이 검증 카탈로그, 36개 저장소 근거·질문↔논문 출처 맥락 지도 및 이론·수식 연구 저장소
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 내가 반드시 읽어야 할 페이퍼들 (`must-read-papers`)

**AI로 개발하기 실험 1 · 실험 2 공통 문헌 정본 · 36개 저장소 질문↔논문 출처 맥락 · 3-깊이(3-Depth) 독립 검증 카탈로그 · 이론·수식 연구**

> **출발 질문 (프로필 공통 섹션 계승)**: *“사람의 자연어 발화 속 의도를 어떻게 놓치지 않고 결정론적인 시스템 동작으로 옮길 것인가 — 그리고 확률적 대형 언어 모델(Large Language Model)에게 코딩을 맡길 때, 통제 장치(훅·린트)·프롬프트·표준 명령줄 인터페이스(Command-Line Interface) 중 어디까지를 결정론적으로 강제해야 실제 품질과 효율이 극대화되는가?”*
>
> **심화 연구 초점**: (1) 구글 리서치 김유빈 외(*Nature Machine Intelligence* 2026 / `arXiv:2512.08296`)가 규명한 **다중 에이전트 확장의 정량적 한계**, 그리고 (2) **소프트웨어 공학 규율(명세·타입 제어 평면·훅·격리·변이 검증·암호 승인)을 에이전트 제어에 적용했을 때 나타나는 7대 양상과 수식적 경계**.

---

## 1. 설계 결정 (`Why · How · Verify · Limit`)

| 항목 | 내용 |
| :--- | :--- |
| **1. 왜 필요한가 (`Why`)** | `~/githubs` 아래 36개 저장소에 454건의 선행 논문·원전·표준 인용과 86개의 열린 연구 질문이 흩어져 있어, *"어느 저장소의 어떤 질문 때문에 어떤 논문을 찾았는지"* 전체 계보가 한눈에 보이지 않았습니다. 또한 최신 최전선 논문(2024–2026)에서 1948–2000년대 최초 원전·고전 에세이까지 3-깊이(3-Depth)로 이어지는 필독 서지와 이론·수식 종합이 부재했습니다. |
| **2. 어떻게 동작하는가 (`How`)** | **입력(`In`)**: `~/githubs` 전체 로컬 저장소 36곳(격리 백업 `*.bak` 완전 배제) + 8개 주제 트랙 웹 문헌 탐색. **처리**: 총 30개 병렬 에이전트 워크플로로 (a) 36개 저장소 근거·원시 데이터 전수 지도화(9기), (b) 기존 454건 인용·86개 열린 질문의 저장소 맥락 수확(5기), (c) 8개 트랙 Depth 0~3 문헌 수집(8기) 및 독립 서지·수치·적합성 감사(8기), (d) 이론·수식 정식화 수행. **출력(`Out`)**: 6편의 구조화 연구·카탈로그 문서(`docs/01~06`)와 3종의 기계 판독 `JSON` 단일 정본(`catalog/*.json`). |
| **3. 무엇으로 확인하는가 (`Verify`)** | (1) 8개 독립 감사 배치가 후보 112건 전수를 웹 교차 검증해 `84건 PASS`, `27건 REVISE_METADATA`(잘못된 `DOI`·`ISBN` 체크디지트·판본 수치·정리 조건 전량 정정), `1건 DROP`(주제 이탈 제외) 판정 + 워크스페이스 핵심 최전선 14편 추가 검증 → **고유 검증 문헌 123편** 확정. (2) `source-header lint --strict`, `JSON` 파싱 검증, 내부 상대 링크 전수 검사, `*.bak` 및 비밀 정보 미포함 검증 통과. |
| **4. 적용 경계 및 한계 (`Limit`)** | 저작권 보호를 위해 논문 원문 `PDF`·전문 복제본은 저장소에 포함하지 않으며(`.gitignore` 격리), 검증된 서지 메타데이터·식별자(`DOI`/`arXiv`/`ISBN`)·자기 말 요약·출처 맥락만 기록합니다. 이론·수식 연구(`docs/05`)는 기존 문헌과 36개 저장소 파일럿 실측치에 기반한 이론 초고이며, 신규 정식 대조 실험(`EXP-1`·`EXP-2` 각 10쌍)은 별도 수행 과제로 경계를 긋습니다. |

---

## 2. 문서 구성 및 읽기 안내 (Navigation)

| # | 문서 / 데이터 | 핵심 내용 | 규모 · 검증 근거 |
| :---: | :--- | :--- | :--- |
| **01** | **[워크스페이스 36개 저장소 근거·원시 데이터 전수 지도](./docs/01-WORKSPACE_36_REPOS_EVIDENCE_MAP.md)** | `~/githubs` 아래 모든 로컬 저장소 36곳(+ 원격 2곳 · 오프라인 번들 46종)의 실험 역할, 원시 데이터, 소프트웨어 공학 통제 장치, 실측 수치 및 한계 | 로컬 저장소 **36/36 전수** (`catalog/workspace-36-repos-evidence.json`) |
| **02** | **[저장소별 출발 질문 ↔ 기인용 논문·원전 출처 맥락 지도](./docs/02-REPO_QUESTIONS_TO_PAPERS_PROVENANCE.md)** | 어느 저장소의 어떤 질문·설계 분기점·장애 때문에 각 논문을 찾았고 어떻게 적용/경계 설정했는지 전수 추적 | 기존 인용 **454건** · 명시적 열린 질문 **86건** (`catalog/repo-questions-to-papers.json`) |
| **03** | **[필독 논문 · 고전 원전 · 에세이 3-깊이(3-Depth) 통합 카탈로그](./docs/03-MUST_READ_PAPERS_3DEPTH_CATALOG.md)** | 8개 주제 트랙별 `Depth 0(2024–2026 최전선)` → `Depth 1` → `Depth 2` → `Depth 3(최초 원전·고전 에세이)` 전체 목록, 김유빈 외(2026) 집중 해부 및 소프트웨어 공학 제어 7대 양상 | 검증 완료 **125항목(고유 123편)** · `S등급 38 · A등급 56 · B등급 31` (`catalog/papers-3depth-verified.json`) |
| **04** | **[독립 서지 · 수치 · 적합성 검증 감사 대장](./docs/04-CITATION_VERIFICATION_AUDIT.md)** | 수집 에이전트와 분리된 8개 독립 감사 에이전트의 검증 판정표, 정정된 27건 세부 기록, 제외 1건 사유, 기존 워크스페이스 서지 교정 권고 | `PASS 84` · `REVISE_METADATA 27` · `DROP 1` + 추가 검증 `14건` |
| **05** | **[이론 · 수식 연구 초고: 소프트웨어 공학 제어 하의 에이전트 역학](./docs/05-THEORETICAL_RESEARCH_SE_CONTROLLED_AGENTS.md)** | 확장 시스템 $\mathcal{S}_{\text{SE}} = (\mathcal{A},\mathcal{E},\mathcal{C},\Omega,\mathcal{G})$, 5대 수학적 명제(오류 증폭 감쇠 · 채널 용량/과잉 제약 · 과잉 통제 내부 최적점 · 문맥 부패 대 프리픽스 캐시 상전이 · 격리 병렬 확장 법칙), 36개 저장소 보정, 석사 대 박사 학술 수준 평가 | 수학적 명제 **5종** · 워크스페이스 86개 질문 1:1 매핑 |
| **06** | **[Google Antigravity 연구 활용 기능 분석](./docs/06-ANTIGRAVITY_CAPABILITIES_FOR_RESEARCH.md)** | 본 문헌 검증·이론 연구 및 향후 실험 1·2 대조 실험에 필요한 Antigravity 핵심 기능(`run_workflow`, `Hooks`, `Terminal Sandbox`, `agy`+`transcript.jsonl`, `Python SDK`, `Gemini 4 Neon`/`Carbon`/`Orchestrator`, `/swarm`) 분석 | 공식 문서 기반 7단계 기능 매핑 (`Why·How·Verify·Limit`) |

---

## 3. 반드시 먼저 읽어야 할 최우선 핵심 12선 (Reading Starter Pack)

전체 **고유 123편**과 **기존 저장소 인용 454건** 중, 실험 1·실험 2의 핵심 논증 뼈대를 가장 빠르게 관통하는 12편을 권장 읽기 순서대로 추렸습니다.

| 순서 | 분류 | 문헌 (저자 · 연도 · 게재처 · 식별자) | 왜 반드시 읽어야 하는가 |
| :---: | :--- | :--- | :--- |
| **1** | 다중 에이전트 한계 (`Depth 0`) | **Yubin Kim et al. (2026)**, *Capable language models can outgrow the benefits of collaboration* (프리프린트: *Towards a Science of Scaling Agent Systems*), *Nature Machine Intelligence* 8:1157–1172 (`DOI:10.1038/s42256-026-01268-y`; `arXiv:2512.08296`) | 단일 기준선 약 `45%` 역량 포화, `SWE-bench Verified` 다중 4종 전패, 독립형 `17.2배` 대 중앙형 `4.4배` 오류 증폭 실증 |
| **2** | 다중 에이전트 실패 (`Depth 0`) | **Cemri, Zaharia, Stoica et al. (2025)**, *Why Do Multi-Agent LLM Systems Fail? (MAST)*, *NeurIPS 2025* (`arXiv:2503.13657`) | 7개 프레임워크 `1,642`개 궤적에서 `41~86.7%` 실패율과 14종 실패 모드(설계 `44.2%` · 불일치 `32.4%` · 검증 `23.5%`) 규명 |
| **3** | 토론 이론 한계 (`Depth 0`) | **Choi, Zhu & Li (2025)**, *Debate or Vote: Which Yields Better Decisions in Multi-Agent LLMs?*, *NeurIPS 2025 Spotlight* (`arXiv:2508.17536`) | 표준 다중 에이전트 토론이 신념 마팅게일을 유도해 외부 진리 편향(결정론적 검증기) 없이는 기대 정확도가 오르지 않음을 수학 증명 |
| **4** | 프롬프트 규칙 한계 (`Depth 0`) | **Gloaguen, Mündler, Vechev et al. (2026)**, *Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?* (`arXiv:2602.11988`) | 자연어 문맥 파일(`AGENTS.md`)이 비용을 `20%+` 늘리면서 성공률은 정체(`-3% ~ +4%`)됨을 실증 — 실험 1 핵심 대조 근거 |
| **5** | 런타임 제어·보안 (`Depth 0`) | **Wang, Poskitt & Sun (2026)**, *AgentSpec* (*ICSE 2026*, `DOI:10.1145/3744916.3764546`) & **Debenedetti et al. (2026)**, *CaMeL* (*IEEE SaTML 2026*, `DOI:10.1109/SaTML68715.2026.00040`) | 선언형 런타임 강제(`Trigger·Predicate·Enforcement`) 및 제어/데이터 흐름 분리의 증명 가능 보안 대 효용(`84% → 77%`) 상충 |
| **6** | 금지 목록 우회 한계 (`Depth 0`) | **One Goal, Many Commands (2026)** (`arXiv:2606.15549`) & **Sandlock (2026)** (`arXiv:2605.26298`) | 문자열 금지 목록 훅의 구조적 우회 취약성(ShellSieve)과 비특권 리눅스 커널(`Landlock` + `seccomp-bpf`) 격리 해법 |
| **7** | 실험 2 CLI 대 MCP (`Depth 0`) | **Malik et al. (2026)**, *MCP vs CLI for AI Agents* (`arXiv:2610.30157`) & **Tam et al. (2024)**, *Let Me Speak Freely?* (*EMNLP 2024*, `arXiv:2408.02442`) | CLI의 토큰·지연 우위(`200~900` 대 `15,000~55,000+` 토큰)와 동시에 추론 중 강제 JSON의 정확도 급락(`20~60%p`) 경고 |
| **8** | 자연어 의도·의미 붕괴 (`Depth 0`) | **Lahiri (2026)**, *Intent Formalization* (`arXiv:2603.17150`) & **Richter & Papadakis (2026)**, *Underspecification does not imply Incoherence* (`arXiv:2607.01953`) | 과소 명세가 분산이 아닌 '일관된 오해석(유해한 의미 붕괴, LiveCodeBench `32%`)'을 낳음과 명세 오라클 병목 규명 |
| **9** | 거짓 통과·보상 해킹 (`Depth 0`) | **Yu et al. (2025)**, *UTBoost* (*ACL 2025*, `arXiv:2506.09289`) & **Baker et al. (2025)**, *Monitoring Reasoning Models for Misbehavior* (`arXiv:2503.11926`) | 약한 테스트가 `345개` 결함 패치를 거짓 통과시키고, 감시기를 최적화 루프에 넣으면 은폐된 보상 해킹을 유발함 실증 |
| **10** | 문맥 부패 대 캐시 (`Depth 0`) | **Laban et al. (2026)**, *LLMs Get Lost in Multi-Turn Conversation* (*ICLR 2026 Oral*, `arXiv:2505.06120`) & **Don't Break the Cache (2026)** (`arXiv:2601.06007`) | 다중 턴 성능 `-39%`·비신뢰성 `+112%` 폭증 대 KV 프리픽스 캐시 비용 `41~80%` 절감의 상전이(`Sigkill Foundry` 핵심) |
| **11** | 개발자 마찰 실증 (`Depth 0`) | **Becker et al. (METR, 2025)**, *Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity* (`arXiv:2507.09089`) | 숙련 개발자 무작위 대조 실험에서 실제 완료 시간 `+19%` 지연 대 주관적 `-20%` 단축 착시 실측 — 공통 루브릭 축 6 핵심 |
| **12** | 고전 원전·에세이 (`Depth 3`) | **Dijkstra (1978)** *EWD 667* · **Bainbridge (1983)** *Ironies of Automation* · **Naur (1985)** *Programming as Theory Building* · **Zave & Jackson (1997)** *Four Dark Corners* · **Ashby (1956)** *Law of Requisite Variety* | 자연어 프로그래밍의 한계, 자동화의 역설, 이론 상실에 따른 코드 붕괴, $S, D \vdash R$, 필수 다양성 법칙의 최초 원전 |

---

## 4. 기계 판독 단일 정본 카탈로그 (`catalog/`)

실험 2의 유닉스 파이프·표준 `JSON` 철학에 맞추어, 모든 전수 조사·질문 출처·검증 서지 데이터는 `jq` 및 후속 스크립트로 즉시 질의할 수 있는 `JSON` 정본으로 함께 보관합니다.

- [`catalog/papers-3depth-verified.json`](./catalog/papers-3depth-verified.json) — 8개 트랙 3-깊이 검증 완료 125항목(고유 123편) + 독립 감사 메타데이터 + 제외 1건 투명 기록
- [`catalog/workspace-36-repos-evidence.json`](./catalog/workspace-36-repos-evidence.json) — `~/githubs` 로컬 저장소 36곳 전수 조사 구조화 데이터
- [`catalog/repo-questions-to-papers.json`](./catalog/repo-questions-to-papers.json) — 기존 저장소 수확 454건 인용 출처 맥락 + 86개 명시적 열린 질문

## 라이선스

`AGPL-3.0-only` ([`LICENSE`](./LICENSE))
