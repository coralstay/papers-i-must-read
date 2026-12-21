---
title: papers-i-must-read
description: ~/githubs 44개 전 저장소 실험 의도와 합당한 13대 기둥 72편 무중복 필독 문헌(56편 공개 PDF 직통 · 52편 origin/main 실제 코드 대조 링크), 19대 개발 방법론·실무 하네스·11개 기업 사례 및 적대적 감사 원장
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-21'
---

# papers-i-must-read

- **소개**: `~/githubs` 아래 **44개 전체 저장소**(`repos.tsv` 정본)의 실험 의도와 합당한 **13대 기둥 72편** 무중복 문헌(인공지능 코딩 에이전트·에이전트 운영체제·하네스 제어 48편 + 리팩토링·경량 형식 검증·커널 `eBPF`·카나리 배포·영속성/불변 원장·PDF 읽기 흐름/문서 동기화·코드 리뷰/공급망 무결성 24편), 19대 개발 방법론·실무 하네스(`affaan-m/ECC` · 로렌 탄 `@poteto` 포함)·11개 기업 사례 및 20개 저장소 적대적 감사 원장을 정리한 아카이브입니다 *(구 `must-read-papers`에서 개명)*.
- **실측 · 특징**: 단일 논지 1편 원칙의 **13대 기둥 72편** 무중복 정본(동료 심사·원전 **56편 `77.8%`**, 명시 태그 프리프린트 **16편 `22.2%`**, 중복 `0건`, 허위 식별자 `0건`, 44개 저장소 매핑 누락 `0건`), **72편 전수 외부 원문 연결(56편 공개 `PDF` 직통 · 16편 공식 `DOI` 랜딩)**, **52편 `origin/main` 실제 소스 코드 대조 링크(직접 구현 2 · 부분·변형 29 · 규격·테스트 7 · 반증·대조 14)** 고정.
- **핵심 정본 · 읽기 순서**: [우선 읽기 12선 + 실전 공학 24편 외부 원문·실제 코드 바로가기](#3-빠른-시작) · [전체 13대 기둥 72편 & 52편 코드 대조 (01)](docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [19대 방법론·하네스·11개 기업 사례 (02)](docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md)
- **체계 · 문서 지도**: [13대 기둥 체계 (01)](docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [방법론·기업 사례 총람 (02)](docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [이론·가설·미해결 과제 (04)](docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) · [전체 문서 (docs/)](docs/)
- **감사 · 출처**: [적대적 인용·방법론 감사 원장 (03)](docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) · [서지·코드 대조 카탈로그 72편 (essential-canon.json)](catalog/essential-canon.json) · [감사 원장 원시 데이터 (adversarial-audit-ledger.json)](catalog/adversarial-audit-ledger.json)

> **출발 질문**: *“사람의 자연어 발화 속 의도를 어떻게 놓치지 않고 결정론적인 시스템 동작으로 옮길 것인가 — 그리고 확률적 대형 언어 모델(Large Language Model)에게 코딩을 맡길 때, 통제 장치(훅·린트·격리)·소프트웨어 공학 방법론·표준 명령줄 인터페이스(Command-Line Interface)와 실전 시스템 검증(형식 검증·커널 관측·카나리·불변 원장·공급망)을 어디까지 결정론적으로 강제해야 실제 품질과 효율이 높아지는가?”*
>
> **정리 원칙**: 중복 논지와 미검증·허위 식별자를 걷어내고, 주요 동료 심사 문헌과 최신 프리프린트를 구분해 외부 원문·공개 `PDF` 링크를 직접 연결했으며, **52편**에 대해 공개 `origin/main` 실제 소스 코드 구현 여부와 파일·줄 링크를 과장 없이 병기했습니다.

---

## 1. 핵심 구조

### 학술적 정체성 매핑 (`~/githubs` 44개 저장소 실험 축)

| `coralstay` 실험 · 저장소 축 | 학술 문헌 정식 명칭 (Paradigm Name) | 핵심 직계 논문 · 원전 (본 저장소 정본) | 산업계 수렴 지점 (2025–2026) |
| :--- | :--- | :--- | :--- |
| **`freeride` + `doctree` (고정 문자열 `grep`; `Lucene BM25` 미구현·초안)** (`P5`) | **실행 가능한 지식 코드화 + 정본 문서 기반 코드 검색 증강 생성 + 실행 검증 스킬 라이브러리** | `DocPrompting` -> [`Voyager` (`EC-28`)](https://arxiv.org/pdf/2305.16291) -> [`CodeRAG-Bench` (`EC-29`)](https://aclanthology.org/2025.findings-naacl.176.pdf) -> [`S-Code` (`EC-30`)](https://arxiv.org/pdf/2612.07455) | OpenAI `docs/` 점진적 공개 정본, Uber 3,600+ 검증 스킬 저장소 |
| **`coralstay-software-factory` · `agile-hooks` · `agent-orchestrator`** (`P1`~`P4`, `P7`~`P8`) | **소프트웨어 팩토리 + 충돌 전용 역할 격리 에이전트 운영체제 / 하네스 공학** | [Cusumano (`EC-27`)](https://doi.org/10.1109/MS.1989.10017) · [Candea & Fox (`EC-13`)](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) · [`AIOS` (`EC-07`)](https://arxiv.org/pdf/2403.16971) · [`Agentix` (`EC-08`)](https://arxiv.org/pdf/2502.13965) · [`AgentSpec` (`EC-14`)](https://arxiv.org/pdf/2503.18666) · [`Sandlock` (`EC-11`)](https://arxiv.org/pdf/2605.26298) · [`CAID` (`EC-04`)](https://arxiv.org/pdf/2603.21489) | Birgitta Böckeler 2×2 가이드/센서, Anthropic(2026) 독립 평가자, Stripe `Blueprints`, 로렌 탄(`@poteto`) `pstack`·`noodle` |
| **`bin` (60링크) · `cli-showcase` · `engineering-baselines` (80종 카탈로그)** (`P6`) | **타입 기반 컴포넌트 도구 합성 + 에이전트-컴퓨터 인터페이스 + 적응형 명령줄 제어 평면** | [`SyPet` (`EC-31`)](https://doi.org/10.1145/3009837.3009851) · [`SWE-agent` (`EC-32`)](https://arxiv.org/pdf/2405.15793) · [`CodeAct` (`EC-33`)](https://arxiv.org/pdf/2402.01030) · [`ToolScope` (`EC-35`)](https://aclanthology.org/2026.acl-long.1573.pdf) · [Meta `How Many Tools` (`EC-36`)](https://arxiv.org/pdf/2605.24660) · [`MCP vs CLI` (`EC-37`)](https://arxiv.org/pdf/2610.30157) | Netflix Paved Road / Spotify Golden Paths, Uber 온디맨드 명령줄 게이트웨이, `affaan-m/ECC` `<80` 도구 경고 |
| **`refactoring-*` · `kray` · `canary-rollout-lab` · `settlebook` · `pg-orm` · `pdf-flow-*` · `docsync` · `enclave-ssh-queue` · `.github`** (`P9`~`P13`) | **행위 보존 리팩토링 · 경량 형식 오라클 · 결정론적 시뮬레이션 · `eBPF` 관측 · 자동 카나리 · 불변 원장 · 읽기 흐름 중간 표현 · 문서 동기화 · 소규모 리뷰 · 공급망 무결성** | [`EM-Assist` (`EC-49`)](https://arxiv.org/pdf/2405.20551) · [`Cedar` (`EC-51`)](https://arxiv.org/pdf/2403.04651) · [`AWS TLA+` (`EC-52`)](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf) · [`FoundationDB` (`EC-53`)](https://www.foundationdb.org/files/fdb-paper.pdf) · [`XDP` (`EC-55`)](https://github.com/tohojo/xdp-paper/blob/master/xdp-the-express-data-path.pdf) · [`Gandalf` (`EC-57`)](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf) · [`Immutability` (`EC-61`)](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf) · [`OmniDocBench` (`EC-64`)](https://arxiv.org/pdf/2412.07626) · [`Doc Issues` (`EC-66`)](https://doi.org/10.1109/ICSE.2019.00122) · [`Peer Review` (`EC-69`)](https://doi.org/10.1145/2491411.2491444) · [`Supply Chain SoK` (`EC-71`)](https://arxiv.org/pdf/2204.04008) | AWS Verification-Guided Development, FoundationDB/TigerBeetle DST, Azure Safe Deployment, OpenTelemetry eBPF, SLSA v1.0 |

### 설계 결정 (`Why · How · Verify · Limit`)

| 항목 | 내용 |
| :--- | :--- |
| **1. 왜 필요한가 (`Why`)** | v2(8대 기둥 48편)에 빠져 있던 실전 공학 원전(`P9`~`P13`)을 채우고, 문헌 링크와 실제 저장소 코드 구현 여부(직접 구현 대 부분 변형 대 미구현·대조 원전)를 1클릭으로 교차 검증할 수 있게 만들어 과장 인용을 구조적으로 차단한다. |
| **2. 어떻게 동작하는가 (`How`)** | **입력(`In`)**: `dev-toolchain/workspace/repos.tsv` 44개 저장소 + 13대 기둥 72편 1차 서지 + 공개 저장소 `origin/main` 소스 트리. **처리**: 단일 정본 `catalog/essential-canon.json`에 72편 서지·56편 공개 `PDF`·52편 `origin/main` 코드 판정·링크를 고정해 렌더링. **출력(`Out`)**: 4편의 연구 문서(`docs/01~04`) + 2종의 정화된 `JSON` 정본(`catalog/`). |
| **3. 무엇으로 확인하는가 (`Verify`)** | (1) 72편 전수 `DOI`/Handle/`arXiv`/USENIX 검증(동료 심사 56 · 프리프린트 16, 중복 0 · 허위 0) + 56편 공개 `PDF` `HTTP 200`/`206`·`%PDF-` 검증; (2) 52편·146개 공개 `origin/main` 소스 코드 링크 `git ls-tree origin/main` 및 라이브 `HTTP 200` 전수 검증; (3) `docsync check --strict`, `source-header lint --strict`, `JSON` 검증 통과. |
| **4. 적용 경계 및 한계 (`Limit`)** | 저작권 보호를 위해 논문 원문 `PDF` 파일은 포함하지 않는다. 코드 대조는 공개 저장소 `origin/main` 기준이며 비공개 저장소(`infra-cost-radar`, `upkeep`)는 링크에서 제외한다. 나머지 20편(`P1`~`P8` 배경 원전)은 `배경 문헌(미연결)`으로 구분했다. |

---

## 2. 저장소 구조

```text
papers-i-must-read/
├── README.md                                          # 5단 요약 · 외부 원문/PDF · origin/main 실제 코드 대조 링크
├── catalog/
│   ├── essential-canon.json                           # 13대 기둥 72편 서지·PDF·52편 코드 링크·44개 저장소 매핑 정본
│   └── adversarial-audit-ledger.json                  # 20개 저장소 42건 적대적 인용·방법론 감사 원장
├── docs/
│   ├── 01-ESSENTIAL_CANON_TOP_TIER.md                 # 13대 기둥 72편 필독 정본 · 52편 실제 코드 대조 요약 & 상세 링크
│   ├── 02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md   # 19대 소프트웨어 공학 방법론 · 하네스 · 11개 기업 사례
│   ├── 03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md     # 자가 감사 · 10종 허위 식별자 격리 · 타 저장소 정리표
│   ├── 04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md      # 건전 수식 5종 · 반증 가능 가설 H1~H4 · 6대 미해결 과제
│   └── docsync/                                       # 오프라인 사실 원장(facts.v1.json · evidence.v1.json)
├── .docsync.json                                      # docsync v2 선언적 매니페스트 (research_archive)
├── .source-header.json                                # source-header YAML 7필드 검증 범위 설정
└── LICENSE                                            # GNU Affero General Public License v3.0 (AGPL-3.0-only)
```

---

## 3. 빠른 시작

제목·식별자는 공식 출판사 페이지로, **`[PDF]`**는 공개 원문 `PDF`로, **실제 코드 링크**는 공개 저장소 `origin/main` 소스 파일과 정확한 줄 번호로 바로 이동합니다(전체 72편 중 **56편 공개 `PDF` 직통** · **52편 실제 코드 대조**, [상세 대조표 (01)](docs/01-ESSENTIAL_CANON_TOP_TIER.md#실제-소스-코드originmain-대조-감사-요약-52편)).

### 우선 읽기 12선 (Starter Pack — AI 코딩 에이전트 · 운영체제 · 하네스 핵심, `P1`~`P8`)

| 순서 | ID | 문헌 및 외부 원문 · PDF 바로가기 | 이 1편으로 확정되는 핵심 원리 | 실제 코드 판정 · 구현 위치 (`origin/main`) |
| :---: | :---: | :--- | :--- | :--- |
| **1** | `EC-01` | [**Kim et al. (2026)**, *Nature Machine Intelligence*](https://doi.org/10.1038/s42256-026-01268-y) ([**PDF**](https://arxiv.org/pdf/2512.08296)) | 단일 ~45% 포화, 순차 `-39~-70%`, 독립 `17.2x` vs 중앙 `4.4x` 오류 증폭 | `반증·통제` — 단일 `Implementer`·상한 1: [`RunCommand.java#L56`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/RunCommand.java#L56) · [`SessionRegistry.java#L52`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/registry/SessionRegistry.java#L52) |
| **2** | `EC-03` | [**Choi et al. (2025)**, *NeurIPS 2025 Spotlight*](https://arxiv.org/abs/2508.17536) ([**PDF**](https://arxiv.org/pdf/2508.17536)) | 외부 오라클 없는 다중 에이전트 토론은 마팅게일(평균 상승 불가) | `반증·통제` — 외부 게이트만 허용: [`RunCommand.java#L234`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/RunCommand.java#L234) · [`require_coverage_on_done.py#L116`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/require_coverage_on_done.py#L116) |
| **3** | `EC-07` | [**Mei et al. (2025)**, *COLM 2025*](https://arxiv.org/abs/2403.16971) ([**PDF**](https://arxiv.org/pdf/2403.16971)) | `AIOS`: LLM·문맥·메모리·도구 스케줄링 분리 ([`EC-08` PDF](https://arxiv.org/pdf/2502.13965)) | `부분·변형` — 외곽 셸 구현(`ModelPolicy` 스텁): [`SessionRegistry.java#L121`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/registry/SessionRegistry.java#L121) · [`AgentSpawner.java#L208`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java#L208) |
| **4** | `EC-10` | [**Debenedetti et al. (2026)**, *IEEE SaTML 2026*](https://doi.org/10.1109/SaTML68715.2026.00040) ([**PDF**](https://arxiv.org/pdf/2503.18813)) | `CaMeL`: 특권 제어·격리 데이터 이중 LLM ([`EC-11` PDF](https://arxiv.org/pdf/2605.26298)) | `반증·통제` — 이중 LLM·커널 격리 **0줄**, 정규식 훅 완화: [`instructions_audit.py#L66`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/instructions_audit.py#L66) · [`reserved_tag_guard.py#L42`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/reserved_tag_guard.py#L42) |
| **5** | `EC-15` | [**Gloaguen et al. (2026)**, *ETH Zurich Preprint*](https://arxiv.org/abs/2602.11988) ([**PDF**](https://arxiv.org/pdf/2602.11988)) | 장문 `AGENTS.md`는 추론 토큰 `+20%+` 증가 대 성공률 정체/하락 | `반증·통제` — 10줄 압축·감사 훅: [`doctree/AGENTS.md#L1-L10`](https://github.com/coralstay/doctree/blob/main/AGENTS.md#L1-L10) · [`dead_rules_audit.py#L48`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/dead_rules_audit.py#L48) |
| **6** | `EC-16` | [**Chen & Lin (2026)**, *Ohio State Preprint*](https://arxiv.org/abs/2606.15549) ([**PDF**](https://arxiv.org/pdf/2606.15549)) | 문자열 거부 목록 훅 `69~98.6%` 우회 — 하드웨어/커널 격리 필수 | `반증·통제` — 한계 자인 + 하드웨어 승인 분리: [`block_dangerous_commands.py#L45`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/block_dangerous_commands.py#L45) · [`ApprovalQueue.swift#L391`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/ApprovalQueue.swift#L391) |
| **7** | `EC-18` | [**Foster, Harman et al. (2025)**, *ACM FSE '25*](https://doi.org/10.1145/3696630.3728544) ([**PDF**](https://arxiv.org/pdf/2501.12862)) | Meta `ACH`: 변이 유도 테스트 `73%` 수용(비순환 변이 오라클) | `부분·변형` — 결정론 변이(`LLM` 생성 미구현): [`mut-audit.py#L86`](https://github.com/coralstay/engineering-baselines/blob/main/mut-audit.py#L86) · [`build.gradle.kts#L202`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/build.gradle.kts#L202) (`84.20%`) |
| **8** | `EC-23` | [**Alonso, Yovine & Braberman (2026)**, *Preprint*](https://arxiv.org/abs/2603.17973) ([**PDF**](https://arxiv.org/pdf/2603.17973)) | `TDAD`: 프롬프트 TDD 회귀 악화 vs 그래프 영향 선별 회귀 `-70%` | `부분·변형` — 표식 선행 훅(영향 그래프 미구현): [`require_test_first.py#L204`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/require_test_first.py#L204) · [`protect_tests.py#L41`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/protect_tests.py#L41) |
| **9** | `EC-29` | [**Wang et al. (2025)**, *Findings NAACL '25*](https://doi.org/10.18653/v1/2025.findings-naacl.176) ([**PDF**](https://aclanthology.org/2025.findings-naacl.176.pdf)) | `CodeRAG-Bench`: 정본 문서 검색 `SWE-bench-Lite +27.4%` | `부분·변형` — `grep -rnFI` 구현(`Lucene` **0줄**): [`common_search_runner.sh.frag#L47`](https://github.com/coralstay/doctree/blob/main/src/doctree/runtime_env/scaffold_templates/common_search_runner.sh.frag#L47) · [`category_classifier.py#L181`](https://github.com/coralstay/doctree/blob/main/src/doctree/content_taxonomy/category_classifier.py#L181) |
| **10** | `EC-36` | [**Meta Platforms (2026)**, *Preprint*](https://arxiv.org/abs/2605.24660) ([**PDF**](https://arxiv.org/pdf/2605.24660)) | 과다 도구 주입 붕괴 vs 적응형 `~7`개 선별 ([`EC-35`](https://aclanthology.org/2026.acl-long.1573.pdf) · [`EC-37`](https://arxiv.org/pdf/2610.30157)) | `부분·변형` — 80종 정적 필터(적응형 미구현): [`queries.py#L61`](https://github.com/coralstay/engineering-baselines/blob/main/cli_catalog/queries.py#L61) · [`bin-cli-catalog.json#L1`](https://github.com/coralstay/engineering-baselines/blob/main/catalog/bin-cli-catalog.json#L1) |
| **11** | `EC-38` | [**Laban et al. (2026)**, *ICLR 2026 Oral*](https://arxiv.org/abs/2505.06120) ([**PDF**](https://arxiv.org/pdf/2505.06120)) | 다중 턴 `-39%` 붕괴 — 깨끗한 문맥 초기화 ([`EC-13`](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) · [`EC-40`](https://arxiv.org/pdf/2601.06007)) | `반증·통제` — 프로세스 회수·외부 체크포인트: [`AgentSpawner.java#L284`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java#L284) · [`operations.py#L194`](https://github.com/coralstay/session-checkpoints/blob/main/ckpt_core/operations.py#L194) |
| **12** | `EC-43` | [**Becker et al. (2025)**, *METR RCT Preprint*](https://arxiv.org/abs/2507.09089) ([**PDF**](https://arxiv.org/pdf/2507.09089)) | 숙련자 `+19%` 소요 증가(체감 `-20%` 착각) ([`EC-46`](https://arxiv.org/pdf/2506.12286) · [`EC-48`](https://doi.org/10.1016/0165-6074%2885%2990032-8)) | `반증·통제` — 턴 계측(대조 실행 0건): [`collector.py#L169`](https://github.com/coralstay/engineering-baselines/blob/main/cli_matrix/collector.py#L169) · [`snapshot.py#L276`](https://github.com/coralstay/engineering-baselines/blob/main/cli_matrix/snapshot.py#L276) |

### `~/githubs` 44개 전 저장소 실전 공학 실험 의도별 필독 문헌 (`P9`~`P13` · 24편 원문 · 실제 코드 링크)

| 기둥 | 대상 저장소군 | 동료 심사 원전 · 최신 논문 (원문 · PDF 바로가기) | 실제 코드 판정 · 구현 위치 (`origin/main`) |
| :---: | :--- | :--- | :--- |
| **P9** | `refactoring-mechanical` · `coding-style-*` | [`EC-49` EM-Assist (FSE '24)](https://doi.org/10.1145/3663529.3663803) ([PDF](https://arxiv.org/pdf/2405.20551)) · [`EC-50` How We Refactor (TSE '12)](https://doi.org/10.1109/TSE.2011.41) | `부분·변형`(`EC-49`, IDE 자동 추출 미구현) · `대조`(`EC-50`): [`advisor.py#L32-L96`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/advisor.py#L32-L96) · [`verifier.py#L168-L203`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/verifier.py#L168-L203) · [`preflight.py#L361-L428`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/preflight.py#L361-L428) |
| **P9** | `refactoring-domain` · `troubleshooting` | [`EC-51` AWS Cedar (OOPSLA '24)](https://doi.org/10.1145/3649835) ([PDF](https://arxiv.org/pdf/2403.04651)) · [`EC-52` AWS TLA+ (CACM '15)](https://doi.org/10.1145/2699417) ([PDF](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf)) · [`EC-53` FoundationDB (SIGMOD '21)](https://doi.org/10.1145/3448016.3457559) ([PDF](https://www.foundationdb.org/files/fdb-paper.pdf)) | `부분·변형`(`EC-51`/`EC-53`, 분산 DST·프로덕션 Lean 4 미구현) · `규격·템플릿`(`EC-52`): [`oracle.py#L498-L534`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/oracle.py#L498-L534) · [`probe.py#L472-L500`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/probe.py#L472-L500) · [`Oracle.lean#L1-L35`](https://github.com/coralstay/refactoring-domain/blob/main/templates/Oracle.lean#L1-L35) · [`spec.tla#L1-L47`](https://github.com/coralstay/refactoring-domain/blob/main/templates/spec.tla#L1-L47) |
| **P10** | `ebpf-wire-to-code-tracer` (`kray`) · `networking` · `handcrafted-cpp` | [`EC-54` Tail at Scale (CACM '13)](https://doi.org/10.1145/2408776.2408794) · [`EC-55` XDP (CoNEXT '18)](https://doi.org/10.1145/3281411.3281443) ([PDF](https://github.com/tohojo/xdp-paper/blob/master/xdp-the-express-data-path.pdf)) · [`EC-56` DeepFlow (SIGCOMM '23)](https://doi.org/10.1145/3603269.3604823) | **`직접 구현`**(`EC-55`, `XDP_PASS` 계측) · `부분·변형`(`EC-54` 헤지 미구현 · `EC-56` 단일 호스트): [`tracer_l2_xdp.bpf.c#L136-L352`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/progs/tracer_l2_xdp.bpf.c#L136-L352) · [`tracer_l7_uprobe.bpf.c#L20-L163`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/progs/tracer_l7_uprobe.bpf.c#L20-L163) · [`daemon_hist.h#L40-L75`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/daemon/daemon_hist.h#L40-L75) |
| **P10** | `canary-rollout-lab` · `cloud-devops` | [`EC-57` Azure Gandalf (NSDI '20)](https://www.usenix.org/conference/nsdi20/presentation/li) ([PDF](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf)) · [`EC-58` Diagnosing SRM (KDD '19)](https://doi.org/10.1145/3292500.3330722) | `부분·변형`(`EC-57`, 휴리스틱 임계치) · `대조`(`EC-58`, **SRM 0줄 미구현**): [`canary_rollout.py#L387-L536`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py#L387-L536) · [`RolloutController#L910`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py#L910) |
| **P11** | `settlebook` · `erp-toy` *(문서 전용)* | [`EC-59` PostgreSQL SSI (TODS '09)](https://doi.org/10.1145/1620585.1620587) · [`EC-61` Immutability (CACM '16)](https://doi.org/10.1145/2844112) ([PDF](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf)) | **`직접 구현`**(`EC-61` 불변 원장) · `부분·변형`(`EC-59`, **`SERIALIZABLE SSI` 0줄** — `READ COMMITTED`+락+`REPEATABLE READ`+`FORCE RLS`): [`V5__security_rls...sql#L38-L71`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/resources/db/migration/V5__security_rls_child_partitions_and_immutability.sql#L38-L71) · [`TenantTransactionExecutor.java#L43-L59`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/java/com/settlebook/api/tenancy/TenantTransactionExecutor.java#L43-L59) · [`SettlementCalculationResult.java#L104-L120`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/java/com/settlebook/api/settlement/engine/SettlementCalculationResult.java#L104-L120) |
| **P11** | `pg-orm-boundary-lab` · `refactoring-mechanical` · `databases` | [`EC-60` DB-Backed Web App Bugs (ICSE '18)](https://doi.org/10.1145/3180155.3180194) ([PDF](https://hyperloop-rails.github.io/220-HowNotStructure.pdf)) · [`EC-62` Schema-Code Co-Evolution (FSE '13)](https://doi.org/10.1145/2491411.2491431) | `규격·테스트`(`EC-60`, 1계층 비용 중단 미실측) · `부분·변형`(`EC-62`, 3릴리스 순서·DDL 차단): [`Exp02DataAccessAbstractionService.java#L135-L261`](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/backend/benchmark-runner/src/main/java/com/pgorm/lab/exp02/Exp02DataAccessAbstractionService.java#L135-L261) · [`pg_engine.py#L259-L286`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/pg_engine.py#L259-L286) · [`sql_migration_guard.py#L143-L200`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/sql_migration_guard.py#L143-L200) |
| **P12** | `pdf-flow-markdown` · `pdf-flow-server` · `handcrafted-python` | [`EC-63` DocLayNet (KDD '22)](https://doi.org/10.1145/3534678.3539043) ([PDF](https://arxiv.org/pdf/2206.01062)) · [`EC-64` OmniDocBench (CVPR '25)](https://doi.org/10.1109/CVPR52734.2025.02313) ([PDF](https://arxiv.org/pdf/2412.07626)) · [`EC-65` Reading Order (EMNLP '23)](https://doi.org/10.18653/v1/2023.emnlp-main.846) ([PDF](https://aclanthology.org/2023.emnlp-main.846.pdf)) | `규격·테스트`(`EC-63`/`EC-64`, 분할 모델 미구현·프록시 채점) · `부분·변형`(`EC-65`, 6대 단조성 게이트): [`flow.ir.v1.schema.json#L414-L429`](https://github.com/coralstay/pdf-flow-markdown/blob/main/spec/flow.ir.v1.schema.json#L414-L429) · [`eval_flow_benchmark.py#L190-L343`](https://github.com/coralstay/pdf-flow-markdown/blob/main/scripts/eval_flow_benchmark.py#L190-L343) · [`reading_order_metrics.py#L178-L216`](https://github.com/coralstay/pdf-flow-server/blob/main/document-core/src/document_core/quality/reading_order_metrics.py#L178-L216) |
| **P12** | `docsync` · `source-header` · `workspace-audit` | [`EC-66` Documentation Issues (ICSE '19)](https://doi.org/10.1109/ICSE.2019.00122) · [`EC-67` JIT Comment-Code (AAAI '21)](https://doi.org/10.1609/aaai.v35i1.16119) ([PDF](https://arxiv.org/pdf/2010.01625)) | `부분·변형`(`EC-66` 원시 파싱·`EC-67` 날짜/구조 린트, 딥러닝 의미 탐지 미구현): [`doc_matrix.py#L117-L166`](https://github.com/coralstay/docsync/blob/main/docsync_core/doc_matrix.py#L117-L166) · [`facts.py#L66-L163`](https://github.com/coralstay/docsync/blob/main/docsync_core/facts.py#L66-L163) · [`freshness_rules.py#L31-L49`](https://github.com/coralstay/source-header/blob/main/source_header_core/rules/freshness_rules.py#L31-L49) |
| **P13** | `enclave-ssh-queue` · `coralstay/.github` | [`EC-68` Modern Code Review (ICSE '13)](https://doi.org/10.1109/ICSE.2013.6606617) ([PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf)) · [`EC-69` Peer Review (FSE '13)](https://doi.org/10.1145/2491411.2491444) · [`EC-70` SWR-Bench (FSE '26)](https://doi.org/10.1145/3808144) ([PDF](https://arxiv.org/pdf/2509.01494)) | `부분·변형`(`EC-68`/`EC-69`, 1인 게이트·5파일 초과는 경고/분할 권고) · `대조`(`EC-70`, 벤치 0줄): [`BlastRadiusAnalyzer.swift#L392-L472`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/BlastRadiusAnalyzer.swift#L392-L472) · [`ApprovalSlicePolicy.swift#L175-L180`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/ApprovalSlicePolicy.swift#L175-L180) · [`catalog.json#L6-L31`](https://github.com/coralstay/.github/blob/main/rulesets/catalog.json#L6-L31) |
| **P13** | `dev-toolchain` · `homebrew-tap` · `.github` · `kray` | [`EC-71` Supply Chain SoK (IEEE S&P '23)](https://doi.org/10.1109/SP46215.2023.10179304) ([PDF](https://arxiv.org/pdf/2204.04008)) · [`EC-72` Reproducible Builds (IEEE SW '22)](https://doi.org/10.1109/MS.2021.3073045) ([PDF](https://arxiv.org/pdf/2104.06020)) | `부분·변형`(`EC-71` 일부 가변 태그 잔존 · `EC-72` `SOURCE_DATE_EPOCH`/`mtime` 미고정): [`.github/ci.yml#L39-L67`](https://github.com/coralstay/.github/blob/main/.github/workflows/ci.yml#L39-L67) · [`enclave/release.yml#L61-L180`](https://github.com/coralstay/enclave-ssh-queue/blob/main/.github/workflows/release.yml#L61-L180) · [`package_release.py#L128-L145`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/scripts/package_release.py#L128-L145) |

### 정본 무결성 검증 및 카탈로그 조회

```bash
~/githubs/bin/docsync check . --strict                  # 문서 매트릭스·README 포맷·사실 원장 무결성 검증
~/githubs/bin/source-header lint --strict .             # 마크다운 YAML 7필드 머리말 검증
python3 -m json.tool catalog/essential-canon.json > /dev/null
python3 -m json.tool catalog/adversarial-audit-ledger.json > /dev/null
```

---

## 4. 문서 지도

| 구분 | 문서 / 정본 데이터 | 핵심 내용 | 규모 · 검증 상태 |
| :---: | :--- | :--- | :--- |
| **01** | [핵심 읽어야 할 문서 72편 & 52편 실제 코드 대조 (docs/01-ESSENTIAL_CANON_TOP_TIER.md)](docs/01-ESSENTIAL_CANON_TOP_TIER.md) | `P1~P8`(48편) + `P9~P13`(24편) + 52편 `origin/main` 실제 소스 코드 판정·146개 링크 + 44개 저장소 1:1 매핑 | 72편 무중복 (동료 심사 56 · 프리프린트 16 · 공개 PDF 56 · 코드 대조 52) |
| **02** | [19대 소프트웨어 공학 방법론 · 실무 하네스 · 11개 기업 사례 (docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md)](docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) | 19대 개발 방법론 전수 대조, 5대 연구 공백, [`affaan-m/ECC`](https://github.com/affaan-m/ECC) · 로렌 탄([`@poteto`](https://github.com/poteto)) 비교, 11개 기업 사례 | 19대 방법론 · 5대 포스트-애자일 · 10종 하네스 · 11개 기업 1차 원문 확인 |
| **03** | [적대적 인용 · 방법론 감사 및 문서 정리 원장 (docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md)](docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) | 자가 감사·즉시 삭제 내역(`MRP-01~05`, 구 `must-read-papers`), 10종 허위 식별자 격리, 타 저장소 20곳 42건 판정표 | 20개 저장소 · 42건 감사 |
| **04** | [이론 토대 · 반증 가능한 실험 가설 · 미해결 과제 (docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md)](docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) | v1 유사 수학 정정 고지, 건전 수식 5종, 실험 1·2 반증 가능 가설 `H1~H4`, `experiment-rubric.md` 교정안 및 6대 미해결 과제 | 건전 수식 5종 · 반증 가능 가설 4종 · 미해결 과제 6선 |
| **정본** | [서지·코드 대조 정본 원장 JSON (catalog/essential-canon.json)](catalog/essential-canon.json) | 13대 기둥 72편 서지·`pdf_url`·52편 `code_status`/`code_links`·44개 저장소 매핑 기계 가독 단일 정본 | 72편 · 중복 0 · 허위 0 · 코드 링크 146건 검증 |
| **감사** | [적대적 감사 원장 JSON (catalog/adversarial-audit-ledger.json)](catalog/adversarial-audit-ledger.json) | 20개 저장소 42건 판정 결과·증거 경로·권고 조치 기계 가독 원장 (허위 식별자는 결함 기록 전용 격리) | 42건 판정 · 1차 증거 1:1 매핑 |
| **색인** | [전체 문서 디렉터리 (docs/)](docs/) | 4편 핵심 연구 문서 및 오프라인 `docsync` 사실 원장(`docs/docsync/`) 전체 | `docsync check --strict` 검증 대상 |

---

## 5. 적용 경계 및 라이선스

- **저작권 및 원문 제외**: 저작권 보호를 위해 논문 원문 `PDF` 파일은 포함하지 않으며, 검증된 서지 메타데이터·외부 원문/공개 `PDF` 링크·`origin/main` 코드 대조 링크만 수록합니다.
- **감사 기록과 정본의 분리**: [적대적 감사 원장 (03)](docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md)에 기록된 허위 `arXiv`/`DOI` 10종은 격리·삭제 대상 감사 기록으로만 보존하며 유효 정본(`docs/01`, `catalog/essential-canon.json`)에는 포함하지 않습니다.
- **경험 가설의 검증 경계**: [이론·가설 문서 (04)](docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md)의 `H1~H4`는 수학 정리가 아닌 반증 가능한 경험 가설이며, 실험 1·2 대조 실행으로 참·거짓을 확정합니다.
- **라이선스**: 본 저장소는 `AGPL-3.0-only`([LICENSE](LICENSE))를 따릅니다.
