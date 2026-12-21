---
title: must-read-papers
description: ~/githubs 44개 전 저장소 실험 의도(인공지능 코딩 에이전트·하네스·리팩토링·형식 검증·eBPF·카나리·영속성·PDF 읽기 흐름·문서 동기화·코드 리뷰·공급망)와 합당한 13대 기둥 72편 무중복 필독 문헌, 19대 개발 방법론·실무 하네스·11개 기업 사례 및 적대적 감사 원장
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-21'
---

# must-read-papers

- **소개**: `~/githubs` 아래 **44개 전체 저장소**(`repos.tsv` 정본)의 실험 의도와 합당한 **13대 기둥 72편** 무중복 문헌(인공지능 코딩 에이전트·에이전트 운영체제·하네스 제어 48편 + 리팩토링·경량 형식 검증·커널 `eBPF`·카나리 배포·영속성/복식부기 원장·PDF 읽기 흐름/문서 동기화·코드 리뷰/공급망 무결성 24편), 19대 개발 방법론·실무 하네스(`affaan-m/ECC` · 로렌 탄 `@poteto` 포함)·11개 기업 사례 및 20개 저장소 적대적 감사 원장을 정리한 아카이브입니다.
- **실측 · 특징**: 단일 논지 1편 원칙의 **13대 기둥 72편** 무중복 정본(동료 심사·원전 **56편 `77.8%`**, 명시 태그 프리프린트 **16편 `22.2%`**, 중복 `0건`, 허위 식별자 `0건`, `~/githubs` 44개 저장소 1:1 매핑 누락 `0건`), **72편 전수 외부 원문 연결(56편 공개 `PDF` 직통 · 16편 출판사 공식 `DOI` 랜딩)**, 20개 저장소 42건 적대적 감사 원장 및 반증 가능 가설 `H1~H4` 고정.
- **핵심 정본 · 읽기 순서**: [우선 읽기 12선 + 44개 저장소별 24편 외부 원문 바로가기](#3-빠른-시작) · [전체 13대 기둥 72편 & 44개 저장소 매핑 (01)](docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [19대 방법론·실무 하네스·11개 기업 사례 (02)](docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md)
- **체계 · 문서 지도**: [13대 기둥 체계 (01)](docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [방법론·기업 사례 총람 (02)](docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [이론·가설·미해결 과제 (04)](docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) · [전체 문서 (docs/)](docs/)
- **감사 · 출처**: [적대적 인용·방법론 감사 원장 (03)](docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) · [서지 카탈로그 72편 (essential-canon.json)](catalog/essential-canon.json) · [감사 원장 원시 데이터 (adversarial-audit-ledger.json)](catalog/adversarial-audit-ledger.json)

> **출발 질문**: *“사람의 자연어 발화 속 의도를 어떻게 놓치지 않고 결정론적인 시스템 동작으로 옮길 것인가 — 그리고 확률적 대형 언어 모델(Large Language Model)에게 코딩을 맡길 때, 통제 장치(훅·린트·격리)·소프트웨어 공학 방법론·표준 명령줄 인터페이스(Command-Line Interface)와 실전 시스템 검증(형식 검증·커널 관측·카나리·불변 원장·공급망)을 어디까지 결정론적으로 강제해야 실제 품질과 효율이 높아지는가?”*
>
> **정리 원칙**: 중복 논지와 미검증·허위 식별자를 걷어내고, 주요 학회·저널(`Nature Machine Intelligence`, `NeurIPS`, `ICLR`, `ICML`, `USENIX NSDI`, `IEEE S&P`, `IEEE SaTML`, `ACM SIGCOMM`, `ACM CoNEXT`, `ACM SIGMOD`, `ACM OOPSLA`, `ICSE`, `ACM FSE`, `ACM POPL`, `CVPR`, `ACL`, `EMNLP` 등) 동료 심사 문헌과 최신 프리프린트를 구분해 모든 식별자에 외부 원문 링크를 직접 연결했습니다.

---

## 1. 핵심 구조

### 학술적 정체성 매핑 (`~/githubs` 44개 저장소 실험 축)

| `coralstay` 실험 · 저장소 축 | 학술 문헌 정식 명칭 (Paradigm Name) | 핵심 직계 논문 · 원전 (본 저장소 정본) | 산업계 수렴 지점 (2025–2026) |
| :--- | :--- | :--- | :--- |
| **`freeride` + `doctree` + `Apache Lucene BM25`** (`P5`) | **실행 가능한 지식 코드화 + 정본 문서 기반 코드 검색 증강 생성 + 실행 검증 스킬 라이브러리** | `DocPrompting` -> [`Voyager` (`EC-28`)](https://arxiv.org/pdf/2305.16291) -> [`CodeRAG-Bench` (`EC-29`)](https://aclanthology.org/2025.findings-naacl.176.pdf) -> [`S-Code` (`EC-30`)](https://arxiv.org/pdf/2612.07455) | OpenAI `docs/` 점진적 공개 정본, Uber 3,600+ 검증 스킬 저장소 |
| **`coralstay-software-factory` · `agile-hooks` · `agent-orchestrator`** (`P1`~`P4`, `P7`~`P8`) | **소프트웨어 팩토리 + 충돌 전용 역할 격리 에이전트 운영체제 / 하네스 공학** | [Cusumano (`EC-27`)](https://doi.org/10.1109/MS.1989.10017) · [Candea & Fox (`EC-13`)](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) · [`AIOS` (`EC-07`)](https://arxiv.org/pdf/2403.16971) · [`Agentix` (`EC-08`)](https://arxiv.org/pdf/2502.13965) · [`AgentSpec` (`EC-14`)](https://arxiv.org/pdf/2503.18666) · [`Sandlock` (`EC-11`)](https://arxiv.org/pdf/2605.26298) · [`CAID` (`EC-04`)](https://arxiv.org/pdf/2603.21489) | Birgitta Böckeler 2×2 가이드/센서, Anthropic(2026) 독립 평가자, Stripe `Blueprints`, 로렌 탄(`@poteto`) `pstack`·`noodle` |
| **`bin` · `cli-showcase` · `engineering-baselines`** (`P6`) | **타입 기반 컴포넌트 도구 합성 + 에이전트-컴퓨터 인터페이스 + 적응형 명령줄 제어 평면** | [`SyPet` (`EC-31`)](https://doi.org/10.1145/3009837.3009851) · [`SWE-agent` (`EC-32`)](https://arxiv.org/pdf/2405.15793) · [`CodeAct` (`EC-33`)](https://arxiv.org/pdf/2402.01030) · [`ToolScope` (`EC-35`)](https://aclanthology.org/2026.acl-long.1573.pdf) · [Meta `How Many Tools` (`EC-36`)](https://arxiv.org/pdf/2605.24660) · [`MCP vs CLI` (`EC-37`)](https://arxiv.org/pdf/2610.30157) | Netflix Paved Road / Spotify Golden Paths, Uber 온디맨드 명령줄 게이트웨이, `affaan-m/ECC` `<80` 도구 경고 |
| **`refactoring-mechanical` · `refactoring-domain` · `kray` · `canary-rollout-lab` · `settlebook` · `pg-orm` · `pdf-flow-*` · `docsync` · `enclave-ssh-queue` · `.github`** (`P9`~`P13`) | **행위 보존 리팩토링 · 경량 형식 오라클 · 결정론적 시뮬레이션 · `eBPF` 관측 · 자동 카나리 · 불변 원장 · 읽기 흐름 중간 표현 · 문서 동기화 · 소규모 리뷰 · 공급망 무결성** | [`EM-Assist` (`EC-49`)](https://arxiv.org/pdf/2405.20551) · [`Cedar` (`EC-51`)](https://arxiv.org/pdf/2403.04651) · [`AWS TLA+` (`EC-52`)](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf) · [`FoundationDB` (`EC-53`)](https://www.foundationdb.org/files/fdb-paper.pdf) · [`DeepFlow` (`EC-56`)](https://doi.org/10.1145/3603269.3604823) · [`Gandalf` (`EC-57`)](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf) · [`PostgreSQL SSI` (`EC-59`)](https://doi.org/10.1145/1620585.1620587) · [`OmniDocBench` (`EC-64`)](https://arxiv.org/pdf/2412.07626) · [`Doc Issues` (`EC-66`)](https://doi.org/10.1109/ICSE.2019.00122) · [`Peer Review` (`EC-69`)](https://doi.org/10.1145/2491411.2491444) · [`Supply Chain SoK` (`EC-71`)](https://arxiv.org/pdf/2204.04008) | AWS Verification-Guided Development, FoundationDB/TigerBeetle DST, Azure Safe Deployment, OpenTelemetry eBPF, SLSA v1.0 |

### 설계 결정 (`Why · How · Verify · Limit`)

| 항목 | 내용 |
| :--- | :--- |
| **1. 왜 필요한가 (`Why`)** | v2(8대 기둥 48편)는 AI 코딩 에이전트·하네스 축을 정밀하게 다뤘으나, 실제 `~/githubs` 44개 저장소가 다루는 리팩토링·경량 형식 검증·`eBPF`·카나리·영속성/불변 원장·PDF 읽기 흐름·문서 동기화·코드 리뷰·공급망 보안 원전이 비어 있었고, 대문 표에서 외부 원문 링크로 바로 이동할 수 없었습니다. |
| **2. 어떻게 동작하는가 (`How`)** | **입력(`In`)**: `dev-toolchain/workspace/repos.tsv` 44개 전체 저장소(`*.bak` 완전 배제) + 13대 학술 기둥 1차 서지 검증 + 19대 방법론 + 10종 실무 하네스 + 11개 기업 원문. **처리**: 단일 논지 1편 원칙으로 **13대 기둥 72편** 무중복 정본을 `catalog/essential-canon.json`에 고정하고 모든 식별자에 외부 원문 링크를 결합. **출력(`Out`)**: 4편의 연구 문서(`docs/01~04`) + 2종의 정화된 `JSON` 단일 정본(`catalog/`). |
| **3. 무엇으로 확인하는가 (`Verify`)** | (1) `catalog/essential-canon.json` 72편 전수 독립 검증(동료 심사·원전 **56편 [77.8%]** + 명시 태그 프리프린트 **16편 [22.2%]**, 중복 **0건**, 허위 식별자 **0건**); (2) 전 72편 `DOI` Handle·Crossref·`arXiv`·`USENIX` 실측 검증, **56편 공개 `PDF` 직통 링크 `HTTP 200`/`206` + `%PDF-` 헤더 검증** 및 44개 저장소 매핑 누락 `0건`; (3) `docsync check --strict`, `source-header lint --strict`, `JSON` 검증 전량 통과. |
| **4. 적용 경계 및 한계 (`Limit`)** | 저작권 보호를 위해 논문 원문 Portable Document Format(PDF)은 포함하지 않습니다. 일부 출판사 웹 페이지(ACM·SIAM·MIT Press·SAGE 등)는 자동화 요청에 `HTTP 403` 봇 차단을 반환하나 Handle·Crossref 공식 레지스트리로 실존을 확인했습니다. `docs/04`의 경험 가설 `H1~H4`는 향후 실험 1·2 대조 실행으로 반증·확정합니다. |

---

## 2. 저장소 구조

```text
must-read-papers/
├── README.md                                          # 5단 요약 · 학술 정체성 · 외부 원문 링크 바로가기 · 문서 지도
├── catalog/
│   ├── essential-canon.json                           # 13대 기둥 72편 무중복 서지·DOI·arXiv·URL + 44개 저장소 매핑 단일 정본
│   └── adversarial-audit-ledger.json                  # 20개 저장소 42건 적대적 인용·방법론 감사 원장
├── docs/
│   ├── 01-ESSENTIAL_CANON_TOP_TIER.md                 # 13대 기둥 72편 필독 정본 (외부 링크 전수 연결) & 44개 저장소 매핑표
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

제목·식별자를 누르면 공식 출판사·초록 페이지로, **`[PDF]`**를 누르면 공식 공개 원문 `PDF`가 브라우저에서 바로 열립니다(전체 72편 중 **56편 공개 `PDF` 직통** · 16편 출판사 공식 `DOI` 연결, [전체 72편 목록 (01)](docs/01-ESSENTIAL_CANON_TOP_TIER.md)).

### 우선 읽기 12선 (Starter Pack — AI 코딩 에이전트 · 운영체제 · 하네스 핵심, `P1`~`P8`)

| 순서 | ID | 문헌 및 외부 원문 · PDF 바로가기 (저자 · 연도 · 게재처) | 이 1편으로 확정되는 핵심 원리 |
| :---: | :---: | :--- | :--- |
| **1** | `EC-01` | [**Kim et al. (2026)**, *Nature Machine Intelligence*](https://doi.org/10.1038/s42256-026-01268-y) ([**PDF**](https://arxiv.org/pdf/2512.08296) · [`arXiv:2512.08296`](https://arxiv.org/abs/2512.08296)) | 180구성 실증: 단일 능력 ~45% 포화, 순차 과제 `-39%~-70%` 악화, 독립형 `17.2x` vs 중앙형 `4.4x` 오류 증폭 |
| **2** | `EC-03` | [**Choi et al. (2025)**, *NeurIPS 2025 Spotlight*](https://arxiv.org/abs/2508.17536) ([**PDF**](https://arxiv.org/pdf/2508.17536) · [`arXiv:2508.17536`](https://arxiv.org/abs/2508.17536)) | 외부 오라클 없는 다중 에이전트 토론은 마팅게일(평균 상승 불가)임을 수학 증명 |
| **3** | `EC-07` | [**Mei et al. (2025)**, *COLM 2025*](https://arxiv.org/abs/2403.16971) ([**PDF**](https://arxiv.org/pdf/2403.16971) · [`arXiv:2403.16971`](https://arxiv.org/abs/2403.16971)) | `AIOS`: 대형 언어 모델·문맥·메모리·도구 스케줄링을 커널 계층으로 분리한 에이전트 운영체제 원형 ([`EC-08 Agentix` PDF](https://arxiv.org/pdf/2502.13965) NSDI '26 연계) |
| **4** | `EC-10` | [**Debenedetti et al. (2026)**, *IEEE SaTML 2026*](https://doi.org/10.1109/SaTML68715.2026.00040) ([**PDF**](https://arxiv.org/pdf/2503.18813) · [`arXiv:2503.18813`](https://arxiv.org/abs/2503.18813)) | `CaMeL`: 특권 제어 모델과 격리 데이터 모델 분리로 프롬프트 인젝션을 설계 수준에서 차단 ([`EC-11 Sandlock` PDF](https://arxiv.org/pdf/2605.26298) 연계) |
| **5** | `EC-15` | [**Gloaguen et al. (2026)**, *ETH Zurich Preprint*](https://arxiv.org/abs/2602.11988) ([**PDF**](https://arxiv.org/pdf/2602.11988) · [`arXiv:2602.11988`](https://arxiv.org/abs/2602.11988)) | 장문 `AGENTS.md`는 추론 토큰 `+20%+` 증가 대 성공률 정체/하락 — 산문 과적재 반증 |
| **6** | `EC-16` | [**Chen & Lin (2026)**, *Ohio State Univ. Preprint*](https://arxiv.org/abs/2606.15549) ([**PDF**](https://arxiv.org/pdf/2606.15549) · [`arXiv:2606.15549`](https://arxiv.org/abs/2606.15549)) | 터미널 문자열 거부 목록 훅의 `69%~98.6%` 우회 취약성 실증 — 커널 격리·허용 목록 필수 근거 |
| **7** | `EC-18` | [**Foster, Harman et al. (2025)**, *ACM FSE Companion 2025*](https://doi.org/10.1145/3696630.3728544) ([**PDF**](https://arxiv.org/pdf/2501.12862) · [`arXiv:2501.12862`](https://arxiv.org/abs/2501.12862)) | Meta `ACH`: 10,795 클래스 변이 유도 테스트 `73%` 수용 — 단순 커버리지를 넘는 비순환 변이 오라클 산업 실증 |
| **8** | `EC-23` | [**Alonso, Yovine & Braberman (2026)**, *Preprint*](https://arxiv.org/abs/2603.17973) ([**PDF**](https://arxiv.org/pdf/2603.17973) · [`arXiv:2603.17973`](https://arxiv.org/abs/2603.17973)) | `TDAD`: 프롬프트 테스트 주도 개발은 회귀율 `9.94%` 악화 vs 의존성 그래프 영향 도구는 회귀 `-70%`·해결률 `24%->32%` |
| **9** | `EC-29` | [**Wang et al. (2025)**, *Findings of NAACL 2025*](https://doi.org/10.18653/v1/2025.findings-naacl.176) ([**PDF**](https://aclanthology.org/2025.findings-naacl.176.pdf) · [`arXiv:2406.14497`](https://arxiv.org/abs/2406.14497)) | `CodeRAG-Bench`: 정본 문서 검색이 `ODEX-hard +20.3~40.1%`, `SWE-bench-Lite +27.4%` 견인(`doctree` 근거) |
| **10** | `EC-36` | [**Meta Platforms (2026)**, *Preprint*](https://arxiv.org/abs/2605.24660) ([**PDF**](https://arxiv.org/pdf/2605.24660) · [`arXiv:2605.24660`](https://arxiv.org/abs/2605.24660)) | 도구 수 스케일링 법칙: 과다 도구 사전 주입 붕괴 vs 적응형 `~7`개 후보 선별 우위 ([`EC-35 ToolScope` PDF](https://aclanthology.org/2026.acl-long.1573.pdf) · [`EC-37 MCP vs CLI` PDF](https://arxiv.org/pdf/2610.30157) 연계) |
| **11** | `EC-38` | [**Laban et al. (2026)**, *ICLR 2026 Oral*](https://arxiv.org/abs/2505.06120) ([**PDF**](https://arxiv.org/pdf/2505.06120) · [`arXiv:2505.06120`](https://arxiv.org/abs/2505.06120)) | 다중 턴 대화 `-39%` 평균 성능 붕괴 실증 — 프로세스 경계 깨끗한 문맥 초기화 ([`EC-13 Crash-Only` PDF](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) · [`EC-40 Cache` PDF](https://arxiv.org/pdf/2601.06007) 연계) |
| **12** | `EC-43` | [**Becker et al. (2025)**, *METR RCT Preprint*](https://arxiv.org/abs/2507.09089) ([**PDF**](https://arxiv.org/pdf/2507.09089) · [`arXiv:2507.09089`](https://arxiv.org/abs/2507.09089)) | 성숙 저장소 숙련자 `+19%` 소요 시간 증가(체감 `-20%` 착각) — 검증 세금과 객관 계측 필수성 ([`EC-46 SWE-Bench Illusion` PDF](https://arxiv.org/pdf/2506.12286) · [`EC-48 Naur`](https://doi.org/10.1016/0165-6074%2885%2990032-8) 연계) |

### `~/githubs` 44개 전 저장소 실전 공학 실험 의도별 필독 문헌 (`P9`~`P13` · 24편 외부 원문 · PDF 바로가기)

| 기둥 | 대상 `~/githubs` 저장소군 | 합당한 동료 심사 원전 · 최신 논문 (원문 · 공개 PDF 바로가기) | 핵심 실험 의도 연결 |
| :---: | :--- | :--- | :--- |
| **P9** | `refactoring-mechanical` · `coding-style-refactoring-principles` | [`EC-49` EM-Assist (FSE '24)](https://doi.org/10.1145/3663529.3663803) ([PDF](https://arxiv.org/pdf/2405.20551)) · [`EC-50` How We Refactor (IEEE TSE '12)](https://doi.org/10.1109/TSE.2011.41) | LLM+IDE 정적 행위 보존 검증 결합 및 수동 치실 리팩토링 회귀 차단 |
| **P9** | `refactoring-domain` · `troubleshooting` | [`EC-51` AWS Cedar (OOPSLA '24)](https://doi.org/10.1145/3649835) ([PDF](https://arxiv.org/pdf/2403.04651)) · [`EC-52` AWS TLA+ (CACM '15)](https://doi.org/10.1145/2699417) ([PDF](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf)) · [`EC-53` FoundationDB DST (SIGMOD '21)](https://doi.org/10.1145/3448016.3457559) ([PDF](https://www.foundationdb.org/files/fdb-paper.pdf)) | 소형 `Lean 4` 오라클+차분 테스트, `TLA+` 불변식 반례, 시드 100% 재현 결정론 시뮬레이션 |
| **P10** | `ebpf-wire-to-code-tracer` (`kray`) · `networking` · `handcrafted-cpp` | [`EC-54` The Tail at Scale (CACM '13)](https://doi.org/10.1145/2408776.2408794) · [`EC-55` XDP (CoNEXT '18)](https://doi.org/10.1145/3281411.3281443) ([PDF](https://github.com/tohojo/xdp-paper/blob/master/xdp-the-express-data-path.pdf)) · [`EC-56` DeepFlow (SIGCOMM '23)](https://doi.org/10.1145/3603269.3604823) | 꼬리 지연(`p99`/`p99.9`), 커널 `L2 XDP`, 무계측 `eBPF` 네트워크-코드 상관 지연 추적 |
| **P10** | `canary-rollout-lab` · `infra-cost-radar` · `cloud-devops` | [`EC-57` Azure Gandalf (USENIX NSDI '20)](https://www.usenix.org/conference/nsdi20/presentation/li) ([PDF](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf)) · [`EC-58` Diagnosing SRM (KDD '19)](https://doi.org/10.1145/3292500.3330722) | 점진적 카나리 자동 롤백(`92~95%` 정밀·`100%` 재현) 및 표본 비율 불일치(`SRM`) 선행 차단 |
| **P11** | `settlebook` · `erp-toy` · `software-architecture` | [`EC-59` PostgreSQL SSI (ACM TODS '09)](https://doi.org/10.1145/1620585.1620587) · [`EC-61` Immutability Changes Everything (CACM '16)](https://doi.org/10.1145/2844112) ([PDF](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf)) | 직렬화 가능 스냅샷 격리(`SSI`)와 불변 추가 전용 복식부기 원장·역분개 정산 대사 |
| **P11** | `pg-orm-boundary-lab` · `databases` · `handcrafted-java` · 풀스택 | [`EC-60` DB-Backed Web App Bugs (ICSE '18)](https://doi.org/10.1145/3180155.3180194) ([PDF](https://hyperloop-rails.github.io/220-HowNotStructure.pdf)) · [`EC-62` Schema-Code Co-Evolution (FSE '13)](https://doi.org/10.1145/2491411.2491431) | 9대 `ORM` 성능 안티패턴(중앙값 `2x`·최대 `39x` 개선) 및 무중단 스키마 공진화 |
| **P12** | `pdf-flow-markdown` · `pdf-flow-server` · `handcrafted-python` | [`EC-63` DocLayNet (KDD '22)](https://doi.org/10.1145/3534678.3539043) ([PDF](https://arxiv.org/pdf/2206.01062)) · [`EC-64` OmniDocBench (CVPR '25)](https://doi.org/10.1109/CVPR52734.2025.02313) ([PDF](https://arxiv.org/pdf/2412.07626)) · [`EC-65` Reading Order Matters (EMNLP '23)](https://doi.org/10.18653/v1/2023.emnlp-main.846) ([PDF](https://aclanthology.org/2023.emnlp-main.846.pdf)) | 11종 레이아웃 중간 표현, 4대 축 PDF 파싱 평가 및 사람 기준 읽기 순서 복원 |
| **P12** | `docsync` · `source-header` · `workspace-audit` | [`EC-66` Documentation Issues Unveiled (ICSE '19)](https://doi.org/10.1109/ICSE.2019.00122) · [`EC-67` JIT Comment-Code Inconsistency (AAAI '21)](https://doi.org/10.1609/aaai.v35i1.16119) ([PDF](https://arxiv.org/pdf/2010.01625)) | 162종 문서 결함 체계화·원시 산출물 기반 문서 동기화 및 커밋 전 주석 드리프트 탐지 |
| **P13** | `enclave-ssh-queue` · `github-governance` (`coralstay/.github`) | [`EC-68` Modern Code Review (ICSE '13)](https://doi.org/10.1109/ICSE.2013.6606617) ([PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf)) · [`EC-69` Peer Review Convergence (FSE '13)](https://doi.org/10.1145/2491411.2491444) · [`EC-70` SWR-Bench (FSE '26)](https://doi.org/10.1145/3808144) ([PDF](https://arxiv.org/pdf/2509.01494)) | 변경 이해 중심 리뷰, 3~5파일 소규모 슬라이싱 결함 탐지, AI 코드 리뷰 정밀·재현 한계 |
| **P13** | `dev-toolchain` · `homebrew-tap` · `upkeep` · `central-docs-collector` | [`EC-71` Supply Chain Attacks SoK (IEEE S&P '23)](https://doi.org/10.1109/SP46215.2023.10179304) ([PDF](https://arxiv.org/pdf/2204.04008)) · [`EC-72` Reproducible Builds (IEEE SW '22)](https://doi.org/10.1109/MS.2021.3073045) ([PDF](https://arxiv.org/pdf/2104.06020)) | 107개 공급망 공격 벡터·Actions 해시 고정·`SLSA`·비트 단위 재현 가능 빌드 |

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
| **01** | [핵심 읽어야 할 문서 72편 & 44개 저장소 매핑 (docs/01-ESSENTIAL_CANON_TOP_TIER.md)](docs/01-ESSENTIAL_CANON_TOP_TIER.md) | AI 에이전트·운영체제·제어·방법론·팩토리·CLI·문맥·사각지대(`P1~P8`, 48편) + 리팩토링·형식 검증·eBPF·카나리·영속성·PDF 읽기 흐름·문서 동기화·리뷰·공급망(`P9~P13`, 24편) + 44개 저장소 1:1 매핑 | 72편 무중복 (동료 심사 56 · 프리프린트 16 · 외부 링크 전수 연결) |
| **02** | [19대 소프트웨어 공학 방법론 · 실무 하네스 · 11개 기업 사례 (docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md)](docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) | `UP/RUP`·`XP`·`Scrum`·`Kanban`·`Waterfall`·`V-Model`·`Spiral`·`Cleanroom`·`DDD`·`BDD`·`SDD`·`DbC`·`MDE`·`DevOps`·`SRE`·`TBD`·`Shape Up` 전수 대조, 5대 연구 공백, [`affaan-m/ECC`](https://github.com/affaan-m/ECC) · 로렌 탄([`@poteto`](https://github.com/poteto)) 비교, 11개 기업 사례 | 19대 방법론 · 5대 포스트-애자일 · 10종 하네스 · 11개 기업 1차 원문 확인 |
| **03** | [적대적 인용 · 방법론 감사 및 문서 정리 원장 (docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md)](docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) | `must-read-papers` 자가 감사·즉시 삭제 내역(`MRP-01~05`), 10종 허위 식별자 격리 블랙리스트, 타 저장소 20곳 42건 판정표(`DELETE`/`FIX`/`NARROW`/`KEEP`), 정화된 출발 질문 색인 | 20개 저장소 · 42건 감사 |
| **04** | [이론 토대 · 반증 가능한 실험 가설 · 미해결 과제 (docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md)](docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) | v1 유사 수학 정정 고지, 수학적으로 건전한 5대 정식화 보존, 실험 1·2 반증 가능 가설 `H1~H4`, `experiment-rubric.md` `pass^3`·구성 오염 교정안 및 6대 미해결 과제 | 건전 수식 5종 · 반증 가능 가설 4종 · 미해결 과제 6선 |
| **정본** | [서지 정본 원장 JSON (catalog/essential-canon.json)](catalog/essential-canon.json) | 13대 기둥 72편 서지 메타데이터·식별자(`DOI`/`arXiv`/`USENIX`)·`primary_url`·44개 저장소 매핑 기계 가독 단일 정본 | 72편 · 중복 0건 · 허위 식별자 0건 · 44개 저장소 100% 매핑 |
| **감사** | [적대적 감사 원장 JSON (catalog/adversarial-audit-ledger.json)](catalog/adversarial-audit-ledger.json) | 20개 저장소 42건 판정 결과·증거 경로·권고 조치 기계 가독 원장 (허위 식별자는 결함 기록 전용 격리) | 42건 판정 · 1차 증거 1:1 매핑 |
| **색인** | [전체 문서 디렉터리 (docs/)](docs/) | 4편 핵심 연구 문서 및 오프라인 `docsync` 사실 원장(`docs/docsync/`) 전체 | `docsync check --strict` 검증 대상 |

---

## 5. 적용 경계 및 라이선스

- **저작권 및 원문 제외**: 저작권 보호를 위해 논문 원문 Portable Document Format(PDF) 파일은 저장소에 포함하지 않으며, 검증된 서지 메타데이터·외부 원문 링크(`DOI`/`arXiv`/`USENIX`)·핵심 논지·계보만 수록합니다.
- **감사 기록과 정본의 분리**: [적대적 감사 원장 (03)](docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md)에 기록된 허위 `arXiv`/`DOI` 10종은 격리·삭제 대상 감사 기록으로만 보존하며 유효 정본(`docs/01`, `catalog/essential-canon.json`)에는 포함하지 않습니다. 타 저장소 정리 목록은 해당 저장소 소유자 확인 후 외과적으로 적용합니다.
- **경험 가설의 검증 경계**: [이론·가설 문서 (04)](docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md)의 `H1~H4`는 수학 정리가 아닌 반증 가능한 경험 가설이며, 수정된 평가 루브릭 기반의 실험 1·2 대조 실행으로 참·거짓을 확정합니다.
- **라이선스**: 본 저장소는 `AGPL-3.0-only`([LICENSE](LICENSE))를 따릅니다.
