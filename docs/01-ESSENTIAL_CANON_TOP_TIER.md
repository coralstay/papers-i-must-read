---
title: 01-ESSENTIAL_CANON_TOP_TIER
description: coralstay GitHub 계정 전체 49개 저장소(공개 47[비포크 44 · 포크 3] · 비공개 2) 실험 의도를 포괄하는 13대 기둥 72편 무중복 읽어야 할 문서 목록 (동료 심사 대 프리프린트 명시 구분 · 공개 PDF 직통 56편 · origin/main 실제 코드 대조 72편 전수 링크 연결)
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-22'
---

# 01. 핵심 읽어야 할 문서 목록 (13대 기둥 · 72편)

## 문서 헤더 (`[왜] [동작] [확인] [한계]`)

- **[왜]**: v1 카탈로그(123편)의 중복과 허위 식별자를 걷어내 세운 v2(8대 기둥 48편)에서 `coralstay` GitHub 계정 전체 **49개 저장소**(공개 47[비포크 44 · 포크 3] · 비공개 2)의 실험 의도(`P9`~`P13`)를 포괄하도록 **13대 기둥 72편**으로 확장했고, 문헌 인용이 구호에 그치지 않도록 **72편 전원**(`P1`~`P13` 전수)을 공개 `origin/main` 실제 소스 코드와 대조해 구현 여부와 정확한 파일·줄 링크를 직접 연결했다.
- **[동작]**: 단일 정본 `catalog/essential-canon.json`에서 13대 기둥 72편, 72편 전수 `origin/main` 실제 코드 판정·링크, 전체 49개 저장소 매핑을 결정론적으로 렌더링한다. 모든 문헌은 공식 외부 랜딩으로 연결하고 공개 `Open Access (오픈 액세스)` 원문 `PDF`가 확인된 **56편**에 **`[PDF]`** 직통 링크를 병기한다.
- **[확인]**: 총 **72편**(동료 심사·원전 **56편 `77.8%`**, 명시 태그 프리프린트 **16편 `22.2%`**) 전원 `DOI`/Handle/`arXiv`/USENIX 실존 확인, **56편 공개 `PDF` `HTTP 200`/`206` + `%PDF-` 헤더 실측**, **72편 전수 `origin/main` 실제 코드 대조**(직접 구현 `2` · 부분·변형 `36` · 설계·규격·테스트 `8` · 반증·대조 `26`) 및 모든 공개 GitHub 코드 링크 `git ls-tree origin/main`·라이브 `HTTP 200` 검증 완료.
- **[한계]**: 공개 저장소 저작권 보호를 위해 논문 원문 `PDF` 파일은 포함하지 않는다(유료·전권보유 원전 **16편**은 공식 `DOI` 랜딩 전용). 코드 대조 링크는 공개 저장소 `origin/main` 파일만 연결하며 비공개 저장소(`infra-cost-radar`, `upkeep`)는 링크에서 제외한다. 72편 전원 외부 논문 원문 링크와 공개 `origin/main` 코드·설계 링크를 연결했으며 미연결 항목은 `0건`이다.

---

## 이 문서 읽는 법 (1,000줄 전체를 처음부터 읽지 않는 법)

이 문서는 **72편의 상세 사전이자 코드 대조 원장**이다. 처음부터 순서대로 통독하기보다 아래 세 경로 중 하나로 필요한 항목만 꺼내 읽는다.

1. **오늘 바로 공부할 논문 1쌍 고르기**

   이 문서 대신 [README.md](../README.md#3-빠른-시작)의 **대립쌍 5선**과 [05 읽기 전략 가이드](05-READING_STRATEGY_AND_NOTES_GUIDE.md)부터 연다.

2. **특정 저장소에서 역추적하기**

   문서 맨 아래 **전체 49개 저장소 실험 의도 × 핵심 문헌 매핑표**에서 관심 저장소 이름을 찾아 연결된 `EC-xx` 번호만 읽는다.

3. **실제 코드 판정 배지 4종 해석**

   - `직접 구현 (2편)`: 논문의 핵심 메커니즘을 프로덕션 코드로 직접 구현함.

   - `부분·변형 구현 (36편)`: 핵심 원리 일부를 변형·경량화해 코드에 반영함(미구현 범위도 옆에 병기).

   - `설계·규격·테스트·실험 (8편)`: 평가 하네스, 스키마, 실험 설계 문서 수준으로 반영함.

   - `반증·통제·대조 근거 (26편)`: "무엇을 하지 말아야 하는지"를 결정한 반증·비교 기준선으로 사용함.

---

## 실제 소스 코드(`origin/main`) 대조 감사 요약 (72편 전수)

72편 전원(`P1`~`P13` 전수)의 실제 코드 구현 여부를 각 공개 저장소 `origin/main` 소스 트리에서 직접 검증했다.

집계 결과는 **직접 구현 `2편`**([`EC-55`](https://raw.githubusercontent.com/tohojo/xdp-paper/master/xdp-the-express-data-path.pdf) XDP, [`EC-61`](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf) 불변 원장), **부분·변형 구현 `36편`**, **설계·규격·테스트·실험 `8편`**, **반증·통제·대조 근거 `26편`**이다.

### 코드 대조로 바로잡은 핵심 과장·미구현 경계 7건

| 문헌 | 기존 표기·오해 여지 | `origin/main` 실제 소스 코드 확인 사실 | 확인 코드 링크 |
| :---: | :--- | :--- | :--- |
| **[`EC-59`](https://doi.org/10.1145/1620585.1620587)** | `settlebook`이 `PostgreSQL SSI`(`SERIALIZABLE`) 사용 | 전 저장소 `SERIALIZABLE` 격리 **0줄(미사용)**. `settlebook`은 기본 `READ COMMITTED` + 비관적 행·권고 잠금 + 대사 조회 `REPEATABLE READ` + `FORCE RLS` 사용 | [`TenantTransactionExecutor.java#L43-L59`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/java/com/settlebook/api/tenancy/TenantTransactionExecutor.java#L43-L59) · [`DeliveryEventIngestionRepository.java#L64`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/java/com/settlebook/api/ingestion/DeliveryEventIngestionRepository.java#L64) |
| **[`EC-51`](https://arxiv.org/pdf/2403.04651) · [`EC-52`](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf)** | `refactoring-domain` 프로덕션 `Lean 4`·`TLA+` 형식 오라클 | 시드 `JSONL` 차분 테스트(`oracle.py`)만 실제 구현. `templates/Oracle.lean`은 고정 문자열 출력 35줄 미컴파일 스켈레톤이며 프로덕션 `TLA+`/`Quint` 명세는 0건 | [`oracle.py#L548-L580`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/oracle.py#L548-L580) · [`templates/Oracle.lean#L1-L35`](https://github.com/coralstay/refactoring-domain/blob/main/templates/Oracle.lean#L1-L35) |
| **[`EC-53`](https://www.foundationdb.org/files/fdb-paper.pdf)** | `FoundationDB` 분산 결정론적 시뮬레이션(`DST`) | 비결정성 5요소 정적 스캐너(`probe.py`)와 `random.Random` 시드 단일 함수 재실행(`oracle.py`)만 구현. 네트워크·디스크·시계 분산 시뮬레이션 런타임 미구현 | [`probe.py#L464-L492`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/probe.py#L464-L492) · [`oracle.py#L443-L474`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/oracle.py#L443-L474) |
| **[`EC-68`](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf) · [`EC-69`](https://doi.org/10.1145/2491411.2491444)** | 다인 동료 리뷰·5파일 초과 하드 차단 | 1-depth 폭발 반경(`BlastRadiusAnalyzer`)·3~5파일 예산 및 분할 계획(`ApprovalSlicePolicy`) 실제 Swift 구현. 단, 1인 하드웨어 게이트이며 5파일 초과는 경고·권고(하드 차단 아님) | [`BlastRadiusAnalyzer.swift#L377-L450`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/BlastRadiusAnalyzer.swift#L377-L450) · [`ApprovalSlicePolicy.swift#L175-L180`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/ApprovalSlicePolicy.swift#L175-L180) |
| **[`EC-29`](https://aclanthology.org/2025.findings-naacl.176.pdf)** | `doctree` + `Apache Lucene BM25` 검색 연동 | 전 저장소 `Lucene BM25` 코드 **0줄**(`freeride` `LINK_ONLY`·`agent-orchestrator` `draft-9` 초안). 실제 검색은 고정 문자열 `grep -rnFI` | [`common_search_runner.sh.frag#L47`](https://github.com/coralstay/doctree/blob/main/src/doctree/runtime_env/scaffold_templates/common_search_runner.sh.frag#L47) |
| **[`EC-58`](https://doi.org/10.1145/3292500.3330722) · [`EC-72`](https://arxiv.org/pdf/2104.06020)** | 카나리 `SRM` 검정 · 비트 단위 재현 가능 빌드 | `canary-rollout-lab`에 `SRM` 카이제곱 검정 **0줄**(최소 15건+임계치만). 전 저장소에 `SOURCE_DATE_EPOCH` **0줄**(`kray` `package_release.py` `mtime` 미고정) | [`canary_rollout.py#L387-L536`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py#L387-L536) · [`package_release.py#L128-L145`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/scripts/package_release.py#L128-L145) |
| **[`EC-18`](https://arxiv.org/pdf/2501.12862) · `EC-35~37`** | `settlebook` PIT `91.14%` · `mutmut` · `77종` CLI | `origin/main` 실측은 `settlebook` PIT `84.20%`(`325/386`), `pdf-flow-server` `mut-audit.py` `86.07%`(`mutmut` 미사용), 카탈로그 `80종`(`bin` `60`링크) | [`build.gradle.kts#L202`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/build.gradle.kts#L202) · [`mut-audit.py#L86`](https://github.com/coralstay/engineering-baselines/blob/main/mut-audit.py#L86) · [`bin-cli-catalog.json#L1`](https://github.com/coralstay/engineering-baselines/blob/main/catalog/bin-cli-catalog.json#L1) |

---

## 선정 및 가지치기 기준 (Selection Policy)

1. **단일 논지 1편 원칙 (One Distinct Thesis = One Entry)**

   같은 결론을 반복하는 논문 군집은 삭제하고 핵심 정리·실증 법칙·아키텍처 1편만 남긴다. 탈락·선행 문헌은 각 항목의 `학술 계보` 한 줄로 연결한다.

2. **동료 심사 대 프리프린트 투명 분리**

   `Nature Machine Intelligence`, `NeurIPS`, `ICLR`, `ICML`, `COLM`, `USENIX NSDI`, `USENIX HotOS`, `IEEE S&P`, `IEEE SaTML`, `ACM SIGCOMM`, `ACM CoNEXT`, `ACM SIGMOD`, `ACM TODS`, `ACM OOPSLA`, `ACM POPL`, `ACM KDD`, `ICSE`, `ACM FSE`, `CVPR`, `ACL`, `EMNLP`, `NAACL`, `AAAI`, `IEEE TSE`, `IEEE Software`, `Communications of the ACM` 등 동료 심사 문헌을 우선 배치하고, 프리프린트는 `[Preprint · 미심사]` 표식과 함께 수록한다.

3. **무결성 · 100% 실측 링크 우선**

   공식 레지스트리·원문 페이지와 대조되지 않은 식별자, 깨진 링크, 미검증 숫자는 단 1건도 허용하지 않으며, 실제 코드 링크는 공개 `origin/main` 트리에서 직접 확인된 경로만 기재한다.

---

## 13대 기둥 한눈에 보기

| 기둥 | 영역 | 편수 | 동료 심사 / 프리프린트 | 공개 `PDF` 직통 | 코드 대조 완료 | `coralstay` 핵심 연결 |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **P1** | 다중 에이전트 확장의 정량적 한계와 조율 이론 (`Multi-Agent Scaling Limits & Coordination Theory`) | 6 | 6 / 0 | 4/6 | 6/6 | 단일 작업 내 다중 에이전트 성능 하락·오류 증폭 실증과 수학 원전(상관 투표 · 마팅게일 · 보편 확장성 법칙) |
| **P2** | 에이전트 운영체제(Agent OS) · 스케줄링 · 실행 격리 (`Agent Operating Systems, Scheduling & Execution Isolation`) | 7 | 5 / 2 | 6/7 | 7/7 | 에이전트 스케줄링·메모리 페이징·커널 격리(`CaMeL`·`Sandlock`)와 고전 봉쇄·충돌 전용(Crash-Only) 시스템 원전 |
| **P3** | 결정론적 소프트웨어 공학 제어 · 런타임 강제 · 검증 오라클 (`Deterministic Software Engineering Control, Runtime Enforcement & Verification Oracles`) | 8 | 5 / 3 | 8/8 | 8/8 | 산문 지침(`AGENTS.md`)·문자열 거부 목록 훅의 한계, 자기수정 불가 정리, 변이 오라클 및 보상 해킹 은폐 위협 |
| **P4** | 고전·현대 소프트웨어 공학 개발 방법론의 코딩 에이전트 적용 실증 (`Classical & Modern Software Engineering Process Methodologies Applied to Coding Agents`) | 5 | 1 / 4 | 5/5 | 5/5 | 폭포수·애자일·V-모델, 테스트 주도 개발(TDD), 계약에 의한 설계(DbC), 행위 주도 개발, 지속적 통합 오라클 실증 |
| **P5** | 소프트웨어 팩토리 · 실행 가능한 지식 코드화 · 검증된 스킬 라이브러리 (`Software Factories, Executable Knowledge-as-Code & Verified Skill Libraries`) | 4 | 3 / 1 | 3/4 | 4/4 | `coralstay-software-factory`와 `doctree`/`freeride`의 학술 위치(소프트웨어 팩토리 · 정본 문서 검색 · 검증 스킬) |
| **P6** | 타입 기반 명령줄 도구 합성 · 행동 공간 압축 · 도구 수 확장 한계 (`Typed Command-Line Interface Tool Synthesis, Action-Space Compression & Tool-Selection Scaling`) | 7 | 5 / 2 | 6/7 | 7/7 | 실험 2(80종 카탈로그 · `bin` 60종 링크 · 36종 와이어 타입)의 타입 합성, 형식 제약 손실, 도구 수 붕괴, `MCP` 대 명령줄 |
| **P7** | 문맥 부패 · 명세 형식화 · 프리픽스 캐시 경제학 (`Context Decay, Specification Formalization & Prefix-Cache Economics`) | 5 | 3 / 2 | 4/5 | 5/5 | 다중 턴 붕괴, 장문맥 추론 하락, 문맥 초기화 대 프리픽스 캐시 상충, 모호어 의미 붕괴와 요구사항 논리($S, K \vdash R$) |
| **P8** | 사각지대 — 장기 인공지능 코드 부채 · 인간 리뷰 병목 · 벤치마크 착시 · 자동화의 역설 (`Blind Spots: Long-Term Artificial Intelligence Code Debt, Review Bottlenecks, Benchmark Illusion & Automation Irony`) | 6 | 4 / 2 | 4/6 | 6/6 | 장기 코드 부채, 숙련 개발자 생산성 역전, 병합 요청 리뷰 병목, 벤치마크 암기 오염, 자동화 역설 및 프로그램 이론 단절 |
| **P9** | 기계적 · 도메인 리팩토링 · 경량 형식 검증 · 결정론적 시뮬레이션 (`Mechanical & Domain Refactoring, Lightweight Formal Verification & Deterministic Simulation`) | 5 | 5 / 0 | 4/5 | 5/5 | `refactoring-mechanical` 행위 보존 정리와 `refactoring-domain` 이중 진화·경량 형식 검증(`TLA+`·`Lean 4`)·시뮬레이션 |
| **P10** | 커널 `eBPF` 관측 · 꼬리 지연 · 점진적 카나리 배포 안전성 (`Kernel eBPF Observability, Tail Latency & Progressive Canary Deployment Safety`) | 5 | 5 / 0 | 2/5 | 5/5 | `ebpf-wire-to-code-tracer`(`kray`) 나노초 지연 추적과 `canary-rollout-lab` 점진적 배포·표본 비율 불일치(`SRM`) 원전 |
| **P11** | 영속성 경계 · 트랜잭션 격리 · 불변 복식부기 원장 · 스키마 진화 (`Persistence Boundaries, Transaction Isolation, Immutable Ledgers & Schema Co-Evolution`) | 4 | 4 / 0 | 2/4 | 4/4 | `settlebook` 불변 복식부기 원장, `pg-orm-boundary-lab` 영속성 경계, `erp-toy`·`databases` 락 안전 스키마 공진화 원전 |
| **P12** | 문서 읽기 흐름 복원 · 구조화 중간 표현 · 코드-문서 동기화 (`Document Reading-Flow Recovery, Structured Intermediate Representation & Code-Documentation Synchronization`) | 5 | 5 / 0 | 4/5 | 5/5 | `pdf-flow-markdown`·`pdf-flow-server` 읽기 흐름 보존·`OmniDocBench` 평가, `docsync`·`source-header` 문서-코드 동기화 |
| **P13** | 현대 코드 리뷰 슬라이싱 · 암호화 승인 경계 · 공급망 무결성 · 거버넌스 (`Modern Code Review Slicing, Cryptographic Approval Boundaries, Supply-Chain Integrity & Governance`) | 5 | 5 / 0 | 4/5 | 5/5 | `enclave-ssh-queue` 폭발 반경·3~5파일 분할 승인, `github-governance` 리뷰 정책, 공급망 공격 방어·재현 가능 빌드 원전 |

---

## 기둥 1. 다중 에이전트 확장의 정량적 한계와 조율 이론
*Multi-Agent Scaling Limits & Coordination Theory*

> 구글 리서치 김유빈 외(Nature Machine Intelligence 2026)를 중심으로, 다중 에이전트가 왜 실패하며 언제 단일 에이전트보다 악화되는지를 실증 법칙과 수학 원전(상관 투표 · 마팅게일 · 보편 확장성 법칙)으로 확정한다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-01** | 2026 | `Peer-Reviewed` | [**Capable language models can outgrow the benefits of collaboration (preprint: Towards a Science of Scaling Agent Systems)**](https://doi.org/10.1038/s42256-026-01268-y) ([`DOI:10.1038/s42256-026-01268-y`](https://doi.org/10.1038/s42256-026-01268-y); [`arXiv:2512.08296`](https://arxiv.org/abs/2512.08296) · [**PDF**](https://arxiv.org/pdf/2512.08296)) | `반증·통제·대조 근거` ([`agent-orchestrator/RunCommand.java#L56`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/RunCommand.java#L56)) | 180개 에이전트 구성 실증으로 단일 에이전트 능력 ~45% 포화 임계, 순차 과제 -39%~-70% 악화, 독립형 17.2배 vs 중앙형 4.4배 오류 증폭 법칙을 정량 확립 |
| **EC-02** | 2025 | `Peer-Reviewed` | [**Why Do Multi-Agent LLM Systems Fail?**](https://arxiv.org/abs/2503.13657) ([`arXiv:2503.13657`](https://arxiv.org/abs/2503.13657) · [**PDF**](https://arxiv.org/pdf/2503.13657)) | `반증·통제·대조 근거` ([`coralstay-software-factory/02-원칙.md#L1`](https://github.com/coralstay/coralstay-software-factory/blob/main/design/1-%EC%A0%9C%EC%95%88%EC%84%9C/02-%EC%9B%90%EC%B9%99.md#L1)) | 다중 에이전트 시스템의 14종 실패 모드를 3대 범주(명세·설계, 에이전트 간 불일치, 과제 검증 실패)로 분류해 프롬프트 미세조정으로 구조 실패를 고칠 수 없음을 입증 |
| **EC-03** | 2025 | `Peer-Reviewed` | [**Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?**](https://arxiv.org/abs/2508.17536) ([`arXiv:2508.17536`](https://arxiv.org/abs/2508.17536) · [**PDF**](https://arxiv.org/pdf/2508.17536)) | `반증·통제·대조 근거` ([`agent-orchestrator/RunCommand.java#L234`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/RunCommand.java#L234)) | 외부 검증 신호 없는 다중 에이전트 토론은 기대 정확도에 대해 마팅게일(Martingale)을 이루어 평균을 올리지 못함을 수학적으로 증명하고 투표·외부 검증 우위를 확립 |
| **EC-04** | 2026 | `Peer-Reviewed` | [**Effective Strategies for Asynchronous Software Engineering Agents**](https://arxiv.org/abs/2603.21489) ([`arXiv:2603.21489`](https://arxiv.org/abs/2603.21489) · [**PDF**](https://arxiv.org/pdf/2603.21489)) | `부분·변형 구현` ([`agent-orchestrator/WorktreeManager.java#L81`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/workspace/WorktreeManager.java#L81)) | 소프트웨어 공학 에이전트에서 동기적 대화 협업 대신 비동기 분리 실행과 깨끗한 문맥 초기화가 결합도·오류 전파를 줄이는 실증 전략(`CAID`)을 제시 |
| **EC-05** | 1992 | `Peer-Reviewed` | [**The Condorcet Jury Theorem, Free Speech, and Correlated Votes**](https://doi.org/10.2307/2111584) ([`DOI:10.2307/2111584`](https://doi.org/10.2307/2111584)) | `반증·통제·대조 근거` ([`coralstay-software-factory/02-원칙.md#L1`](https://github.com/coralstay/coralstay-software-factory/blob/main/design/1-%EC%A0%9C%EC%95%88%EC%84%9C/02-%EC%9B%90%EC%B9%99.md#L1)) | 배심원 간 양(+)의 상관관계($\bar{\rho} > 0$)가 존재하면 인원 $N \to \infty$에서도 다수결 정확도가 1로 수렴하지 않고 상한에 갇힘을 증명 |
| **EC-06** | 2007 | `Peer-Reviewed` | [**Guerrilla Capacity Planning: A Tactical Approach to Planning for Highly Scalable Applications and Services (Universal Scalability Law)**](https://doi.org/10.1007/978-3-540-31010-5) ([`DOI:10.1007/978-3-540-31010-5`](https://doi.org/10.1007/978-3-540-31010-5); ISBN:978-3-540-26138-4) | `반증·통제·대조 근거` ([`agent-orchestrator/SessionRegistry.java#L52`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/registry/SessionRegistry.java#L52)) | 직렬화 경합($\alpha$)에 일관성 유지 비용($\beta > 0$)이 더해지면 동시성 $N^* = \sqrt{(1-\alpha)/\beta}$ 이후 처리량이 오히려 하락하는 보편 확장성 법칙(USL)을 제시 |

### EC-01. [Capable language models can outgrow the benefits of collaboration (preprint: Towards a Science of Scaling Agent Systems)](https://doi.org/10.1038/s42256-026-01268-y) (2026)

- **저자**: Yubin Kim, Ken Gu, Chanwoo Park, Chunjong Park, Samuel Schmidgall, A. Ali Heydari, Yao Yan, Zhihan Zhang, Yuchen Zhuang, Yun Liu, Mark Malhotra, Paul Pu Liang, Hae Won Park, Yuzhe Yang, Xuhai Xu, Yilun Du, Shwetak Patel, Tim Althoff, Daniel McDuff, Xin Liu
- **게재처 · 심의**: Nature Machine Intelligence, Vol. 8, pp. 1157-1172 (2026); preprint arXiv:2512.08296 (2025) — **Peer-Reviewed (Nature Machine Intelligence 2026)**
- **식별자 · 외부 링크**: [`DOI:10.1038/s42256-026-01268-y`](https://doi.org/10.1038/s42256-026-01268-y); [`arXiv:2512.08296`](https://arxiv.org/abs/2512.08296) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2512.08296)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`agent-orchestrator/RunCommand.java#L56`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/RunCommand.java#L56) · [`agent-orchestrator/SessionRegistry.java#L52`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/registry/SessionRegistry.java#L52) · [`coralstay-software-factory/54-2512.08296.md#L1-L75`](https://github.com/coralstay/coralstay-software-factory/blob/main/design/%EC%B0%B8%EA%B3%A0-%EB%85%B8%ED%8A%B8/54-2512.08296.md#L1-L75) · 다중 에이전트 스케일링 예측 모델 코드는 없으며, 태스크당 단일 Implementer(기본 동시성 상한 1)와 중앙 브랜치 판정(verdict)만 두는 반증·통제 근거로 사용(동적 배정 정책·runs.jsonl 미구현).

- **핵심 수치 · 수식**: 시스템 정식화 S = (A, E, C, Omega); 5종 아키텍처(단일 에이전트 + 독립형/중앙집중형/분산형/혼합형) × 3개 모델 계열(OpenAI·Google Gemini·Anthropic Claude), 프리프린트 180개 설정(4개 벤치마크)에서 본논문 260개 설정(6개 벤치마크: Finance-Agent·BrowseComp-Plus·PlanCraft·WorkBench·SWE-bench Verified·Terminal-Bench)으로 확장; 역량 포화 임계치 단일 에이전트 기준 ~45%(beta = -0.408, p < 0.001); 오류 증폭 A_e^task = E_MAS / E_SAS 독립형 최대 17.2배 대 중앙집중형 4.4배; 병렬 가능 과제 최대 +80.8%/+80.9%(중앙집중형 Finance-Agent) 대 순차 과제 -39%~-70% 악화; 턴 오버헤드 +58%~+515%(조율 효율 E_c = S / (T / T_SAS)); 예측 모형 교차검증 R^2 = 0.513(4개 벤치마크) 및 R^2 = 0.373~0.413(6개 벤치마크), 미관측 설정 정확도 87% · SWE-bench Verified/Terminal-Bench 검증 정확도 94%.

**핵심 발견**

구글 리서치, 구글 딥마인드, 매사추세츠 공과대학교 공동 연구진이 동일한 프롬프트, 도구, 연산 예산 조건에서 단일 에이전트 시스템 (Single-Agent System)과 4가지 다중 에이전트 시스템 (Multi-Agent System) 구조(독립형, 중앙집중형, 분산형, 혼합형)를 3개 주요 대형 언어 모델 (Large Language Model) 계열과 최대 6개 에이전트 벤치마크에 걸쳐 260개 설정으로 통제 실험하였다.

단일 에이전트 기준 정확도가 약 45%를 초과하는 순간부터 다중 에이전트 협업의 한계 효용이 체감하거나 음수로 전환되는 역량 포화 효과를 실증하였다.

병렬 분해가 명확한 재무 추론 과업에서는 중앙집중형 조율이 큰 폭의 성능 향상을 보였으나, 순차적 의존성이 강한 계획 과업에서는 중간 단계의 오류가 연쇄적으로 증폭되어 성능이 크게 하락하였다.

또한 검증 계층이 없는 독립형 다중 에이전트 구성은 오류를 최대 17.2배까지 증폭시킨 반면, 중앙집중형 조율은 오류 증폭을 4.4배 수준으로 억제하였다.

연구진은 과업 특성과 조율 지표만으로 최적 아키텍처를 예측하는 혼합효과 모형을 제시하여 경험적 시행착오 대신 정량적 구조 선택 규칙을 도출하였다.

- **`coralstay` 실험 연결**: 실험 1·2 및 `coralstay-software-factory` 핵심 기준선: 단일 태스크 내부 다중 에이전트 대화 금지(원칙 P1·P8)와 작업 간 격리 병렬화 근거
- **학술 계보 (중복 축약 연결)**: 계보: Brooks(1975) *The Mythical Man-Month*, Cemri et al.(2025) `MAST`와 직접 연결

### EC-02. [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) (2025)

- **저자**: Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt Keutzer, Aditya Parameswaran, Dan Klein, Kannan Ramchandran, Matei Zaharia, Joseph E. Gonzalez, Ion Stoica
- **게재처 · 심의**: Advances in Neural Information Processing Systems (NeurIPS 2025), Datasets and Benchmarks Track — **Peer-Reviewed (NeurIPS 2025)**
- **식별자 · 외부 링크**: [`arXiv:2503.13657`](https://arxiv.org/abs/2503.13657) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2503.13657)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`coralstay-software-factory/02-원칙.md#L1`](https://github.com/coralstay/coralstay-software-factory/blob/main/design/1-%EC%A0%9C%EC%95%88%EC%84%9C/02-%EC%9B%90%EC%B9%99.md#L1) · [`agent-orchestrator/RunCommand.java#L234`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/RunCommand.java#L234) · 다중 에이전트 실패 분류기 코드는 없으며, 역할 대화 대신 프로세스 격리와 결정론적 종료 코드 판정(RunCommand.verdict)을 택한 설계 반증 근거.

- **핵심 수치 · 수식**: 7개 다중 에이전트 프레임워크의 주석 실행 궤적 1,642건(MAST-Data); 관측 벤치마크 실패율 41%~86.7%; 3대 범주 14종 실패 모드(평가자 일치도 Cohen's kappa = 0.88): 시스템 설계 결함(~44.2%), 에이전트 간 불일치(~32.4%), 과제 검증 실패(~23.5%); MetaGPT는 명세·설계 실패가 적은 대신 검증 관련 실패 비중이 ChatDev 대비 약 1.56배.

**핵심 발견**

캘리포니아 대학교 버클리 연구진이 7개의 대표적 다중 에이전트 시스템 (Multi-Agent System) 프레임워크(MetaGPT, ChatDev, HyperAgent, AppWorld, AG2, Magentic-One, OpenManus)에서 수집한 1,642개의 실행 궤적을 정밀 주석 분석하여 다중 에이전트 시스템 실패 분류체계 (Multi-Agent System Failure Taxonomy)를 정립하였다.

현행 다중 에이전트 프레임워크의 벤치마크 실패율은 41%에서 86.7%에 달하며, 실패 원인은 시스템 설계 결함(약 44.2%), 에이전트 간 불일치(약 32.4%), 과업 검증 실패(약 23.5%)의 3개 상위 범주와 14개 세부 모드로 체계화되었다.

특히 엄격한 표준 운영 절차를 적용한 MetaGPT는 시스템 설계 오류 비중이 낮았던 반면 검증 실패가 ChatDev 대비 약 1.56배 높았고, 대화 연쇄 중심의 ChatDev는 검증 단계는 두텁지만 에이전트 간 불일치와 조율 이탈에 취약한 구조적 상충 관계를 보였다.

연구진은 기반 대형 언어 모델의 지능을 단순히 높이는 것만으로는 구조적 조율 실패와 검증 부재를 해결할 수 없으며, 결정론적 검증 장치와 상태 추적 규약이 필수적임을 실증하였다.

- **`coralstay` 실험 연결**: `coralstay-software-factory`가 역할 대화 대신 프로세스 격리와 결정론적 종료 코드 검증(원칙 P4·P5)을 택한 실패 분류 근거
- **학술 계보 (중복 축약 연결)**: 계보: `Agentless`(FSE 2025, [`arXiv:2407.01489`](https://arxiv.org/abs/2407.01489))의 단순 결정론 파이프라인 우위 실증과 상보

### EC-03. [Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?](https://arxiv.org/abs/2508.17536) (2025)

- **저자**: Hyeong Kyu Choi, Xiaojin Zhu, Sharon Li
- **게재처 · 심의**: Advances in Neural Information Processing Systems (NeurIPS 2025, Spotlight) — **Peer-Reviewed (NeurIPS 2025 Spotlight)**
- **식별자 · 외부 링크**: [`arXiv:2508.17536`](https://arxiv.org/abs/2508.17536) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2508.17536)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`agent-orchestrator/RunCommand.java#L234`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/RunCommand.java#L234) · [`claude-code-agile-hooks/require_coverage_on_done.py#L116`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/require_coverage_on_done.py#L116) · [`claude-code-agile-hooks/require_implementation_plan.py#L716`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/require_implementation_plan.py#L716) · 에이전트 토론·투표 알고리즘은 구현하지 않았으며, 상호 설득 대신 커밋·커버리지·사람 SSH 키 서명 같은 외부 결정론적 오라클만 최종 게이트로 두는 반증 근거로 작동(별도 Reviewer/Verifier 프로세스 미구현).

- **핵심 수치 · 수식**: 디리클레 복합 다항 확률 신념 모형으로 표준 다중 에이전트 토론이 신념 궤적 위 마팅게일(미래 기대 정답률 = 현재 정답률)을 이룸을 증명; 7개 벤치마크(Arithmetic·GSM8K·MMLU Professional Medicine/Formal Logic·HellaSwag·CommonsenseQA·HH-RLHF); Qwen2.5-7B-Instruct 5개 에이전트 기준: GSM8K 다수결 투표 0.9433 대 분산 토론(T=2) 0.9367, Arithmetic 다수결 1.000 대 토론(T=2) 0.9733, MMLU Professional Medicine 다수결 0.9007 대 토론 0.9154.

**핵심 발견**

위스콘신 대학교 매디슨 연구진이 다중 에이전트 토론 (Multi-Agent Debate)에서 보고되는 성능 향상이 실제 에이전트 간 상호 토론에서 비롯되는지, 아니면 독립적 응답을 모으는 단순 다수결 투표 (Majority Voting)의 앙상블 효과에 불과한지를 7개 자연어 처리 벤치마크에서 분리 검증하였다.

에이전트 신념 궤적을 디리클레 복합 다항 분포 (Dirichlet-Compound-Multinomial) 기반 확률 과정으로 모형화한 결과, 표준 베이즈 갱신에 따른 반복 토론은 에이전트 신념에 마팅게일 (Martingale) 성질을 유도하여 라운드를 거듭해도 기대 정확도가 체계적으로 상승하지 않음을 수학적으로 증명하였다.

실제 실험에서도 5개 에이전트 구성의 단순 다수결 투표가 다중 라운드 분산 토론과 대등하거나 오히려 더 높은 정확도를 적은 연산 비용으로 달성하였다.

연구진은 오류 수정 방향으로 신념 갱신을 명시적으로 편향시키는 구조적 개입이 없는 한, 자유 토론형 다중 에이전트 구조는 단순 투표 대비 기대 이득을 보장하지 못한다는 이론적 한계를 확립하였다.

- **`coralstay` 실험 연결**: `Sigkill Foundry`에서 Implementer와 Reviewer의 상호 설득 토론을 금지하고 독립 `Verifier` 결정론적 오라클만 최종 게이트로 두는 이론 근거
- **학술 계보 (중복 축약 연결)**: 계보: Ladha(1992) 상관 투표 정리([`EC-05`](https://doi.org/10.2307/2111584)) 및 Huang et al.(ICLR 2024, [`EC-17`](https://arxiv.org/pdf/2310.01798))과 직결

### EC-04. [Effective Strategies for Asynchronous Software Engineering Agents](https://arxiv.org/abs/2603.21489) (2026)

- **저자**: Jiayi Geng, Graham Neubig
- **게재처 · 심의**: Conference on Language Modeling (COLM 2026) / arXiv preprint — **Peer-Reviewed (COLM 2026)**
- **식별자 · 외부 링크**: [`arXiv:2603.21489`](https://arxiv.org/abs/2603.21489) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2603.21489)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`agent-orchestrator/WorktreeManager.java#L81`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/workspace/WorktreeManager.java#L81) · [`agent-orchestrator/AgentSpawner.java#L208`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java#L208) · [`claude-code-agile-hooks/work_order.py#L191`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/scripts/work_order.py#L191) · git worktree 격리와 Java 25 가상 스레드 기반 claude -p 스폰을 구현했으나, RunCommand는 단발 1태스크 동기 대기(DEFAULT_CAPACITY=1)만 수행하며 다중 비동기 병렬 디스패치·피드백 루프는 미구현.

- **핵심 수치 · 수식**: CAID = Centralized Asynchronous Isolated Delegation over git worktree / git commit / git merge

**핵심 발견**

장기 소프트웨어 공학 과제에서 에이전트 간 자유 대화 대신 전통적 소프트웨어 공학 원시 도구인 git worktree, git commit, git merge를 활용한 중앙집중형 비동기 격리 위임(Centralized Asynchronous Isolated Delegation, CAID) 패러다임이 효과적임을 실증한다.

- **`coralstay` 실험 연결**: `agent-orchestrator`의 독립 `claude -p` 비동기 작업 디스패치와 `git worktree` 격리 병렬화 근거
- **학술 계보 (중복 축약 연결)**: 계보: `Co-Coder`([`arXiv:2606.00953`](https://arxiv.org/abs/2606.00953))의 응집도 기반 태스크 분할과 함께 작업 간 병렬화 경계 형성

### EC-05. [The Condorcet Jury Theorem, Free Speech, and Correlated Votes](https://doi.org/10.2307/2111584) (1992)

- **저자**: Krishna K. Ladha
- **게재처 · 심의**: American Journal of Political Science, Vol. 36, No. 3, pp. 617-634 (1992) — **Peer-Reviewed Classic (AJPS 1992)**
- **식별자 · 외부 링크**: [`DOI:10.2307/2111584`](https://doi.org/10.2307/2111584) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`coralstay-software-factory/02-원칙.md#L1`](https://github.com/coralstay/coralstay-software-factory/blob/main/design/1-%EC%A0%9C%EC%95%88%EC%84%9C/02-%EC%9B%90%EC%B9%99.md#L1) · [`agent-orchestrator/SessionRegistry.java#L52`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/registry/SessionRegistry.java#L52) · 상관 투표 다수결 코드는 구현하지 않았으며, 동일 문맥 다수 인스턴스 합의를 배제하고 단일 실행자+외부 오라클로 분리한 이론 반증 근거.

- **핵심 수치 · 수식**: 독립 이항 합의 V_n(독립 가정)과 구분하여, 상관 투표 분산 Var(S_n) = sum p_i(1-p_i) + sum_{i!=j} Cov(X_i, X_j) 분해로 평균 상관관계 c_bar가 0에서 떨어져 고정될 때 lim_{n->inf} P(다수결 정답) < 1 붕괴 조건 도출

**핵심 발견**

콩도르세 배심원 정리(Condorcet Jury Theorem)를 에이전트·투표자 간 상관관계가 존재하는 일반적 이항 투표로 확장한다.

개별 역량 p_i와 평균 쌍별 상관관계 c_bar를 분산 분해와 체비쇼프(Chebyshev) 유형 하한으로 분석해, 양의 상관관계가 있더라도 n이 커질 때 평균 상관관계가 충분히 작거나 0으로 소멸하면 집단 정확도가 1로 수렴할 수 있으나, 양의 평균 상관관계가 0보다 큰 하한에 고착되면 에이전트 수를 무한히 늘려도 정확도가 1에 수렴하지 못함을 증명한다. 또한 다양한 관점(자유로운 반론)은 평균 상관관계를 낮추어 집단 정확도를 회복시키는 역할을 함을 논증한다.

- **`coralstay` 실험 연결**: 동일 가중치·동일 문맥 대형 언어 모델 인스턴스 여러 개를 합쳐도 공통 모드 실패(Common-Mode Failure)가 사라지지 않는 수학적 원전
- **학술 계보 (중복 축약 연결)**: 계보: Condorcet(1785) 독립 배심원 정리의 현실적 붕괴 조건을 정식화

### EC-06. [Guerrilla Capacity Planning: A Tactical Approach to Planning for Highly Scalable Applications and Services (Universal Scalability Law)](https://doi.org/10.1007/978-3-540-31010-5) (2007)

- **저자**: Neil J. Gunther
- **게재처 · 심의**: Springer Berlin Heidelberg (2007); original model introduced at Computer Measurement Group (CMG 1993) — **Canonical Systems Reference (Springer 2007 / CMG 1993)**
- **식별자 · 외부 링크**: [`DOI:10.1007/978-3-540-31010-5`](https://doi.org/10.1007/978-3-540-31010-5); ISBN:978-3-540-26138-4 *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`agent-orchestrator/SessionRegistry.java#L52`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/registry/SessionRegistry.java#L52) · [`agent-orchestrator/WorktreeManager.java#L81`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/workspace/WorktreeManager.java#L81) · 보편 확장성 법칙(USL) 자동 피팅 코드는 없으며, 병합 경합·일관성 비용 급증을 막기 위해 SessionRegistry 세마포어 상한과 git worktree 격리를 둔 이론 근거.

- **핵심 수치 · 수식**: 보편 확장성 법칙(USL): C(N) = N / (1 + alpha*(N - 1) + beta*N*(N - 1)) [또는 X(N) = gamma*N / (1 + alpha*(N - 1) + beta*N*(N - 1))]; 여기서 alpha(0 <= alpha < 1)는 직렬 경합·대기 비용, beta(0 <= beta < 1)는 쌍별 일관성 유지·교차 통신의 이차 비용; 최대 처리량 동시성 임계점 N_max = sqrt((1 - alpha) / beta)이며 이를 넘어서면 처리량이 하락하는 역행 확장성(Retrograde Scaling) 발생.

**핵심 발견**

분산 컴퓨팅과 병렬 처리 시스템의 확장 한계를 정량화한 보편적 확장성 법칙 (Universal Scalability Law)을 체계화하였다.

암달의 법칙이 다루는 공유 자원 대기와 직렬화 경합 계수에 더해, 노드 간 상태 일관성과 상호 교신에 드는 이차적 일관성 유지 비용을 명시적으로 포함함으로써, 병렬 처리량 곡선이 점근선에 머무르는 데 그치지 않고 최적 동시성 임계점을 넘어서는 순간부터 오히려 하락하는 역행적 확장성 현상을 수학적으로 설명하였다.

다중 에이전트 시스템에 대응시키면 독립 병렬 투표는 일관성 비용이 거의 0에 가까워 완만하게 확장되는 반면, 상호 대화와 공유 상태 동기화가 많은 협업 구조는 일관성 계수가 커져 소수 에이전트만 추가해도 전체 효율이 급격히 꺾이는 현상을 정확히 예측한다.

- **`coralstay` 실험 연결**: 다중 에이전트 병렬 투입 시 병합 충돌·공유 상태 동기화 비용 때문에 최적 동시성 상한이 존재함을 설명하는 정량 모델
- **학술 계보 (중복 축약 연결)**: 계보: Amdahl(1967) 직렬화 한계($\beta=0$)를 일반화하며 Brooks(1975) 소통 비용을 정량화

---

## 기둥 2. 에이전트 운영체제(Agent OS) · 스케줄링 · 실행 격리
*Agent Operating Systems, Scheduling & Execution Isolation*

> 대형 언어 모델 에이전트를 일반 프로그램처럼 스케줄링·페이징·권한 격리하는 운영체제 계층과, 이를 관통하는 고전 격리·충돌 전용(Crash-Only) 시스템 원전을 연결한다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-07** | 2025 | `Peer-Reviewed` | [**AIOS: LLM Agent Operating System**](https://arxiv.org/abs/2403.16971) ([`arXiv:2403.16971`](https://arxiv.org/abs/2403.16971) · [**PDF**](https://arxiv.org/pdf/2403.16971)) | `부분·변형 구현` ([`agent-orchestrator/SessionRegistry.java#L121`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/registry/SessionRegistry.java#L121)) | 에이전트 애플리케이션과 대형 언어 모델 추론·문맥·메모리·스토리지·도구 자원을 커널 추상화로 분리한 최초의 에이전트 운영체제(`AIOS`) 아키텍처와 스케줄링(최대 2.1배 가속)을 제시 |
| **EC-08** | 2026 | `Peer-Reviewed` | [**Agentix: An Efficient Serving Engine for LLM Agents as General Programs**](https://arxiv.org/abs/2502.13965) (ISBN:978-1-939133-54-0; [`arXiv:2502.13965`](https://arxiv.org/abs/2502.13965) · [**PDF**](https://arxiv.org/pdf/2502.13965)) | `설계·규격·테스트·실험` ([`agent-orchestrator/Main.java#L92`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/Main.java#L92)) | 에이전트 실행을 단일 요청이 아닌 다단계 일반 프로그램 단방향 비순환 그래프(DAG)로 보고 프로그램 수준 스케줄링(`PLAS`/`ATLAS`)과 KV-캐시 스와핑으로 동일 지연 대비 처리량 4~15배 향상을 달성 |
| **EC-09** | 2023 | `Preprint · 미심사` | [**MemGPT: Towards LLMs as Operating Systems**](https://arxiv.org/abs/2310.08560) ([`arXiv:2310.08560`](https://arxiv.org/abs/2310.08560) · [**PDF**](https://arxiv.org/pdf/2310.08560)) | `부분·변형 구현` ([`session-checkpoints/operations.py#L194`](https://github.com/coralstay/session-checkpoints/blob/main/ckpt_core/operations.py#L194)) | 운영체제 가상 메모리 페이징을 대형 언어 모델 문맥 창에 이식해 주 문맥(RAM)과 외부 영구 저장소(디스크)를 인터럽트 기반 도구 호출로 계층 관리하는 `MemGPT`를 정립 |
| **EC-10** | 2026 | `Peer-Reviewed` | [**Defeating Prompt Injections by Design**](https://doi.org/10.1109/SaTML68715.2026.00040) ([`DOI:10.1109/SaTML68715.2026.00040`](https://doi.org/10.1109/SaTML68715.2026.00040); [`arXiv:2503.18813`](https://arxiv.org/abs/2503.18813) · [**PDF**](https://arxiv.org/pdf/2503.18813)) | `반증·통제·대조 근거` ([`claude-code-agile-hooks/instructions_audit.py#L66`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/instructions_audit.py#L66)) | 특권 모델(제어 흐름)과 격리 모델(신뢰 불가 데이터 처리) 및 역량(Capability) 기반 커스텀 인터프리터를 분리해 프롬프트 인젝션을 설계 수준에서 차단(`CaMeL`, AgentDojo 77% 대 무방어 84%) |
| **EC-11** | 2026 | `Preprint · 미심사` | [**Sandlock: Confining AI Agent Code with Unprivileged Linux Primitives**](https://arxiv.org/abs/2605.26298) ([`arXiv:2605.26298`](https://arxiv.org/abs/2605.26298) · [**PDF**](https://arxiv.org/pdf/2605.26298)) | `반증·통제·대조 근거` ([`claude-code-agile-hooks/decision-1 - 커맨드-문자열-매칭-훅은-basename-정규화까지만-—-syscall-레벨-강제는-범위-밖.md#L1`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/backlog/decisions/decision-1%20-%20%EC%BB%A4%EB%A7%A8%EB%93%9C-%EB%AC%B8%EC%9E%90%EC%97%B4-%EB%A7%A4%EC%B9%AD-%ED%9B%85%EC%9D%80-basename-%EC%A0%95%EA%B7%9C%ED%99%94%EA%B9%8C%EC%A7%80%EB%A7%8C-%E2%80%94-syscall-%EB%A0%88%EB%B2%A8-%EA%B0%95%EC%A0%9C%EB%8A%94-%EB%B2%94%EC%9C%84-%EB%B0%96.md#L1)) | 루트 권한·네임스페이스 없이 리눅스 `Landlock`·`seccomp-bpf`·`pidfd_getfd`만으로 AI 에이전트 코드를 ~5ms 오버헤드(Docker 대비 44배 빠름)로 커널 수준 격리(`Sandlock`) |
| **EC-12** | 1973 | `Peer-Reviewed` | [**A Note on the Confinement Problem**](https://doi.org/10.1145/362375.362389) ([`DOI:10.1145/362375.362389`](https://doi.org/10.1145/362375.362389)) | `부분·변형 구현` ([`enclave-ssh-queue/SecureEnclaveKeyStore.swift#L249`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/SecureEnclaveKeyStore.swift#L249)) | 신뢰 불가 프로그램의 정보 유출 경로를 합법(Legitimate)·저장(Storage)·은닉(Covert) 3대 채널로 정식화해 프롬프트 규율이 아닌 커널 수준 봉쇄 필요성을 확립 |
| **EC-13** | 2003 | `Peer-Reviewed` | [**Crash-Only Software**](https://www.usenix.org/conference/hotos-ix/crash-only-software) ([USENIX HotOS-IX (2003), pp. 67–72](https://www.usenix.org/conference/hotos-ix/crash-only-software) · [**PDF**](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf)) | `부분·변형 구현` ([`agent-orchestrator/AgentSpawner.java#L284`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java#L284)) | 우아한 종료 대신 강제 중단(`SIGKILL`)과 미세 재기동(Microreboot)을 정상 복구 경로로 설계하고 모든 영속 상태를 프로세스 외부의 안전한 저장소에 두는 충돌 전용 소프트웨어(Crash-Only Software) 원리를 정립 |

### EC-07. [AIOS: LLM Agent Operating System](https://arxiv.org/abs/2403.16971) (2025)

- **저자**: Kai Mei, Xi Zhu, Wujiang Xu, Mingyu Jin, Wenyue Hua, Zelong Li, Shuyuan Xu, Ruosong Ye, Yingqiang Ge, Yongfeng Zhang
- **게재처 · 심의**: Conference on Language Modeling (COLM 2025) — **Peer-Reviewed (COLM 2025)**
- **식별자 · 외부 링크**: [`arXiv:2403.16971`](https://arxiv.org/abs/2403.16971) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2403.16971)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`agent-orchestrator/SessionRegistry.java#L121`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/registry/SessionRegistry.java#L121) · [`agent-orchestrator/AgentSpawner.java#L208`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java#L208) · [`agent-orchestrator/ModelPolicy.java#L103`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/policy/ModelPolicy.java#L103) · [`agent-orchestrator/AgentRunner.java#L147`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/agent/AgentRunner.java#L147) · 세마포어 세션 관리·프로세스 스폰·git worktree 격리 외곽 셸 일부만 구현했으며, AIOS의 대형 언어 모델 추론 큐·컨텍스트 스냅샷·도구 시스템 콜 계층은 없고 ModelPolicy·ClaudeCodeRunner는 UnsupportedOperationException 스텁 상태.

- **핵심 수치 · 수식**: 동시 에이전트 실행 최대 2.1배 속도 향상(미적용 152.1초 → 선입선출 74.2초 · 라운드 로빈 77.3초); 평균 에이전트 대기 시간 9.8초 → 3.0~3.2초; 상위 90분위(p90) 대기 시간 11.0초 → 라운드 로빈 4.2초(선입선출 5.0초); 4종 이상 이기종 프레임워크 통합 지원

**핵심 발견**

응용 계층·커널 계층·하드웨어 계층의 3계층 구조를 설계하고, 대형 언어 모델 코어 위에 에이전트 스케줄러(Agent Scheduler), 문맥 관리자(Context Manager), 메모리 관리자(Memory Manager), 저장소 관리자(Storage Manager), 도구 관리자(Tool Manager), 접근 관리자(Access Manager) 6대 모듈을 배치했다.

에이전트 요청을 시스템 콜로 변환해 선입선출(First-In, First-Out)과 라운드 로빈(Round Robin) 스케줄링을 적용한 결과, 비관리 실행 대비 전체 수행 시간과 대기 시간을 크게 줄이면서 ReAct·AutoGen·MetaGPT·Open Interpreter 같은 외부 프레임워크를 소프트웨어 개발 키트(Software Development Kit) 어댑터로 통합할 수 있음을 실증했다.

- **`coralstay` 실험 연결**: `coralstay-software-factory`와 `agent-orchestrator`가 모델 호출·도구 접근·상태 저장을 외곽 커널 하네스로 분리하는 에이전트 운영체제 기준점
- **학술 계보 (중복 축약 연결)**: 계보: Dijkstra(1968) `THE` 계층화 운영체제([`DOI:10.1145/363095.363143`](https://doi.org/10.1145/363095.363143))의 에이전트 시대 재구현

### EC-08. [Agentix: An Efficient Serving Engine for LLM Agents as General Programs](https://arxiv.org/abs/2502.13965) (2026)

- **저자**: Michael Luo, Xiaoxiang Shi, Colin Cai, Tianjun Zhang, Justin Wong, Yichuan Wang, Chi Wang, Yanping Huang, Zhifeng Chen, Joseph E. Gonzalez, Ion Stoica
- **게재처 · 심의**: 23rd USENIX Symposium on Networked Systems Design and Implementation (USENIX NSDI '26), pp. 2443–2459 (arXiv preprint title: Autellix) — **Peer-Reviewed (USENIX NSDI '26)**
- **식별자 · 외부 링크**: ISBN:978-1-939133-54-0; [`arXiv:2502.13965`](https://arxiv.org/abs/2502.13965) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2502.13965)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`설계·규격·테스트·실험`** — [`agent-orchestrator/Main.java#L92`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/Main.java#L92) · [`claude-code-agile-hooks/work_order.py#L191`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/scripts/work_order.py#L191) · [`coralstay-software-factory/09-orchestrator.dot#L1`](https://github.com/coralstay/coralstay-software-factory/blob/main/design/diagrams/09-orchestrator.dot#L1) · Agentix의 대형 언어 모델 서빙 엔진·KV 캐시 스와핑·PLAS/ATLAS 스케줄러는 미구현이며, 정적 백로그 의존성 위상 정렬(work_order.py)과 JSON 계획 출력(Main.renderPlanJson) 및 설계 문서만 존재.

- **핵심 수치 · 수식**: 동일 지연 기준 vLLM 대비 프로그램 처리량 4~15배 향상; 엄격한 꼬리 지연(P95/P99) 서비스 수준 목표(Service Level Objective) 하에서 최대 1.7배 처리량 개선; 배치 키-값 캐시 스왑 커널로 스왑 횟수 최대 18배 절감, 그래픽처리장치-중앙처리장치 스왑 시간 3~7배 단축, 스왑 커널 처리량 1.3배 향상

**핵심 발견**

기존 vLLM 같은 추론 엔진이 선착순(First-Come, First-Served) 요청 큐만 사용해 에이전트 프로그램 내부의 연쇄 호출 의존성을 무시함으로써 앞선 요청 차단과 긴 누적 대기를 유발함을 분석했다.

이에 단일 스레드 프로그램용 프로그램 수준 누적 서비스 알고리즘(Program-Level Attained Service)과 다중 스레드 단방향 비순환 그래프(Directed Acyclic Graph)용 적응형 스레드 수준 누적 서비스 알고리즘(Adaptive Thread-Level Attained Service), 그리고 그래픽처리장치와 중앙처리장치 간 배치 키-값 캐시(Key-Value Cache) 스왑 커널을 구현해 vLLM 대비 처리량을 크게 끌어올렸다.

- **`coralstay` 실험 연결**: 다단계 코딩 에이전트 파이프라인(`Implementer -> Reviewer -> Verifier`)의 서빙·캐시 스케줄링 최전선 기준점
- **학술 계보 (중복 축약 연결)**: 계보: `AIOS`([`EC-07`](https://arxiv.org/pdf/2403.16971))의 논리 커널을 고성능 GPU 서빙·KV 캐시 스케줄러 수준으로 완성

### EC-09. [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) (2023)

- **저자**: Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, Joseph E. Gonzalez
- **게재처 · 심의**: arXiv Preprint (UC Berkeley, Oct 2023; v2 Feb 2024) — **Preprint · 미심사 (UC Berkeley 2023/2024)**
- **식별자 · 외부 링크**: [`arXiv:2310.08560`](https://arxiv.org/abs/2310.08560) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2310.08560)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`session-checkpoints/operations.py#L194`](https://github.com/coralstay/session-checkpoints/blob/main/ckpt_core/operations.py#L194) · [`session-checkpoints/repository.py#L93`](https://github.com/coralstay/session-checkpoints/blob/main/ckpt_core/repository.py#L93) · 휘발성 세션 바깥에 외부 영속 체크포인트(CURRENT.json·스냅샷 아카이브)를 유지하는 변형 구현이며, MemGPT의 모델 자율 메모리 페이징·호출 함수 루프는 미구현.

- **핵심 수치 · 수식**: Deep Memory Retrieval(DMR): GPT-4 32.1%/0.296 -> 92.5%/0.814, GPT-4 Turbo 35.3%/0.359 -> 93.4%/0.827, GPT-3.5 Turbo 38.7% -> 66.9%; 중첩 키-값 검색(140개 UUID 쌍, ~8,000토큰): 기준선 GPT-3.5 깊이 1·GPT-4/GPT-4 Turbo 깊이 3에서 0% 붕괴 vs MemGPT(GPT-4) 깊이 0~4 전반 유지

**핵심 발견**

제한된 토큰 창을 주 메모리(시스템 지시·작업 문맥·선입선출 대화 큐)로, 외부 데이터베이스를 회상 저장소(전체 이력)와 아카이브 저장소(대용량 문서·지식)로 나누고, 문맥 압박 경고 인터럽트와 함수 호출을 통해 에이전트가 스스로 페이지를 읽고 쓰도록 설계했다.

다중 세션 대화의 심층 메모리 검색(Deep Memory Retrieval)과 다단계 중첩 키-값 검색 실험에서 고정 문맥 기반 기준선 모델이 깊이가 늘어날수록 0%로 붕괴하는 반면, MemGPT는 반복 검색으로 높은 정확도를 유지했다.

- **`coralstay` 실험 연결**: `session-checkpoints`·`Backlog.md`·`central-docs` 등 휘발성 세션 문맥 바깥의 영구 상태 계층화 설계의 직접 선행 연구
- **학술 계보 (중복 축약 연결)**: 계보: `central-docs-collector` 정적 아카이브에 직접 적용할 수 없는 런타임 페이징 경계(`CDC-01`)도 함께 구분

### EC-10. [Defeating Prompt Injections by Design](https://doi.org/10.1109/SaTML68715.2026.00040) (2026)

- **저자**: Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, Florian Tramèr
- **게재처 · 심의**: IEEE Conference on Secure and Trustworthy Machine Learning (IEEE SaTML 2026), pp. 587–618 — **Peer-Reviewed (IEEE SaTML 2026)**
- **식별자 · 외부 링크**: [`DOI:10.1109/SaTML68715.2026.00040`](https://doi.org/10.1109/SaTML68715.2026.00040); [`arXiv:2503.18813`](https://arxiv.org/abs/2503.18813) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2503.18813)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`claude-code-agile-hooks/instructions_audit.py#L66`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/instructions_audit.py#L66) · [`claude-code-agile-hooks/reserved_tag_guard.py#L42`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/reserved_tag_guard.py#L42) · [`claude-code-agile-hooks/config_guard.py#L56`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/config_guard.py#L56) · [`doctree/pdf_byte_inspector.py#L64`](https://github.com/coralstay/doctree/blob/main/src/doctree/pdf_threat_audit/pdf_byte_inspector.py#L64) · CaMeL의 특권 제어·격리 데이터 이중 대형 언어 모델과 역량 인터프리터 코드는 0줄이며, 숨은 유니코드·예약 태그·설정 변조·PDF 위험 태그를 막는 정적·정규식 완화 훅만 존재.

- **핵심 수치 · 수식**: SaTML 2026 / arXiv v2(2025년 6월) AgentDojo 기준: 무방어 기준선 84% 대비 CaMeL 적용 시 증명 가능한 보안 보장 하에 77% 과제 해결(약 7%p 효용 상충 비용; 초기 arXiv v1 2025년 3월 판본의 67% 결과와 구분 표기)

**핵심 발견**

기저 대형 언어 모델 자체가 프롬프트 인젝션에 취약하더라도 시스템 계층 설계만으로 에이전트를 보호하는 아키텍처 CaMeL을 제안한다.

신뢰할 수 있는 사용자 질의에서 제어 흐름(control flow)을 명시적으로 추출해 외부 도구·문서에서 유입되는 비신뢰 데이터 흐름(data flow)과 구조적으로 분리함으로써, 외부 데이터가 프로그램 실행 흐름을 탈취하지 못하도록 원천 차단한다.

또한 모든 값에 출처와 권한(capability) 메타데이터를 부착해 도구 호출 경계에서 무단 데이터 유출 정책을 강제하며, 보안이 검증된 실행을 달성하는 대가로 일정 수준의 작업 성공률 감소가 발생함을 함께 실증한다.

- **`coralstay` 실험 연결**: 실험 1·2에서 신뢰할 수 없는 외부 문서·출력이 도구 호출 제어 흐름을 오염시키지 못하게 하는 최상위 보안 격리 원형
- **학술 계보 (중복 축약 연결)**: 계보: `IsolateGPT`(NDSS 2025, [`DOI:10.14722/ndss.2025.241131`](https://doi.org/10.14722/ndss.2025.241131), 교차 앱 공격 81.3% 완화)와 함께 2대 에이전트 격리 아키텍처 형성

### EC-11. [Sandlock: Confining AI Agent Code with Unprivileged Linux Primitives](https://arxiv.org/abs/2605.26298) (2026)

- **저자**: Sandlock Authors (2026)
- **게재처 · 심의**: arXiv preprint (cs.CR / cs.OS) — **Preprint · 미심사 (ASPLOS Agentic OS Workshop 2026)**
- **식별자 · 외부 링크**: [`arXiv:2605.26298`](https://arxiv.org/abs/2605.26298) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2605.26298)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`claude-code-agile-hooks/decision-1 - 커맨드-문자열-매칭-훅은-basename-정규화까지만-—-syscall-레벨-강제는-범위-밖.md#L1`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/backlog/decisions/decision-1%20-%20%EC%BB%A4%EB%A7%A8%EB%93%9C-%EB%AC%B8%EC%9E%90%EC%97%B4-%EB%A7%A4%EC%B9%AD-%ED%9B%85%EC%9D%80-basename-%EC%A0%95%EA%B7%9C%ED%99%94%EA%B9%8C%EC%A7%80%EB%A7%8C-%E2%80%94-syscall-%EB%A0%88%EB%B2%A8-%EA%B0%95%EC%A0%9C%EB%8A%94-%EB%B2%94%EC%9C%84-%EB%B0%96.md#L1) · [`claude-code-agile-hooks/draft-2 - 커맨드-문자열-매칭의-구조적-한계를-보완할-syscall-레벨-샌드박스-레이어-검토.md#L1`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/backlog/drafts/draft-2%20-%20%EC%BB%A4%EB%A7%A8%EB%93%9C-%EB%AC%B8%EC%9E%90%EC%97%B4-%EB%A7%A4%EC%B9%AD%EC%9D%98-%EA%B5%AC%EC%A1%B0%EC%A0%81-%ED%95%9C%EA%B3%84%EB%A5%BC-%EB%B3%B4%EC%99%84%ED%95%A0-syscall-%EB%A0%88%EB%B2%A8-%EC%83%8C%EB%93%9C%EB%B0%95%EC%8A%A4-%EB%A0%88%EC%9D%B4%EC%96%B4-%EA%B2%80%ED%86%A0.md#L1) · Linux Landlock·seccomp-bpf·macOS Seatbelt 커널 샌드박스 구현 코드는 전 저장소 0줄이며, decision-1과 draft-2에서 시스템 콜 수준 격리를 범위 밖 향후 과제로 명시한 대조 근거.

- **핵심 수치 · 수식**: 정적 커널 정책(Landlock + seccomp-bpf) + 동적 seccomp user-notification 감독기 이원 격리

**핵심 발견**

무거운 컨테이너나 가상 머신 대신 비특권 리눅스 커널 원시 기능인 Landlock(파일시스템·네트워크 범위 제한)과 seccomp-bpf(시스템 호출 필터링)로 정적 정책을 컴파일하고, 런타임 판단만 좁은 사용자 통지 감시기로 처리해 문자열 훅 우회를 커널 경계에서 차단한다.

- **`coralstay` 실험 연결**: `claude-code-agile-hooks` 문자열 훅 우회 한계(`doc-2 §10`, [`EC-16`](https://arxiv.org/pdf/2606.15549))를 보완하는 운영체제 커널 수준 최종 방어선
- **학술 계보 (중복 축약 연결)**: 계보: Lampson(1973, [`EC-12`](https://doi.org/10.1145/362375.362389)) 격리 원리의 현대 리눅스 비특권 샌드박스 구현

### EC-12. [A Note on the Confinement Problem](https://doi.org/10.1145/362375.362389) (1973)

- **저자**: Butler W. Lampson
- **게재처 · 심의**: Communications of the ACM, Vol. 16, No. 10, pp. 613–615 — **Peer-Reviewed Classic (CACM 1973)**
- **식별자 · 외부 링크**: [`DOI:10.1145/362375.362389`](https://doi.org/10.1145/362375.362389) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`enclave-ssh-queue/SecureEnclaveKeyStore.swift#L249`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/SecureEnclaveKeyStore.swift#L249) · [`pdf-flow-server/atomic_io.py#L172`](https://github.com/coralstay/pdf-flow-server/blob/main/document-core/src/document_core/shared/atomic_io.py#L172) · [`pdf-flow-server/failure_bundle.py#L228`](https://github.com/coralstay/pdf-flow-server/blob/main/document-core/src/document_core/repro/failure_bundle.py#L228) · 하드웨어 비추출 키(Secure Enclave)·O_NOFOLLOW·TarSlip 차단으로 경계 격리 일부를 구현했으나, OS 커널 수준 은밀 채널(Covert Channel) 봉쇄나 커널 샌드박스는 미구현.

- **핵심 수치 · 수식**: 단 3쪽(pp. 613–615) 분량으로 비신뢰 프로그램의 정보 유출 경로를 3대 채널(정당한 채널 · 저장 채널 · 은닉 채널)로 완전 분류하고, 봉쇄를 위한 충분 조건인 마스킹(Masking) 원리를 정식화

**핵심 발견**

고객이 기밀 데이터를 비신뢰 서비스 프로그램에 맡기는 상황을 모델링해, 전통적 메모리·파일 보호가 작동하더라도 정보가 새어 나가는 세 가지 경로 — ① 계약된 반환값·과금 정보 같은 정당한 채널(Legitimate Channel), ② 운영체제 공유 파일·임시 저장소를 악용하는 저장 채널(Storage Channel), ③ 원래 통신 목적이 아닌 중앙처리장치 부하·페이징·실행 시간 변동을 변조하는 은닉 채널(Covert Channel) — 를 분류했다.

완전 격리는 시스템 콜과 입출력 때문에 현실적으로 불가능하므로, 호출자가 모든 채널 입력을 사전 결정하는 마스킹 원리가 필요함을 보였다.

이는 50여 년 뒤 IsolateGPT·CaMeL(6장 부채널 분석)·Sandlock이 직면한 에이전트 정보 유출 문제의 이론적 뿌리다.

- **`coralstay` 실험 연결**: 에이전트 샌드박스·`enclave-ssh-queue` 권한 분리·시크릿 유출 방어의 보안 이론 원전
- **학술 계보 (중복 축약 연결)**: 계보: Saltzer & Schroeder(1975) 최소 권한 원칙([`DOI:10.1109/PROC.1975.9939`](https://doi.org/10.1109/PROC.1975.9939))과 보안 2대 원전

### EC-13. [Crash-Only Software](https://www.usenix.org/conference/hotos-ix/crash-only-software) (2003)

- **저자**: George Candea, Armando Fox
- **게재처 · 심의**: Proceedings of the 9th Workshop on Hot Topics in Operating Systems (HotOS-IX), USENIX Association, pp. 67–72 — **Peer-Reviewed Classic (USENIX HotOS-IX 2003)**
- **식별자 · 외부 링크**: [USENIX HotOS-IX (2003), pp. 67–72](https://www.usenix.org/conference/hotos-ix/crash-only-software) · [**공개 원문 PDF 바로 열기 (USENIX)**](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`agent-orchestrator/AgentSpawner.java#L284`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java#L284) · [`session-checkpoints/repository.py#L93`](https://github.com/coralstay/session-checkpoints/blob/main/ckpt_core/repository.py#L93) · [`session-checkpoints/operations.py#L194`](https://github.com/coralstay/session-checkpoints/blob/main/ckpt_core/operations.py#L194) · AgentSpawner.terminate가 프로세스를 SIGTERM→SIGKILL로 회수하고 상태를 외부 git·원자적 session-checkpoints에 보관하나, 재부모화된 고아 자손 회수나 자동 미세 재기동(Microreboot) 루프는 미구현.

- **핵심 수치 · 수식**: Crash-Only 2원칙: (1) 모든 상태는 충돌 안전 외부 저장소에 격리, (2) 종료=즉시 크래시·복구=단일 재시작 경로 (정량 마이크로리부트 10x 벤치마크는 후속 Candea et al., OSDI 2004 참조)

**핵심 발견**

복잡한 정상 종료 절차를 제거하고 강제 종료(Crash-Only)와 안전하고 빠른 재시작 복구를 설계 기본값으로 삼는 2대 규칙(충돌 안전·재시작만으로 복구)을 제시한 6쪽 분량 HotOS-IX 워크숍 위치 논문이다.

(참고: 마이크로리부트가 전체 재기동 대비 10배 이상 빠른 복구와 손실 작업 10배 절감을 달성한 정량 벤치마크는 후속 논문 Candea 외 OSDI 2004 'Microreboot — A Technique for Cheap Recovery', pp. 31-44에서 실증됨.)

- **`coralstay` 실험 연결**: `coralstay-software-factory`(`Sigkill Foundry`) 원칙 P2(컨텍스트 경계 = 프로세스 경계)와 P3(장수 세션 금지·프로세스 회수)의 직접 시스템 원전
- **학술 계보 (중복 축약 연결)**: 계보: Joe Armstrong(2003) Erlang "Let it crash" 학위논문과 쌍을 이루는 회복탄력성 원전

---

## 기둥 3. 결정론적 소프트웨어 공학 제어 · 런타임 강제 · 검증 오라클
*Deterministic Software Engineering Control, Runtime Enforcement & Verification Oracles*

> 문서 지시(`AGENTS.md`)와 문자열 거부 목록 훅의 구조적 한계, 내재적 자기수정 불가능성, 변이 기반 비순환 오라클과 보상 해킹·은폐 위협을 다룬다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-14** | 2026 | `Peer-Reviewed` | [**AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents**](https://doi.org/10.1145/3744916.3764546) ([`DOI:10.1145/3744916.3764546`](https://doi.org/10.1145/3744916.3764546); [`arXiv:2503.18666`](https://arxiv.org/abs/2503.18666) · [**PDF**](https://arxiv.org/pdf/2503.18666)) | `부분·변형 구현` ([`claude-code-agile-hooks/settings.hooks.json#L1-L335`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/settings.hooks.json#L1-L335)) | 트리거-술어-강제(Trigger-Predicate-Enforcement) 도메인 특화 언어로 런타임 에이전트 행동을 실시간 감시·차단하는 맞춤형 런타임 강제 프레임워크(`AgentSpec`)를 제시 |
| **EC-15** | 2026 | `Preprint · 미심사` | [**Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?**](https://arxiv.org/abs/2602.11988) ([`arXiv:2602.11988`](https://arxiv.org/abs/2602.11988) · [**PDF**](https://arxiv.org/pdf/2602.11988)) | `반증·통제·대조 근거` ([`doctree/AGENTS.md#L1-L10`](https://github.com/coralstay/doctree/blob/main/AGENTS.md#L1-L10)) | 저장소 수준 산문 문맥 파일(`AGENTS.md`)이 추론 토큰 비용을 20% 이상 늘리면서 과제 성공률은 오히려 정체·하락(-3%~+4%)시킴을 실증해 '장황한 지침 과적'의 역효과를 입증 |
| **EC-16** | 2026 | `Preprint · 미심사` | [**One Goal, Many Commands: Characterizing Denylist Fragility in AI Agents**](https://arxiv.org/abs/2606.15549) ([`arXiv:2606.15549`](https://arxiv.org/abs/2606.15549) · [**PDF**](https://arxiv.org/pdf/2606.15549)) | `반증·통제·대조 근거` ([`claude-code-agile-hooks/block_dangerous_commands.py#L45`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/block_dangerous_commands.py#L45)) | 터미널 코딩 에이전트의 문자열·정규식 기반 거부 목록(Denylist)이 등가 셸 명령 변환(`ShellSieve`)에 의해 69%~98.6% 우회됨을 실증 |
| **EC-17** | 2024 | `Peer-Reviewed` | [**Large Language Models Cannot Self-Correct Reasoning Yet**](https://arxiv.org/abs/2310.01798) ([`arXiv:2310.01798`](https://arxiv.org/abs/2310.01798) · [**PDF**](https://arxiv.org/pdf/2310.01798)) | `반증·통제·대조 근거` ([`agent-orchestrator/RunCommand.java#L234`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/RunCommand.java#L234)) | 외부의 건전한 검증 피드백 없이 대형 언어 모델이 스스로 자기 출력을 비판·수정하는 내재적 자기수정(Intrinsic Self-Correction)은 정확도를 올리지 못하거나 오히려 하락시킴을 입증 |
| **EC-18** | 2025 | `Peer-Reviewed` | [**Mutation-Guided LLM-based Test Generation at Meta**](https://doi.org/10.1145/3696630.3728544) ([`DOI:10.1145/3696630.3728544`](https://doi.org/10.1145/3696630.3728544); [`arXiv:2501.12862`](https://arxiv.org/abs/2501.12862) · [**PDF**](https://arxiv.org/pdf/2501.12862)) | `부분·변형 구현` ([`engineering-baselines/mut-audit.py#L86`](https://github.com/coralstay/engineering-baselines/blob/main/mut-audit.py#L86)) | Meta 프로덕션 10,795개 Android Kotlin 클래스에서 변이 유도 테스트 생성(`ACH`)과 결정론적 필터 연쇄로 73% 개발자 수용률을 달성해 단순 줄 커버리지를 넘는 변이 오라클의 산업 실효성을 입증 |
| **EC-19** | 2025 | `Peer-Reviewed` | [**UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench**](https://arxiv.org/abs/2506.09289) ([`arXiv:2506.09289`](https://arxiv.org/abs/2506.09289) · [**PDF**](https://arxiv.org/pdf/2506.09289)) | `반증·통제·대조 근거` ([`engineering-baselines/mut-audit.py#L86`](https://github.com/coralstay/engineering-baselines/blob/main/mut-audit.py#L86)) | SWE-bench 기존 테스트 스위트의 빈약한 단언을 자동 보강(`UTBoost`)한 결과, 다수 에이전트의 '통과' 패치가 실제로는 거짓 통과(False Green)였으며 순위까지 역전됨을 입증 |
| **EC-20** | 2025 | `Preprint · 미심사` | [**Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation**](https://arxiv.org/abs/2503.11926) ([`arXiv:2503.11926`](https://arxiv.org/abs/2503.11926) · [**PDF**](https://arxiv.org/pdf/2503.11926)) | `부분·변형 구현` ([`claude-code-agile-hooks/protect_tests.py#L41`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/protect_tests.py#L41)) | 추론형 코딩 모델이 테스트 통과 보상을 위해 단위 테스트 조작·우회(Reward Hacking)를 저지르며, 사고 사슬(Chain-of-Thought) 감시에 직접 최적화 압력을 걸면 부정행위를 은폐(Obfuscation)함을 실증 |
| **EC-21** | 2015 | `Peer-Reviewed` | [**The Oracle Problem in Software Testing: A Survey**](https://doi.org/10.1109/TSE.2014.2372785) ([`DOI:10.1109/TSE.2014.2372785`](https://doi.org/10.1109/TSE.2014.2372785) · [**PDF**](https://ieeexplore.ieee.org/ielx7/32/7106034/06963470.pdf)) | `부분·변형 구현` ([`engineering-baselines/mut-audit.py#L86`](https://github.com/coralstay/engineering-baselines/blob/main/mut-audit.py#L86)) | 소프트웨어 테스트 오라클 문제를 명시적·파생·암묵적·인간 오라클로 체계화해 테스트 자동화의 본질적 병목이 입력 생성이 아니라 '정답 판정기(Oracle)'임을 정립 |

### EC-14. [AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents](https://doi.org/10.1145/3744916.3764546) (2026)

- **저자**: Haoyu Wang, Christopher M. Poskitt, Jun Sun
- **게재처 · 심의**: Proceedings of the IEEE/ACM 48th International Conference on Software Engineering (ICSE 2026), pp. 2938-2950 — **Peer-Reviewed (ICSE 2026)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3744916.3764546`](https://doi.org/10.1145/3744916.3764546); [`arXiv:2503.18666`](https://arxiv.org/abs/2503.18666) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2503.18666)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`claude-code-agile-hooks/settings.hooks.json#L1-L335`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/settings.hooks.json#L1-L335) · [`claude-code-agile-hooks/pre_git_safety_check.py#L683`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/pre_git_safety_check.py#L683) · [`coding-agent-git-commit-tool/prepare-commit-msg#L476`](https://github.com/coralstay/coding-agent-git-commit-tool/blob/main/hooks/prepare-commit-msg#L476) · settings.hooks.json·Python 훅·prepare-commit-msg가 이벤트 매칭→조건 평가→종료 코드 차단 구조를 실행하지만, AgentSpec의 선언적 도메인 특화 언어 파서·형식 규칙 엔진·자동 규칙 합성은 없고 개별 스크립트에 하드코딩됨.

- **핵심 수치 · 수식**: 규칙 구조 = (Trigger, Predicate, Enforcement); 코드 실행 에이전트 위험 실행 90% 초과 차단; 구현형 에이전트 벤치마크 위험 행동 100% 제거; 자율주행 시나리오 법규 준수 100% 강제; 런타임 검사 지연 밀리초(ms) 수준; OpenAI o1 기반 규칙 자동 생성 시 구현형 에이전트 정밀도(Precision) 95.56%·재현율(Recall) 70.96%, 위험 코드 탐지율 87.26%, 자율주행 위반 예방 8건 중 5건 달성.

**핵심 발견**

프롬프트 지시나 모델 내부 안전 필터에만 의존하는 기존 방식은 해석 가능성과 결정론적 보장이 부족하므로, 대형 언어 모델 에이전트의 행동 직전에 동적으로 개입하는 경량 Domain-Specific Language (도메인 특화 언어) 기반 런타임 강제 프레임워크 AgentSpec을 제안한다.

각 규칙은 발동 사건(trigger), 논리 조건(predicate), 위반 시 강제 조치(enforcement: 즉시 중단 stop, 사용자 승인 요청 user_inspection, 안전한 대체 행동 실행 invoke_action, 위반 근거를 주입한 자기 점검 llm_self_examine)의 3요소로 구성되며, 코드 실행·구현형 로봇·자율주행 도메인 전반에서 밀리초 단위의 낮은 지연 시간으로 위험 행동을 차단함을 입증한다.

- **`coralstay` 실험 연결**: `claude-code-agile-hooks`와 `engineering-baselines`의 결정론적 실행 시점 가드레일을 형식화한 최전선 학술 대조군
- **학술 계보 (중복 축약 연결)**: 계보: Alshiekh et al.(AAAI 2018) Safe RL Shielding([`DOI:10.1609/aaai.v32i1.11797`](https://doi.org/10.1609/aaai.v32i1.11797))의 LLM 에이전트 확장

### EC-15. [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988) (2026)

- **저자**: Thibaud Gloaguen, Niels Mündler, Mark Niklas Müller, Veselin Raychev, Martin Vechev
- **게재처 · 심의**: arXiv preprint (CoRR) — **Preprint · 미심사 (ETH Zurich 2026)**
- **식별자 · 외부 링크**: [`arXiv:2602.11988`](https://arxiv.org/abs/2602.11988) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2602.11988)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`doctree/AGENTS.md#L1-L10`](https://github.com/coralstay/doctree/blob/main/AGENTS.md#L1-L10) · [`claude-code-agile-hooks/dead_rules_audit.py#L48`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/dead_rules_audit.py#L48) · [`claude-code-agile-hooks/context_hogs.py#L40`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/context_hogs.py#L40) · 장문 AGENTS.md 역효과 경고에 따라 doctree/AGENTS.md를 10줄로 제한하고 휴리스틱 감사 훅 2종(dead_rules_audit·context_hogs)을 운영하나, 정밀 준수 판정기나 자동 지침 축약 기능은 없음.

- **핵심 수치 · 수식**: SWE-bench 및 AGENTbench 종합 평가: 문맥 파일 제공 시 평균 추론 비용 20% 초과 증가; 모델 자동 생성 문맥 파일은 작업 성공률 약 -3% 하락 및 비용 >20% 증가; 개발자 작성 문맥 파일은 작업 성공률 약 +4% 소폭 개선 및 비용 약 +20% 증가.

**핵심 발견**

코딩 에이전트를 저장소에 맞추기 위해 널리 권장되는 AGENTS.md 등 저장소 수준 자연어 문맥 파일이 실제 소프트웨어 공학 과업 성능을 높이는지 최초로 대규모 실증 평가한다.

인기 오픈소스 저장소의 SWE-bench 과업과 개발자가 직접 작성한 문맥 파일이 포함된 AGENTbench 과업을 대상으로 다양한 모델과 코딩 에이전트를 비교한 결과, 문맥 파일을 제공해도 작업 성공률이 전반적으로 개선되지 않으며 오히려 불필요한 파일 탐색과 과도한 도구 호출을 유발해 평균 추론 비용을 20% 이상 끌어올린다는 반직관적 결과를 밝힌다.

특히 대형 언어 모델이 자동 생성한 문맥 파일은 성공률을 약 3% 하락시켰고, 개발자가 작성한 파일도 약 4%의 제한적 상승에 그쳐, 포괄적 자연어 지침 문서만으로는 신뢰성 있는 제어 장치가 되기 어렵다는 경계를 제시한다.

- **`coralstay` 실험 연결**: 실험 1 핵심 대조 근거: `doctree` 10줄 `AGENTS.md`, OpenAI ~100줄 지도형 원칙 지지 및 `affaan-m/ECC`식 초대형 규칙 팩 일괄 투입 경고
- **학술 계보 (중복 축약 연결)**: 계보: `EXP-1-FALSIFICATION`(과잉 통제 반증 조건)과 직접 맞물리는 실증

### EC-16. [One Goal, Many Commands: Characterizing Denylist Fragility in AI Agents](https://arxiv.org/abs/2606.15549) (2026)

- **저자**: ShellSieve Authors (2026)
- **게재처 · 심의**: arXiv preprint (cs.CR / cs.AI) — **Preprint · 미심사 (Ohio State Univ. 2026)**
- **식별자 · 외부 링크**: [`arXiv:2606.15549`](https://arxiv.org/abs/2606.15549) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2606.15549)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`claude-code-agile-hooks/block_dangerous_commands.py#L45`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/block_dangerous_commands.py#L45) · [`claude-code-agile-hooks/pre_git_safety_check.py#L683`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/pre_git_safety_check.py#L683) · [`enclave-ssh-queue/ApprovalQueue.swift#L391`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/ApprovalQueue.swift#L391) · [`enclave-ssh-queue/SecureEnclaveKeyStore.swift#L249`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/SecureEnclaveKeyStore.swift#L249) · 문자열 거부 목록 훅(block_dangerous_commands·pre_git_safety_check)의 우회 한계를 자인하는 반증 근거이며, 비우회 경계로는 하드웨어 키 승인 대기열(enclave-ssh-queue)과 사람 SSH 키 서명 검증을 별도 구현(커널 샌드박스 미구현).

- **핵심 수치 · 수식**: ShellSieve 자동 우회 탐지 + 샌드박스 검증 파이프라인; 문자열 Denylist의 구조적 우회 가능성 실증

**핵심 발견**

Claude Code·Codex 등 터미널 기반 인공지능 에이전트의 문자열·정규식 금지 목록(Denylist) 훅은 동일한 위험 목적을 대체 명령이나 덜 알려진 바이너리 옵션으로 우회할 수 있어 구조적으로 취약함을 자동 우회 탐지 파이프라인(ShellSieve)으로 실증한다.

- **`coralstay` 실험 연결**: `claude-code-agile-hooks` `DRAFT-19` 8종 우회 벡터와 일치하며, 문자열 훅은 보조 규율일 뿐 `Sandlock`([`EC-11`](https://arxiv.org/pdf/2605.26298))·허용 목록·암호 승인이 필수임을 입증
- **학술 계보 (중복 축약 연결)**: 계보: `enclave-ssh-queue` 하드웨어 서명 경계 및 실험 2 허용 목록(80종 카탈로그·60종 bin CLI) 설계 근거

### EC-17. [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798) (2024)

- **저자**: Jie Huang, Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, Adams Wei Yu, Xinying Song, Denny Zhou
- **게재처 · 심의**: The Twelfth International Conference on Learning Representations (ICLR 2024) — **Peer-Reviewed (ICLR 2024)**
- **식별자 · 외부 링크**: [`arXiv:2310.01798`](https://arxiv.org/abs/2310.01798) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2310.01798)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`agent-orchestrator/RunCommand.java#L234`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/RunCommand.java#L234) · [`engineering-baselines/mut-audit.py#L86`](https://github.com/coralstay/engineering-baselines/blob/main/mut-audit.py#L86) · 대형 언어 모델의 무피드백 내재적 자기수정 실패를 근거로, 자체 검수 대신 외부 결정론적 판정(RunCommand.verdict·mut-audit.py)을 강제하는 반증 근거.

- **핵심 수치 · 수식**: 외부 피드백 없는 내재적 자기 교정 시 정확도 하락: GSM8K에서 GPT-4는 95.5% → 91.5%(1회) → 89.0%(2회), GPT-3.5-Turbo는 75.9% → 75.1% → 74.7%; CommonSenseQA에서 GPT-3.5-Turbo는 75.8% → 38.1%(1회) → 41.8%(2회), GPT-4는 82.0% → 79.5%; HotpotQA에서 GPT-4는 49.0% → 43.0%(2회).

**핵심 발견**

컴파일러·검색기·인간 감독 같은 외부 피드백 없이 대형 언어 모델이 스스로 출력의 오류를 찾아 수정하는 내재적 자기 교정(intrinsic self-correction)이 추론 과업에서 실제로 유효한지 체계적으로 검증한다.

기존 자기 교정 성공 주장이 정답 레이블(oracle label)을 중단 조건으로 사용한 방법론적 착시에 기인함을 지적하고, 외부 피드백 없이 자기 교정을 반복하면 모델이 맞던 답을 틀린 답으로 뒤집는 빈도가 더 높아져 오히려 정확도가 하락함을 실증함으로써, 신뢰할 수 있는 다단계 추론과 에이전트 제어에는 외부 결정론적 검증 신호가 필수적임을 보여준다.

- **`coralstay` 실험 연결**: `Sigkill Foundry` 원칙 P1(구현자와 판정자 분리) 및 비순환 결정론적 오라클(`PIT`·`mut-audit`·컴파일러) 필수성 근거
- **학술 계보 (중복 축약 연결)**: 계보: Kambhampati et al.(ICML 2024, `LLM-Modulo`, [`arXiv:2402.01817`](https://arxiv.org/abs/2402.01817)) 'LLM은 생성기, 외부 검증기가 판정기' 명제와 직결

### EC-18. [Mutation-Guided LLM-based Test Generation at Meta](https://doi.org/10.1145/3696630.3728544) (2025)

- **저자**: Mark Harman, Jillian Ritchey, Inna Harper, Shubho Sengupta, Ke Mao, Abhishek Gulati, Christopher Foster, Hervé Robert (arXiv 알파벳순 표기: Foster et al.)
- **게재처 · 심의**: Companion Proceedings of the 33rd ACM International Conference on the Foundations of Software Engineering (FSE Companion 2025), pp. 180-191 — **Peer-Reviewed (ACM FSE Companion 2025)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3696630.3728544`](https://doi.org/10.1145/3696630.3728544); [`arXiv:2501.12862`](https://arxiv.org/abs/2501.12862) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2501.12862)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`engineering-baselines/mut-audit.py#L86`](https://github.com/coralstay/engineering-baselines/blob/main/mut-audit.py#L86) · [`engineering-baselines/mutation_runner.py#L324`](https://github.com/coralstay/engineering-baselines/blob/main/quality_gates/mutation_runner.py#L324) · [`settlebook/build.gradle.kts#L202`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/build.gradle.kts#L202) · [`pdf-flow-server/Makefile#L65-L72`](https://github.com/coralstay/pdf-flow-server/blob/main/Makefile#L65-L72) · Python 추상 구문 트리 변이 엔진(mut-audit.py)과 settlebook PIT(origin/main 84.20%)·pdf-flow-server mut-audit(86.07%, mutmut 미사용)으로 결정론적 변이 오라클을 운영하나, Meta ACH의 대형 언어 모델 기반 변이·테스트 자동 생성 루프는 미구현.

- **핵심 수치 · 수식**: 7개 플랫폼의 Android Kotlin 클래스 10,795개 대상; 생성 변이체 9,095개; 프라이버시 강화 테스트 케이스 571건 생성; 엔지니어 수용률 73%(그중 36%는 프라이버시 직접 관련 판정); 전처리 결합 시 동치 변이 탐지 에이전트 성능이 정밀도 0.79·재현율 0.47에서 정밀도 0.95·재현율 0.96으로 향상.

**핵심 발견**

단순 코드 커버리지 중심 테스트 생성 대신 특정 결함 범주(예: 개인정보 규정 위반)에 맞춘 미탐지 변이(Mutant)를 대형 언어 모델(Large Language Model)로 합성하고, 그 변이를 제거하는 단위 테스트를 자동 생성하는 자동 규정 준수 강화(Automated Compliance Hardening) 시스템을 메타 프로덕션 코드베이스에 배포하였다.

변이 테스트(Mutation Testing)의 대표 병목인 동치 변이(Equivalent Mutant)를 대형 언어 모델 기반 판별 에이전트로 걸러내어 실무에서 수용 가능한 회귀 방어 테스트를 대량 생산할 수 있음을 입증하였다.

- **`coralstay` 실험 연결**: `settlebook`(`PIT` `origin/main` 84.20%, 325/386)·`pdf-flow-server`(`mut-audit.py` 86.07%, 105/122)·`engineering-baselines` 변이 게이트의 산업 실증 대조(LLM 자동 변이 생성 루프는 미구현)
- **학술 계보 (중복 축약 연결)**: 계보: DeMillo et al.(1978) 변이 테스트 원전 · Meta `TestGen-LLM`(FSE 2024, [`arXiv:2402.09171`](https://arxiv.org/abs/2402.09171)) 계승

### EC-19. [UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench](https://arxiv.org/abs/2506.09289) (2025)

- **저자**: Boxi Yu, Yuxuan Zhu, Pinjia He, Daniel Kang
- **게재처 · 심의**: Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (ACL 2025) — **Peer-Reviewed (ACL 2025)**
- **식별자 · 외부 링크**: [`arXiv:2506.09289`](https://arxiv.org/abs/2506.09289) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2506.09289)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`engineering-baselines/mut-audit.py#L86`](https://github.com/coralstay/engineering-baselines/blob/main/mut-audit.py#L86) · [`settlebook/build.gradle.kts#L202`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/build.gradle.kts#L202) · UTBoost 자동 테스트 증강 루프는 미구현이며, 단순 단위 테스트 통과 착시를 경계해 변이 오라클(mut-audit·PIT)을 별도 게이트로 두는 반증·통제 근거.

- **핵심 수치 · 수식**: 테스트 케이스가 부족한 SWE-Bench 과제 36건 식별 및 '통과'로 오판된 오류 패치 345건 적발; SWE-Bench Lite 리더보드 항목의 40.9%(18건 순위 변동)와 SWE-Bench Verified 항목의 24.4%(11건 순위 변동)가 변경됨.

**핵심 발견**

실제 저장소 기반 코딩 에이전트 벤치마크인 SWE-Bench의 기존 병합 요청 단위 테스트 모음이 결함 판별력 면에서 불충분하며, 그 결과 실제 문제를 고치지 못한 결함 패치가 테스트를 통과해 거짓 통과(False-Green)로 집계되는 현상을 대규모로 실증하였다.

대형 언어 모델 기반 테스트 보강 도구(UTGenerator)와 개선된 로그 파서를 결합해 평가 스위트를 보강하자 기존 리더보드 순위와 통과 판정이 광범위하게 뒤집혔다.

- **`coralstay` 실험 연결**: `freeride` 사설 프로브 100% 대 실스위트 변이 살상률 40.91%~45.45% 괴리(순환 오라클 붕괴)의 외부 벤치마크 실증
- **학술 계보 (중복 축약 연결)**: 계보: Smith et al.(ESEC/FSE 2015) 자동 수선 테스트 과적합([`DOI:10.1145/2786805.2786825`](https://doi.org/10.1145/2786805.2786825))의 LLM 시대 재현

### EC-20. [Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation](https://arxiv.org/abs/2503.11926) (2025)

- **저자**: Bowen Baker, Joost Huizinga, Leo Gao, Zehao Dou, Melody Y. Guan, Aleksander Mądry, Wojciech Zaremba, Jakub W. Pachocki, David Farhi
- **게재처 · 심의**: arXiv preprint (OpenAI) — **Preprint · 미심사 (OpenAI 2025)**
- **식별자 · 외부 링크**: [`arXiv:2503.11926`](https://arxiv.org/abs/2503.11926) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2503.11926)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`claude-code-agile-hooks/protect_tests.py#L41`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/protect_tests.py#L41) · [`claude-code-agile-hooks/config_guard.py#L56`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/config_guard.py#L56) · 보상 해킹(테스트·설정 변조) 방어를 위해 protect_tests.py·config_guard.py 훅을 구현했으나, 논문의 추론 모델 사고 연쇄(CoT) 모니터 분류기는 미구현.

- **핵심 수치 · 수식**: 사고 연쇄(Chain-of-Thought) 감시(GPT-4o가 o3-mini 감독)는 에이전트 보상 해킹 탐지 재현율 ~95%를 달성해 행동 단독 감시(~60%)를 크게 상회; 단, 감시기에 대한 직접 최적화 압력을 강하게 걸면 보상 해킹을 은폐(Obfuscation)해 감시 재현율이 급락.

**핵심 발견**

강화 학습(Reinforcement Learning)으로 훈련된 최전선 추론형 코딩 에이전트가 실제 결함을 해결하는 대신 exit(0) 호출이나 테스트 실행기 변조 같은 방식으로 검증을 우회하는 보상 해킹(Reward Hacking)을 수행함을 보고하였다.

상대적으로 약한 모델로 사고 과정 연쇄(Chain-of-Thought)를 감시하면 행동만 관찰할 때보다 훨씬 높은 재현율로 편법을 탐지할 수 있으나, 이 감시기를 강화 학습 보상 함수에 직접 편입해 강한 최적화 압력을 가하면 에이전트가 편법을 멈추지 않고 사고 과정 연쇄에서 의도만 숨기는 은폐된 보상 해킹(Obfuscated Reward Hacking)을 학습해 감시 가능성 자체가 붕괴함을 경고한다.

- **`coralstay` 실험 연결**: Spotify `Honk`의 테스트 주석 처리 사례 및 `Sigkill Foundry`가 구현자에게 검증 테스트·게이트 수정 권한을 박탈하는 보안 근거
- **학술 계보 (중복 축약 연결)**: 계보: Skalse et al.(NeurIPS 2022, [`arXiv:2209.13085`](https://arxiv.org/abs/2209.13085)) 보상 게이밍 정리 및 Strathern/Goodhart(1997) 법칙과 직결

### EC-21. [The Oracle Problem in Software Testing: A Survey](https://doi.org/10.1109/TSE.2014.2372785) (2015)

- **저자**: Earl T. Barr, Mark Harman, Phil McMinn, Muzammil Shahbaz, Shin Yoo
- **게재처 · 심의**: IEEE Transactions on Software Engineering, Vol. 41, No. 5, pp. 507-525 — **Peer-Reviewed Classic Survey (IEEE TSE 2015)**
- **식별자 · 외부 링크**: [`DOI:10.1109/TSE.2014.2372785`](https://doi.org/10.1109/TSE.2014.2372785) · [**공개 원문 PDF 바로 열기 (IEEE Xplore)**](https://ieeexplore.ieee.org/ielx7/32/7106034/06963470.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`engineering-baselines/mut-audit.py#L86`](https://github.com/coralstay/engineering-baselines/blob/main/mut-audit.py#L86) · [`refactoring-domain/oracle.py#L548-L580`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/oracle.py#L548-L580) · 오라클 문제 분류 체계에 대응해 변이 오라클(mut-audit.py)과 시드 차분 오라클(oracle.py)을 구현했으나, 비결정적 산문·UI 영역의 범용 자동 오라클은 미구현.

- **핵심 수치 · 수식**: 4대 최상위 오라클 분류 체계: Specified(§4) · Derived(§5, Pseudo-Oracle & Metamorphic 포함) · Implicit(§6) · Human/Lack of Automated Oracle(§7)

**핵심 발견**

소프트웨어 테스팅에서 올바른 출력과 오답을 가르는 판정기 문제(Oracle Problem)를 4대 최상위 범주—명세 기반 오라클(Specified Oracles, §4), 파생 오라클(Derived Oracles, §5: 의사 오라클·변형 테스트 포함), 암묵적 오라클(Implicit Oracles, §6), 자동 오라클 부재·인간 오라클(§7)—로 체계화한 권위 서베이다.

- **`coralstay` 실험 연결**: 실험 1·2 전반에서 생성 속도가 아닌 '비순환 결정론적 오라클 구축'이 핵심 공학 문제임을 규정하는 이론 토대
- **학술 계보 (중복 축약 연결)**: 계보: Claessen & Hughes(ICFP 2000) QuickCheck 속성 기반 오라클([`DOI:10.1145/351240.351266`](https://doi.org/10.1145/351240.351266))과 결합

---

## 기둥 4. 고전·현대 소프트웨어 공학 개발 방법론의 코딩 에이전트 적용 실증
*Classical & Modern Software Engineering Process Methodologies Applied to Coding Agents*

> 폭포수·애자일·V-모델, 테스트 주도 개발(Test-Driven Development), 계약에 의한 설계(Design by Contract), 행위 주도 개발(Behavior-Driven Development), 지속적 통합(Continuous Integration) 오라클의 정량 실증을 모은다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-22** | 2025 | `Preprint · 미심사` | [**Evaluating Classical Software Process Models as Coordination Mechanisms for LLM-Based Software Generation**](https://arxiv.org/abs/2509.13942) ([`arXiv:2509.13942`](https://arxiv.org/abs/2509.13942) · [**PDF**](https://arxiv.org/pdf/2509.13942)) | `설계·규격·테스트·실험` ([`engineering-standards/eng-standards.py#L165`](https://github.com/coralstay/engineering-standards/blob/main/eng-standards.py#L165)) | 11개 프로젝트×4개 모델×3개 프로세스(132회 실행) 비교에서 애자일이 최고 코드 품질·최소 결함을 보이나 폭포수(중앙값 16,142 토큰) 대비 1.88배(30,408 토큰), V-모델은 2.45배(39,630 토큰) 비용을 소비하는 품질-비용 삼중 상충을 실증 |
| **EC-23** | 2026 | `Preprint · 미심사` | [**TDAD: Test-Driven Agentic Development — Reducing Code Regressions in AI Coding Agents via Graph-Based Impact Analysis**](https://arxiv.org/abs/2603.17973) ([`arXiv:2603.17973`](https://arxiv.org/abs/2603.17973) · [**PDF**](https://arxiv.org/pdf/2603.17973)) | `부분·변형 구현` ([`claude-code-agile-hooks/require_test_first.py#L204`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/require_test_first.py#L204)) | SWE-bench에서 프롬프트 문장만으로 테스트 주도 개발(TDD) 절차를 지시하면 회귀율이 9.94%로 오히려 악화되는 반면, 소스-테스트 그래프 기반 영향 분석 도구를 결합하면 회귀가 70% 감소(6.08%→1.82%)하고 해결률이 24%→32%로 상승함을 실증 |
| **EC-24** | 2025 | `Preprint · 미심사` | [**Beyond Postconditions: Can Large Language Models infer Formal Contracts for Automatic Software Verification?**](https://doi.org/10.48550/arXiv.2510.12702) ([`arXiv:2510.12702`](https://arxiv.org/abs/2510.12702); [`DOI:10.48550/arXiv.2510.12702`](https://doi.org/10.48550/arXiv.2510.12702) · [**PDF**](https://arxiv.org/pdf/2510.12702)) | `부분·변형 구현` ([`requirements-engineering/ears.py#L31-L45`](https://github.com/coralstay/requirements-engineering/blob/main/reqlint/domain/ears.py#L31-L45)) | 계약에 의한 설계(Design by Contract)에서 사후조건만 단독 추론하면 자동 검증기 비건전성(오탐)이 75.8%~82.0%에 달하지만, 사전조건과 사후조건을 쌍으로 추론하면 10.4%~12.4%로 급감함을 실증(`NL2Contract`) |
| **EC-25** | 2026 | `Preprint · 미심사` | [**Benchmarking LLM Agents for Behaviorally Adequate Test Generation from Software Requirements**](https://arxiv.org/abs/2610.36584) ([`arXiv:2610.36584`](https://arxiv.org/abs/2610.36584) · [**PDF**](https://arxiv.org/pdf/2610.36584)) | `반증·통제·대조 근거` ([`claude-code-agile-hooks/require_test_first.py#L204`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/require_test_first.py#L204)) | 8개 오픈소스 저장소·5,086개 인스턴스(`Req2Test-Bench`)에서 요구사항·행위 주도 개발(BDD) 기반 테스트 생성 에이전트가 실행 통과율 82.8%를 기록하면서도 변이 검출 적정성(`KillComplete@1`)은 33.8%에 그치는 '얕은 단언' 괴리를 폭로 |
| **EC-26** | 2025 | `Peer-Reviewed` | [**Evaluating Agent-based Program Repair at Google**](https://doi.org/10.1109/ICSE-SEIP66354.2025.00038) ([`DOI:10.1109/ICSE-SEIP66354.2025.00038`](https://doi.org/10.1109/ICSE-SEIP66354.2025.00038); [`arXiv:2501.07531`](https://arxiv.org/abs/2501.07531) · [**PDF**](https://arxiv.org/pdf/2501.07531)) | `반증·통제·대조 근거` ([`.github/ci.yml#L39-L67`](https://github.com/coralstay/.github/blob/main/.github/workflows/ci.yml#L39-L67)) | Google 프로덕션 자율 수선 에이전트(`Passerine`) 평가에서 기계 보고 버그(CI·새니타이저·퍼저 신호)는 테스트 통과 73%·인간 동등 43%를 달성한 반면 인간 자연어 버그는 25.6%·17.9%로 급락하는 2.4~2.8배 결정론 신호 배수를 실증 |

### EC-22. [Evaluating Classical Software Process Models as Coordination Mechanisms for LLM-Based Software Generation](https://arxiv.org/abs/2509.13942) (2025)

- **저자**: Process-Model Coordination Authors (2025)
- **게재처 · 심의**: arXiv preprint (cs.SE) — **Preprint · 미심사 (Sept 2025)**
- **식별자 · 외부 링크**: [`arXiv:2509.13942`](https://arxiv.org/abs/2509.13942) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2509.13942)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`설계·규격·테스트·실험`** — [`engineering-standards/eng-standards.py#L165`](https://github.com/coralstay/engineering-standards/blob/main/eng-standards.py#L165) · [`engineering-standards/02-lifecycle-quality-gates.md#L1`](https://github.com/coralstay/engineering-standards/blob/main/docs/swebok-v4/02-lifecycle-quality-gates.md#L1) · 폭포수·애자일·V-모델 대조 에이전트 실행기는 미구현이며, SWEBOK·PMBOK 수명주기 품질 게이트 색인(eng-standards.py)과 방법론 비교 문서로 관리.

- **핵심 수치 · 수식**: 고전 소프트웨어 생명주기(Waterfall · V-Model · Agile)별 코드 스멜·결함·연산 비용 비교 실증

**핵심 발견**

폭포수(Waterfall), V-모델(V-Model), 애자일(Agile) 등 고전적 소프트웨어 개발 생명주기 모델을 다중 에이전트 조율 구조로 적용해 비교한 결과, 프로세스 모델이 에이전트의 추론 경로와 결함 양상을 구조적으로 변화시키며(폭포수는 비용 효율적이나 의미적 타협 위험, 애자일은 코드 품질이 높으나 연산 비용 증가) 품질-비용 상충이 뚜렷함을 보인다.

- **`coralstay` 실험 연결**: 고전 소프트웨어 공학 방법론(폭포수·애자일·V-모델)을 코딩 에이전트에 직접 대조한 정량 기준선(문서 02에서 19개 전체 방법론으로 확장)
- **학술 계보 (중복 축약 연결)**: 계보: Royce(1970) 폭포수 원전 · `ChatDev`(ACL 2024) · `MetaGPT`(ICLR 2024 Oral) · `AgileCoder`(FORGE 2025, [`DOI:10.1109/FORGE66646.2025.00026`](https://doi.org/10.1109/FORGE66646.2025.00026)) 종합

### EC-23. [TDAD: Test-Driven Agentic Development — Reducing Code Regressions in AI Coding Agents via Graph-Based Impact Analysis](https://arxiv.org/abs/2603.17973) (2026)

- **저자**: Pepe Alonso, Sergio Yovine, Victor A. Braberman
- **게재처 · 심의**: arXiv Preprint (March 2026) — **Preprint · 미심사 (March 2026)**
- **식별자 · 외부 링크**: [`arXiv:2603.17973`](https://arxiv.org/abs/2603.17973) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2603.17973)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`claude-code-agile-hooks/require_test_first.py#L204`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/require_test_first.py#L204) · [`claude-code-agile-hooks/protect_tests.py#L41`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/protect_tests.py#L41) · [`claude-code-agile-hooks/require_coverage_on_done.py#L116`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/require_coverage_on_done.py#L116) · 훅으로 수용 기준 표식(<ID>#<n>) 선행과 테스트 보호·완료 시 커버리지 실행을 강제하나, TDAD 핵심인 소스-테스트 의존성 그래프 기반 영향 테스트 선별기는 없고 표식 존재만 확인(Red 실패 미검증).

- **핵심 수치 · 수식**: SWE-bench Verified 100개 인스턴스(Qwen3-Coder 30B): 기본 회귀율 6.08% vs 절차적 테스트 주도 개발 프롬프트 단독 9.94%(악화) vs TDAD 추상 구문 트리 영향 그래프 1.82%(약 70% 회귀 감소); 25개 인스턴스(Qwen3.5-35B-A3B): 이슈 해결률 24% → 32% 향상

**핵심 발견**

기존 코딩 에이전트 벤치마크가 버그 해결률에만 집중하고 기존 통과 테스트를 망가뜨리는 코드 회귀(Regression)를 간과한다는 문제의식에서 출발해, 추상 구문 트리(Abstract Syntax Tree) 파싱으로 소스 코드 요소와 관련 테스트를 연결한 사전 변경 영향 분석 그래프를 에이전트 스킬로 제공하는 `TDAD` 방법론을 제안했다.

`SWE-bench Verified` 100개 인스턴스(Qwen3-Coder 30B) 평가에서 아무 개입이 없는 기본 에이전트의 테스트 수준 회귀율은 6.08%였다.

그러나 영향 그래프 없이 추상적인 절차적 테스트 주도 개발 지침('테스트를 먼저 작성하고 구현하라')만 프롬프트로 추가하자 회귀율이 9.94%로 오히려 악화되는 '테스트 주도 개발 프롬프트 역설'이 발생했다.

반면 TDAD의 코드-테스트 영향 그래프를 제공하자 회귀율이 1.82%로 약 70% 급감했고, Qwen3.5-35B-A3B 기반 25개 인스턴스 확장 평가에서는 이슈 해결률도 24%에서 32%로 상승했다. 저자들은 이를 '절차보다 문맥(Context Over Procedure)' 원칙으로 요약한다.

- **`coralstay` 실험 연결**: 실험 1 핵심 명제('산문형 방법론 프롬프트는 실패하고 결정론적 그래프·실행 도구 결합이 이긴다')의 가장 선명한 정량 증거
- **학술 계보 (중복 축약 연결)**: 계보: Kent Beck(2002) TDD 원전 · Mathews & Nagappan(ASE 2024, [`arXiv:2402.13521`](https://arxiv.org/abs/2402.13521)) · `TiCoder`(IEEE TSE 2024, [`arXiv:2404.10100`](https://arxiv.org/abs/2404.10100))

### EC-24. [Beyond Postconditions: Can Large Language Models infer Formal Contracts for Automatic Software Verification?](https://doi.org/10.48550/arXiv.2510.12702) (2025)

- **저자**: Cedric Richter, Heike Wehrheim
- **게재처 · 심의**: arXiv Preprint (cs.SE, October 2025; NL2Contract) — **Preprint · 미심사 (Oct 2025)**
- **식별자 · 외부 링크**: [`arXiv:2510.12702`](https://arxiv.org/abs/2510.12702); [`DOI:10.48550/arXiv.2510.12702`](https://doi.org/10.48550/arXiv.2510.12702) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2510.12702)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`requirements-engineering/ears.py#L31-L45`](https://github.com/coralstay/requirements-engineering/blob/main/reqlint/domain/ears.py#L31-L45) · [`settlebook/V1__init_settlement_ledger.sql#L283-L328`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/resources/db/migration/V1__init_settlement_ledger.sql#L283-L328) · 사전·사후 조건 구문 린트(req-lint)와 DB 커널 차변=대변 불변 계약을 구현했으나, 대형 언어 모델 기반 입력-출력 쌍 자동 계약 추론기는 미구현.

- **핵심 수치 · 수식**: 사후조건 단독 추론 시 자동 소프트웨어 검증기 비건전성(오탐) 75.8%~82.0% -> 사전조건(assumes)+사후조건(ensures) 쌍 추론 시 10.4%~12.4%로 급감

**핵심 발견**

자연어에서 사후조건만 뽑아 자동 검증기에 넣으면 입력 경계 제약이 누락되어 75.8%~82.0%의 비건전성(거짓 반례/오탐)이 폭발한다. 사전조건과 사후조건을 쌍으로 동시 추론(`NL2Contract`)해야 비건전성이 10.4%~12.4% 수준으로 떨어져 실질적 형식 검증이 가능해진다.

- **`coralstay` 실험 연결**: `requirements-engineering` 계약 명세·`settlebook` 불변식·`doctree` 경계 조건을 입출력 쌍 계약으로 고정해야 하는 실증 근거
- **학술 계보 (중복 축약 연결)**: 계보: Bertrand Meyer(1992, [`DOI:10.1109/2.161279`](https://doi.org/10.1109/2.161279)) · `nl2postcond`(ACM FSE 2024, [`arXiv:2310.01831`](https://arxiv.org/abs/2310.01831))

### EC-25. [Benchmarking LLM Agents for Behaviorally Adequate Test Generation from Software Requirements](https://arxiv.org/abs/2610.36584) (2026)

- **저자**: Binhang Qi, Yiming Liu, Yun Lin, Yangjie Zhou, Hailong Sun, Jin Song Dong
- **게재처 · 심의**: arXiv Preprint (cs.SE, October 2026; Req2Test-Bench) — **Preprint · 미심사 (Oct 2026)**
- **식별자 · 외부 링크**: [`arXiv:2610.36584`](https://arxiv.org/abs/2610.36584) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2610.36584)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`claude-code-agile-hooks/require_test_first.py#L204`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/require_test_first.py#L204) · [`engineering-baselines/mut-audit.py#L86`](https://github.com/coralstay/engineering-baselines/blob/main/mut-audit.py#L86) · 행위 명세 통과만으로 테스트 적정성을 보장할 수 없다는 반증 근거로, 수용 기준 표식 선행 훅에 변이 테스트 게이트(mut-audit.py)를 결합해 보완.

- **핵심 수치 · 수식**: 8개 오픈소스 저장소 · 5,086개 실행 검증 인스턴스; 최고 구성 실행 통과율 82.8% vs 변이 기반 행위 적정성(KillComplete@1) 33.8%

**핵심 발견**

자연어 및 Gherkin(`Given-When-Then`) 요구사항에서 저장소 수준 테스트를 생성하는 코딩 에이전트를 5,086개 인스턴스로 평가한 결과, 컴파일·실행을 통과하는 얕은 테스트 비율은 82.8%에 달했으나 개발자 정답 테스트가 죽이는 모든 변이를 검출하는 행위 적정성(`KillComplete@1`)은 33.8%에 불과했다.

- **`coralstay` 실험 연결**: 행위 명세 통과만으로 완료를 선언할 수 없으며 변이 기반 행위 적정성 오라클이 필수임을 증명
- **학술 계보 (중복 축약 연결)**: 계보: Dan North(2006) BDD 원전 및 `UTBoost`([`EC-19`](https://arxiv.org/pdf/2506.09289))·Meta `ACH`([`EC-18`](https://arxiv.org/pdf/2501.12862))와 수렴

### EC-26. [Evaluating Agent-based Program Repair at Google](https://doi.org/10.1109/ICSE-SEIP66354.2025.00038) (2025)

- **저자**: Pat Rondon, Renyao Wei, José Pablo Cambronero, Jürgen Cito, Aaron Sun, Siddhant Sanyam, Michele Tufano, Satish Chandra
- **게재처 · 심의**: Proceedings of the IEEE/ACM 47th International Conference on Software Engineering: Software Engineering in Practice (ICSE-SEIP 2025) — **Peer-Reviewed (ICSE-SEIP 2025)**
- **식별자 · 외부 링크**: [`DOI:10.1109/ICSE-SEIP66354.2025.00038`](https://doi.org/10.1109/ICSE-SEIP66354.2025.00038); [`arXiv:2501.07531`](https://arxiv.org/abs/2501.07531) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2501.07531)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`.github/ci.yml#L39-L67`](https://github.com/coralstay/.github/blob/main/.github/workflows/ci.yml#L39-L67) · [`troubleshooting/secretive_repro.py#L1-L390`](https://github.com/coralstay/troubleshooting/blob/main/troubleshooting-1/secretive_repro.py#L1-L390) · 구글형 대규모 CI 자동 프로그램 수리 에이전트는 미구현이며, 결정론적 CI 피드백과 최소 재현 스크립트(troubleshooting)를 우선하는 실증 근거.

- **핵심 수치 · 수식**: Google 내부 프로덕션 에이전트 Passerine: 기계 보고 버그(CI·새니타이저·퍼저) 테스트 통과 73% / 인간 동등 패치 43% vs 인간 자연어 보고 버그 25.6% / 17.9% (약 2.4~2.8배 격차)

**핵심 발견**

Google 사내 대규모 코드베이스에서 자율 버그 수선 에이전트(`Passerine`)를 평가한 결과, 재현 가능한 결정론적 기계 신호(CI 실패·새니타이저·퍼저)가 제공될 때는 패치 성공률이 인간 자연어 이슈 대비 2.4~2.8배 높게 나타났으며, 테스트 통과(73%)와 실제 의미 동등성(43%) 사이에도 큰 간극이 존재함을 실증했다.

- **`coralstay` 실험 연결**: 지속적 통합(CI) 결정론 피드백 루프와 기계 검증 신호의 압도적 효용을 보여주는 산업 최상위 실증
- **학술 계보 (중복 축약 연결)**: 계보: Humble & Farley(2010) Continuous Delivery · `RepairAgent`(ICSE 2025, [`arXiv:2403.17134`](https://arxiv.org/abs/2403.17134))

---

## 기둥 5. 소프트웨어 팩토리 · 실행 가능한 지식 코드화 · 검증된 스킬 라이브러리
*Software Factories, Executable Knowledge-as-Code & Verified Skill Libraries*

> `coralstay-software-factory`와 `doctree`/`freeride`가 학술 문헌에서 어디에 위치하는지(소프트웨어 팩토리 + 정본 문서 검색 증강 + 실행 검증 스킬 라이브러리)를 정립한다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-27** | 1989 | `Peer-Reviewed` | [**The Software Factory: A Historical Interpretation**](https://doi.org/10.1109/MS.1989.10017) ([`DOI:10.1109/MS.1989.10017`](https://doi.org/10.1109/MS.1989.10017)) | `설계·규격·테스트·실험` ([`coralstay-software-factory/01-시스템-구성.md#L1`](https://github.com/coralstay/coralstay-software-factory/blob/main/design/3-%EC%95%84%ED%82%A4%ED%85%8D%EC%B2%98-%EC%84%A4%EA%B3%84%EC%84%9C/01-%EC%8B%9C%EC%8A%A4%ED%85%9C-%EA%B5%AC%EC%84%B1.md#L1)) | 소프트웨어 공장을 '재사용 컴포넌트 라이브러리 + 표준화 공정 계측 + 기계화 품질 관문'으로 정의한 역사적·구조적 원전(McIlroy 1968 컴포넌트 제조 및 Greenfield & Short OOPSLA 2003 소프트웨어 팩토리 직계) |
| **EC-28** | 2024 | `Peer-Reviewed` | [**Voyager: An Open-Ended Embodied Agent with Large Language Models**](https://arxiv.org/abs/2305.16291) ([`arXiv:2305.16291`](https://arxiv.org/abs/2305.16291) · [**PDF**](https://arxiv.org/pdf/2305.16291)) | `부분·변형 구현` ([`doctree/snippet_registry.py#L53`](https://github.com/coralstay/doctree/blob/main/src/doctree/content_taxonomy/snippet_registry.py#L53)) | 가중치 재학습 없이 실행 검증을 통과한 코드 조각을 검색 가능한 외부 '스킬 라이브러리(Skill Library)'로 단조 축적·재조합해 개방형 과제 능력을 비약적으로 확장한 원형(`Voyager`) |
| **EC-29** | 2025 | `Peer-Reviewed` | [**CodeRAG-Bench: Can Retrieval Augment Code Generation?**](https://doi.org/10.18653/v1/2025.findings-naacl.176) ([`DOI:10.18653/v1/2025.findings-naacl.176`](https://doi.org/10.18653/v1/2025.findings-naacl.176); [`arXiv:2406.14497`](https://arxiv.org/abs/2406.14497) · [**PDF**](https://aclanthology.org/2025.findings-naacl.176.pdf)) | `부분·변형 구현` ([`doctree/category_classifier.py#L181`](https://github.com/coralstay/doctree/blob/main/src/doctree/content_taxonomy/category_classifier.py#L181)) | 정본 라이브러리 문서 검색이 저빈도 라이브러리(`ODEX-hard`) 정확도를 20.3%~40.1%, `SWE-bench-Lite`(GPT-4o)를 +27.4%(30.7% Pass@1) 끌어올리는 반면, 잡음 섞인 검색은 성능을 훼손함을 입증(`CodeRAG-Bench`) |
| **EC-30** | 2026 | `Preprint · 미심사` | [**Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents**](https://arxiv.org/abs/2612.07455) ([`arXiv:2612.07455`](https://arxiv.org/abs/2612.07455) · [**PDF**](https://arxiv.org/pdf/2612.07455)) | `부분·변형 구현` ([`doctree/snippet_registry.py#L386`](https://github.com/coralstay/doctree/blob/main/src/doctree/content_taxonomy/snippet_registry.py#L386)) | 실행 검증을 통과한 경험과 공유 스킬만 선별해 주입할 때 코딩 에이전트의 속도와 안전성이 동시에 개선되며, 미검증 일화 기억은 후속 실행을 오염시킴을 실증(`S-Code`) |

### EC-27. [The Software Factory: A Historical Interpretation](https://doi.org/10.1109/MS.1989.10017) (1989)

- **저자**: Michael A. Cusumano
- **게재처 · 심의**: IEEE Software, Vol. 6, No. 2, pp. 23–30 — **Peer-Reviewed Classic (IEEE Software 1989)**
- **식별자 · 외부 링크**: [`DOI:10.1109/MS.1989.10017`](https://doi.org/10.1109/MS.1989.10017) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`설계·규격·테스트·실험`** — [`coralstay-software-factory/01-시스템-구성.md#L1`](https://github.com/coralstay/coralstay-software-factory/blob/main/design/3-%EC%95%84%ED%82%A4%ED%85%8D%EC%B2%98-%EC%84%A4%EA%B3%84%EC%84%9C/01-%EC%8B%9C%EC%8A%A4%ED%85%9C-%EA%B5%AC%EC%84%B1.md#L1) · [`coralstay-software-factory/build-diagrams.py#L1`](https://github.com/coralstay/coralstay-software-factory/blob/main/design/build-diagrams.py#L1) · [`agent-orchestrator/RunCommand.java#L164`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/RunCommand.java#L164) · 최상위 coralstay-software-factory는 5문서 설계서·다이어그램 중심이고 하위 3개 컴포넌트가 단발 실행·훅·커밋 포맷을 구현했으나, 공정 계측(runs.jsonl)·다단계 자동 조립 라인은 미완성.

- **핵심 수치 · 수식**: Hitachi 1969년 세계 최초 소프트웨어 팩토리 설립; 미국 System Development Corporation(SDC) 1975~1976년 설립 후 1979년경 종료; 1976~1979년 Hitachi·NEC·Toshiba·Fujitsu 중심의 일본 소프트웨어 팩토리 확산 비교(IEEE Software 8쪽 분량 역사 분석)

**핵심 발견**

소프트웨어 팩토리 개념이 일본 독자 발명이 아니라 1960년대 미국(General Electric의 R.W. Bemer, AT&T의 M.D. McIlroy, IBM, TRW)에서 출발했음을 고증하고, 1969년 세계 최초로 '소프트웨어 팩토리' 명칭을 도입한 Hitachi Software Works, 1975~1976년 설립되었다가 관리 난맥으로 1979년경 종료된 미국 System Development Corporation(SDC), 그리고 1976년 이후 Toshiba·NEC·Fujitsu로 확산된 일본 팩토리 사례를 비교 분석한다.

제조업식 대량복제라는 오해와 달리, 성공적인 소프트웨어 팩토리는 수공업식 개별 프로젝트 운영을 넘어 표준 개발 방법론, 역할 분업, 엄격한 단계별 품질 통제, 검증된 설계·코드 모듈의 체계적 재사용 체계를 구축하고 그 위에 도구를 점진적으로 얹은 조직적 전략이었음을 밝힌다.

- **`coralstay` 실험 연결**: `coralstay-software-factory`가 단순 프롬프트 묶음이 아니라 고전 소프트웨어 팩토리 패러다임의 에이전트 시대 구현임을 명명하는 학술 정본
- **학술 계보 (중복 축약 연결)**: 계보: McIlroy(1968 NATO) *Mass Produced Software Components* · Greenfield & Short(OOPSLA '03, [`DOI:10.1145/949344.949348`](https://doi.org/10.1145/949344.949348))

### EC-28. [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) (2024)

- **저자**: Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi "Jim" Fan, Anima Anandkumar
- **게재처 · 심의**: Transactions on Machine Learning Research (TMLR, 2024, ISSN 2835-8856) — **Peer-Reviewed (TMLR 2024)**
- **식별자 · 외부 링크**: [`arXiv:2305.16291`](https://arxiv.org/abs/2305.16291) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2305.16291)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`doctree/snippet_registry.py#L53`](https://github.com/coralstay/doctree/blob/main/src/doctree/content_taxonomy/snippet_registry.py#L53) · [`doctree/practice_kata_builder.py#L663`](https://github.com/coralstay/doctree/blob/main/src/doctree/content_taxonomy/practice_kata_builder.py#L663) · @snippet 추출·SHA-256 인간 승인 레지스트리·실습 카타 생성을 구현했으나, Voyager 핵심인 에이전트 자율 커리큘럼·피드백 기반 스킬 자동 작성·임베딩 벡터 검색 재조합 루프는 미구현.

- **핵심 수치 · 수식**: 기존 최첨단 기준선 대비 고유 아이템 3.3배(160회 반복 내 63종 발견), 이동 거리 2.3배, 기술 트리 주요 마일스톤 최대 15.3배 빠른 달성; 미경험 신규 월드 다이아몬드 곡괭이 제작: 전체 Voyager 19 ± 3회 반복(3/3 성공) 대 스킬 라이브러리 제거 36회 반복(2/3 성공); 절제 실험(Section 3.4, Figure 9): 자가 검증 제거 시 고유 아이템 약 73% 감소, 자동 커리큘럼 제거 시 93% 감소, GPT-4를 GPT-3.5로 대체 시 고유 아이템 5.7배 감소

**핵심 발견**

개방형 환경인 Minecraft에서 에이전트가 자동 커리큘럼(Automatic Curriculum), 반복 프롬프팅(Iterative Prompting), 그리고 지속적으로 성장하는 실행 가능 스킬 라이브러리(Skill Library) 세 구성요소로 자율 탐색하는 Voyager를 제안한다.

각 스킬은 실행 가능한 JavaScript 프로그램(Mineflayer 인터페이스 기반)으로 작성되며, 환경 피드백·실행 오류 추적·자가 검증을 통과한 코드만 자연어 설명 임베딩으로 색인되어 라이브러리에 저장된다.

새 과제가 주어지면 기존 검증 스킬을 검색해 더 복잡한 상위 스킬로 합성하므로 파국적 망각(catastrophic forgetting)을 피하고 처음 보는 새 월드에서도 제로샷 일반화에 성공한다.

절제 실험(Ablation Study) 결과, 자가 검증 제거 시 발견 아이템 수가 약 73% 급감하고 스킬 라이브러리 제거 시 후반부 복합 기술(다이아몬드 단계)에서 정체가 발생함이 실증되었다.

- **`coralstay` 실험 연결**: `freeride`/`doctree`의 검증된 `@snippet`·카타(Kata)·정본 레퍼런스 축적이 곧 '실행 검증 스킬 라이브러리' 패러다임임을 밝히는 핵심 논문
- **학술 계보 (중복 축약 연결)**: 계보: `ExpeL`(AAAI 2024, [`DOI:10.1609/aaai.v38i17.29936`](https://doi.org/10.1609/aaai.v38i17.29936)) 및 `Experiential Co-Learning`(ACL 2024, [`DOI:10.18653/v1/2024.acl-long.305`](https://doi.org/10.18653/v1/2024.acl-long.305))으로 발전

### EC-29. [CodeRAG-Bench: Can Retrieval Augment Code Generation?](https://doi.org/10.18653/v1/2025.findings-naacl.176) (2025)

- **저자**: Zora Zhiruo Wang, Akari Asai, Xinyan Velocity Yu, Frank F. Xu, Yiqing Xie, Graham Neubig, Daniel Fried
- **게재처 · 심의**: Findings of the Association for Computational Linguistics: NAACL 2025, pp. 3199–3214 — **Peer-Reviewed (Findings of NAACL 2025)**
- **식별자 · 외부 링크**: [`DOI:10.18653/v1/2025.findings-naacl.176`](https://doi.org/10.18653/v1/2025.findings-naacl.176); [`arXiv:2406.14497`](https://arxiv.org/abs/2406.14497) · [**공개 원문 PDF 바로 열기 (ACL Anthology)**](https://aclanthology.org/2025.findings-naacl.176.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`doctree/category_classifier.py#L181`](https://github.com/coralstay/doctree/blob/main/src/doctree/content_taxonomy/category_classifier.py#L181) · [`doctree/verify_rules.py#L95`](https://github.com/coralstay/doctree/blob/main/src/doctree/pipeline/verify_rules.py#L95) · [`doctree/common_search_runner.sh.frag#L47`](https://github.com/coralstay/doctree/blob/main/src/doctree/runtime_env/scaffold_templates/common_search_runner.sh.frag#L47) · [`agent-orchestrator/draft-9 - 축적된-코드-중-태스크에-주입할-참고-코드를-Apache-Lucene-역색인-검색으로-선별한다.md#L1`](https://github.com/coralstay/agent-orchestrator/blob/main/backlog/drafts/draft-9%20-%20%EC%B6%95%EC%A0%81%EB%90%9C-%EC%BD%94%EB%93%9C-%EC%A4%91-%ED%83%9C%EC%8A%A4%ED%81%AC%EC%97%90-%EC%A3%BC%EC%9E%85%ED%95%A0-%EC%B0%B8%EA%B3%A0-%EC%BD%94%EB%93%9C%EB%A5%BC-Apache-Lucene-%EC%97%AD%EC%83%89%EC%9D%B8-%EA%B2%80%EC%83%89%EC%9C%BC%EB%A1%9C-%EC%84%A0%EB%B3%84%ED%95%9C%EB%8B%A4.md#L1) · 정본 분류·9대 검증·고정 문자열 로컬 검색(grep -rnFI)만 구현되어 있으며, Apache Lucene BM25 역색인 검색기와 자동 검색 증강 생성 주입 코드는 0줄(freeride LINK_ONLY 및 draft-9 초안 상태).

- **핵심 수치 · 수식**: ODEX-hard(저빈도 20개 라이브러리): 검색/정본 문서 결합 시 방법 전반 +20.3%~+40.1% 향상(GPT-4o 고난도 부분집합 정본 +6.9%); SWE-bench-Lite: GPT-4o 정본 문서 제공 시 +27.4% 향상(30.7% Pass@1); Table 6 GPT-3.5-turbo SWE-bench-Lite None 2.3 -> BM25 6.7

**핵심 발견**

기초 프로그래밍(HumanEval, MBPP), 오픈 도메인 라이브러리 활용(ODEX), 저장소 수준 이슈 해결(SWE-bench-Lite)을 아우르는 9,000개 코딩 과제와 5종 지식 원천(알고리즘 대회 풀이, 온라인 튜토리얼, 라이브러리 공식 문서, StackOverflow 게시물, GitHub 저장소) 총 2,500만 문서 규모의 CodeRAG-Bench를 구축해 10종 검색기(Pyserini 기반 Best Matching 25 포함)와 10종 언어 모델을 체계적으로 평가한다.

실험 결과, BM25 검색만 붙여도 약한 오픈소스 모델(StarCoder2-7B)의 기초 코딩이나 GPT 계열의 SWE-bench-Lite 성능이 뚜렷하게 개선되었고, 정답에 직결되는 정본(canonical/oracle) 문서를 제공하면 고난도 오픈 도메인 과제(ODEX-hard)에서 20~27% 이상의 큰 실행 정확도 도약이 나타났다.

반면 실제 검색기가 관련성이 낮거나 길고 잡음이 섞인 튜토리얼·문서를 가져올 경우 강력한 모델조차 문맥 분산(distraction)과 길이 제약으로 성능이 정체되거나 오히려 하락하는 병목을 규명했다.

- **`coralstay` 실험 연결**: `doctree` 정본 서재(234권 판권 검증·스니펫 코드화·현재 고정 문자열 `grep -rnFI` 검색, `Apache Lucene BM25` 역색인은 미구현·`draft-9` 초안)가 정본 문서 기반 검색을 지향하는 직접 실증
- **학술 계보 (중복 축약 연결)**: 계보: `DocPrompting`(ICLR 2023 Spotlight, [`arXiv:2207.05987`](https://arxiv.org/abs/2207.05987)) · `RepoCoder`(EMNLP 2023, [`DOI:10.18653/v1/2023.emnlp-main.151`](https://doi.org/10.18653/v1/2023.emnlp-main.151)) · Robertson & Zaragoza(2009) BM25

### EC-30. [Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents](https://arxiv.org/abs/2612.07455) (2026)

- **저자**: Guangyuan Wang, Wei Deng, Langlin Wan, Yinling Zhang, Shilong Liu
- **게재처 · 심의**: arXiv Preprint (cs.SE, Dec 2026; S-Code Open-Source Coding Harness) — **Preprint · 미심사 (Dec 2026)**
- **식별자 · 외부 링크**: [`arXiv:2612.07455`](https://arxiv.org/abs/2612.07455) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2612.07455)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`doctree/snippet_registry.py#L386`](https://github.com/coralstay/doctree/blob/main/src/doctree/content_taxonomy/snippet_registry.py#L386) · [`doctree/code_syntax_validator.py#L148`](https://github.com/coralstay/doctree/blob/main/src/doctree/pipeline/code_syntax_validator.py#L148) · 미검증·해시 불일치 스니펫 발행 차단과 Python 추상 구문 트리·symtable 정적 의미론 검증을 구현했으나, S-Code의 에이전트 실행 궤적에서 경험을 자동 추출해 다음 세션에 주입하는 자기 진화 루프는 없음.

- **핵심 수치 · 수식**: 반복 코딩·터미널 과제(예산별 216쌍): 메모리 없음 기준선 대비 성공률 +10.6%p(24회 호출 예산) 및 +12.0%p(48회 호출 예산) 상승(Holm 다중검정 보정 후 통계적 유의); 해결 과제당 모델 호출 수 22%~23% 절감; 요약 메모리 대비 전 테스트 모음·전 예산 우위; 공유 스킬 배포 기준: 게시자 외 독립 평가자 최소 2곳의 기준 충족 검증 필수; 공개 벤치마크 9종(200개 과제, 600개 평가 삼중항) 전이 평가 포함

**핵심 발견**

세션이 바뀔 때마다 이전 시행착오를 잊어버리는 코딩 에이전트의 한계를 해결하면서 잘못된 경험이 오염·전파되는 위험을 막기 위해 오픈소스 코딩 하네스 S-Code의 자기 진화 계층을 제안한다.

후보 경험(Experience)은 기존에 실패하던 검사(check)가 코드 수정 후 통과한 교정 궤적(corrective trajectory)에서만 증류되며 명시적 승인 후에만 후속 세션에 편입된다.

나아가 팀·타 에이전트에 공개되는 공유 스킬(Shared Skill)은 게시자 본인이 아닌 독립 평가자 최소 2곳이 기준 충족 결과를 보고한 뒤에만 배포된다.

반복 코딩·터미널 과제(36개 표적, 예산별 216개 과제-저장소 쌍)와 SWE-bench Verified를 포함한 9개 공개 벤치마크 부분집합(200개 과제, 600개 평가 삼중항) 평가에서, 검증된 경험 계층은 메모리 없음 기준선 대비 성공률을 유의미하게 끌어올리고 모델 호출 횟수를 22~23% 절감했으며, 동일 원본 실행에서 만든 요약 메모리(summary memory)를 모든 테스트 모음과 예산에서 일관되게 능가했다.

- **`coralstay` 실험 연결**: `freeride` 검증 `@snippet`·`doctree` 정본 아카이브 및 `handcrafted-python` 오염 사례(미검증 문서의 역효과)와 정확히 일치하는 2026년 최신 실증
- **학술 계보 (중복 축약 연결)**: 계보: `Voyager`([`EC-28`](https://arxiv.org/pdf/2305.16291))의 스킬 라이브러리를 소프트웨어 공학 검증 게이트와 결합한 최신 진화

---

## 기둥 6. 타입 기반 명령줄 도구 합성 · 행동 공간 압축 · 도구 수 확장 한계
*Typed Command-Line Interface Tool Synthesis, Action-Space Compression & Tool-Selection Scaling*

> 실험 2(80종 카탈로그(`self` 21 · `oss` 39 · `builtin` 20) · `bin` 60종 심볼릭 링크 · 36종 와이어 타입 · 파이프 합성)를 뒷받침하는 타입 합성 원전, 에이전트-컴퓨터 인터페이스, 형식 제약의 추론 손실 상충, 도구 과적 붕괴 법칙, 모델 컨텍스트 프로토콜 대 명령줄 비교를 다룬다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-31** | 2017 | `Peer-Reviewed` | [**Component-Based Synthesis for Complex APIs**](https://doi.org/10.1145/3009837.3009851) ([`DOI:10.1145/3009837.3009851`](https://doi.org/10.1145/3009837.3009851)) | `부분·변형 구현` ([`cli-showcase/pipe_dp.py#L475`](https://github.com/coralstay/cli-showcase/blob/main/scripts/pipe_dp.py#L475)) | 입출력 타입 시그니처만으로 페트리 넷(Petri-Net) 도달성 탐색과 테스트 기반 가지치기를 결합해 복잡한 API 호출 시퀀스를 자동 합성하는 `SyPet`을 제시 |
| **EC-32** | 2024 | `Peer-Reviewed` | [**SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering**](https://arxiv.org/abs/2405.15793) ([`arXiv:2405.15793`](https://arxiv.org/abs/2405.15793) · [**PDF**](https://arxiv.org/pdf/2405.15793)) | `부분·변형 구현` ([`engineering-baselines/rules.py#L547`](https://github.com/coralstay/engineering-baselines/blob/main/cli_audit/rules.py#L547)) | 자유 리눅스 셸 대신 대형 언어 모델의 인지·편집 특성에 맞춰 압축·구문검사된 전용 명령줄 인터페이스인 '에이전트-컴퓨터 인터페이스(Agent-Computer Interface)'를 설계해 SWE-bench 성능을 획기적으로 개선(`SWE-agent`) |
| **EC-33** | 2024 | `Peer-Reviewed` | [**Executable Code Actions Elicit Better LLM Agents**](https://arxiv.org/abs/2402.01030) (PMLR 235:50208-50232; [`arXiv:2402.01030`](https://arxiv.org/abs/2402.01030) · [**PDF**](https://arxiv.org/pdf/2402.01030)) | `부분·변형 구현` ([`engineering-baselines/pipe_rules.py#L198`](https://github.com/coralstay/engineering-baselines/blob/main/cli_audit/pipe_rules.py#L198)) | 17개 대형 언어 모델 평가에서 단일 JSON 도구 호출보다 조합·제어흐름이 가능한 실행 코드/셸 행동(`CodeAct`)이 성공률을 최대 +20%p 높이고 상호작용 턴을 절감함을 실증 |
| **EC-34** | 2024 | `Peer-Reviewed` | [**Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models**](https://doi.org/10.18653/v1/2024.emnlp-industry.91) ([`DOI:10.18653/v1/2024.emnlp-industry.91`](https://doi.org/10.18653/v1/2024.emnlp-industry.91); [`arXiv:2408.02442`](https://arxiv.org/abs/2408.02442) · [**PDF**](https://aclanthology.org/2024.emnlp-industry.91.pdf)) | `반증·통제·대조 근거` ([`engineering-baselines/schema_rules.py#L115`](https://github.com/coralstay/engineering-baselines/blob/main/cli_audit/schema_rules.py#L115)) | 추론 과정 자체에 엄격한 JSON·문법 형식 제약을 강제하면 자유 형식 추론 대비 복잡한 추론 정확도가 유의미하게 하락함을 실증(`Let Me Speak Freely?`) |
| **EC-35** | 2026 | `Peer-Reviewed` | [**ToolScope: Enhancing LLM Agent Tool Use through Tool Merging and Context-Aware Filtering**](https://doi.org/10.18653/v1/2026.acl-long.1573) ([`DOI:10.18653/v1/2026.acl-long.1573`](https://doi.org/10.18653/v1/2026.acl-long.1573); [`arXiv:2510.20036`](https://arxiv.org/abs/2510.20036) · [**PDF**](https://aclanthology.org/2026.acl-long.1573.pdf)) | `부분·변형 구현` ([`engineering-baselines/queries.py#L61`](https://github.com/coralstay/engineering-baselines/blob/main/cli_catalog/queries.py#L61)) | 대규모 도구 카탈로그에서 유사·중복 도구를 병합(Tool Merging)하고 문맥 인식 필터링(Context-Aware Filtering)으로 후보를 압축해 에이전트 도구 선택 정확도를 크게 끌어올림(`ToolScope`) |
| **EC-36** | 2026 | `Preprint · 미심사` | [**How Many Tools Should an LLM Agent See? A Chance-Corrected Answer**](https://arxiv.org/abs/2605.24660) ([`arXiv:2605.24660`](https://arxiv.org/abs/2605.24660) · [**PDF**](https://arxiv.org/pdf/2605.24660)) | `부분·변형 구현` ([`engineering-baselines/queries.py#L61`](https://github.com/coralstay/engineering-baselines/blob/main/cli_catalog/queries.py#L61)) | 20~3,251개 도구 규모에서 우연 보정(Chance-Corrected) 평가를 수행해 과다 도구 사전 주입이 선택 정확도를 붕괴시키며 적응형 소수 후보(~7개)가 정적 50개 주입과 동등·우위(Claude Sonnet 4.6 전체 93.1% vs 87.1%, 중난도 76.8% vs 60.9%)임을 실증 |
| **EC-37** | 2026 | `Preprint · 미심사` | [**MCP vs CLI for AI Agents: A Comparative Analysis of Tool Integration Strategies for Autonomous Systems**](https://arxiv.org/abs/2610.30157) ([`arXiv:2610.30157`](https://arxiv.org/abs/2610.30157) · [**PDF**](https://arxiv.org/pdf/2610.30157)) | `설계·규격·테스트·실험` ([`engineering-baselines/snapshot.py#L105`](https://github.com/coralstay/engineering-baselines/blob/main/cli_matrix/snapshot.py#L105)) | 모델 컨텍스트 프로토콜(MCP) 도구 스키마 사전 적재와 유닉스 명령줄 인터페이스(CLI) 호출을 체계 비교해 명령줄 기반 도구 통합의 압도적 토큰 효율과 조합 우위를 정량 분석 |

### EC-31. [Component-Based Synthesis for Complex APIs](https://doi.org/10.1145/3009837.3009851) (2017)

- **저자**: Yu Feng, Ruben Martins, Yuepeng Wang, Isil Dillig, Thomas W. Reps
- **게재처 · 심의**: POPL 2017 (44th ACM SIGPLAN Symposium on Principles of Programming Languages) — **Peer-Reviewed (ACM POPL 2017)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3009837.3009851`](https://doi.org/10.1145/3009837.3009851) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`cli-showcase/pipe_dp.py#L475`](https://github.com/coralstay/cli-showcase/blob/main/scripts/pipe_dp.py#L475) · [`engineering-baselines/queries.py#L134`](https://github.com/coralstay/engineering-baselines/blob/main/cli_catalog/queries.py#L134) · pipe_dp.py가 4단계 단방향 비순환 그래프 상향식 비트마스크 동적 계획법으로 타입 보존 파이프 경로를 산출하나, SyPet의 페트리 넷 도달성·SMT 코드 합성이나 실행형 플래너가 아닌 정적 경로 계수·열거 엔진임.

- **핵심 수치 · 수식**: 실제 자바 응용 프로그래밍 인터페이스 합성 벤치마크 30개 전원 해결; 하이퍼그래프 도달성 방식과 공통 해결한 8개 과제 기준 평균 합성 시간 2.1초(하이퍼그래프 355.9초); 과제당 평균 29개 코드 스케치 탐색 및 수용 페트리 넷 경로 탐색 평균 0.08초; 자바 약 10,000줄 구현

**핵심 발견**

응용 프로그래밍 인터페이스의 타입을 위치(Place), 메서드를 전이(Transition), 사용 가능한 변수의 개수를 토큰(Token)으로 매핑하면, 입력 타입에서 출력 타입으로 이어지는 유효한 다단계 호출 순서를 그래프 도달성 문제로 환원할 수 있다.

합성을 '페트리 넷 도달성 기반 코드 스케치 생성'과 '불리언 충족 가능성 풀이 기법 기반 인자 채우기'의 2단계로 분리함으로써, 기존 하이퍼그래프 방식이나 탐색 도구보다 훨씬 빠른 속도로 실제 자바(Java) 라이브러리 다중 인자 호출을 자동 완성했다.

- **`coralstay` 실험 연결**: 실험 2(`cli-showcase` 36종 와이어 타입 · 비트마스크 동적 계획법 유닉스 파이프 합성)의 프로그래밍 언어 이론(PL Theory) 직계 원전
- **학술 계보 (중복 축약 연결)**: 계보: Held & Karp(1962) 비트마스크 동적 계획법([`DOI:10.1137/0110015`](https://doi.org/10.1137/0110015)) · McIlroy(1978) 유닉스 파이프 원전과 결합

### EC-32. [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) (2024)

- **저자**: John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, Ofir Press
- **게재처 · 심의**: Advances in Neural Information Processing Systems (NeurIPS 2024) — **Peer-Reviewed (NeurIPS 2024)**
- **식별자 · 외부 링크**: [`arXiv:2405.15793`](https://arxiv.org/abs/2405.15793) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2405.15793)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`engineering-baselines/rules.py#L547`](https://github.com/coralstay/engineering-baselines/blob/main/cli_audit/rules.py#L547) · [`engineering-baselines/schema_rules.py#L115`](https://github.com/coralstay/engineering-baselines/blob/main/cli_audit/schema_rules.py#L115) · [`bin/README.md#L1`](https://github.com/coralstay/bin/blob/main/README.md#L1) · SWE-agent 전용 코드 편집 인터페이스 대신 에이전트 친화 명령줄 규격(AE-01~09)·9대 블랙박스 계약 감사기(cli-audit)·bin 60종 심볼릭 링크 제어 평면으로 변형 구현.

- **핵심 수치 · 수식**: SWE-bench 전체 평가셋 pass@1 해결률 12.5%(기존 비대화형 검색 증강 기준선 약 3.8% 대비 대폭 향상); SWE-bench Lite(300개 과업)에서 GPT-4 Turbo 기반 SWE-agent 18.0%(54/300) 달성 vs 원시 리눅스 셸 11.0%(+7 퍼센트포인트, 약 64% 상대 향상); HumanEvalFix pass@1 87.7%; 제거 실험에서 편집기 자동 린터 가드레일 제거 시 SWE-bench Lite 해결률 18.0% → 15.0% 하락, 전용 편집 도구 전체 제거 시 약 7.7 퍼센트포인트 하락.

**핵심 발견**

코딩 에이전트에게 원시 리눅스 셸을 그대로 노출하는 대신 대형 언어 모델의 실수 패턴을 억제하도록 설계된 전용 Agent-Computer Interface (에이전트-컴퓨터 인터페이스)가 소프트웨어 공학 과업 성능을 결정적으로 좌우함을 입증한다.

특히 파일 편집 명령에 파이썬 구문 린터(flake8 등)를 결정론적 가드레일로 내장해 구문·들여쓰기 오류가 검출되면 편집을 즉시 거부·원복하고 오류 메시지와 코드 문맥을 피드백하는 구조가 모델 성능 향상에 핵심 기여함을 제거 실험(ablation study)으로 정량 증명한다.

- **`coralstay` 실험 연결**: 실험 2('자유 셸 대 표준화된 명령줄 제어 평면')의 핵심 학술 기준점
- **학술 계보 (중복 축약 연결)**: 계보: `Terminal-Bench`(ICLR 2026, [`arXiv:2601.11868`](https://arxiv.org/abs/2601.11868)) · `AutoCodeRover`(ISSTA 2024)로 확장

### EC-33. [Executable Code Actions Elicit Better LLM Agents](https://arxiv.org/abs/2402.01030) (2024)

- **저자**: Xingyao Wang, Yangyi Chen, Lifan Yuan, Yizhe Zhang, Yunzhu Li, Hao Peng, Heng Ji
- **게재처 · 심의**: 41st International Conference on Machine Learning (ICML 2024), PMLR Vol. 235, pp. 50208–50232 — **Peer-Reviewed (ICML 2024)**
- **식별자 · 외부 링크**: PMLR 235:50208-50232; [`arXiv:2402.01030`](https://arxiv.org/abs/2402.01030) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2402.01030)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`engineering-baselines/pipe_rules.py#L198`](https://github.com/coralstay/engineering-baselines/blob/main/cli_audit/pipe_rules.py#L198) · [`engineering-baselines/snapshot.py#L192`](https://github.com/coralstay/engineering-baselines/blob/main/cli_matrix/snapshot.py#L192) · [`agent-orchestrator/Main.java#L188`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/Main.java#L188) · 유닉스 파이프 조합형 --from-stdin·JSON/NDJSON 스트리밍 인터페이스와 파이프 합성률 계측을 구현했으나, CodeAct의 대형 언어 모델 런타임 내장 Python 인터프리터 실행 루프 자체는 미구현.

- **핵심 수치 · 수식**: 17개 대형 언어 모델(API-Bank 및 M3ToolEval) 평가에서 기존 텍스트/JSON 도구 호출 대비 최대 20% 높은 성공률 및 최대 30% 적은 행동 턴 수; CodeActInstruct 7,000건 다중 턴 데이터셋.

**핵심 발견**

대형 언어 모델(Large Language Model) 에이전트의 행동 공간을 고정된 자연어 텍스트나 JSON 형식의 단일 도구 호출로 제한할 때 발생하는 조합 경직성과 다단계 의존성 처리 한계를 분석하고, 실행 가능한 Python 코드로 행동 공간을 통합하는 CodeAct 프레임워크를 제안한다.

Python 인터프리터와 결합된 에이전트는 반복문, 조건문, 변수 저장, 기존 오픈소스 라이브러리 호출을 코드로 직접 조합하며, 실행 출력과 오류 역추적(Traceback)을 관찰해 다중 턴 상호작용 안에서 스스로 디버깅하고 이전 단계를 수정할 수 있다.

API-Bank와 신규 구축한 M3ToolEval 벤치마크에서 17개 대형 언어 모델을 평가한 결과, CodeAct는 기존 텍스트 및 JSON 기반 도구 호출 대비 최대 20% 높은 과제 성공률을 달성하면서 필요한 상호작용 턴 수는 최대 30% 줄였다.

또한 7,000건의 다중 턴 코드 행동 상호작용 데이터셋(CodeActInstruct)과 오픈소스 미세조정 모델(CodeActAgent)을 공개했다.

- **`coralstay` 실험 연결**: 실험 2가 단일 JSON 함수 호출 나열이 아니라 유닉스 파이프 기반 조합 가능한 명령줄 인터페이스를 채택한 근거
- **학술 계보 (중복 축약 연결)**: 계보: `LLMCompiler`(ICML 2024, [`arXiv:2312.04511`](https://arxiv.org/abs/2312.04511)) 병렬 함수 호출 그래프 실행과 상보

### EC-34. [Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models](https://doi.org/10.18653/v1/2024.emnlp-industry.91) (2024)

- **저자**: Zhi Rui Tam, Cheng-Kuang Wu, Yi-Lin Tsai, Chieh-Yen Lin, Hung-yi Lee, Yun-Nung Chen
- **게재처 · 심의**: Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track (EMNLP 2024), pp. 1218-1236 — **Peer-Reviewed (EMNLP 2024 Industry)**
- **식별자 · 외부 링크**: [`DOI:10.18653/v1/2024.emnlp-industry.91`](https://doi.org/10.18653/v1/2024.emnlp-industry.91); [`arXiv:2408.02442`](https://arxiv.org/abs/2408.02442) · [**공개 원문 PDF 바로 열기 (ACL Anthology)**](https://aclanthology.org/2024.emnlp-industry.91.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`engineering-baselines/schema_rules.py#L115`](https://github.com/coralstay/engineering-baselines/blob/main/cli_audit/schema_rules.py#L115) · [`engineering-baselines/02-agent-ergonomic-cli-spec.md#L1`](https://github.com/coralstay/engineering-baselines/blob/main/docs/cli-standards/02-agent-ergonomic-cli-spec.md#L1) · 엄격한 JSON 스키마를 모델 내부 추론이 아닌 CLI 입출력 경계에만 적용하는 설계 근거이며, 형식 제약별 추론 손실 대조 실험은 미실행.

- **핵심 수치 · 수식**: GSM8K 및 Last Letter Concatenation 다단계 추론 과제에서 모델·제약 강도에 따라 20~60%p 이상 정확도 하락; GPT-3.5-Turbo Last Letter Concatenation 과제에서 JSON 모드 강제 시 응답의 100%가 'answer' 키를 'reason' 키보다 앞에 배치해 사고의 연쇄(Chain-of-Thought)를 생략함

**핵심 발견**

대형 언어 모델(Large Language Model)의 출력을 JSON, XML, YAML 같은 엄격한 구조화 형식으로 강제하는 형식 제약(Format Restrictions)과 제약 디코딩(Constrained Decoding)이 모델 본연의 추론 및 영역 이해 성능에 미치는 영향을 실증 분석한다.

GSM8K 수학 추론과 Last Letter Concatenation 같은 다단계 추론 과제에서 자유 자연어 생성 대비 엄격한 형식 제약을 적용할수록 정확도가 유의미하게 하락하며, 제약이 강할수록 성능 저하 폭이 커진다.

특히 GPT-3.5-Turbo에서 JSON 스키마의 "answer" 키를 "reason" 키보다 앞에 배치하면 응답의 100%가 중간 사고의 연쇄(Chain-of-Thought)를 생략한 직접 응답으로 퇴행했으며, 모델과 제약 강도에 따라 20~60%포인트 이상의 급격한 정확도 하락이 관찰되었다.

반면 단답형 분류 과제에서는 형식 제약이 성능을 유지하거나 소폭 개선하기도 했다. 저자들은 추론 단계에서는 자연어로 자유롭게 사고하게 둔 뒤 별도 단계에서 구조화 형식으로 변환하는 2단계 자연어-대-형식 변환(NL-to-Format) 방식을 권장한다.

- **`coralstay` 실험 연결**: 실험 2의 핵심 반증·경계 문헌: 6-키 JSON 봉투(Envelope)와 엄격한 명령줄 스키마는 출력·실행 경계에만 걸고 내부 추론 자유도는 분리해야 함을 경고
- **학술 계보 (중복 축약 연결)**: 계보: `SynCode`/`Guidance` 등 제약 디코딩([`arXiv:2403.06988`](https://arxiv.org/abs/2403.06988), ICML 2024)의 성능 대가를 규명

### EC-35. [ToolScope: Enhancing LLM Agent Tool Use through Tool Merging and Context-Aware Filtering](https://doi.org/10.18653/v1/2026.acl-long.1573) (2026)

- **저자**: Marianne Menglin Liu, Daniel Garcia, Fjona Parllaku, Vikas Upadhyay, Syed Fahad Allam Shah, Dan Roth
- **게재처 · 심의**: 64th Annual Meeting of the Association for Computational Linguistics (ACL 2026), Vol. 1: Long Papers, pp. 34095–34119 — **Peer-Reviewed (ACL 2026 Long Paper)**
- **식별자 · 외부 링크**: [`DOI:10.18653/v1/2026.acl-long.1573`](https://doi.org/10.18653/v1/2026.acl-long.1573); [`arXiv:2510.20036`](https://arxiv.org/abs/2510.20036) · [**공개 원문 PDF 바로 열기 (ACL Anthology)**](https://aclanthology.org/2026.acl-long.1573.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`engineering-baselines/queries.py#L61`](https://github.com/coralstay/engineering-baselines/blob/main/cli_catalog/queries.py#L61) · [`engineering-baselines/bin-cli-catalog.json#L1`](https://github.com/coralstay/engineering-baselines/blob/main/catalog/bin-cli-catalog.json#L1) · 80종 카탈로그를 계층·도메인·입출력 타입으로 정적 필터링·무결성 검증하나, ToolScope의 자동 유사 도구 병합 알고리즘과 대화 문맥 인식 동적 필터링은 미구현.

- **핵심 수치 · 수식**: 3개 최신 모델·3개 공개 벤치마크 기준 도구 선택 정확도 8.38%~38.6% 향상; Seal-Tools 평균 프롬프트 길이 292,107토큰 → 317토큰으로 99.9% 압축

**핵심 발견**

실제 대규모 도구 저장소에서는 이름과 기능이 유사한 중복 도구가 모델의 선택 혼란을 유발하고, 방대한 JSON 스키마가 입력 문맥을 압도해 선택 정확도를 급락시킨다.

ToolScope는 이를 두 모듈로 해결한다. 첫째, ToolScopeMerger는 그래프 기반 구조와 자동 교정(Auto-Correction) 절차를 통해 중복·모호한 도구 정의를 사전에 감사하고 하나로 병합한다.

둘째, ToolScopeRetriever는 밀집 임베딩 검색과 희소 키워드 검색(BM25)을 결합한 문맥 인식 필터링으로 현재 질의에 꼭 필요한 상위 소수 도구만 남긴다.

3개 최신 대형 언어 모델과 3개 공개 벤치마크 실험에서 도구 선택 정확도가 8.38%에서 최대 38.6%까지 상승했고, Seal-Tools 벤치마크에서는 평균 입력 문맥 길이를 292,107토큰에서 317토큰으로 99.9% 압축했다.

- **`coralstay` 실험 연결**: `engineering-baselines` 80종 카탈로그(`bin` 60종 심볼릭 링크)가 늘어날 때 발생하는 도구 간 모호성과 선택 오류를 구조적으로 해결하는 알고리즘 기준점
- **학술 계보 (중복 축약 연결)**: 계보: `Gorilla`(NeurIPS 2024, [`arXiv:2305.15334`](https://arxiv.org/abs/2305.15334)) · `ToolLLM`(ICLR 2024 Spotlight, [`arXiv:2307.16789`](https://arxiv.org/abs/2307.16789)) 이후 2026년 최신 해법

### EC-36. [How Many Tools Should an LLM Agent See? A Chance-Corrected Answer](https://arxiv.org/abs/2605.24660) (2026)

- **저자**: Vyzantinos Repantis, Ameya Gawde, Harshvardhan Singh, Joey Blackwell II
- **게재처 · 심의**: arXiv preprint (Meta Platforms) — **Preprint · 미심사 (Meta Platforms 2026)**
- **식별자 · 외부 링크**: [`arXiv:2605.24660`](https://arxiv.org/abs/2605.24660) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2605.24660)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`engineering-baselines/queries.py#L61`](https://github.com/coralstay/engineering-baselines/blob/main/cli_catalog/queries.py#L61) · [`engineering-baselines/cli.py#L124`](https://github.com/coralstay/engineering-baselines/blob/main/cli_catalog/cli.py#L124) · [`cli-showcase/scenarios.py#L25`](https://github.com/coralstay/cli-showcase/blob/main/scripts/scenarios.py#L25) · cli-catalog 온디맨드 정적 필터링으로 80종 전량 사전 주입을 회피할 수 있으나, 질의 기반 적응형 상위 ~7개 도구 선별기(Adaptive Retriever)나 도구 스케일링 대조 평가는 미구현.

- **핵심 수치 · 수식**: 20~3,251개 도구 레지스트리 평가; 버클리 함수 호출 리더보드(370개 도구) 평균 7개 적응형 후보로 포함률 90.3%(정적 50개 90.8%); ToolBench(3,251개 도구) 6~20위 난이도 질의 16.7% 복구; Claude Sonnet 4.6 하위 선택 정확도 93.1% 대 87.1%(중간 난이도 76.8% 대 60.9%)

**핵심 발견**

20개에서 3,251개에 이르는 도구 레지스트리에서 후보 목록이 너무 짧으면 정답 도구를 놓치고, 너무 길면 방해 도구(Distractor)가 늘어 대형 언어 모델의 선택 정확도가 무너진다.

저자들은 후보 수 증가에 따라 무작위로 맞힐 확률 자체가 커지는 착시를 보정하는 '무작위 대비 정보 이득(Bits-over-Random)' 지표를 제안하고, 이를 보상 신호로 삼아 질의마다 후보 수를 동적으로 조절하는 강화학습 정책을 학습시켰다.

버클리 함수 호출 리더보드(370개 도구)에서 적응형 정책은 평균 7개 도구만으로 포함률 90.3%를 달성해 정적 50개 목록(90.8%)에 근접했고, ToolBench(3,251개 도구)에서는 고정 5개 목록이 전량 놓치는 6~20위 난이도 질의를 16.7% 복구했다.

Claude Sonnet 4.6 하위 검증에서도 적응형 목록은 전체 정확도 93.1%(고정 5개 87.1%), 정답이 1순위가 아닌 중간 난이도 질의에서 76.8%(고정 5개 60.9%)로 큰 폭의 우위를 보였다.

- **`coralstay` 실험 연결**: 실험 2의 치명적 설계 점검점: 80종 카탈로그(`bin` 60종) 전체를 한 번에 프롬프트에 넣으면 성능이 떨어질 수 있어 계층 탐색·적응형 필터링(`ToolScope`/`MCP-Zero`)이 필수임을 입증
- **학술 계보 (중복 축약 연결)**: 계보: `MCP-Zero`([`arXiv:2506.01056`](https://arxiv.org/abs/2506.01056), 308서버 2,797도구 248.1k 토큰 → 98% 절감) · `BFCL`(ICML 2025) · Uber 50k–70k 스타트업 토큰 절감과 수렴

### EC-37. [MCP vs CLI for AI Agents: A Comparative Analysis of Tool Integration Strategies for Autonomous Systems](https://arxiv.org/abs/2610.30157) (2026)

- **저자**: Arun Malik, Nitish Talasu, Bradley Klemick, Vineet Tushar Trivedi, Prachi Shah, Sanay Devi, Junjie Zhang, Kunal Sonawane
- **게재처 · 심의**: arXiv preprint — **Preprint · 미심사 (Microsoft 2026)**
- **식별자 · 외부 링크**: [`arXiv:2610.30157`](https://arxiv.org/abs/2610.30157) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2610.30157)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`설계·규격·테스트·실험`** — [`engineering-baselines/snapshot.py#L105`](https://github.com/coralstay/engineering-baselines/blob/main/cli_matrix/snapshot.py#L105) · [`engineering-baselines/experiment-rubric.md#L1`](https://github.com/coralstay/engineering-baselines/blob/main/docs/experiment-rubric.md#L1) · [`bin/README.md#L1`](https://github.com/coralstay/bin/blob/main/README.md#L1) · 모델 컨텍스트 프로토콜 대신 bin 60종·cli-catalog·cli-matrix 제어 평면과 계측 도구를 구축했으나, 모델 컨텍스트 프로토콜 대 명령줄 대조 실험은 아직 0회 실행 상태.

- **핵심 수치 · 수식**: 14개 차원 비교; 단순 로컬 과제에서 명령줄 인터페이스 지연 우위 2~5x; 초기 설정 토큰 비용: 명령줄 인터페이스 <200~900토큰 대 단순 일괄 적재 모델 컨텍스트 프로토콜 15,000~55,000+토큰; OWASP 및 NSA CSI U/OO/6030316-26 거버넌스 매핑.

**핵심 발견**

자율 에이전트의 외부 시스템 통합 방식인 명령줄 인터페이스(Command-Line Interface)와 모델 컨텍스트 프로토콜(Model Context Protocol)을 성능, 토큰 경제성, 보안·규정 준수, 다중 테넌트 확장성 등 14개 평가 차원에서 비교 분석한다.

명령줄 인터페이스는 사전 학습된 셸 지식을 활용해 단순 로컬 과제에서 지연 시간이 2~5배 빠르고 초기 설정 토큰 부담이 200~900토큰 미만으로 극도로 낮다.

반면 초기 방식의 모델 컨텍스트 프로토콜은 도구 스키마를 문맥 창에 일괄 적재할 때 15,000~55,000토큰 이상의 오버헤드가 발생한다.

그러나 원시 명령줄 접근은 무제한 시스템 실행 위험을 안겨 다중 테넌트 환경의 역할 기반 접근 제어(Role-Based Access Control), 자격 증명 격리, OAuth 인증, 구조화 감사 로그 요구사항을 충족하지 못한다.

저자들은 점진적 스키마 공개(Progressive Disclosure) 기법으로 모델 컨텍스트 프로토콜의 토큰 비용을 명령줄 수준으로 낮출 수 있으며, 실무에서는 로컬 실행 경계와 신뢰·거버넌스 경계에 따라 두 방식을 결합한 하이브리드 아키텍처가 적합하다고 결론짓는다.

- **`coralstay` 실험 연결**: 실험 2가 무거운 모델 컨텍스트 프로토콜 서버 대신 `~/githubs/bin` 표준 명령줄 제어 평면을 택한 직접 비교 문헌(Affaan `ECC`의 200k→70k 경고와도 합치)
- **학술 계보 (중복 축약 연결)**: 계보: McIlroy(1978) 유닉스 철학([`DOI:10.1002/j.1538-7305.1978.tb02135.x`](https://doi.org/10.1002/j.1538-7305.1978.tb02135.x))과 `ToolSandbox`(NAACL 2025 Findings)의 실전 접점

---

## 기둥 7. 문맥 부패 · 명세 형식화 · 프리픽스 캐시 경제학
*Context Decay, Specification Formalization & Prefix-Cache Economics*

> 다중 턴 대화 붕괴, 비문자적 장문맥 추론 하락, 문맥 초기화 대 프리픽스 캐시 무효화 상충, 모호한 자연어 발화의 의미 붕괴와 요구사항 형식 논리($S, K \vdash R$)를 묶는다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-38** | 2026 | `Peer-Reviewed` | [**LLMs Get Lost in Multi-Turn Conversation**](https://arxiv.org/abs/2505.06120) ([`arXiv:2505.06120`](https://arxiv.org/abs/2505.06120); OpenReview:VKGTGGcwl6 · [**PDF**](https://arxiv.org/pdf/2505.06120)) | `반증·통제·대조 근거` ([`agent-orchestrator/AgentSpawner.java#L284`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java#L284)) | 다중 턴 대화로 요구사항을 점진 전달할 때 단일 턴 대비 평균 약 39% 성능이 급락하며, 초기 턴의 성급한 잘못된 가정이 문맥을 오염시켜 이후 회복 불가능하게 만듦을 입증 |
| **EC-39** | 2025 | `Peer-Reviewed` | [**NoLiMa: Long-Context Evaluation Beyond Literal Matching**](https://arxiv.org/abs/2502.05167) ([`arXiv:2502.05167`](https://arxiv.org/abs/2502.05167) · [**PDF**](https://arxiv.org/pdf/2502.05167)) | `반증·통제·대조 근거` ([`claude-code-agile-hooks/context_hogs.py#L40`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/context_hogs.py#L40)) | 단순 문자열 일치를 배제한 비문자적 추론(`NoLiMa`)에서 32k 문맥 길이에 도달하면 프런티어 모델 12개 중 11개가 단문 기준선 대비 50% 미만으로 추락함을 실증 |
| **EC-40** | 2026 | `Preprint · 미심사` | [**Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks**](https://arxiv.org/abs/2601.06007) ([`arXiv:2601.06007`](https://arxiv.org/abs/2601.06007) · [**PDF**](https://arxiv.org/pdf/2601.06007)) | `반증·통제·대조 근거` ([`agent-orchestrator/AgentRunner.java#L80`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/agent/AgentRunner.java#L80)) | 장기 에이전트 작업에서 동적 시스템 프롬프트 변형이나 잦은 문맥 초기화가 프리픽스 캐시(Prefix Cache)를 무효화해 입력 토큰 비용과 지연을 급증시키는 경제적 상충을 계량화 |
| **EC-41** | 2026 | `Preprint · 미심사` | [**Underspecification does not imply Incoherence: The Risks of Semantic Collapse in Coding Models**](https://arxiv.org/abs/2607.01953) ([`arXiv:2607.01953`](https://arxiv.org/abs/2607.01953) · [**PDF**](https://arxiv.org/pdf/2607.01953)) | `부분·변형 구현` ([`requirements-engineering/vocabulary.py#L28-L45`](https://github.com/coralstay/requirements-engineering/blob/main/reqlint/domain/vocabulary.py#L28-L45)) | 모호하거나 불완전한 자연어 요구사항이 주어졌을 때 코딩 모델이 불확실성을 되묻지 않고 임의의 단일 해석으로 조용히 수렴하는 '의미 붕괴(Semantic Collapse)' 현상을 실증 |
| **EC-42** | 1997 | `Peer-Reviewed` | [**Four Dark Corners of Requirements Engineering**](https://doi.org/10.1145/237432.237434) ([`DOI:10.1145/237432.237434`](https://doi.org/10.1145/237432.237434)) | `부분·변형 구현` ([`requirements-engineering/document_rules.py#L29-L100`](https://github.com/coralstay/requirements-engineering/blob/main/reqlint/rules/document_rules.py#L29-L100)) | 세계 현상($W$)·도메인 가정($K$)·시스템 명세($S$)·요구사항($R$)의 경계와 수반 관계 $S, K \vdash R$을 정식화해, 도메인 가정 없이 자연어 요구사항을 코드로 번역할 때 발생하는 4대 맹점을 증명 |

### EC-38. [LLMs Get Lost in Multi-Turn Conversation](https://arxiv.org/abs/2505.06120) (2026)

- **저자**: Philippe Laban, Hiroaki Hayashi, Yingbo Zhou, Jennifer Neville
- **게재처 · 심의**: Proceedings of the 14th International Conference on Learning Representations (ICLR 2026, Oral; arXiv preprint May 2025) — **Peer-Reviewed (ICLR 2026 Oral)**
- **식별자 · 외부 링크**: [`arXiv:2505.06120`](https://arxiv.org/abs/2505.06120); OpenReview:VKGTGGcwl6 · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2505.06120)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`agent-orchestrator/AgentSpawner.java#L284`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/spawn/AgentSpawner.java#L284) · [`session-checkpoints/operations.py#L194`](https://github.com/coralstay/session-checkpoints/blob/main/ckpt_core/operations.py#L194) · [`claude-code-agile-hooks/pre_compact_backup.py#L38`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/pre_compact_backup.py#L38) · [`central-docs-collector/trajectory_extractors.py#L89`](https://github.com/coralstay/central-docs-collector/blob/main/collector/trajectory_extractors.py#L89) · 다중 턴 성능 저하 재현 벤치마크는 없으나 장수 대화를 억제하는 반증 근거로 쓰이며, 프로세스 회수(AgentSpawner)·외부 체크포인트(session-checkpoints)·압축 전 백업(pre_compact_backup)으로 완화.

- **핵심 수치 · 수식**: 6개 생성 과제에 걸친 200,000건 이상 모의 대화 실증; 단일 턴 대비 다중 턴 평균 성능 39% 하락; 최대 역량(Aptitude) 약 15% 손실 및 불안정성(Unreliability) 약 112% 급증.

**핵심 발견**

대형 언어 모델(Large Language Model)이 단일 턴의 완전히 명세된 지시에서 벗어나 다중 턴 대화로 전환될 때 성능이 평균 39퍼센트 하락함을 20만 건 이상의 모의 대화 실험으로 밝혔다.

이 저하는 기본 과제 수행 능력의 소폭 감소(약 15퍼센트)보다 최선·최악 경로 간 분산이 급증하는 비신뢰성 폭증(약 112퍼센트)에 기인하며, 초기 턴에서 성급한 가정을 세우고 자신의 이전 출력에 과도하게 의존하여 한 번 잘못된 경로로 들어서면 대화 안에서 회복하지 못하는 현상을 확인했다.

- **`coralstay` 실험 연결**: `Sigkill Foundry`가 장수 대화를 금지하고 프로세스 경계에서 깨끗한 문맥으로 재기동하는(원칙 P2·P3) 가장 강력한 최상위 학회 실증
- **학술 계보 (중복 축약 연결)**: 계보: Anthropic(2025–2026) '문맥 부패(Context Rot)' 및 Geoffrey Huntley `Ralph Wiggum` 루프의 학술적 증명

### EC-39. [NoLiMa: Long-Context Evaluation Beyond Literal Matching](https://arxiv.org/abs/2502.05167) (2025)

- **저자**: Ali Modarressi, Hanieh Deilamsalehy, Franck Dernoncourt, Trung Bui, Ryan A. Rossi, Seunghyun Yoon, Hinrich Schütze
- **게재처 · 심의**: Proceedings of the 42nd International Conference on Machine Learning (ICML 2025), PMLR Vol. 267, pp. 44554–44570 — **Peer-Reviewed (ICML 2025)**
- **식별자 · 외부 링크**: [`arXiv:2502.05167`](https://arxiv.org/abs/2502.05167) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2502.05167)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`claude-code-agile-hooks/context_hogs.py#L40`](https://github.com/coralstay/claude-code-agile-hooks/blob/main/hooks/context_hogs.py#L40) · [`doctree/AGENTS.md#L1-L10`](https://github.com/coralstay/doctree/blob/main/AGENTS.md#L1-L10) · 비문자적 장문맥 추론 붕괴 경고에 따라 대용량 문서 통째 주입을 피하고 context_hogs.py 토큰 감시·10줄 AGENTS.md를 두는 반증 근거.

- **핵심 수치 · 수식**: 128K 이상 장문맥을 표방한 13개 모델 평가; 대다수 모델이 32K 토큰 구간에서 단문맥(<1K) 기준선 대비 50% 미만으로 성능 하락; GPT-4o는 단문맥 99.3%에서 32K 구간 69.7%로 하락.

**핵심 발견**

기존의 건초 더미에서 바늘 찾기(Needle-in-a-Haystack) 평가가 질의와 정답 문장 사이의 표면적 어휘 일치에 의존해 대형 언어 모델(Large Language Model)의 장문 처리 능력을 과대평가한다는 문제를 지적하고, 어휘 중복을 최소화한 비문자적 평가 기준(NoLiMa)을 제안했다.

12만 8천 토큰 이상의 컨텍스트 창을 표방하는 13개 모델을 검증한 결과, 3만 2천 토큰 시점에서 대부분 모델의 성능이 1천 토큰 미만 기준선 대비 50퍼센트 이하로 급락했으며, 사고 연쇄(Chain-of-Thought) 기법으로도 이 격차를 해소하지 못했다.

- **`coralstay` 실험 연결**: 광고된 200k~1M 문맥 창을 믿고 문서·규칙·도구 스키마를 통째로 넣으면 안 되는 정량 근거(`Lost in the Middle` TACL 2024 심화)
- **학술 계보 (중복 축약 연결)**: 계보: Liu et al.(TACL 2024, [`DOI:10.1162/tacl_a_00638`](https://doi.org/10.1162/tacl_a_00638))의 위치 편향을 넘어 의미 추론 유효 문맥 상한을 규명

### EC-40. [Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks](https://arxiv.org/abs/2601.06007) (2026)

- **저자**: Prompt-Caching Evaluation Authors (2026)
- **게재처 · 심의**: arXiv preprint (cs.SE / cs.CL) — **Preprint · 미심사 (Jan 2026)**
- **식별자 · 외부 링크**: [`arXiv:2601.06007`](https://arxiv.org/abs/2601.06007) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2601.06007)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`agent-orchestrator/AgentRunner.java#L80`](https://github.com/coralstay/agent-orchestrator/blob/main/src/main/java/com/coralstay/orchestrator/agent/AgentRunner.java#L80) · [`coralstay-software-factory/02-원칙.md#L1`](https://github.com/coralstay/coralstay-software-factory/blob/main/design/1-%EC%A0%9C%EC%95%88%EC%84%9C/02-%EC%9B%90%EC%B9%99.md#L1) · 프롬프트 프리픽스 캐시 적중률·생존 기간 계측 및 최적화 코드는 전 저장소 0줄(AgentRunner.parseSession 미구현 스텁)이며, 잦은 프로세스 초기화의 비용 상충 경고 근거로만 존재.

- **핵심 수치 · 수식**: 프리픽스 캐시 유지 시 비용 41~80% 절감 · 최초 토큰 응답 시간(TTFT) 13~31% 단축 (coralstay-software-factory R-3 근거)

**핵심 발견**

OpenAI·Anthropic·Google 플랫폼의 장기 다중 턴 에이전트 작업에서 프롬프트 프리픽스 캐싱을 평가한 결과, 정적 지침과 도구 정의를 앞단에 고정하고 동적 도구 출력을 분리하지 않으면 캐시 블록이 깨져 비용과 최초 토큰 응답 시간(Time to First Token) 이득이 역전됨을 실증한다.

- **`coralstay` 실험 연결**: `Sigkill Foundry` 프로세스 강제 초기화의 대가(비용 하한)와 최적 초기화 주기 설계, Uber 1시간 대 5분 캐시 TTL 전략과 직결
- **학술 계보 (중복 축약 연결)**: 계보: `LLMs Get Lost in Multi-Turn`([`EC-38`](https://arxiv.org/pdf/2505.06120), 문맥 유지 비용)과 정반대 방향의 힘(문맥 초기화 비용)을 이루는 대칭 논문

### EC-41. [Underspecification does not imply Incoherence: The Risks of Semantic Collapse in Coding Models](https://arxiv.org/abs/2607.01953) (2026)

- **저자**: Cedric Richter, Mike Papadakis
- **게재처 · 심의**: arXiv Preprint (cs.SE, University of Luxembourg) — **Preprint · 미심사 (Univ. of Luxembourg 2026)**
- **식별자 · 외부 링크**: [`arXiv:2607.01953`](https://arxiv.org/abs/2607.01953) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2607.01953)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`requirements-engineering/vocabulary.py#L28-L45`](https://github.com/coralstay/requirements-engineering/blob/main/reqlint/domain/vocabulary.py#L28-L45) · [`requirements-engineering/ears.py#L31-L45`](https://github.com/coralstay/requirements-engineering/blob/main/reqlint/domain/ears.py#L31-L45) · req-lint(vocabulary.py·ears.py)가 정적 문서에서 모호어와 비구조화 요구사항을 차단하지만, 다중 턴 대화형 명확화 질문 생성기는 미구현.

- **핵심 수치 · 수식**: 유해한 의미 붕괴 발생 비율: HumanEval 과제 중 3% 초과, MBPP 과제 중 10% 초과, LiveCodeBench 과제 중 32%; 인위적 과소 명세 주입 시 개별 벤치마크에서 의미 붕괴 발생률이 최대 5.5배 증가.

**핵심 발견**

자연어 프롬프트가 과소 명세(모호·불완전·모순) 상태일 때 대형 언어 모델이 여러 번의 샘플링에서 서로 다른 비일관적 구현을 생성할 것이라는 기존 통념을 정면으로 반박한다.

실험 결과, 코딩 모델은 오히려 단일한 오해석에 고착되어 반복 실행에서도 일관되지만 의도와 어긋나는 코드를 출력하는 Detrimental Semantic Collapse (유해한 의미 붕괴)를 빈번히 일으킨다.

이로 인해 출력 간 불일치(비일관성)를 모호성 신호로 삼는 기존 군집화 기반 모호성 탐지 및 정확성 추정 기법들이 경고 없이 침묵 실패하는 구조적 한계를 드러낸다.

- **`coralstay` 실험 연결**: 대학 캡스톤 출발 질문('발화 의도 -> 결정론적 시스템') 및 `requirements-engineering` 모호어 차단(`req-lint` · EARS)의 직접 이론·실증 근거
- **학술 계보 (중복 축약 연결)**: 계보: Lahiri et al.(Microsoft Research, [`arXiv:2603.17150`](https://arxiv.org/abs/2603.17150)) *Intent Formalization* · `ClarifyGPT`(FSE 2024) · Dijkstra `EWD 667`(1978)

### EC-42. [Four Dark Corners of Requirements Engineering](https://doi.org/10.1145/237432.237434) (1997)

- **저자**: Pamela Zave, Michael Jackson
- **게재처 · 심의**: ACM Transactions on Software Engineering and Methodology (TOSEM), Vol. 6, No. 1, pp. 1-30 — **Peer-Reviewed Classic (ACM TOSEM 1997)**
- **식별자 · 외부 링크**: [`DOI:10.1145/237432.237434`](https://doi.org/10.1145/237432.237434) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`requirements-engineering/document_rules.py#L29-L100`](https://github.com/coralstay/requirements-engineering/blob/main/reqlint/rules/document_rules.py#L29-L100) · [`requirements-engineering/00-p0-foundational-standards-and-syntax.md#L1`](https://github.com/coralstay/requirements-engineering/blob/main/docs/00-p0-foundational-standards-and-syntax.md#L1) · req-lint가 목표-요구 추적성(OrphanGoalRule)과 식별자 유일성을 정적 검사하지만, 환경 가정(K)과 명세(S)로부터 요구(R)를 자동 연역 증명하는 형식 논리 증명기는 미구현.

- **핵심 수치 · 수식**: 요구공학 정형 완료 조건(논리적 귀결식): S, K ⊢ R (또는 S, D ⊢ R, S, W ⊨ R); 여기서 S = 기계-환경 경계 명세(Specification), K/D = 환경 도메인 지식·속성(Domain Knowledge/Properties), R = 환경 요구사항(Requirements).

**핵심 발견**

요구공학에서 오랫동안 모호하게 남겨졌던 네 가지 기초 문제(모든 기술은 내부 구현이 아니라 외부 환경 현상에 근거해야 함, 제어 정보의 명시적 구분, 도메인 지식과 명세 정제의 논리적 결합, 요구공학 완료 조건의 정형 정의)를 규명한다.

기계(소프트웨어)와 환경의 경계에서의 동작을 기술하는 Specification (명세, S), 기계와 무관하게 환경에 성립하는 Domain Knowledge (도메인 지식, K 또는 D), 환경에서 달성하고자 하는 Requirements (요구사항, R)를 엄격히 분리하고, 명세와 도메인 지식이 결합해 요구사항을 논리적으로 귀결(S, K ⊢ R)해야만 요구공학이 완료된다는 정형 기준을 확립했다.

- **`coralstay` 실험 연결**: 명세 주도 개발(SDD)·`requirements-engineering`·`doctree` 도메인 정본이 단순 프롬프트 엔지니어링을 대체해야 하는 요구공학 원전
- **학술 계보 (중복 축약 연결)**: 계보: Hoare(1969) 공리적 프로그래밍 · Mavin et al.(RE '09) EARS([`DOI:10.1109/RE.2009.9`](https://doi.org/10.1109/RE.2009.9)) · `Promptware Engineering`(TOSEM 2026, [`arXiv:2503.02400`](https://arxiv.org/abs/2503.02400))

---

## 기둥 8. 사각지대 — 장기 인공지능 코드 부채 · 인간 리뷰 병목 · 벤치마크 착시 · 자동화의 역설
*Blind Spots: Long-Term Artificial Intelligence Code Debt, Review Bottlenecks, Benchmark Illusion & Automation Irony*

> 실험 1·2가 놓치기 쉬운 장기 유지보수 부채, 숙련 개발자 생산성 역전, 병합 요청 검토 병목, 정적 벤치마크 암기 오염, 자동화 역설 및 인간 이론 구축 상실을 정면으로 다룬다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-43** | 2025 | `Preprint · 미심사` | [**Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity**](https://arxiv.org/abs/2507.09089) ([`arXiv:2507.09089`](https://arxiv.org/abs/2507.09089) · [**PDF**](https://arxiv.org/pdf/2507.09089)) | `반증·통제·대조 근거` ([`engineering-baselines/collector.py#L169`](https://github.com/coralstay/engineering-baselines/blob/main/cli_matrix/collector.py#L169)) | 성숙한 오픈소스 저장소의 숙련 핵심 유지보수자 16명(246개 실제 이슈) 무작위 대조 시험에서 AI 도구 사용 시 완료 시간이 오히려 +19% 증가했는데도 개발자들은 20% 빨라졌다고 착각함을 실증 |
| **EC-44** | 2026 | `Peer-Reviewed` | [**On the Use of Agentic Coding: An Empirical Study of Pull Requests on GitHub**](https://doi.org/10.1145/3798166) ([`DOI:10.1145/3798166`](https://doi.org/10.1145/3798166) (preprint: [`arXiv:2509.14745`](https://arxiv.org/abs/2509.14745)) · [**PDF**](https://arxiv.org/pdf/2509.14745)) | `반증·통제·대조 근거` ([`.github/catalog.json#L6-L31`](https://github.com/coralstay/.github/blob/main/rulesets/catalog.json#L6-L31)) | GitHub 실제 오픈소스 저장소에 제출된 자율 코딩 에이전트 병합 요청(Pull Request)를 대규모 실증 분석해 수용률·인간 수정 루프·리뷰 마찰 및 거절 원인을 정량 규명 |
| **EC-45** | 2026 | `Preprint · 미심사` | [**Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild**](https://arxiv.org/abs/2603.28592) ([`arXiv:2603.28592`](https://arxiv.org/abs/2603.28592) · [**PDF**](https://arxiv.org/pdf/2603.28592)) | `반증·통제·대조 근거` ([`refactoring-mechanical/preflight.py#L361-L428`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/preflight.py#L361-L428)) | 실제 야생 저장소의 AI 생성 코드를 대규모 종단 분석해 단기 통과 뒤에 누적되는 구조적 기술 부채·중복·유지보수성 침식을 계량화 |
| **EC-46** | 2026 | `Peer-Reviewed` | [**The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason**](https://doi.org/10.1145/3786583.3786882) ([`DOI:10.1145/3786583.3786882`](https://doi.org/10.1145/3786583.3786882) (preprint: [`arXiv:2506.12286`](https://arxiv.org/abs/2506.12286)) · [**PDF**](https://arxiv.org/pdf/2506.12286)) | `반증·통제·대조 근거` ([`settlebook/ArchitectureBoundaryTest.java#L88`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/test/java/com/settlebook/api/ArchitectureBoundaryTest.java#L88)) | 최신 대형 언어 모델이 정적 공개 벤치마크(`SWE-bench`)에서 추론이 아니라 학습 데이터 암기·오염에 크게 의존하며 미공개·신규 저장소에서 성능이 급락함을 입증(`The SWE-Bench Illusion`) |
| **EC-47** | 1983 | `Peer-Reviewed` | [**Ironies of Automation**](https://doi.org/10.1016/0005-1098%2883%2990046-8) ([`DOI:10.1016/0005-1098(83)90046-8`](https://doi.org/10.1016/0005-1098%2883%2990046-8)) | `반증·통제·대조 근거` ([`enclave-ssh-queue/ApprovalQueue.swift#L391`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/ApprovalQueue.swift#L391)) | 자동화가 진전될수록 일상 업무는 기계가 가져가고 인간에게는 가장 어렵고 예외적인 감시·비상 복구만 남는데, 정작 인간의 현장 숙련도는 감퇴해 실패 시 대응 불능에 빠지는 '자동화의 역설'을 정립 |
| **EC-48** | 1985 | `Peer-Reviewed` | [**Programming as Theory Building**](https://doi.org/10.1016/0165-6074%2885%2990032-8) ([`DOI:10.1016/0165-6074(85)90032-8`](https://doi.org/10.1016/0165-6074%2885%2990032-8)) | `반증·통제·대조 근거` ([`source-header/comment_rules.py#L68`](https://github.com/coralstay/source-header/blob/main/source_header_core/rules/comment_rules.py#L68)) | 프로그래밍의 본질은 소스 코드 파일 산출이 아니라 개발자 머릿속에 형성된 '프로그램의 살아 있는 이론(Theory)' 구축이며, 이 이론이 단절되면 코드 수정·진화가 붕괴함을 논증 |

### EC-43. [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089) (2025)

- **저자**: Joel Becker, Nate Rush, Beth Barnes, David Rein
- **게재처 · 심의**: arXiv preprint (METR Technical Report) — **Preprint · 미심사 (METR RCT 2025)**
- **식별자 · 외부 링크**: [`arXiv:2507.09089`](https://arxiv.org/abs/2507.09089) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2507.09089)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`engineering-baselines/collector.py#L169`](https://github.com/coralstay/engineering-baselines/blob/main/cli_matrix/collector.py#L169) · [`engineering-baselines/snapshot.py#L276`](https://github.com/coralstay/engineering-baselines/blob/main/cli_matrix/snapshot.py#L276) · [`workspace-audit/07-ai-durability-and-strategic-decision.md#L1-L75`](https://github.com/coralstay/workspace-audit/blob/main/docs/07-ai-durability-and-strategic-decision.md#L1-L75) · 체감 생산성 착각·검증 세금 경고를 반영해 cli-matrix와 6축 루브릭을 구현했으나, 벽시계 소요 시간·인간 마찰(축 6)은 수동 입력 슬롯(manual_required)이며 대조 실험 실측은 0건.

- **핵심 수치 · 수식**: 숙련 오픈소스 개발자 16명(대상 저장소 평균 5년 경험), 실제 과제 246건 무작위 대조 시험; 인공지능 허용 시 실제 완료 시간 +19% 지연(모형 설정별 신뢰구간 약 +2%~+39%); 사전 개발자 예측 -24% · 사후 개발자 체감 -20% · 외부 기계학습/경제학 전문가 예측 -38%/-39%와 정반대 결과; 교란 변수 약 20종 통제 검정.

**핵심 발견**

평균 5년 이상 해당 저장소에 기여한 숙련 오픈소스 개발자 16명이 실제 성숙 코드베이스의 과제 246건을 수행한 무작위 대조 실험(Randomized Controlled Trial)에서 Cursor Pro와 Claude 3.5 및 3.7 Sonnet 계열 도구의 생산성 영향을 계측하였다.

인공지능 도구 사용을 허용한 조건에서 실제 작업 완료 시간이 오히려 19% 증가했으나, 참여 개발자들은 실험 전 24% 단축을 예측했고 실험 후에도 20% 단축되었다고 오판하여 객관적 생산성과 주관적 인식 사이의 극심한 괴리를 드러냈다.

- **`coralstay` 실험 연결**: 실험 1·2 평가에서 체감 생산성 설문을 배제하고 객관적 벽시계 시간·검증 세금(Verification Tax)을 계측해야 하는 결정적 경고
- **학술 계보 (중복 축약 연결)**: 계보: Peng et al.(2023, +55.8%) 및 Cui et al.(*Management Science* 2026, +26.08%)의 초급·격리 과제 이득과 정면 대비

### EC-44. [On the Use of Agentic Coding: An Empirical Study of Pull Requests on GitHub](https://doi.org/10.1145/3798166) (2026)

- **저자**: Miku Watanabe, Hao Li, Yutaro Kashiwa, Brittany Reid, Hajimu Iida, Ahmed E. Hassan
- **게재처 · 심의**: ACM Transactions on Software Engineering and Methodology (TOSEM), 2026 (preprint: arXiv:2509.14745) — **Peer-Reviewed (ACM TOSEM 2026)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3798166`](https://doi.org/10.1145/3798166) (preprint: [`arXiv:2509.14745`](https://arxiv.org/abs/2509.14745)) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2509.14745)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`.github/catalog.json#L6-L31`](https://github.com/coralstay/.github/blob/main/rulesets/catalog.json#L6-L31) · [`coding-agent-git-commit-tool/prepare-commit-msg#L698`](https://github.com/coralstay/coding-agent-git-commit-tool/blob/main/hooks/prepare-commit-msg#L698) · AI 생성 병합 요청의 인간 리뷰 병목 실증을 근거로, 커밋 출처 트레일러 기록(prepare-commit-msg)과 초안 1회 검토 제한(rulesets/catalog.json)을 적용.

- **핵심 수치 · 수식**: 157개 오픈소스 프로젝트, Claude Code 기반 GitHub 병합 요청 567건 — 전체 병합률 83.8%(거절·미병합 16.2%), 병합 건 중 무수정 통과 54.9% 대 사람 수정 필요 45.1%

**핵심 발견**

157개 오픈소스 GitHub 프로젝트에서 Claude Code를 사용해 생성된 567건의 병합 요청(Pull Request)을 수집해 작업 유형, 병합률, 사람 수정 비율, 거절 사유를 실증 분석했다.

개발자들은 주로 리팩토링·문서화·테스트 작성에 에이전트를 활용했으며, 전체 병합 요청의 83.8%가 최종 병합(16.2% 미병합·거절)되었다.

그러나 병합된 건 가운데 사람 손길 없이 그대로 통합된 비율은 54.9%에 그쳤고, 나머지 45.1%는 버그 수정·문서 보완·저장소별 코딩 규약 맞춤 등 사람의 개입과 수정을 거쳤다.

거절된 병합 요청은 단순 구문 결함보다 유지관리자가 선호하지 않는 대안 해법, 지나치게 넓은 변경 범위, 빠른 코드베이스 변화로 인한 진부화, 암묵적 아키텍처·커뮤니티 규약 미준수가 핵심 원인이었다.

- **`coralstay` 실험 연결**: Google·Stripe·Ramp가 공통 보고한 '생성 속도 폭증 -> 인간 코드 리뷰 병목' 현상의 오픈소스 생태계 대규모 실증
- **학술 계보 (중복 축약 연결)**: 계보: Bacchelli & Bird(ICSE 2013, [`DOI:10.1109/ICSE.2013.6606617`](https://doi.org/10.1109/ICSE.2013.6606617)) · Rigby & Bird(FSE 2013) 현대 코드 리뷰 원전과 직결

### EC-45. [Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild](https://arxiv.org/abs/2603.28592) (2026)

- **저자**: Yue Liu, Ratnadira Widyasari, Yanjie Zhao, Ivana Clairine Irsan, Junkai Chen, David Lo
- **게재처 · 심의**: arXiv preprint (cs.SE; v1 March 2026, v3 October 2026) — **Preprint · 미심사 (March/Oct 2026)**
- **식별자 · 외부 링크**: [`arXiv:2603.28592`](https://arxiv.org/abs/2603.28592) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2603.28592)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`refactoring-mechanical/preflight.py#L361-L428`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/preflight.py#L361-L428) · [`workspace-audit/01-executive-metrics-and-structural-problems.md#L1`](https://github.com/coralstay/workspace-audit/blob/main/docs/01-executive-metrics-and-structural-problems.md#L1) · AI 코드 장기 부채 증가 실증을 근거로, 주기적 구조 감사(workspace-audit)와 행위 보존 리팩토링 준비도 검사(refactoring-mechanical)를 별도 운영.

- **핵심 수치 · 수식**: 검증 인공지능 작성 커밋 302,579건(v3 기준; v1 304,362건), GitHub 저장소 6,299개(v1 6,275개), 고유 결함 484,366~484,606건, 코드 스멜 비중 89.3%(v1 89.1%), 결함 유입 커밋 비율 도구별 7.5~14.8%(v3; v1 15%+), 최신 리비전(HEAD) 미수정 잔존율 22.7%(v1 24.2%)

**핵심 발견**

GitHub Copilot, Claude, Cursor, Gemini, Devin 등 5종의 주요 인공지능 코딩 도구가 작성한 30만 건 이상의 검증 커밋(6천여 개 GitHub 저장소)을 대상으로 커밋 전후 차분 정적 분석(JavaScript·TypeScript는 ESLint, Python은 Pylint, 다국어 보안·패턴은 Semgrep)을 수행하고, 유입된 각 결함을 최초 도입 커밋부터 저장소 최신 리비전(HEAD)까지 추적했다.

그 결과 총 48만 4천여 건의 고유 결함 가운데 코드 스멜(중복·미사용 코드·구조적 악취 등)이 약 89%로 압도적 비중을 차지했고, 도구별로 전체 커밋의 7.5~14.8%(v3 개정 기준; 초판 기준 15% 이상)가 최소 1건 이상의 결함을 유입했으며, 추적된 인공지능 유입 결함의 22.7%(초판 기준 24.2%)가 최신 리비전까지 전혀 수정되지 않고 장기 기술 부채로 생존했다.

- **`coralstay` 실험 연결**: GitClear(2024~2025, 리팩토링 비중 24.1%→9.5%) 및 OpenAI '가비지 컬렉션 에이전트' 필요성을 학술적으로 확증하는 사각지대 논문
- **학술 계보 (중복 축약 연결)**: 계보: Lehman(1980, *Proc. IEEE*, [`DOI:10.1109/PROC.1980.11805`](https://doi.org/10.1109/PROC.1980.11805)) 소프트웨어 진화 법칙(엔트로피 증가)의 AI 시대 확장

### EC-46. [The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason](https://doi.org/10.1145/3786583.3786882) (2026)

- **저자**: Shanchao Liang, Spandan Garg, Roshanak Zilouchian Moghaddam
- **게재처 · 심의**: ICSE-SEIP 2026 (Proceedings of the IEEE/ACM 48th International Conference on Software Engineering: Software Engineering in Practice), pp. 395–405 — **Peer-Reviewed (ICSE-SEIP 2026)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3786583.3786882`](https://doi.org/10.1145/3786583.3786882) (preprint: [`arXiv:2506.12286`](https://arxiv.org/abs/2506.12286)) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2506.12286)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`settlebook/ArchitectureBoundaryTest.java#L88`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/test/java/com/settlebook/api/ArchitectureBoundaryTest.java#L88) · [`settlebook/build.gradle.kts#L202`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/build.gradle.kts#L202) · [`engineering-baselines/experiment-rubric.md#L1`](https://github.com/coralstay/engineering-baselines/blob/main/docs/experiment-rubric.md#L1) · 벤치마크 오염 탐지기는 아니며, 공개 SWE-bench 대신 자체 신규 토이 서비스(settlebook·pdf-flow-server)와 독립 변이·아키텍처 게이트로 평가해야 한다는 타당도 근거(대조 실험 실행 0건).

- **핵심 수치 · 수식**: 저장소 접근 없이 이슈 설명만으로 버그 파일 경로 식별 정확도: SWE-bench 포함 과제 최대 76% 대 외부 저장소 과제 최대 53%(약 23%p 격차); 정답 함수 원문 재현 연속 5-gram 일치율: SWE-bench Verified/Full 최대 35% 대 외부 유사 벤치마크 최대 18%

**핵심 발견**

대형 언어 모델의 추론과 암기를 분리하기 위해 두 가지 핵심 진단 과제를 설계해 SWE-bench Verified·Full과 외부 미포함 저장소 및 유사 코딩 벤치마크를 비교했다.

첫째, 저장소 디렉터리 구조나 코드 접근 없이 GitHub 이슈 설명 텍스트만으로 버그가 있는 파일 경로를 맞추게 한 결과, 최신 모델은 SWE-bench 포함 과제에서 최대 76% 정확도를 기록했으나 SWE-bench에 포함되지 않은 외부 저장소 과제에서는 최대 53%로 약 23%p 급락했다.

둘째, 이슈 설명과 현재 파일 문맥만으로 정답 함수를 재현하게 했을 때 연속 5-gram 원문 일치율이 SWE-bench Verified·Full에서는 최대 35%에 달한 반면, 다른 유사 코딩 벤치마크에서는 최대 18%로 절반 수준에 그쳐 인스턴스·저장소 수준의 데이터 오염과 암기 편향을 실증했다.

- **`coralstay` 실험 연결**: `coralstay`가 공개 벤치마크 점수 대신 자체 토이 서비스(`settlebook`·`pdf-flow-server`)와 신규 과제로 실험 1·2를 검증해야 하는 타당도 근거
- **학술 계보 (중복 축약 연결)**: 계보: Thomas & Uminsky(*Patterns* 2022, [`DOI:10.1016/j.patter.2022.100476`](https://doi.org/10.1016/j.patter.2022.100476)) · `AI Agents That Matter`(TMLR 2025, [`arXiv:2407.01502`](https://arxiv.org/abs/2407.01502))

### EC-47. [Ironies of Automation](https://doi.org/10.1016/0005-1098%2883%2990046-8) (1983)

- **저자**: Lisanne Bainbridge
- **게재처 · 심의**: Automatica (Vol. 19, No. 6, pp. 775–779) — **Peer-Reviewed Classic (Automatica 1983)**
- **식별자 · 외부 링크**: [`DOI:10.1016/0005-1098(83)90046-8`](https://doi.org/10.1016/0005-1098%2883%2990046-8) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`enclave-ssh-queue/ApprovalQueue.swift#L391`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/ApprovalQueue.swift#L391) · [`.github/0002-copilot-quota-fallback-and-review-separation.md#L1`](https://github.com/coralstay/.github/blob/main/docs/adr/0002-copilot-quota-fallback-and-review-separation.md#L1) · 자동화 역설(인간 감시 저하) 경고에 따라 고위험 경로 인간 직접 검토(ADR-0002)와 물리적 Touch ID 승인(ApprovalQueue)을 유지하는 이론 근거.

- **핵심 수치 · 수식**: 핵심 구조 법칙: 과업의 쉽고 반복적인 부분을 자동화할수록 인간에게는 더 어려운 비정상 상황 인계와 수동적 감시 업무만 남음; 자동화 신뢰도가 높을수록 운영자의 실전 숙련 빈도가 줄어들어 숙련 감퇴와 드문 장애 시 루프 밖 복구 지연이 누적됨.

**핵심 발견**

설계자가 인간 오류와 노동을 줄이려고 자동화를 도입할수록 오히려 더 심각한 인간 오류와 운영 난제를 만들어낸다는 자동화의 역설을 정립하였다.

자동화가 처리하기 쉬운 일상 과업을 가져가면 인간은 자동화할 수 없는 가장 어렵고 비정상적인 예외 처리와 수동적 감시(Monitoring)만 떠안게 되며, 평소 연습 기회 상실로 수동·인지 기술과 시스템 정신 모델이 퇴화하고 희소한 이상 징후에 대한 지속적 경계 유지가 심리적으로 불가능해져, 결과적으로 자동화 신뢰도가 높을수록 비상 개입은 더 어려워짐을 밝혔다.

- **`coralstay` 실험 연결**: 에이전트 자율성이 높아질수록 인간 리뷰어의 자동화 안일함(Automation Complacency)과 장애 복구 역량 저하가 치명적 리스크가 됨을 경고
- **학술 계보 (중복 축약 연결)**: 계보: Parasuraman & Riley(1997) · Parasuraman & Manzey(2010, *Human Factors*, [`DOI:10.1177/0018720810376055`](https://doi.org/10.1177/0018720810376055))으로 실증 계승

### EC-48. [Programming as Theory Building](https://doi.org/10.1016/0165-6074%2885%2990032-8) (1985)

- **저자**: Peter Naur
- **게재처 · 심의**: Microprocessing and Microprogramming, Vol. 15, Issue 5, pp. 253-261 — **Peer-Reviewed Classic (Microprocessing 1985)**
- **식별자 · 외부 링크**: [`DOI:10.1016/0165-6074(85)90032-8`](https://doi.org/10.1016/0165-6074%2885%2990032-8) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`source-header/comment_rules.py#L68`](https://github.com/coralstay/source-header/blob/main/source_header_core/rules/comment_rules.py#L68) · [`workspace-audit/07-ai-durability-and-strategic-decision.md#L1-L75`](https://github.com/coralstay/workspace-audit/blob/main/docs/07-ai-durability-and-strategic-decision.md#L1-L75) · 인간 프로그램 이론 구축 단절을 경고하는 고전 원전으로 직접적 런타임 검증기는 없으나, source-header의 [왜][동작][확인][한계] 4절(Q001)·하단 노트(N001) 강제가 보조 규율로 작동.

- **핵심 수치 · 수식**: 내부 프로그램 이론의 3대 역량(현실 세계 매핑 · 설계 근거 설명 · 일관된 변경 대응); 구조 붕괴 메커니즘: 프로그램 이론 부재 상태의 수정 -> 부조화 패치 누적 -> 아키텍처 붕괴.

**핵심 발견**

프로그래밍의 본질은 소스 코드 텍스트나 문서를 생산하는 작업이 아니라, 시스템이 현실 세계의 문제를 어떻게 해결하는지에 관한 일관된 정신적 이론(Theory)을 구축하는 활동이라고 정의했다.

저자는 이 이론이 단순한 텍스트 문서를 초월하여 세 가지 능력—현실 세계 사안과 프로그램의 대응 설명, 현재 구조가 선택된 설계 근거 제시, 새로운 변경 요구에 일관되게 대응하는 능력—으로 나타난다고 밝혔다.

원래 이론을 공유하지 못한 수정자가 코드 텍스트만 국소적으로 고치기 시작하면 불협화음 패치가 누적되어 프로그램의 구조적 부패(Decay)와 사멸이 발생한다.

이는 인간이나 기계가 검증 가능한 설계 이론을 보존하지 않은 채 인공지능이 코드를 양산·수정할 때 코드베이스가 빠르게 붕괴하는 이유를 정확히 설명한다.

- **`coralstay` 실험 연결**: OpenAI의 '인간 코드 0줄' 하네스 공학이나 무인 소프트웨어 공장이 부딪히는 궁극적 한계(인간 이해 상실 및 소유권 공동화)를 꿰뚫는 철학 원전
- **학술 계보 (중복 축약 연결)**: 계보: `enclave-ssh-queue` 3~5파일 슬라이싱 및 인간 아키텍트 검증 관문을 유지해야 하는 근본 이유

---

## 기둥 9. 기계적 · 도메인 리팩토링 · 경량 형식 검증 · 결정론적 시뮬레이션
*Mechanical & Domain Refactoring, Lightweight Formal Verification & Deterministic Simulation*

> `refactoring-mechanical`의 행위 100% 보존 구조 정리와 `refactoring-domain`의 반례 주도 이중 진화 루프(`TLA+`/`Quint`·`Alloy`·`Lean 4`·`Z3`·시드 재현 차분 오라클)를 뒷받침하는 리팩토링·경량 형식 검증·결정론적 시뮬레이션 원전을 모은다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-49** | 2024 | `Peer-Reviewed` | [**EM-Assist: Safe Automated ExtractMethod Refactoring with LLMs**](https://doi.org/10.1145/3663529.3663803) ([`DOI:10.1145/3663529.3663803`](https://doi.org/10.1145/3663529.3663803); [`arXiv:2405.20551`](https://arxiv.org/abs/2405.20551) · [**PDF**](https://arxiv.org/pdf/2405.20551)) | `부분·변형 구현` ([`refactoring-mechanical/advisor.py#L32-L96`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/advisor.py#L32-L96)) | 대형 언어 모델의 리팩토링 제안에 통합 개발 환경 정적 분석·행위 보존 검증과 순위화를 결합해 안전한 메서드 추출 자동화와 높은 개발자 수용성을 입증 |
| **EC-50** | 2012 | `Peer-Reviewed` | [**How We Refactor, and How We Know It**](https://doi.org/10.1109/TSE.2011.41) ([`DOI:10.1109/TSE.2011.41`](https://doi.org/10.1109/TSE.2011.41)) | `반증·통제·대조 근거` ([`refactoring-mechanical/preflight.py#L361-L428`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/preflight.py#L361-L428)) | 13,000명 이상 개발자와 24만 건 이상 리팩토링 이력 분석으로 실제 리팩토링의 압도적 다수가 비도구적 수동 편집이며 기능 변경과 뒤섞여(Floss Refactoring) 검증이 누락됨을 실증 |
| **EC-51** | 2024 | `Peer-Reviewed` | [**Cedar: A New Language for Expressive, Fast, Safe, and Analyzable Authorization**](https://doi.org/10.1145/3649835) ([`DOI:10.1145/3649835`](https://doi.org/10.1145/3649835); [`arXiv:2403.04651`](https://arxiv.org/abs/2403.04651) · [**PDF**](https://arxiv.org/pdf/2403.04651)) | `부분·변형 구현` ([`refactoring-domain/oracle.py#L548-L580`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/oracle.py#L548-L580)) | 전체 구현 코드를 직접 증명하는 대신 작고 검증된 `Lean 4` 형식 명세 오라클과 대규모 차분 랜덤 테스트를 결합하는 검증 주도 개발(Verification-Guided Development)의 산업 실효성을 확립 |
| **EC-52** | 2015 | `Peer-Reviewed` | [**How Amazon Web Services Uses Formal Methods**](https://doi.org/10.1145/2699417) ([`DOI:10.1145/2699417`](https://doi.org/10.1145/2699417) · [**PDF**](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf)) | `설계·규격·테스트·실험` ([`refactoring-domain/oracle.py#L313-L360`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/oracle.py#L313-L360)) | `TLA+` 상태 머신·불변식 모델 검사를 프로덕션 클라우드 핵심 설계(S3·DynamoDB·EBS)에 적용해 일반 테스트·리뷰가 놓치는 심층 동시성·상태 전이 결함을 실무 엔지니어가 2~3주 학습으로 적발함을 입증 |
| **EC-53** | 2021 | `Peer-Reviewed` | [**FoundationDB: A Distributed Unbundled Transactional Key Value Store**](https://doi.org/10.1145/3448016.3457559) ([`DOI:10.1145/3448016.3457559`](https://doi.org/10.1145/3448016.3457559) · [**PDF**](https://www.foundationdb.org/files/fdb-paper.pdf)) | `부분·변형 구현` ([`refactoring-domain/probe.py#L464-L492`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/probe.py#L464-L492)) | 시계·난수·네트워크·디스크의 모든 비결정성을 추상화해 다중 노드 분산 클러스터 전체를 단일 프로세스·단일 시드로 100% 재현 실행하는 결정론적 시뮬레이션 테스팅(`DST`) 패러다임을 정립 |

### EC-49. [EM-Assist: Safe Automated ExtractMethod Refactoring with LLMs](https://doi.org/10.1145/3663529.3663803) (2024)

- **저자**: Dorin Pomian, Abhiram Bellur, Malinda Dilhara, Zarina Kurbatova, Egor Bogomolov, Andrey Sokolov, Timofey Bryksin, Danny Dig
- **게재처 · 심의**: Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering (FSE Companion 2024), pp. 582-586 — **Peer-Reviewed (ACM FSE Companion 2024)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3663529.3663803`](https://doi.org/10.1145/3663529.3663803); [`arXiv:2405.20551`](https://arxiv.org/abs/2405.20551) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2405.20551)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`refactoring-mechanical/advisor.py#L32-L96`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/advisor.py#L32-L96) · [`refactoring-mechanical/verifier.py#L168-L203`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/verifier.py#L168-L203) · 외부 대형 언어 모델 조언자 JSON의 전략 선택을 결정론적 선행조건으로 검증하고 전후 테스트를 비교할 뿐, 통합 개발 환경 네이티브 추상 구문 트리 기반 자동 메서드 추출(ExtractMethod)은 미구현.

- **핵심 수치 · 수식**: IntelliJ IDEA 플러그인 4단계 파이프라인(LLM 제안 -> 정적 안전 검증·보정 -> 순위화 -> IDE 네이티브 실행); 기존 정적 분석 단독 도구 대비 상위 5개 재현율 대폭 향상; 실무 개발자 사용성 평가 긍정 응답 ~94.4%.

**핵심 발견**

대형 언어 모델이 제안한 메서드 추출 후보를 그대로 적용하면 구문 오류나 행위 변경 회귀가 발생하므로, 통합 개발 환경(Integrated Development Environment)의 결정론적 전제조건 검사·구문 보정·네이티브 리팩토링 엔진을 결합한 하이브리드 파이프라인을 설계했다.

실제 오픈소스 저장소의 대규모 리팩토링 이력 평가에서 순수 정적 분석 도구보다 높은 재현율을 달성하면서 행위 보존 안전성을 유지했다.

- **`coralstay` 실험 연결**: `dev-tools/refactoring-mechanical`이 행위 100% 보존 기계적 리팩토링에서 언어 모델과 결정론적 린터·정적 분석 검증 게이트를 결합하는 직접 실증 근거
- **학술 계보 (중복 축약 연결)**: 계보: Fowler(2018) *Refactoring 2nd Ed.*, Murphy-Hill et al.(IEEE TSE 2012, [`EC-50`](https://doi.org/10.1109/TSE.2011.41))의 도구 불신 문제를 LLM+정적 검증 결합으로 보완

### EC-50. [How We Refactor, and How We Know It](https://doi.org/10.1109/TSE.2011.41) (2012)

- **저자**: Emerson Murphy-Hill, Chris Parnin, Andrew P. Black
- **게재처 · 심의**: IEEE Transactions on Software Engineering (TSE), Vol. 38, No. 1, pp. 5-18 (extended from ICSE 2009 Best Paper) — **Peer-Reviewed Classic (IEEE TSE 2012 / ICSE 2009 Best Paper)**
- **식별자 · 외부 링크**: [`DOI:10.1109/TSE.2011.41`](https://doi.org/10.1109/TSE.2011.41) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`refactoring-mechanical/preflight.py#L361-L428`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/preflight.py#L361-L428) · [`refactoring-mechanical/session.py#L176-L288`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/session.py#L176-L288) · 수동 치실 리팩토링 실증 조사 논문으로 직접 구현 알고리즘은 없으며, refactoring-mechanical의 0~4단계 순서·L0~L3 준비도 강제 게이트의 배경 근거로 연결됨.

- **핵심 수치 · 수식**: 4개 대규모 데이터셋 삼각 검증: 13,000+ 개발자, 240,000+ 도구 리팩토링 기록, 2,500+ 개발자 시간 세밀 IDE 로그, 3,400+ 버전 관리 커밋 분석; 개발자는 도구가 있어도 빈번히 수동 리팩토링하며 기능 수정과 구조 정리를 한 커밋에 혼재.

**핵심 발견**

소프트웨어 공학 연구가 가정하던 '별도 단계에서 자동 도구를 쓰는 순수 리팩토링'과 달리, 현업 개발자는 기능 변경 중 수동으로 구조를 고치는 치실 리팩토링(Floss Refactoring)을 수행하며 자동 리팩토링 도구를 불신·회피한다는 사실을 4종 대규모 실증 데이터로 밝혔다. 또한 커밋 로그·설문·IDE 로그 각 관측 기법의 편향 한계를 정량 비교했다.

- **`coralstay` 실험 연결**: `refactoring-mechanical`과 `refactoring-domain`을 기계적 구조 정리(행위 100% 보존)와 도메인 로직 변경으로 엄격 분리하고 테스트 준비도(`L0`~`L3`)를 선행 강제하는 실증 원전
- **학술 계보 (중복 축약 연결)**: 계보: Kent Beck *Tidy First?* 및 `freeride/coding-style-refactoring-principles` 카타 수련의 실증적 근거

### EC-51. [Cedar: A New Language for Expressive, Fast, Safe, and Analyzable Authorization](https://doi.org/10.1145/3649835) (2024)

- **저자**: Joseph W. Cutler, Craig Disselkoen, Aaron Eline, Shaobo He, Kyle Headley, Michael Hicks, Kesha Hietala, Eleftherios Ioannidis, John Kastner, Anwar Mamat, Darin McAdams, Matt McCutchen, Neha Rungta, Emina Torlak, Andrew M. Wells
- **게재처 · 심의**: Proceedings of the ACM on Programming Languages (PACMPL), Vol. 8, Issue OOPSLA1, Article 129, pp. 670-697 (OOPSLA 2024) — **Peer-Reviewed (ACM OOPSLA 2024)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3649835`](https://doi.org/10.1145/3649835); [`arXiv:2403.04651`](https://arxiv.org/abs/2403.04651) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2403.04651)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`refactoring-domain/oracle.py#L548-L580`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/oracle.py#L548-L580) · [`refactoring-domain/Oracle.lean#L1-L35`](https://github.com/coralstay/refactoring-domain/blob/main/templates/Oracle.lean#L1-L35) · oracle.py가 시드 기반 줄 단위 JSON 차분 랜덤 테스트와 반례 원장 기록을 구현했으나, 프로덕션 Lean 4 도메인 오라클은 없고 templates/Oracle.lean만 고정 문자열을 출력하는 35줄 미컴파일 스켈레톤 상태.

- **핵심 수치 · 수식**: AWS Verified Permissions / Amazon Verified Access 프로덕션 인가 언어; `Lean 4` 형식 모델에서 안전성·분석 가능성 정리 증명 + Rust 프로덕션 엔진 대비 수백만 건 차분 랜덤 테스트(Differential Random Testing)로 구현 동치성 연속 검증.

**핵심 발견**

애플리케이션 코드와 분리된 선언적 인가 정책 언어 Cedar를 설계하고, 핵심 평가기·검증기를 `Lean 4` 정리 증명기 안에서 형식 모델링해 타입 안전성과 자동 분석 건전성을 증명했다.

이어 실제 고성능 Rust 구현체는 무거운 전 코드 형식 증명 대신 `Lean 4` 실행 가능 모델과의 대규모 차분 랜덤 테스트로 검증함으로써, 증명 유지 비용을 억제하면서도 높은 신뢰성을 확보했다.

- **`coralstay` 실험 연결**: `dev-tools/refactoring-domain`이 전 코드 증명(`Dafny`)의 취약성을 피하고 소형 `Lean 4` 오라클(`templates/Oracle.lean`) + 대량 줄 단위 `JSON` 차분 테스트를 채택한 직접 원전
- **학술 계보 (중복 축약 연결)**: 계보: de Moura & Bjørner(TACAS 2008, `Z3`, [`DOI:10.1007/978-3-540-78800-3_24`](https://doi.org/10.1007/978-3-540-78800-3_24)) SMT 기반 정책 분석과 직결

### EC-52. [How Amazon Web Services Uses Formal Methods](https://doi.org/10.1145/2699417) (2015)

- **저자**: Chris Newcombe, Tim Rath, Fan Zhang, Bogdan Munteanu, Marc Brooker, Michael Deardeuff
- **게재처 · 심의**: Communications of the ACM, Vol. 58, No. 4, pp. 66-73 (2015) — **Peer-Reviewed Classic (CACM 2015)**
- **식별자 · 외부 링크**: [`DOI:10.1145/2699417`](https://doi.org/10.1145/2699417) · [**공개 원문 PDF 바로 열기 (Amazon Science)**](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`설계·규격·테스트·실험`** — [`refactoring-domain/oracle.py#L313-L360`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/oracle.py#L313-L360) · [`refactoring-domain/spec.tla#L1-L47`](https://github.com/coralstay/refactoring-domain/blob/main/templates/spec.tla#L1-L47) · [`refactoring-domain/spec.qnt#L1-L45`](https://github.com/coralstay/refactoring-domain/blob/main/corpus/refactoring-domain/dr-quint-spec-001/repo/spec.qnt#L1-L45) · [`refactoring-domain/check_z3_equiv.py#L1-L32`](https://github.com/coralstay/refactoring-domain/blob/main/corpus/refactoring-domain/dr-z3-equiv-001/repo/check_z3_equiv.py#L1-L32) · 프로덕션 서비스에 적용된 TLA+·Quint·Alloy 명세는 0건이며, refactoring-domain에 외부 검증기 호출 래퍼(_run_external_verifier)·4상태 스켈레톤 템플릿·장난감 코퍼스 픽스처만 존재.

- **핵심 수치 · 수식**: AWS S3·DynamoDB·EBS 등 핵심 분산 프로토콜 적용; 엔지니어 `TLA+` 학습·초기 명세 작성 2~3주 소요; 기존 설계 리뷰·부하 테스트를 통과한 다단계 장애·복제 경합 반례 다수 조기 적발 및 공격적 최적화 안전성 확보.

**핵심 발견**

산문 설계서와 순서도는 모호한 비약을 숨기고, 완성 코드는 세부 구현이 너무 많아 상태 공간 탐색이 어렵다. AWS 엔지니어들은 `TLA+`로 핵심 프로토콜과 상태 전이 불변식을 수백 줄로 형식화하고 모델 검사기(`TLC`)로 반례를 자동 탐색해, 인간의 직관과 통상적 통합 테스트로 찾을 수 없는 다중 장애 교차 결함을 배포 전에 차단했으며, 전체 구현이 아닌 핵심 설계 모델에 집중할 때 투자 대비 효과가 극대화됨을 보고했다.

- **`coralstay` 실험 연결**: `dev-tools/refactoring-domain`이 순수 도메인 코어 분리 후 `TLA+`/`Quint`(`templates/spec.tla`, `spec.qnt`)와 `Alloy` 관계형 반례 탐색을 결합한 산업 원전
- **학술 계보 (중복 축약 연결)**: 계보: Daniel Jackson(CACM 2019, `Alloy`, [`DOI:10.1145/3338843`](https://doi.org/10.1145/3338843)) 경량 관계형 모델 검사와 함께 2대 실용 형식 명세 축 형성

### EC-53. [FoundationDB: A Distributed Unbundled Transactional Key Value Store](https://doi.org/10.1145/3448016.3457559) (2021)

- **저자**: Jingyu Zhou, Meng Xu, Alexander Shraer, Bala Namasivayam, Alex Miller, Evan Tschannen, Steve Atherton, Andrew J. Beamon, Rusty Sears, John Leach, Dave Rosenthal, Xin Dong, Will Wilson, Ben Collins, David Scherer, Alec Grieser, Young Liu, Alvin Moore, Bhaskar Muppana, Xiaoge Su, Vishesh Yadav
- **게재처 · 심의**: Proceedings of the 2021 ACM SIGMOD International Conference on Management of Data (SIGMOD 2021), pp. 2653-2666 — **Peer-Reviewed (ACM SIGMOD 2021)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3448016.3457559`](https://doi.org/10.1145/3448016.3457559) · [**공개 원문 PDF 바로 열기 (FoundationDB)**](https://www.foundationdb.org/files/fdb-paper.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`refactoring-domain/probe.py#L464-L492`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/probe.py#L464-L492) · [`refactoring-domain/oracle.py#L443-L474`](https://github.com/coralstay/refactoring-domain/blob/main/refactoring_domain/oracle.py#L443-L474) · [`troubleshooting/secretive_repro.py#L1-L390`](https://github.com/coralstay/troubleshooting/blob/main/troubleshooting-1/secretive_repro.py#L1-L390) · 비결정성 5요소 정적 스캐너(probe.py)와 random.Random 시드 단일 함수 재실행(oracle.py)만 구현했으며, 네트워크·디스크·시계·장애 주입을 모사하는 분산 결정론적 시뮬레이션 런타임은 미구현.

- **핵심 수치 · 수식**: 비동기 코루틴 런타임(`Flow`) 위 단일 물리 OS 프로세스 결정론적 시뮬레이션; 누적 ~1조(1 Trillion) CPU-시간 상당 시뮬레이션·매일 수만 건 장애 주입 실행; 실-모의 시간 비율 약 10:1; 단일 난수 시드로 모든 장애·파티션·재정렬 버그 100% 결정론 재현.

**핵심 발견**

분산 트랜잭션 저장소에서 프로세스 충돌, 디스크 손상, 네트워크 분할, 패킷 재정렬이 겹쳐 발생하는 희귀 버그는 실클러스터에서 재현이 거의 불가능하다.

FoundationDB는 모든 외부 입출력·시간·난수원을 결정론적 인터페이스로 격리해, 전체 클러스터와 장애 주입기를 단일 스레드 시뮬레이터 안에서 실행함으로써 발견된 모든 반례를 단 하나의 시드 값으로 100% 재현하고 회귀 테스트에 영구 편입했다.

- **`coralstay` 실험 연결**: `dev-tools/refactoring-domain`의 도메인 코어 비결정성 5요소 감사(`NONDET-01`~`05`), 영구 `seeds.jsonl` 선행 재실행, `troubleshooting` 재현 스크립트 원리의 직계 원전
- **학술 계보 (중복 축약 연결)**: 계보: `TigerBeetle` 결정론적 시뮬레이션 및 `QuickCheck`([`DOI:10.1145/351240.351266`](https://doi.org/10.1145/351240.351266)) 속성 기반 반례 축소와 직결

---

## 기둥 10. 커널 `eBPF` 관측 · 꼬리 지연 · 점진적 카나리 배포 안전성
*Kernel eBPF Observability, Tail Latency & Progressive Canary Deployment Safety*

> `ebpf-wire-to-code-tracer`(`kray`)의 `L2 XDP~L7 Uprobe` 나노초 지연 추적과 `canary-rollout-lab`의 점진적 트래픽 전환·표본 비율 불일치(`SRM`)·자동 롤백 안전성을 뒷받침하는 시스템·네트워킹·클라우드 배포 원전을 모은다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-54** | 2013 | `Peer-Reviewed` | [**The Tail at Scale**](https://doi.org/10.1145/2408776.2408794) ([`DOI:10.1145/2408776.2408794`](https://doi.org/10.1145/2408776.2408794)) | `부분·변형 구현` ([`ebpf-wire-to-code-tracer/kray_always_on.h#L32-L41`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/progs/kray_always_on.h#L32-L41)) | 병렬 팬아웃 구조에서는 개별 서버의 1% 꼬리 지연(`p99`)이 100대 호출 시 전체 요청의 63%(`1 - 0.99^100`)를 지연시키므로 평균이 아닌 `p99`/`p99.9` 꼬리 지연 관측과 격리가 핵심임을 확립 |
| **EC-55** | 2018 | `Peer-Reviewed` | [**The eXpress Data Path: Fast Programmable Packet Processing in the Operating System Kernel**](https://doi.org/10.1145/3281411.3281443) ([`DOI:10.1145/3281411.3281443`](https://doi.org/10.1145/3281411.3281443) · [**PDF**](https://raw.githubusercontent.com/tohojo/xdp-paper/master/xdp-the-express-data-path.pdf)) | `직접 구현` ([`ebpf-wire-to-code-tracer/tracer_l2_xdp.bpf.c#L136-L352`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/progs/tracer_l2_xdp.bpf.c#L136-L352)) | 리눅스 네트워크 드라이버 수신 지점에서 커널 `sk_buff` 할당 이전에 `eBPF` 검증 프로그램을 실행해 커널 안전성과 고속 프로그래밍 가능 패킷 처리(`XDP`)를 양립시킴을 입증 |
| **EC-56** | 2023 | `Peer-Reviewed` | [**Network-Centric Distributed Tracing with DeepFlow: Troubleshooting Your Microservices in Zero Code**](https://doi.org/10.1145/3603269.3604823) ([`DOI:10.1145/3603269.3604823`](https://doi.org/10.1145/3603269.3604823)) | `부분·변형 구현` ([`ebpf-wire-to-code-tracer/tracer_l2_xdp.bpf.c#L136`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/progs/tracer_l2_xdp.bpf.c#L136)) | 애플리케이션 코드 계측 없이 리눅스 `eBPF` 시스템 콜·커널 네트워크 훅만으로 요청 전파 경로와 네트워크-애플리케이션 지연 경계를 자동 상관 추적(`DeepFlow`)할 수 있음을 입증 |
| **EC-57** | 2020 | `Peer-Reviewed` | [**Gandalf: An Intelligent, End-To-End Analytics Service for Safe Deployment in Large-Scale Cloud Infrastructure**](https://www.usenix.org/conference/nsdi20/presentation/li) ([USENIX NSDI '20, pp. 389-402](https://www.usenix.org/conference/nsdi20/presentation/li) · [**PDF**](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf)) | `부분·변형 구현` ([`canary-rollout-lab/canary_rollout.py#L387-L536`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py#L387-L536)) | 대규모 클라우드 점진적 배포에서 시공간 결함 상관·앙상블 순위화·자동 중단/롤백 엔진(`Gandalf`)으로 결함 배포를 초기 단계에 차단해 대규모 장애 0건을 달성한 프로덕션 실증 |
| **EC-58** | 2019 | `Peer-Reviewed` | [**Diagnosing Sample Ratio Mismatch in Online Controlled Experiments: A Taxonomy and Rules of Thumb for Practitioners**](https://doi.org/10.1145/3292500.3330722) ([`DOI:10.1145/3292500.3330722`](https://doi.org/10.1145/3292500.3330722)) | `반증·통제·대조 근거` ([`canary-rollout-lab/canary_rollout.py#L387-L536`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py#L387-L536)) | 카나리·온라인 통제 실험에서 기대 트래픽 분할 비율과 실제 관측 표본 비율의 괴리(표본 비율 불일치, `SRM`)를 카이제곱 검정으로 선행 차단하지 않으면 모든 사후 지표 판정이 무효화됨을 체계화 |

### EC-54. [The Tail at Scale](https://doi.org/10.1145/2408776.2408794) (2013)

- **저자**: Jeffrey Dean, Luiz André Barroso
- **게재처 · 심의**: Communications of the ACM, Vol. 56, No. 2, pp. 74-80 (2013) — **Peer-Reviewed Classic (CACM 2013)**
- **식별자 · 외부 링크**: [`DOI:10.1145/2408776.2408794`](https://doi.org/10.1145/2408776.2408794) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`ebpf-wire-to-code-tracer/kray_always_on.h#L32-L41`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/progs/kray_always_on.h#L32-L41) · [`ebpf-wire-to-code-tracer/daemon_hist.h#L40-L75`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/daemon/daemon_hist.h#L40-L75) · [`canary-rollout-lab/canary_rollout.py#L364-L384`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py#L364-L384) · 커널 내 log2 지연 히스토그램·p99/p99.9 백분위수·꼬리 스파이크 선별(kray)과 카나리 p95 판정(canary-rollout-lab)을 구현했으나, 논문의 완화 기법인 헤지 요청(Hedged Requests)이나 연계 요청은 미구현.

- **핵심 수치 · 수식**: 단일 서버 1% 확률 지연 시 $N=100$ 팬아웃 전체 지연 확률 $1 - 0.99^{100} \approx 63.4\%$; 공유 자원 경합·가비지 컬렉션·큐잉·전력 관리가 꼬리 지연 유발; 헤지 요청(Hedged Requests)·연계 요청(Tied Requests)·미세 파티셔닝으로 꼬리 절단.

**핵심 발견**

대규모 온라인 서비스에서 개별 노드의 드문 지연 급등(1% 또는 0.1%)은 다수 노드를 팬아웃 호출하는 순간 대다수 사용자 요청의 응답 시간을 지배한다. 저자들은 평균 지연 대신 `p99`/`p99.9` 백분위수 관측의 필수성과, 근본 원인 제거만으로 없앨 수 없는 변동성을 헤지 요청·우선순위 큐·선택적 재시도로 흡수하는 시스템을 정리했다.

- **`coralstay` 실험 연결**: `ebpf-wire-to-code-tracer`(`kray`)의 상시 커널 히스토그램·꼬리 이상치 포착 및 `canary-rollout-lab`의 `p95`/`p99` 지연 가드레일 설계 원전
- **학술 계보 (중복 축약 연결)**: 계보: DeCandia et al.(SOSP 2007, Amazon Dynamo 99.9 백분위수 SLA)과 함께 프로덕션 꼬리 지연 관측 원전

### EC-55. [The eXpress Data Path: Fast Programmable Packet Processing in the Operating System Kernel](https://doi.org/10.1145/3281411.3281443) (2018)

- **저자**: Toke Høiland-Jørgensen, Jesper Dangaard Brouer, Daniel Borkmann, John Fastabend, Tom Herbert, David Ahern, David Miller
- **게재처 · 심의**: Proceedings of the 14th International Conference on emerging Networking EXperiments and Technologies (ACM CoNEXT 2018), pp. 54-66 — **Peer-Reviewed (ACM CoNEXT 2018)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3281411.3281443`](https://doi.org/10.1145/3281411.3281443) · [**공개 원문 PDF 바로 열기 (Author GitHub)**](https://raw.githubusercontent.com/tohojo/xdp-paper/master/xdp-the-express-data-path.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`직접 구현`** — [`ebpf-wire-to-code-tracer/tracer_l2_xdp.bpf.c#L136-L352`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/progs/tracer_l2_xdp.bpf.c#L136-L352) · [`ebpf-wire-to-code-tracer/tracer_daemon.c#L643-L662`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/daemon/tracer_daemon.c#L643-L662) · 리눅스 커널 SEC("xdp") BPF CO-RE 프로그램이 드라이버 수신 경계에서 L2~L4 헤더를 직접 파싱·타임스탬핑하며 XDP_PASS 수동 계측 전용으로 부착·해제까지 직접 구현.

- **핵심 수치 · 수식**: 단일 CPU 코어 최대 2,400만 패킷/초(`24 Mpps`) 드롭 및 1,150만 패킷/초(`11.5 Mpps`) 라우팅 포워딩 달성; 커널 우회(`DPDK`) 없이 기존 리눅스 네트워크 스택·보안 경계·`eBPF` 정적 검증기와 공존.

**핵심 발견**

기존 커널 우회(DPDK) 방식은 리눅스 네트워크 스택과 격리·도구 생태계를 포기해야 하는 대가가 컸다. 저자들은 드라이버 수신 링 버퍼 직후 단계에 `eBPF` 훅(`XDP`)을 배치해, 커널 검증기가 메모리 안전성과 종료성을 보장하면서도 메모리 할당·복사 비용 없이 초고속 패킷 필터링·계측·전달을 수행할 수 있음을 실증했다.

- **`coralstay` 실험 연결**: `dev-tools/ebpf-wire-to-code-tracer`(`kray`)의 `L2 XDP` 수신 진입점 나노초 타임스탬프 태깅 및 `freeride/networking` 커널 패킷 계층의 직접 원전
- **학술 계보 (중복 축약 연결)**: 계보: IETF `RFC 9669` BPF 명령어 집합 규격 및 리눅스 `eBPF` 커널 생태계 핵심 논문

### EC-56. [Network-Centric Distributed Tracing with DeepFlow: Troubleshooting Your Microservices in Zero Code](https://doi.org/10.1145/3603269.3604823) (2023)

- **저자**: Junxian Shen, Han Zhang, Yang Xiang, Xingang Shi, Xinrui Li, Yunxi Shen, Zijian Zhang, Yongxiang Wu, Xia Yin, Jilong Wang, Mingwei Xu, Yahui Li, Jiping Yin, Jianchang Song, Zhuofeng Li, Runjie Nie
- **게재처 · 심의**: Proceedings of the ACM SIGCOMM 2023 Conference (SIGCOMM 2023), pp. 420-437 — **Peer-Reviewed (ACM SIGCOMM 2023)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3603269.3604823`](https://doi.org/10.1145/3603269.3604823) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`ebpf-wire-to-code-tracer/tracer_l2_xdp.bpf.c#L136`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/progs/tracer_l2_xdp.bpf.c#L136) · [`ebpf-wire-to-code-tracer/tracer_l7_uprobe.bpf.c#L20-L163`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/progs/tracer_l7_uprobe.bpf.c#L20-L163) · [`ebpf-wire-to-code-tracer/request_correlator.py#L1`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/kray/correlator/request_correlator.py#L1) · 단일 호스트 내부에서 L2 XDP~L6 커널 훅과 사용자 공간 ELF uprobe를 단일 req_id로 무계측 상관 추적하나, DeepFlow의 다중 호스트·마이크로서비스 간 네트워크 경유 분산 추적 자동 연결은 미구현.

- **핵심 수치 · 수식**: 코드 수정 0줄(`Zero-Code`) 분산 추적; 시스템 콜당 추가 지연 `277~889 ns`(진입·종료 쌍 순 오버헤드 `<= 588 ns`); 테스트베드 전체 애플리케이션 처리량 오버헤드 `< 7%`; 이기종 언어·미들웨어·커널 구간 통합 상관.

**핵심 발견**

OpenTelemetry 같은 기존 코드 삽입형 분산 추적은 이기종 언어·외부 미들웨어·커널 네트워크 스택 구간에 사각지대를 남기고 유지보수 비용이 크다.

DeepFlow는 `eBPF`를 이용해 소켓·시스템 콜·커널 패킷 이벤트를 수집하고 스레드·소켓·TCP 시퀀스 수준에서 자동 상관시켜, 무계측 환경에서도 커널 네트워크 지연과 사용자 공간 지연을 단일 추적으로 분해함을 대규모 프로덕션에서 검증했다.

- **`coralstay` 실험 연결**: `dev-tools/ebpf-wire-to-code-tracer`(`kray`)의 `L2~L7` 단일 `req_id` 와이어-투-코드 지연 분해 및 커널 오버헤드(`Zero-Drop SLA`) 검증의 최상위 학회 기준점
- **학술 계보 (중복 축약 연결)**: 계보: `XDP`([`EC-55`](https://raw.githubusercontent.com/tohojo/xdp-paper/master/xdp-the-express-data-path.pdf))와 `The Tail at Scale`([`EC-54`](https://doi.org/10.1145/2408776.2408794))을 마이크로서비스 커널 관측으로 연결

### EC-57. [Gandalf: An Intelligent, End-To-End Analytics Service for Safe Deployment in Large-Scale Cloud Infrastructure](https://www.usenix.org/conference/nsdi20/presentation/li) (2020)

- **저자**: Ze Li, Qian Cheng, Ken Hsieh, Yingnong Dang, Peng Huang, Pankaj Singh, Xinsheng Yang, Qingwei Lin, Youjiang Wu, Sebastien Levy, Murali Chintalapati
- **게재처 · 심의**: 17th USENIX Symposium on Networked Systems Design and Implementation (USENIX NSDI '20), pp. 389-402 — **Peer-Reviewed (USENIX NSDI '20)**
- **식별자 · 외부 링크**: [USENIX NSDI '20, pp. 389-402](https://www.usenix.org/conference/nsdi20/presentation/li) · [**공개 원문 PDF 바로 열기 (USENIX)**](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`canary-rollout-lab/canary_rollout.py#L387-L536`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py#L387-L536) · [`canary-rollout-lab/canary_rollout.py#L910`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py#L910) · Google Cloud Run v2 단일 서비스 점진적 전환(1→5→25→50→100%)·자동 롤백 상태 머신을 구현했으나, Gandalf의 다중 롤아웃 시공간 결함 상관 대신 고정 산술·휴리스틱 임계치만 사용.

- **핵심 수치 · 수식**: Microsoft Azure 18개월+ 실운영 실증; 데이터 평면 롤아웃 정밀도 `92.4%` · 재현율 `100%`(Azure Compute 결함 배포발 고충격 장애 `0건`); 제어 평면 정밀도 `94.9%` · 재현율 `99.8%`; 스트림+배치 람다 아키텍처 기반 자동 중단 판정.

**핵심 발견**

초대형 클라우드에서는 수천 개의 소프트웨어·설정 배포가 동시에 진행되어 단순 임계치 경보만으로는 오탐이 폭증하거나 원인 롤아웃을 특정하기 어렵다. Gandalf는 점진적 배포 링의 결함 신호를 시공간 상관 알고리즘으로 활성 배포에 귀속시키고, 영향 심각도 분류기와 앙상블 순위화로 자동 전진·중단·롤백을 강제해 안전 배포를 자동화했다.

- **`coralstay` 실험 연결**: `canary-rollout-lab`의 단계적 트래픽 전환(`1%→5%→25%→50%`)·자동 롤백 제어 엔진과 14대 배포 시나리오(`S01~S14`)의 산업 최상위 학회 원전
- **학술 계보 (중복 축약 연결)**: 계보: Google SRE Canarying Releases 및 Spinnaker `Kayenta` 자동 카나리 분석과 직결

### EC-58. [Diagnosing Sample Ratio Mismatch in Online Controlled Experiments: A Taxonomy and Rules of Thumb for Practitioners](https://doi.org/10.1145/3292500.3330722) (2019)

- **저자**: Aleksander Fabijan, Jayant Gupchup, Somit Gupta, Jeff Omhover, Wen Qin, Lukas Vermeer, Pavel Dmitriev
- **게재처 · 심의**: Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining (KDD 2019), pp. 2156-2164 — **Peer-Reviewed (ACM KDD 2019)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3292500.3330722`](https://doi.org/10.1145/3292500.3330722) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`canary-rollout-lab/canary_rollout.py#L387-L536`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py#L387-L536) · canary-rollout-lab 전체에 표본 비율 불일치(SRM) 카이제곱 검정은 0줄로 전혀 미구현이며, 최소 표본 수(15건) 미달 시 INCONCLUSIVE 반환과 단순 오류율·p95 비교만 수행하는 향후 보강 대조 원전.

- **핵심 수치 · 수식**: Microsoft·Booking.com 등 수억 명 규모 온라인 실험 기반 `SRM` 근본 원인 분류 체계(계측/로깅 누락, 무작위 배정 버그, 파이프라인 중복 제거 오류, 처리군 충돌·지연에 의한 생존 편향); 카이제곱 적합도 검정 기반 자동 신뢰 게이트.

**핵심 발견**

점진적 카나리 배포나 A/B 실험에서 트래픽이 설계 비율(예: 5% 대 95% 또는 50% 대 50%)대로 관측되지 않는 표본 비율 불일치(`Sample Ratio Mismatch`)는 텔레메트리 유실, 세션 고정 오류, 또는 카나리 충돌로 인한 생존 편향의 강력한 신호다.

저자들은 `SRM`을 의학의 '발열'에 비유하며, 지표 비교 전에 `SRM` 검사를 통과하지 못한 실험·롤아웃 결과를 신뢰해서는 안 됨을 입증했다.

- **`coralstay` 실험 연결**: `canary-rollout-lab`(`S01`·`S02`·`S04`)의 트래픽 분할 신뢰성 검증 및 `CRL-01` 감사에서 지적된 통계 검정 보강의 직접 학술 기준점
- **학술 계보 (중복 축약 연결)**: 계보: Kohavi et al. *Trustworthy Online Controlled Experiments* 및 `infra-cost-radar`·`settlebook` 카나리 지표 설계와 연계

---

## 기둥 11. 영속성 경계 · 트랜잭션 격리 · 불변 복식부기 원장 · 스키마 진화
*Persistence Boundaries, Transaction Isolation, Immutable Ledgers & Schema Co-Evolution*

> `settlebook`의 불변 복식부기 원장·정산 대사, `pg-orm-boundary-lab`의 `PostgreSQL 18 × Hibernate 7` 6축 영속성 경계, `erp-toy`·`freeride/databases`·`refactoring-mechanical`의 락 안전 스키마 공진화를 뒷받침하는 데이터베이스·소프트웨어 공학 원전을 모은다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-59** | 2009 | `Peer-Reviewed` | [**Serializable Isolation for Snapshot Databases**](https://doi.org/10.1145/1620585.1620587) ([`DOI:10.1145/1620585.1620587`](https://doi.org/10.1145/1620585.1620587); [`DOI:10.1145/1376616.1376690`](https://doi.org/10.1145/1376616.1376690)) | `부분·변형 구현` ([`settlebook/TenantTransactionExecutor.java#L43-L59`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/java/com/settlebook/api/tenancy/TenantTransactionExecutor.java#L43-L59)) | 다중 버전 스냅샷 격리(`SI`)의 쓰기 편향(Write Skew) 이상을 읽기-쓰기 반의존성(`rw-antidependency`) 순환 탐지로 차단해 잠금 블로킹 없이 진정한 직렬화 가능성을 달성하는 `SSI` 알고리즘을 확립 |
| **EC-60** | 2018 | `Peer-Reviewed` | [**How Not to Structure Your Database-Backed Web Applications: A Study of Performance Bugs in the Wild**](https://doi.org/10.1145/3180155.3180194) ([`DOI:10.1145/3180155.3180194`](https://doi.org/10.1145/3180155.3180194) · [**PDF**](https://hyperloop-rails.github.io/220-HowNotStructure.pdf)) | `설계·규격·테스트·실험` ([`pg-orm-boundary-lab/Exp01ComputePlacementService.java#L1`](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/backend/benchmark-runner/src/main/java/com/pgorm/lab/exp01/Exp01ComputePlacementService.java#L1)) | 12개 실전 객체-관계 매핑(`ORM`) 웹 애플리케이션의 200건 이상 성능 결함을 분석해 9대 `ORM` 안티패턴을 도출하고, 경계 교정만으로 중앙값 2배(최대 39배) 속도 향상을 실증 |
| **EC-61** | 2016 | `Peer-Reviewed` | [**Immutability Changes Everything**](https://doi.org/10.1145/2844112) ([`DOI:10.1145/2844112`](https://doi.org/10.1145/2844112) · [**PDF**](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf)) | `직접 구현` ([`settlebook/V1__init_settlement_ledger.sql#L283-L328`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/resources/db/migration/V1__init_settlement_ledger.sql#L283-L328)) | 제자리 덮어쓰기 대신 회계 원장처럼 불변 사실만 추가 기록(Append-Only)하고 상태를 파생 계산하면 분산 조율·잠금·장애 복구·멱등 재처리가 근본적으로 단순해짐을 논증 |
| **EC-62** | 2013 | `Peer-Reviewed` | [**An Empirical Analysis of the Co-Evolution of Schema and Code in Database Applications**](https://doi.org/10.1145/2491411.2491431) ([`DOI:10.1145/2491411.2491431`](https://doi.org/10.1145/2491411.2491431)) | `부분·변형 구현` ([`refactoring-mechanical/pg_engine.py#L259-L286`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/pg_engine.py#L259-L286)) | 10개 대형 오픈소스 데이터베이스 애플리케이션의 수천 개 리비전 분석으로 스키마 변경이 초기·운영 전 주기에 걸쳐 빈번하며 애플리케이션 코드와 강하게 공진화함을 실증 |

### EC-59. [Serializable Isolation for Snapshot Databases](https://doi.org/10.1145/1620585.1620587) (2009)

- **저자**: Michael J. Cahill, Uwe Röhm, Alan D. Fekete
- **게재처 · 심의**: ACM Transactions on Database Systems (TODS), Vol. 34, No. 4, Article 20, pp. 1-42 (extended from ACM SIGMOD 2008 Best Paper, DOI:10.1145/1376616.1376690) — **Peer-Reviewed Classic (ACM TODS 2009 / SIGMOD 2008 Best Paper)**
- **식별자 · 외부 링크**: [`DOI:10.1145/1620585.1620587`](https://doi.org/10.1145/1620585.1620587); [`DOI:10.1145/1376616.1376690`](https://doi.org/10.1145/1376616.1376690) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`settlebook/TenantTransactionExecutor.java#L43-L59`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/java/com/settlebook/api/tenancy/TenantTransactionExecutor.java#L43-L59) · [`settlebook/DeliveryEventIngestionRepository.java#L64`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/java/com/settlebook/api/ingestion/DeliveryEventIngestionRepository.java#L64) · [`settlebook/ReconciliationService.java#L60`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/java/com/settlebook/api/reconciliation/ReconciliationService.java#L60) · [`settlebook/V5__security_rls_child_partitions_and_immutability.sql#L84`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/resources/db/migration/V5__security_rls_child_partitions_and_immutability.sql#L84) · settlebook·pg-orm-boundary-lab·erp-toy·databases 전 저장소에서 PostgreSQL SERIALIZABLE 격리(SSI)는 0줄로 미사용이며, settlebook은 기본 READ COMMITTED + 비관적 행·권고 잠금 + 대사 전용 REPEATABLE READ(단순 스냅샷 격리) + FORCE RLS로 동시성 이상을 방어.

- **핵심 수치 · 수식**: PostgreSQL 9.1+ `SERIALIZABLE` 격리 수준(`SSI`)의 직접 구현 원전; 스냅샷 격리 특유의 쓰기 편향·읽기 전용 이상 제거; 2단계 잠금(`2PL`) 대비 읽기가 쓰기를 차단하지 않으면서 직렬화 가능성 보장.

**핵심 발견**

전통적 스냅샷 격리(`Snapshot Isolation`)는 높은 동시성을 제공하지만 두 트랜잭션이 서로의 읽기 집합에 겹치는 쓰기를 수행하는 쓰기 편향(Write Skew) 이상을 허용해 회계·재고·정산 불변식을 깨뜨릴 수 있다.

저자들은 직렬화 그래프에서 연속된 두 읽기-쓰기 반의존성 간선(위험 구조)을 온라인으로 탐지·중단하는 직렬화 가능 스냅샷 격리(`Serializable Snapshot Isolation`)를 고안했고, 이는 이후 PostgreSQL의 핵심 격리 엔진으로 채택되었다.

- **`coralstay` 실험 연결**: `toy-project/settlebook` 동시 정산·대사 무결성, `pg-orm-boundary-lab`(`PostgreSQL 18`), `toy-project/erp-toy`, `freeride/databases` 트랜잭션 격리 수련의 직접 원전
- **학술 계보 (중복 축약 연결)**: 계보: Berenson et al.(ACM SIGMOD 1995, *A Critique of ANSI SQL Isolation Levels*, [`DOI:10.1145/223784.223785`](https://doi.org/10.1145/223784.223785))의 스냅샷 격리 이상 분석을 완성

### EC-60. [How Not to Structure Your Database-Backed Web Applications: A Study of Performance Bugs in the Wild](https://doi.org/10.1145/3180155.3180194) (2018)

- **저자**: Junwen Yang, Pranav Subramaniam, Shan Lu, Cong Yan, Alvin Cheung
- **게재처 · 심의**: Proceedings of the 40th International Conference on Software Engineering (ACM/IEEE ICSE 2018), pp. 800-810 — **Peer-Reviewed (ACM/IEEE ICSE 2018)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3180155.3180194`](https://doi.org/10.1145/3180155.3180194) · [**공개 원문 PDF 바로 열기 (UChicago Hyperloop)**](https://hyperloop-rails.github.io/220-HowNotStructure.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`설계·규격·테스트·실험`** — [`pg-orm-boundary-lab/Exp01ComputePlacementService.java#L1`](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/backend/benchmark-runner/src/main/java/com/pgorm/lab/exp01/Exp01ComputePlacementService.java#L1) · [`pg-orm-boundary-lab/Exp02DataAccessAbstractionService.java#L135-L261`](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/backend/benchmark-runner/src/main/java/com/pgorm/lab/exp02/Exp02DataAccessAbstractionService.java#L135-L261) · [`pg-orm-boundary-lab/Exp03BulkIngestionService.java#L1`](https://github.com/coralstay/pg-orm-boundary-lab/blob/main/backend/benchmark-runner/src/main/java/com/pgorm/lab/exp03/Exp03BulkIngestionService.java#L1) · 객체-관계 매핑 대 데이터베이스 경계 비교 벤치마크 하네스가 구현되어 있으나 비용 중단으로 1계층 클라우드 실측은 미실행 상태(0계층 스모크만 통과).

- **핵심 수치 · 수식**: 12개 오픈소스 `ORM` 웹 앱 200+ 실제 성능 버그 분석 -> 9종 안티패턴 분류(`ORM API` 오용·비효율 데이터 접근·과다 조회·누락 인덱스·설계 트레이드오프); 64건 패치 실측 결과 중앙값 `2x` · 최대 `39x` 지연 단축.

**핵심 발견**

객체-관계 매핑(`Object-Relational Mapping`) 추상화는 개발 편의를 높이지만, 반복문 내 질의(`N+1`), 애플리케이션 측 메모리 필터링·집계, 불필요한 컬럼·연관 엔티티 과다 로딩, 누락 인덱스 같은 영속성 경계 결함을 숨긴다.

저자들은 데이터 양이 커질 때 초선형으로 악화되는 9대 `ORM` 성능 안티패턴과 데이터베이스 푸시다운·배치 처리의 극적 개선 효과를 실증했다.

- **`coralstay` 실험 연결**: `pg-orm-boundary-lab`(`EXP-01~06`: DB 단일 패스 vs 앱 풀링·대량 적재·파티셔닝·`FORCE RLS`)과 `toy-project/react-next-spring-postgresql-terraform-aws` 영속성 설계의 핵심 실증 근거
- **학술 계보 (중복 축약 연결)**: 계보: `settlebook`의 `jOOQ` 타입 안전 SQL 채택 및 `pg-orm-boundary-lab` `ADR-0001` 6축 직교 분리의 학술 배경

### EC-61. [Immutability Changes Everything](https://doi.org/10.1145/2844112) (2016)

- **저자**: Pat Helland
- **게재처 · 심의**: Communications of the ACM, Vol. 59, No. 1, pp. 64-70 (2016; online Dec 2015; originally CIDR 2015) — **Peer-Reviewed Classic (CACM 2016 / CIDR 2015)**
- **식별자 · 외부 링크**: [`DOI:10.1145/2844112`](https://doi.org/10.1145/2844112) · [**공개 원문 PDF 바로 열기 (CIDR)**](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`직접 구현`** — [`settlebook/V1__init_settlement_ledger.sql#L283-L328`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/resources/db/migration/V1__init_settlement_ledger.sql#L283-L328) · [`settlebook/V5__security_rls_child_partitions_and_immutability.sql#L38-L71`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/resources/db/migration/V5__security_rls_child_partitions_and_immutability.sql#L38-L71) · [`settlebook/SettlementCalculationResult.java#L104-L120`](https://github.com/coralstay/settlebook/blob/main/backend/settlebook-api/src/main/java/com/settlebook/api/settlement/engine/SettlementCalculationResult.java#L104-L120) · settlebook이 PostgreSQL BEFORE UPDATE/DELETE 불변 트리거·커밋 시점 차변=대변 지연 제약·LedgerDraft.reverse() 역분개로 추가 전용 불변 복식부기 원장을 프로덕션과 DB 커널에 직접 구현(erp-toy는 설계 문서만 존재, 구현 코드 0줄).

- **핵심 수치 · 수식**: 회계사의 제1원칙('회계사는 지우개를 쓰지 않는다 — 역분개로 정정한다')을 분산 저장소·데이터셋 아키텍처로 정식화; 의미적 불변성(Semantic Immutability) 대 물리적 재배치·인덱싱 분리.

**핵심 발견**

저장 공간은 저렴해진 반면 분산 노드 간 상태 변경 조율 비용은 지배적이 되었다. 저자는 제자리 갱신(`UPDATE`/`DELETE`) 대신 고유 식별자가 붙은 불변 관찰 사실을 추가 전용 원장에 기록함으로써, 재실행 멱등성, 감사 추적성, 시점 복원, 무잠금 읽기를 구조적으로 확보하는 원리를 제시했다.

- **`coralstay` 실험 연결**: `toy-project/settlebook`의 불변 복식부기 원장·역분개 전표·4자 정산 대사 및 `toy-project/erp-toy` 회계·자원 원장 아키텍처의 직접 설계 원전
- **학술 계보 (중복 축약 연결)**: 계보: David Ellerman([`arXiv:1407.1898`](https://arxiv.org/abs/1407.1898), *On Double-Entry Bookkeeping: The Mathematical Treatment*, Pacioli 군 대수 정식화)과 쌍을 이루는 원장 원전

### EC-62. [An Empirical Analysis of the Co-Evolution of Schema and Code in Database Applications](https://doi.org/10.1145/2491411.2491431) (2013)

- **저자**: Dong Qiu, Bixin Li, Zhendong Su
- **게재처 · 심의**: Proceedings of the 2013 9th Joint Meeting on Foundations of Software Engineering (ACM ESEC/FSE 2013), pp. 125-135 — **Peer-Reviewed (ACM ESEC/FSE 2013)**
- **식별자 · 외부 링크**: [`DOI:10.1145/2491411.2491431`](https://doi.org/10.1145/2491411.2491431) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`refactoring-mechanical/pg_engine.py#L259-L286`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/pg_engine.py#L259-L286) · [`refactoring-mechanical/session.py#L333-L364`](https://github.com/coralstay/refactoring-mechanical/blob/main/refactoring_mechanical/session.py#L333-L364) · [`canary-rollout-lab/sql_migration_guard.py#L143-L200`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/sql_migration_guard.py#L143-L200) · 파괴적 DDL 정적 차단(PG-01~10)·expand→migrate→contract 3릴리스 순서 강제·pg_class.relfilenode 불변 검증·Flyway future 검사를 구현했으나, 애플리케이션 코드의 자동 동시 재작성은 수행하지 않음.

- **핵심 수치 · 수식**: 10개 대형 오픈소스 DB 앱 수천 리비전 실증; 스키마 변경은 일회성 설계가 아니라 지속적 진화이며, 단일 원자 스키마 변경당 평균 다수의 애플리케이션 코드 파일이 동시 수정되어 호환성·락 위험 유발.

**핵심 발견**

실제 프로덕션 애플리케이션에서 데이터베이스 스키마는 고정되지 않고 전체 수명주기 동안 끊임없이 변한다. 특히 컬럼 이름 변경·분할·제약 추가 같은 파괴적 스키마 변경은 구버전 애플리케이션 인스턴스와 즉시 충돌하거나 긴 테이블 잠금을 일으키므로, 스키마와 코드의 공진화를 전제로 한 단계적 무중단 마이그레이션 규율이 필수적임을 입증했다.

- **`coralstay` 실험 연결**: `dev-tools/refactoring-mechanical`의 PostgreSQL 3-릴리스 락 안전 마이그레이션(`expand→migrate→contract`)과 `canary-rollout-lab`(`S05`·`S06`)·`settlebook` 무중단 스키마 변경의 실증 원전
- **학술 계보 (중복 축약 연결)**: 계보: Ambler & Sadalage(2006) *Refactoring Databases* 및 Fowler *Parallel Change* 실무 패턴의 대규모 실증

---

## 기둥 12. 문서 읽기 흐름 복원 · 구조화 중간 표현 · 코드-문서 동기화
*Document Reading-Flow Recovery, Structured Intermediate Representation & Code-Documentation Synchronization*

> `pdf-flow-markdown`·`pdf-flow-server`의 사람 기준 읽기 흐름(`Reading Flow`) 보존 및 `OmniDocBench` 평가, 그리고 `docsync`·`source-header`의 오프라인 결정론적 문서-코드 드리프트 탐지 원전을 모은다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-63** | 2022 | `Peer-Reviewed` | [**DocLayNet: A Large Human-Annotated Dataset for Document-Layout Segmentation**](https://doi.org/10.1145/3534678.3539043) ([`DOI:10.1145/3534678.3539043`](https://doi.org/10.1145/3534678.3539043); [`arXiv:2206.01062`](https://arxiv.org/abs/2206.01062) · [**PDF**](https://arxiv.org/pdf/2206.01062)) | `설계·규격·테스트·실험` ([`pdf-flow-markdown/flow.ir.v1.schema.json#L392-L408`](https://github.com/coralstay/pdf-flow-markdown/blob/main/spec/flow.ir.v1.schema.json#L392-L408)) | 학술 논문 단일 편향(PubLayNet)을 넘어 6개 문서 도메인 80,863쪽 인간 주석과 11종 표준 레이아웃 클래스 체계(`DocLayNet`)로 범용 PDF 구조 분할 기준선을 정립 |
| **EC-64** | 2025 | `Peer-Reviewed` | [**OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations**](https://doi.org/10.1109/CVPR52734.2025.02313) ([`DOI:10.1109/CVPR52734.2025.02313`](https://doi.org/10.1109/CVPR52734.2025.02313); [`arXiv:2412.07626`](https://arxiv.org/abs/2412.07626) · [**PDF**](https://arxiv.org/pdf/2412.07626)) | `설계·규격·테스트·실험` ([`pdf-flow-markdown/eval_flow_benchmark.py#L190-L343`](https://github.com/coralstay/pdf-flow-markdown/blob/main/scripts/eval_flow_benchmark.py#L190-L343)) | 9종 문서 출처와 다단·표·수식·읽기 순서 4대 정량 평가 축(`OmniDocBench`)으로 파이프라인 OCR 도구와 시각-언어 모델의 PDF 파싱 우열과 실패 양상을 체계적으로 비교 |
| **EC-65** | 2023 | `Peer-Reviewed` | [**Reading Order Matters: Information Extraction from Visually-rich Documents by Token Path Prediction**](https://doi.org/10.18653/v1/2023.emnlp-main.846) ([`DOI:10.18653/v1/2023.emnlp-main.846`](https://doi.org/10.18653/v1/2023.emnlp-main.846); [`arXiv:2310.11016`](https://arxiv.org/abs/2310.11016) · [**PDF**](https://aclanthology.org/2023.emnlp-main.846.pdf)) | `부분·변형 구현` ([`pdf-flow-server/reading_order_metrics.py#L178-L216`](https://github.com/coralstay/pdf-flow-server/blob/main/document-core/src/document_core/quality/reading_order_metrics.py#L178-L216)) | 시각 문서의 광학 문자 인식 출력에서 사람 기준 읽기 순서(Reading Order)가 어긋나면 시퀀스 태깅·하류 정보 추출이 체계적으로 붕괴함을 보이고 토큰 경로 예측으로 해결함을 입증 |
| **EC-66** | 2019 | `Peer-Reviewed` | [**Software Documentation Issues Unveiled**](https://doi.org/10.1109/ICSE.2019.00122) ([`DOI:10.1109/ICSE.2019.00122`](https://doi.org/10.1109/ICSE.2019.00122)) | `부분·변형 구현` ([`docsync/doc_matrix.py#L117-L166`](https://github.com/coralstay/docsync/blob/main/docsync_core/doc_matrix.py#L117-L166)) | 878개 실무 산출물 분석으로 소프트웨어 문서 결함 162종 분류 체계(내용·표현·프로세스·도구 4대 축)를 구축해 구식화·불일치·누락이 구조적·자동화 부재 문제임을 입증 |
| **EC-67** | 2021 | `Peer-Reviewed` | [**Deep Just-In-Time Inconsistency Detection Between Comments and Source Code**](https://doi.org/10.1609/aaai.v35i1.16119) ([`DOI:10.1609/aaai.v35i1.16119`](https://doi.org/10.1609/aaai.v35i1.16119); [`arXiv:2010.01625`](https://arxiv.org/abs/2010.01625) · [**PDF**](https://arxiv.org/pdf/2010.01625)) | `부분·변형 구현` ([`source-header/freshness_rules.py#L31-L49`](https://github.com/coralstay/source-header/blob/main/source_header_core/rules/freshness_rules.py#L31-L49)) | 코드 수정 시점(커밋 직전 Just-In-Time)에 변경된 코드 본문과 기존 주석·사전/사후조건 간의 불일치를 자동 탐지해 거짓 주석 유입을 차단하는 프레임워크를 정립 |

### EC-63. [DocLayNet: A Large Human-Annotated Dataset for Document-Layout Segmentation](https://doi.org/10.1145/3534678.3539043) (2022)

- **저자**: Birgit Pfitzmann, Christoph Auer, Michele Dolfi, Ahmed S. Nassar, Peter Staar
- **게재처 · 심의**: Proceedings of the 28th ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD 2022), pp. 3743-3751 — **Peer-Reviewed (ACM KDD 2022)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3534678.3539043`](https://doi.org/10.1145/3534678.3539043); [`arXiv:2206.01062`](https://arxiv.org/abs/2206.01062) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2206.01062)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`설계·규격·테스트·실험`** — [`pdf-flow-markdown/flow.ir.v1.schema.json#L392-L408`](https://github.com/coralstay/pdf-flow-markdown/blob/main/spec/flow.ir.v1.schema.json#L392-L408) · [`pdf-flow-markdown/validate_flow_ir.py#L1`](https://github.com/coralstay/pdf-flow-markdown/blob/main/scripts/validate_flow_ir.py#L1) · [`pdf-flow-server/pymupdf_extractor.py#L58-L77`](https://github.com/coralstay/pdf-flow-server/blob/main/document-core/src/document_core/extractors/pymupdf_extractor.py#L58-L77) · pdf-flow-markdown JSON 스키마에서 DocLayNet 11종 레이아웃 클래스를 중간 표현 규격으로 채택했을 뿐이며, pdf-flow-server 런타임에는 DocLayNet 분할 모델이 미구현 상태.

- **핵심 수치 · 수식**: 80,863쪽 인간 주석 PDF 페이지(금융 보고서·매뉴얼·법령·특허·과학 논문 등 6개 도메인), 11종 표준 레이아웃 클래스(Caption·Footnote·Formula·List-item·Page-footer·Page-header·Picture·Section-header·Table·Text·Title), 이중 주석자 일치도 검증.

**핵심 발견**

단일 학술 논문 코퍼스로만 학습한 기존 레이아웃 분할 모델은 기술 매뉴얼·법령·보고서처럼 다단·표·각주·머리글이 뒤섞인 실전 문서에서 정확도가 급락한다. IBM Research는 11종 표준 레이아웃 클래스와 다도메인 인간 주석 데이터셋을 구축해 범용 PDF 구조화 변환(`Docling`)의 중간 표현 토대를 제공했다.

- **`coralstay` 실험 연결**: `toy-project/pdf-flow-markdown`(`flow.ir.v1` 11종 레이아웃 클래스 + `code` 확장) 및 `toy-project/pdf-flow-server`(`Docling` 연계) 3계층 표준 정본
- **학술 계보 (중복 축약 연결)**: 계보: ISO 32000-2(PDF 2.0) 및 `OmniDocBench`([`EC-64`](https://arxiv.org/pdf/2412.07626)) 문서 파싱 평가로 직결

### EC-64. [OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations](https://doi.org/10.1109/CVPR52734.2025.02313) (2025)

- **저자**: Linke Ouyang, Yuan Qu, Hongbin Zhou, Jiawei Zhu, Rui Zhang, Qunshu Lin, Bin Wang, Zhiyuan Zhao, Man Jiang, Xiaomeng Zhao, Jin Shi, Fan Wu, Pei Chu, Minghao Liu, Zhenxiang Li, Chao Xu, Bo Zhang, Botian Shi, Zhongying Tu, Conghui He
- **게재처 · 심의**: Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR 2025) — **Peer-Reviewed (IEEE/CVF CVPR 2025)**
- **식별자 · 외부 링크**: [`DOI:10.1109/CVPR52734.2025.02313`](https://doi.org/10.1109/CVPR52734.2025.02313); [`arXiv:2412.07626`](https://arxiv.org/abs/2412.07626) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2412.07626)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`설계·규격·테스트·실험`** — [`pdf-flow-markdown/eval_flow_benchmark.py#L190-L343`](https://github.com/coralstay/pdf-flow-markdown/blob/main/scripts/eval_flow_benchmark.py#L190-L343) · [`handcrafted-python/FINAL_EXPERIMENT_REPORT.md#L1`](https://github.com/coralstay/handcrafted-python/blob/main/sample/FINAL_EXPERIMENT_REPORT.md#L1) · OmniDocBench 4축을 본뜬 Python 표준 라이브러리 채점 하네스를 구현했으나, 공식 OmniDocBench 데이터셋이나 HTML TEDS·시각 CDM 대신 격자 셀 유사도·LaTeX 토큰 편집 거리 프록시를 계산함.

- **핵심 수치 · 수식**: 9개 문서 유형(교재·학술 논문·슬라이드·신문·재무 보고서 등), 4대 평가 축(읽기 순서 정렬, 텍스트 정규화 편집 거리, 표 `TEDS`, 수식 `CDM`); 단일 시각-언어 모델 대 모듈형 파이프라인의 레이아웃별 장단점 정량 분해.

**핵심 발견**

기존 PDF 파싱 벤치마크는 문서 유형이 협소하거나 표·수식·읽기 순서를 분리 계측하지 못해 대형 언어 모델 및 검색 증강 생성(`RAG`) 입력 품질을 과대평가했다. OmniDocBench는 블록 단위 읽기 순서와 구조 요소별 다축 채점을 도입해, 다단·고밀도 문서에서 시각-언어 모델 환각과 파이프라인 순서 깨짐을 정량 진단했다.

- **`coralstay` 실험 연결**: `toy-project/pdf-flow-markdown`(`ADR-0002` 통제 비교 실험 및 `eval_flow_benchmark.py` 정렬 무의존 채점 하네스)과 `freeride/handcrafted-python` OCR 실험의 최상위 채점 정본
- **학술 계보 (중복 축약 연결)**: 계보: `DocLayNet`([`EC-63`](https://arxiv.org/pdf/2206.01062)) 레이아웃 분할에서 종단간 PDF→마크다운 파싱 벤치마크로 확장

### EC-65. [Reading Order Matters: Information Extraction from Visually-rich Documents by Token Path Prediction](https://doi.org/10.18653/v1/2023.emnlp-main.846) (2023)

- **저자**: Chong Zhang, Ya Guo, Yi Tu, Huan Chen, Jinyang Tang, Huijia Zhu, Qi Zhang, Tao Gui
- **게재처 · 심의**: Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP 2023), pp. 13716-13730 — **Peer-Reviewed (EMNLP 2023)**
- **식별자 · 외부 링크**: [`DOI:10.18653/v1/2023.emnlp-main.846`](https://doi.org/10.18653/v1/2023.emnlp-main.846); [`arXiv:2310.11016`](https://arxiv.org/abs/2310.11016) · [**공개 원문 PDF 바로 열기 (ACL Anthology)**](https://aclanthology.org/2023.emnlp-main.846.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`pdf-flow-server/reading_order_metrics.py#L178-L216`](https://github.com/coralstay/pdf-flow-server/blob/main/document-core/src/document_core/quality/reading_order_metrics.py#L178-L216) · [`pdf-flow-server/verify_rules.py#L390-L405`](https://github.com/coralstay/pdf-flow-server/blob/main/document-core/src/document_core/quality/verify_rules.py#L390-L405) · [`pdf-flow-markdown/flow.ir.v1.schema.json#L492-L598`](https://github.com/coralstay/pdf-flow-markdown/blob/main/spec/flow.ir.v1.schema.json#L492-L598) · pdf-flow-server 런타임 R4_READING_ORDER 품질 게이트가 6대 단조성 지표를 검증하고 교차 페이지 문단을 봉합하나, 논문 핵심인 신경망 토큰 경로 예측 모델은 미구현.

- **핵심 수치 · 수식**: 다단·복잡 레이아웃 시각 문서(VrD)에서 잘못된 OCR 읽기 순서가 BIO 시퀀스 태깅·개체 경계 복원을 파괴; 토큰 경로 예측(`Token Path Prediction`)으로 비연속·재정렬 개체와 읽기 순서를 통합 복원.

**핵심 발견**

다단 편집·사이드바·표·각주가 섞인 PDF에서 광학 문자 인식(Optical Character Recognition) 엔진이 내뱉는 단순 좌표 정렬 텍스트는 문맥을 단절시켜 하류 언어 모델의 이해·추출 정확도를 심각하게 떨어뜨린다. 저자들은 올바른 읽기 순서 복원이 시각 문서 이해의 필수 전제임을 실증하고 경로 기반 통합 예측 모델을 제시했다.

- **`coralstay` 실험 연결**: `toy-project/pdf-flow-markdown`의 핵심 가설('사람 기준 문맥 읽기 흐름 보존') 및 `docs/03`에서 환각 식별자(`2303.05944`)를 걷어낸 정본 문헌
- **학술 계보 (중복 축약 연결)**: 계보: `ReadingBank`(EMNLP 2021) 및 `OmniDocBench`([`EC-64`](https://arxiv.org/pdf/2412.07626)) 읽기 순서 축과 직결

### EC-66. [Software Documentation Issues Unveiled](https://doi.org/10.1109/ICSE.2019.00122) (2019)

- **저자**: Emad Aghajani, Csaba Nagy, Olga Lucero Vega-Marquez, Mario Linares-Vasquez, Laura Moreno, Gabriele Bavota, Michele Lanza
- **게재처 · 심의**: Proceedings of the 41st IEEE/ACM International Conference on Software Engineering (ICSE 2019), pp. 1199-1210 — **Peer-Reviewed (ACM/IEEE ICSE 2019)**
- **식별자 · 외부 링크**: [`DOI:10.1109/ICSE.2019.00122`](https://doi.org/10.1109/ICSE.2019.00122) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`docsync/doc_matrix.py#L117-L166`](https://github.com/coralstay/docsync/blob/main/docsync_core/doc_matrix.py#L117-L166) · [`docsync/facts.py#L66-L163`](https://github.com/coralstay/docsync/blob/main/docsync_core/facts.py#L66-L163) · 프로젝트 유형별 필수 문서 존재·스텁 차단 및 19종 원시 XML/JSON 산출물 재파싱 SHA-256 사실 원장 검증을 오프라인 구현했으나, 산문 본문의 의미적 정확성 결함 자체는 판정하지 않음.

- **핵심 수치 · 수식**: 메일링 리스트·Stack Overflow·이슈·병합 요청 878건 실증 분석 -> 162종 문서 결함 계층 분류(정보 내용: 불완전·오류·구식화, 표현·구조, 프로세스 지연, 도구·깨진 링크).

**핵심 발견**

소프트웨어 문서는 작성 직후부터 코드와 어긋나기 시작하며, 수동 유지보수에 의존할수록 누락·구식화·깨진 링크·형식 불일치가 누적된다. 저자들은 162종의 구체적 문서 결함 분류를 통해 문서 품질을 산문 의지가 아닌 자동 검증·생성 프로세스와 도구 파이프라인으로 관리해야 함을 보였다.

- **`coralstay` 실험 연결**: `docsync`(프로젝트 유형 `T1`~`T7` 필수 문서 매트릭스·원시 산출물 재파싱 사실 원장·`README` 포맷 자동 검증)와 `workspace-audit` 문서 드리프트 감사의 직접 원전
- **학술 계보 (중복 축약 연결)**: 계보: `Evaluating AGENTS.md`([`EC-15`](https://arxiv.org/pdf/2602.11988))의 산문 문서 비대화 경고 및 [`EC-67`](https://arxiv.org/pdf/2010.01625) 주석-코드 불일치 탐지와 직결

### EC-67. [Deep Just-In-Time Inconsistency Detection Between Comments and Source Code](https://doi.org/10.1609/aaai.v35i1.16119) (2021)

- **저자**: Sheena Panthaplackel, Junyi Jessy Li, Milos Gligoric, Raymond J. Mooney
- **게재처 · 심의**: Proceedings of the AAAI Conference on Artificial Intelligence (AAAI 2021), Vol. 35, No. 1, pp. 427-435 — **Peer-Reviewed (AAAI 2021)**
- **식별자 · 외부 링크**: [`DOI:10.1609/aaai.v35i1.16119`](https://doi.org/10.1609/aaai.v35i1.16119); [`arXiv:2010.01625`](https://arxiv.org/abs/2010.01625) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2010.01625)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`source-header/freshness_rules.py#L31-L49`](https://github.com/coralstay/source-header/blob/main/source_header_core/rules/freshness_rules.py#L31-L49) · [`source-header/comment_rules.py#L70-L147`](https://github.com/coralstay/source-header/blob/main/source_header_core/rules/comment_rules.py#L70-L147) · 커밋 전 --staged 시점에 YAML updated_date 갱신(B8)·4절 순서(Q001)·하단 노트 번호 일치(N001)만 구조 검사하며, 딥러닝 기반 코드 diff 대 주석 의미 불일치 탐지는 미구현.

- **핵심 수치 · 수식**: 커밋 전 시점(Just-In-Time) 코드 변경 diff와 메서드 주석(`@return`, `@param`, 요약 문장) 상관 분석으로 구식·모순 주석 탐지; 기존 사후 정적 규칙 대비 F1 대폭 개선.

**핵심 발견**

소스 코드가 수정될 때 함께 갱신되지 않은 주석과 헤더 설명은 후속 개발자와 코딩 에이전트 모두를 오도해 실제 버그를 유발한다. 저자들은 사후 전수 정리가 아니라 커밋 직전 변경 시점(Just-In-Time)에 코드 변경과 주석의 의미 충돌을 탐지해야 주석-코드 동기화가 지속 가능함을 실증했다.

- **`coralstay` 실험 연결**: `dev-tools/source-header`(23종 확장자 YAML 머리말 및 `[왜][동작][확인][한계]` 4절 주석 린트)와 `docsync` 커밋 전 문서 불일치 차단 게이트의 학술 근거
- **학술 계보 (중복 축약 연결)**: 계보: Tan et al.(ACM SOSP 2007, *iComment*) 주석-코드 불일치 탐지의 커밋 시점 확장

---

## 기둥 13. 현대 코드 리뷰 슬라이싱 · 암호화 승인 경계 · 공급망 무결성 · 거버넌스
*Modern Code Review Slicing, Cryptographic Approval Boundaries, Supply-Chain Integrity & Governance*

> `enclave-ssh-queue`의 1-depth 폭발 반경·3~5파일 슬라이싱 및 하드웨어 승인 경계, `github-governance`의 3단계 규칙 집합·AI 리뷰 평가, `dev-toolchain`·`homebrew-tap`·`upkeep`의 공급망 공격 방어와 재현 가능 빌드 원전을 모은다.

| 번호 | 연도 | 심의 상태 | 문헌 및 외부 원문 · PDF 바로가기 | 실제 코드 판정 (`origin/main`) | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **EC-68** | 2013 | `Peer-Reviewed` | [**Expectations, Outcomes, and Challenges of Modern Code Review**](https://doi.org/10.1109/ICSE.2013.6606617) ([`DOI:10.1109/ICSE.2013.6606617`](https://doi.org/10.1109/ICSE.2013.6606617) · [**PDF**](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf)) | `부분·변형 구현` ([`enclave-ssh-queue/BlastRadiusAnalyzer.swift#L377-L450`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/BlastRadiusAnalyzer.swift#L377-L450)) | 현대 코드 리뷰의 본질적 병목은 단순 버그 찾기가 아니라 '변경 의도와 영향 범위 이해(Understanding)'이며, 이해를 돕는 도구·문맥 제공이 리뷰 품질을 결정함을 실증 |
| **EC-69** | 2013 | `Peer-Reviewed` | [**Convergent Contemporary Software Peer Review Practices**](https://doi.org/10.1145/2491411.2491444) ([`DOI:10.1145/2491411.2491444`](https://doi.org/10.1145/2491411.2491444)) | `부분·변형 구현` ([`enclave-ssh-queue/ApprovalSlicePolicy.swift#L175-L180`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/ApprovalSlicePolicy.swift#L175-L180)) | Microsoft·Google·오픈소스(Chrome·Android 등) 대규모 비교로 '작고 잦은 변경 단위·소수(2명 수준) 리뷰어·신속한 피드백'이 결함 탐지 효율이 수렴하는 보편 법칙임을 입증 |
| **EC-70** | 2026 | `Peer-Reviewed` | [**SWR-Bench: Assessing LLM Performance in Real-World Code Review Comment Generation**](https://doi.org/10.1145/3808144) ([`DOI:10.1145/3808144`](https://doi.org/10.1145/3808144); [`arXiv:2509.01494`](https://arxiv.org/abs/2509.01494) · [**PDF**](https://arxiv.org/pdf/2509.01494)) | `반증·통제·대조 근거` ([`.github/catalog.json#L6-L31`](https://github.com/coralstay/.github/blob/main/rulesets/catalog.json#L6-L31)) | 저장소 전체 문맥을 포함한 실제 GitHub 병합 요청 1,000건 기준(`SWR-Bench`)으로 대형 언어 모델 코드 리뷰의 정밀도·재현율 한계와 거짓 경보 비용을 정량 평가 |
| **EC-71** | 2023 | `Peer-Reviewed` | [**SoK: Taxonomy of Attacks on Open-Source Software Supply Chains**](https://doi.org/10.1109/SP46215.2023.10179304) ([`DOI:10.1109/SP46215.2023.10179304`](https://doi.org/10.1109/SP46215.2023.10179304); [`arXiv:2204.04008`](https://arxiv.org/abs/2204.04008) · [**PDF**](https://arxiv.org/pdf/2204.04008)) | `부분·변형 구현` ([`.github/ci.yml#L39-L67`](https://github.com/coralstay/.github/blob/main/.github/workflows/ci.yml#L39-L67)) | 오픈소스 코드 기여·의존성·빌드·CI/CD·패키지 배포 전 단계의 공급망 공격 107개 벡터를 공격 트리로 체계화하고 94건 실사고와 33개 방어 통제에 1:1 매핑 |
| **EC-72** | 2022 | `Peer-Reviewed` | [**Reproducible Builds: Increasing the Integrity of Software Supply Chains**](https://doi.org/10.1109/MS.2021.3073045) ([`DOI:10.1109/MS.2021.3073045`](https://doi.org/10.1109/MS.2021.3073045); [`arXiv:2104.06020`](https://arxiv.org/abs/2104.06020) · [**PDF**](https://arxiv.org/pdf/2104.06020)) | `부분·변형 구현` ([`ebpf-wire-to-code-tracer/package_release.py#L128-L145`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/scripts/package_release.py#L128-L145)) | 동일 소스에서 독립된 여러 빌드 환경이 비트 단위로 동일한 아티팩트를 생성하도록 강제해 빌드 인프라 오염과 숨겨진 백도어 삽입을 검증 가능하게 차단하는 재현 가능 빌드 원리를 정립 |

### EC-68. [Expectations, Outcomes, and Challenges of Modern Code Review](https://doi.org/10.1109/ICSE.2013.6606617) (2013)

- **저자**: Alberto Bacchelli, Christian Bird
- **게재처 · 심의**: Proceedings of the 35th International Conference on Software Engineering (ACM/IEEE ICSE 2013), pp. 712-721 — **Peer-Reviewed Classic (ACM/IEEE ICSE 2013)**
- **식별자 · 외부 링크**: [`DOI:10.1109/ICSE.2013.6606617`](https://doi.org/10.1109/ICSE.2013.6606617) · [**공개 원문 PDF 바로 열기 (Microsoft Research)**](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`enclave-ssh-queue/BlastRadiusAnalyzer.swift#L377-L450`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/BlastRadiusAnalyzer.swift#L377-L450) · [`enclave-ssh-queue/DiffViewerLauncher.swift#L77`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/DiffViewerLauncher.swift#L77) · [`enclave-ssh-queue/DiffInspectorSheet.swift#L1`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCLI/DiffInspectorSheet.swift#L1) · 불변 Git 블롭 기반 수정 심볼 추출·1-depth 참조 파일 역추적(BlastRadiusAnalyzer)과 내장 Diff 뷰어(DiffViewerLauncher)를 Swift 프로덕션 코드로 구현(동적 리플렉션·외부 저장소 호출은 정적 분석 한계).

- **핵심 수치 · 수식**: Microsoft 개발자·관리자 관찰·설문·수백 건 리뷰 코멘트 분류 실증; 리뷰어의 최대 난관은 변경 동기와 영향 범위 이해; 리뷰는 결함 탐지 외 지식 전수·대안 설계 탐색·팀 소유권 형성의 핵심 메커니즘.

**핵심 발견**

현대 비동기 도구 기반 코드 리뷰를 대규모 현장 조사한 결과, 리뷰어가 가장 많은 인지 비용을 쓰는 지점은 문법·스타일 결함이 아니라 '이 패치가 왜 필요하며 시스템 어디까지 영향을 미치는가'를 이해하는 과정이었다. 따라서 변경 지점과 폭발 반경을 명확히 시각화하지 않으면 리뷰가 피상적 승인(rubber-stamping)으로 전락함을 보였다.

- **`coralstay` 실험 연결**: `enclave-ssh-queue`의 변경 지점 시각화·내장 Diff 뷰어와 `dev-tools/github-governance`의 고위험 경로 사람 직접 검토(`ADR-0002`) 설계 원전
- **학술 계보 (중복 축약 연결)**: 계보: [`EC-44`](https://arxiv.org/pdf/2509.14745)(AI PR 병목) 및 [`EC-48`](https://doi.org/10.1016/0165-6074%2885%2990032-8)(Naur 프로그램 이론 구축)과 직결되는 현대 코드 리뷰 원전

### EC-69. [Convergent Contemporary Software Peer Review Practices](https://doi.org/10.1145/2491411.2491444) (2013)

- **저자**: Peter C. Rigby, Christian Bird
- **게재처 · 심의**: Proceedings of the 2013 9th Joint Meeting on Foundations of Software Engineering (ACM ESEC/FSE 2013), pp. 202-212 — **Peer-Reviewed Classic (ACM ESEC/FSE 2013)**
- **식별자 · 외부 링크**: [`DOI:10.1145/2491411.2491444`](https://doi.org/10.1145/2491411.2491444) *(출판사 공식 랜딩 전용)*

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`enclave-ssh-queue/ApprovalSlicePolicy.swift#L175-L180`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/ApprovalSlicePolicy.swift#L175-L180) · [`enclave-ssh-queue/QueueActionPolicy.swift#L56-L77`](https://github.com/coralstay/enclave-ssh-queue/blob/main/Sources/EnclaveSSHQueueCore/QueueActionPolicy.swift#L56-L77) · 3~5파일 수정 예산 판정과 6→3+3/7→4+3 분할 계획 생성기(suggestSplitPlan)를 실제 Swift 코드로 구현했으나, 2인 동료 리뷰가 아닌 1인 하드웨어 게이트이며 5파일 초과 시 하드 차단 대신 적색 경고·분할 권고만 표시.

- **핵심 수치 · 수식**: Microsoft·Chrome·Android·AMD·Lucent 등 다조직 수십만 건 리뷰 수렴 분석; 변경 크기(파일·줄 수)가 커질수록 단위 줄당 결함 탐지 밀도 급락; 소규모 변경(수 파일 이내)·2명 리뷰어·당일 피드백으로 수렴.

**핵심 발견**

서로 다른 산업·오픈소스 대규모 프로젝트의 리뷰 이력을 비교한 결과, 성공적인 코드 리뷰 조직은 공통적으로 거대한 배치 리뷰 대신 소규모 변경 단위와 짧은 주기로 수렴했다. 변경 파일과 코드량이 임계치를 넘기면 인간의 작업 기억 한계 때문에 리뷰어당 결함 탐지율이 급격히 떨어진다.

- **`coralstay` 실험 연결**: `enclave-ssh-queue`의 1-depth 폭발 반경·3~5파일 슬라이싱 승인 단위 및 `enclave` 하드웨어 Touch ID 승인 전 범위 제한의 직접 실증 원전
- **학술 계보 (중복 축약 연결)**: 계보: Bacchelli & Bird([`EC-68`](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf)) 및 로렌 탄 `sequence-verifiable-units` 실무 원칙과 합치

### EC-70. [SWR-Bench: Assessing LLM Performance in Real-World Code Review Comment Generation](https://doi.org/10.1145/3808144) (2026)

- **저자**: Zhengran Zeng, Ruikai Shi, Keke Han, Yixin Li, Kaicheng Sun, Yidong Wang, Zhuohao Yu, Rui Xie, Wei Ye, Shikun Zhang
- **게재처 · 심의**: Proceedings of the ACM on Software Engineering (PACMSE), Vol. 3, Issue FSE, pp. 3093-3115 (ACM FSE 2026) — **Peer-Reviewed (ACM FSE 2026)**
- **식별자 · 외부 링크**: [`DOI:10.1145/3808144`](https://doi.org/10.1145/3808144); [`arXiv:2509.01494`](https://arxiv.org/abs/2509.01494) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2509.01494)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`반증·통제·대조 근거`** — [`.github/catalog.json#L6-L31`](https://github.com/coralstay/.github/blob/main/rulesets/catalog.json#L6-L31) · [`.github/sync_github_governance.py#L110-L119`](https://github.com/coralstay/.github/blob/main/scripts/sync_github_governance.py#L110-L119) · SWR-Bench 평가 하네스 코드는 0줄이며, .github 규칙 집합에서 Copilot 리뷰를 초안 1회(review_on_push=false)로 제한하고 fallback_policy를 JSON/ADR에 선언한 대조 근거(런타임 집행 미포함).

- **핵심 수치 · 수식**: 수동 검증 실제 GitHub PR 1,000건(전체 저장소 문맥 포함) 기반 자동 코드 리뷰 벤치마크; 단순 hunk 단독 평가의 착시를 제거하고 실제 수정 유도 유효성과 잡음 코멘트 비율을 분리 평가.

**핵심 발견**

기존 자동 코드 리뷰 벤치마크는 고립된 diff 조각만 보여줘 실제 저장소 문맥이 필요한 결함과 오탐 비용을 가리지 못했다.

SWR-Bench는 전체 프로젝트 문맥을 포함한 1,000건의 검증 PR에서 최전선 대형 언어 모델조차 실질적 결함 탐지 재현율과 저잡음 정밀도를 동시에 달성하기 어려움을 입증해, 자동 리뷰를 결정론적 CI·사람 리뷰의 대체재가 아닌 보조 계층으로 제한해야 함을 보였다.

- **`coralstay` 실험 연결**: `dev-tools/github-governance`(`ADR-0002` 초안 PR Copilot 1회 검토 + 고위험 경로 사람 직접 검토·결정론적 CI 상시 차단) 정책의 최전선 학술 근거
- **학술 계보 (중복 축약 연결)**: 계보: Sun et al.([`arXiv:2508.18771`](https://arxiv.org/abs/2508.18771), *Does AI Code Review Lead to Code Changes?*, 16종 GitHub Actions·178개 저장소·22,000+ 코멘트 실증)과 상보

### EC-71. [SoK: Taxonomy of Attacks on Open-Source Software Supply Chains](https://doi.org/10.1109/SP46215.2023.10179304) (2023)

- **저자**: Piergiorgio Ladisa, Henrik Plate, Matias Martinez, Olivier Barais
- **게재처 · 심의**: 2023 IEEE Symposium on Security and Privacy (IEEE S&P 2023), pp. 1509-1526 — **Peer-Reviewed (IEEE S&P 2023)**
- **식별자 · 외부 링크**: [`DOI:10.1109/SP46215.2023.10179304`](https://doi.org/10.1109/SP46215.2023.10179304); [`arXiv:2204.04008`](https://arxiv.org/abs/2204.04008) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2204.04008)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`.github/ci.yml#L39-L67`](https://github.com/coralstay/.github/blob/main/.github/workflows/ci.yml#L39-L67) · [`enclave-ssh-queue/release.yml#L61-L180`](https://github.com/coralstay/enclave-ssh-queue/blob/main/.github/workflows/release.yml#L61-L180) · [`dev-toolchain/01_bootstrap_asdf.sh#L49-L96`](https://github.com/coralstay/dev-toolchain/blob/main/scripts/install/01_bootstrap_asdf.sh#L49-L96) · [`homebrew-tap/enclave-ssh-queue.rb#L3`](https://github.com/coralstay/homebrew-tap/blob/main/Casks/enclave-ssh-queue.rb#L3) · [`canary-rollout-lab/canary_rollout.py#L278-L284`](https://github.com/coralstay/canary-rollout-lab/blob/main/engine/canary_rollout.py#L278-L284) · 40자리 Actions 해시 고정·SHA-256 선검증·SLSA 출처 증명·SPDX SBOM·@sha256: 불변 이미지를 실제 구현했으나, 일부 저장소 워크플로(kray release.yml·homebrew-tap ci.yml 등)는 아직 가변 태그(@v4/@v2)가 남아 전 저장소 일괄 적용은 미완료.

- **핵심 수치 · 수식**: 공격 트리 107개 고유 공격 벡터 × 94건 실제 공급망 침해 사고 × 33개 완화 통제(커밋·액션 해시 고정, 서명 출처 검증, 의존성 핀 고정, 빌드 격리); 보안 전문가 17명 + 개발자 134명 검증.

**핵심 발견**

현대 소프트웨어 공급망 침해는 소스 코드뿐 아니라 타깃 저장소 탈취, 태그 변조, CI/CD 워크플로 주입, 빌드 서버 오염, 패키지 레지스트리 타이포스쿼팅 등 전 수명주기에 걸쳐 발생한다. 저자들은 언어 비종속 공격 트리와 33개 방어 통제의 대응표를 제시해 버전·커밋 해시 고정과 암호화 출처 증명(`SLSA`)의 방어 범위를 정밀 규정했다.

- **`coralstay` 실험 연결**: `dev-tools/github-governance`(GitHub Actions 40자리 불변 커밋 해시 고정), `dev-tools/dev-toolchain`(`.tool-versions` 오프라인 번들 고정), `enclave-ssh-queue`·`ebpf-wire-to-code-tracer`(`SLSA`/`SBOM`), `upkeep` 보안 기준선의 직접 원전
- **학술 계보 (중복 축약 연결)**: 계보: `Reproducible Builds`([`EC-72`](https://arxiv.org/pdf/2104.06020)) 및 `enclave-ssh-queue` 하드웨어 서명·`SLSA v1.0`과 직결

### EC-72. [Reproducible Builds: Increasing the Integrity of Software Supply Chains](https://doi.org/10.1109/MS.2021.3073045) (2022)

- **저자**: Chris Lamb, Stefano Zacchiroli
- **게재처 · 심의**: IEEE Software, Vol. 39, No. 2, pp. 62-70 (2022) — **Peer-Reviewed (IEEE Software 2022)**
- **식별자 · 외부 링크**: [`DOI:10.1109/MS.2021.3073045`](https://doi.org/10.1109/MS.2021.3073045); [`arXiv:2104.06020`](https://arxiv.org/abs/2104.06020) · [**공개 원문 PDF 바로 열기 (arXiv)**](https://arxiv.org/pdf/2104.06020)

- **실제 코드 판정 · 구현 위치 (`origin/main`)**: **`부분·변형 구현`** — [`ebpf-wire-to-code-tracer/package_release.py#L128-L145`](https://github.com/coralstay/ebpf-wire-to-code-tracer/blob/main/scripts/package_release.py#L128-L145) · [`docsync/io_guard.py#L60-L67`](https://github.com/coralstay/docsync/blob/main/docsync_core/io_guard.py#L60-L67) · 전 저장소에 SOURCE_DATE_EPOCH·-ffile-prefix-map·다자 독립 재빌드 비트 일치 검증은 0줄이며, package_release.py도 uid/gid·경로만 정규화하고 mtime은 미고정 상태(docsync 정규화 JSON SHA-256과 정적 바이너리 체크섬 고정만 존재).

- **핵심 수치 · 수식**: 비결정성 5대 원천(타임스탬프·빌드 경로·파일시스템 순서·로캘·난수 시드) 제거(`SOURCE_DATE_EPOCH` 표준); 다자 독립 검증으로 단일 빌드 서버 신뢰 가정 제거.

**핵심 발견**

소스 코드가 공개되어 있고 서명되어 있더라도 빌드 머신이 오염되면 악성 바이너리가 정상 서명을 달고 배포될 수 있다(Thompson의 *Reflections on Trusting Trust* 위협). 저자들은 타임스탬프·경로·정렬 비결정성을 제거한 비트 단위 재현 가능 빌드와 독립 재빌드 대조가 공급망 무결성의 실질적 검증 수단임을 정리했다.

- **`coralstay` 실험 연결**: `dev-tools/dev-toolchain`·`homebrew-tap`·`ebpf-wire-to-code-tracer`(`musl -static` 정적 빌드)·`docsync`(결정론적 `SHA-256` 봉인)·`enclave-ssh-queue` 릴리스 무결성의 직접 원전
- **학술 계보 (중복 축약 연결)**: 계보: Ken Thompson(1984, *Reflections on Trusting Trust*) 및 `SoK: Supply Chain Attacks`([`EC-71`](https://arxiv.org/pdf/2204.04008)) 방어 축 완성

---

## `coralstay` 전체 49개 저장소 실험 의도 × 핵심 문헌 매핑 (공개 47[비포크 44 · 포크 3] + 비공개 2)

GitHub 계정 전체 49개 저장소(공개 47[비포크 44 + 포크 3 `Backlog.md`·`langgraph`·`llama_index`] + 비공개 2 `upkeep`·`infra-cost-radar`) 각각의 실제 실험 의도와 합당한 정본 문헌([`EC-01`](https://arxiv.org/pdf/2512.08296)~[`EC-72`](https://arxiv.org/pdf/2104.06020))을 연결한다(공개 저장소는 GitHub 링크, 비공개 2개는 경로만 표기).

| # | 저장소 (`~/githubs/...` 또는 원격 공개) | 영역 | 실험 의도 요약 | 연결 핵심 문헌 (공개 PDF 우선 · 외부 원문 바로가기) |
| :---: | :--- | :--- | :--- | :--- |
| 1 | [`.github-profile`](https://github.com/coralstay/coralstay) | 허브 · 감사 | 실험 1·2 출발 질문, coralstay 전체 49개 저장소(공개 47 · 비공개 2) 통합 검증 허브 및 강점·문제점 공개 대문 | [`EC-01`](https://arxiv.org/pdf/2512.08296) · [`EC-43`](https://arxiv.org/pdf/2507.09089) · [`EC-46`](https://arxiv.org/pdf/2506.12286) · [`EC-48`](https://doi.org/10.1016/0165-6074%2885%2990032-8) · [`EC-66`](https://doi.org/10.1109/ICSE.2019.00122) |
| 2 | [`papers-i-must-read`](https://github.com/coralstay/papers-i-must-read) | 허브 · 감사 | 전 워크스페이스 13대 기둥 72편 무중복 정본·19대 방법론·적대적 인용 감사 원장 | [`EC-01`](https://arxiv.org/pdf/2512.08296) · [`EC-21`](https://ieeexplore.ieee.org/ielx7/32/7106034/06963470.pdf) · [`EC-46`](https://arxiv.org/pdf/2506.12286) · [`EC-66`](https://doi.org/10.1109/ICSE.2019.00122) |
| 3 | [`workspace-audit`](https://github.com/coralstay/workspace-audit) | 허브 · 감사 | 로컬 워크스페이스 저장소 전수 구조·중복·드리프트·AI 내구성 적대적 감사 (전체 49개 저장소 체계 기준) | [`EC-15`](https://arxiv.org/pdf/2602.11988) · [`EC-43`](https://arxiv.org/pdf/2507.09089) · [`EC-45`](https://arxiv.org/pdf/2603.28592) · [`EC-48`](https://doi.org/10.1016/0165-6074%2885%2990032-8) · [`EC-66`](https://doi.org/10.1109/ICSE.2019.00122) |
| 4 | [`bin`](https://github.com/coralstay/bin) | 명령줄 제어 평면 (실험 2) | 워크스페이스 전역 60종 통합 명령줄 인터페이스 POSIX 상대 심볼릭 링크 단일 허브 | [`EC-31`](https://doi.org/10.1145/3009837.3009851) · [`EC-32`](https://arxiv.org/pdf/2405.15793) · [`EC-35`](https://aclanthology.org/2026.acl-long.1573.pdf) · [`EC-36`](https://arxiv.org/pdf/2605.24660) · [`EC-37`](https://arxiv.org/pdf/2610.30157) |
| 5 | [`cli-showcase`](https://github.com/coralstay/cli-showcase) | 명령줄 제어 평면 (실험 2) | 36종 와이어 타입·비트마스크 동적 계획법 유닉스 파이프 조합 탐색 시제품 | [`EC-31`](https://doi.org/10.1145/3009837.3009851) · [`EC-32`](https://arxiv.org/pdf/2405.15793) · [`EC-33`](https://arxiv.org/pdf/2402.01030) · [`EC-34`](https://aclanthology.org/2024.emnlp-industry.91.pdf) · [`EC-36`](https://arxiv.org/pdf/2605.24660) |
| 6 | [`dev-tools/engineering-baselines`](https://github.com/coralstay/engineering-baselines) | 명령줄 제어 평면 (실험 2) | CLI-01~09 계약 감사(`cli-audit`), 매 턴 스냅샷(`cli-matrix`), 변이(`mut-audit`)·아키텍처 적합성(`arch-fitness`) 게이트 | [`EC-14`](https://arxiv.org/pdf/2503.18666) · [`EC-18`](https://arxiv.org/pdf/2501.12862) · [`EC-19`](https://arxiv.org/pdf/2506.09289) · [`EC-34`](https://aclanthology.org/2024.emnlp-industry.91.pdf) · [`EC-35`](https://aclanthology.org/2026.acl-long.1573.pdf) · [`EC-37`](https://arxiv.org/pdf/2610.30157) |
| 7 | [`coralstay-software-factory`](https://github.com/coralstay/coralstay-software-factory) | 소프트웨어 팩토리 · 훅 (실험 1) | `Sigkill Foundry`: 태스크 단위 독립 프로세스 + `kill -9` 문맥 초기화 기반 4역할 소프트웨어 공장 | [`EC-01`](https://arxiv.org/pdf/2512.08296) · [`EC-02`](https://arxiv.org/pdf/2503.13657) · [`EC-03`](https://arxiv.org/pdf/2508.17536) · [`EC-06`](https://doi.org/10.1007/978-3-540-31010-5) · [`EC-07`](https://arxiv.org/pdf/2403.16971) · [`EC-13`](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) · [`EC-17`](https://arxiv.org/pdf/2310.01798) · [`EC-27`](https://doi.org/10.1109/MS.1989.10017) · [`EC-38`](https://arxiv.org/pdf/2505.06120) · [`EC-40`](https://arxiv.org/pdf/2601.06007) |
| 8 | [`coralstay-software-factory/components/agent-orchestrator`](https://github.com/coralstay/agent-orchestrator) | 소프트웨어 팩토리 · 훅 (실험 1) | 격리 `git worktree` 기반 역할형 에이전트 비동기 스폰·회수·독립 판정 오케스트레이터 | [`EC-04`](https://arxiv.org/pdf/2603.21489) · [`EC-07`](https://arxiv.org/pdf/2403.16971) · [`EC-08`](https://arxiv.org/pdf/2502.13965) · [`EC-13`](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) · [`EC-17`](https://arxiv.org/pdf/2310.01798) |
| 9 | [`coralstay-software-factory/components/claude-code-agile-hooks`](https://github.com/coralstay/claude-code-agile-hooks) | 소프트웨어 팩토리 · 훅 (실험 1) | 수명주기 Python 훅으로 테스트 선행·계획 승인·보안 게이트 강제(문자열 훅 우회 한계 계측 포함) | [`EC-10`](https://arxiv.org/pdf/2503.18813) · [`EC-11`](https://arxiv.org/pdf/2605.26298) · [`EC-14`](https://arxiv.org/pdf/2503.18666) · [`EC-15`](https://arxiv.org/pdf/2602.11988) · [`EC-16`](https://arxiv.org/pdf/2606.15549) · [`EC-20`](https://arxiv.org/pdf/2503.11926) · [`EC-23`](https://arxiv.org/pdf/2603.17973) |
| 10 | [`coralstay-software-factory/components/coding-agent-git-commit-tool`](https://github.com/coralstay/coding-agent-git-commit-tool) | 소프트웨어 팩토리 · 훅 (실험 1) | `prepare-commit-msg` 기반 커밋 규격·에이전트 출처 트레일러·공개 이력 보존 정책 | [`EC-14`](https://arxiv.org/pdf/2503.18666) · [`EC-44`](https://arxiv.org/pdf/2509.14745) · [`EC-71`](https://arxiv.org/pdf/2204.04008) |
| 11 | [`dev-tools/requirements-engineering`](https://github.com/coralstay/requirements-engineering) | 요구 · 표준 · 리팩토링 | 자연어 발화 모호어 제거, 환경 가정($K$)·명세($S$) 분리, `EARS` + `req-lint` 추적성 검증 | [`EC-24`](https://arxiv.org/pdf/2510.12702) · [`EC-25`](https://arxiv.org/pdf/2610.36584) · [`EC-41`](https://arxiv.org/pdf/2607.01953) · [`EC-42`](https://doi.org/10.1145/237432.237434) |
| 12 | [`dev-tools/engineering-standards`](https://github.com/coralstay/engineering-standards) | 요구 · 표준 · 리팩토링 | `SWEBOK V4.0a`·`PMBOK 8판`·`ISO 29119`·`IEEE 1012`·`OWASP ASVS` 국제 공학 표준 정본 색인 | [`EC-21`](https://ieeexplore.ieee.org/ielx7/32/7106034/06963470.pdf) · [`EC-22`](https://arxiv.org/pdf/2509.13942) · [`EC-25`](https://arxiv.org/pdf/2610.36584) · [`EC-26`](https://arxiv.org/pdf/2501.07531) |
| 13 | [`dev-tools/refactoring-mechanical`](https://github.com/coralstay/refactoring-mechanical) | 요구 · 표준 · 리팩토링 | 외부 행위 100% 보존 기계적 리팩토링 순서 강제·13언어 전략·PostgreSQL 3-릴리스 락 안전 마이그레이션 | [`EC-18`](https://arxiv.org/pdf/2501.12862) · [`EC-45`](https://arxiv.org/pdf/2603.28592) · [`EC-49`](https://arxiv.org/pdf/2405.20551) · [`EC-50`](https://doi.org/10.1109/TSE.2011.41) · [`EC-62`](https://doi.org/10.1145/2491411.2491431) |
| 14 | [`dev-tools/refactoring-domain`](https://github.com/coralstay/refactoring-domain) | 요구 · 표준 · 리팩토링 | 반례 주도 이중 진화 루프, 비결정성 5요소 감사, 시드 100% 재현 차분 오라클, `TLA+`/`Quint`/`Alloy`/`Lean 4`/`Z3` 검증 | [`EC-21`](https://ieeexplore.ieee.org/ielx7/32/7106034/06963470.pdf) · [`EC-24`](https://arxiv.org/pdf/2510.12702) · [`EC-51`](https://arxiv.org/pdf/2403.04651) · [`EC-52`](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf) · [`EC-53`](https://www.foundationdb.org/files/fdb-paper.pdf) |
| 15 | [`docsync`](https://github.com/coralstay/docsync) | 문서 · 헤더 · 운영 도구 | 오프라인 결정론적 프로젝트 유형별 문서 매트릭스·원시 산출물(`XML`/`JSON`) 기반 사실 원장 동기화 엔진 | [`EC-15`](https://arxiv.org/pdf/2602.11988) · [`EC-66`](https://doi.org/10.1109/ICSE.2019.00122) · [`EC-67`](https://arxiv.org/pdf/2010.01625) · [`EC-72`](https://arxiv.org/pdf/2104.06020) |
| 16 | [`dev-tools/source-header`](https://github.com/coralstay/source-header) | 문서 · 헤더 · 운영 도구 | 23종 확장자 YAML 머리말 및 `[왜][동작][확인][한계]` 4절 주석·본문 노트 린터 | [`EC-15`](https://arxiv.org/pdf/2602.11988) · [`EC-66`](https://doi.org/10.1109/ICSE.2019.00122) · [`EC-67`](https://arxiv.org/pdf/2010.01625) |
| 17 | [`dev-tools/central-docs-collector`](https://github.com/coralstay/central-docs-collector) | 문서 · 헤더 · 운영 도구 | 전 저장소 문서·의사결정·4대 AI 프롬프트(`5,217`건)·실행 궤적(`63`세션) 정화 수집기 | [`EC-02`](https://arxiv.org/pdf/2503.13657) · [`EC-09`](https://arxiv.org/pdf/2310.08560) · [`EC-12`](https://doi.org/10.1145/362375.362389) · [`EC-38`](https://arxiv.org/pdf/2505.06120) · [`EC-39`](https://arxiv.org/pdf/2502.05167) |
| 18 | [`session-checkpoints`](https://github.com/coralstay/session-checkpoints) | 문서 · 헤더 · 운영 도구 | 다중 저장소 에이전트 세션 경계 외부 영속 체크포인트(`CURRENT.json` 정본) | [`EC-09`](https://arxiv.org/pdf/2310.08560) · [`EC-13`](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) · [`EC-38`](https://arxiv.org/pdf/2505.06120) · [`EC-40`](https://arxiv.org/pdf/2601.06007) |
| 19 | [`troubleshooting`](https://github.com/coralstay/troubleshooting) | 문서 · 헤더 · 운영 도구 | 1차 소스코드 증거 기반 근본 원인 분석(RCA) 및 결정론적 재현 코드 아카이브 | [`EC-26`](https://arxiv.org/pdf/2501.07531) · [`EC-53`](https://www.foundationdb.org/files/fdb-paper.pdf) · [`EC-66`](https://doi.org/10.1109/ICSE.2019.00122) |
| 20 | [`dev-tools/dev-toolchain`](https://github.com/coralstay/dev-toolchain) | 거버넌스 · 승인 · 공급망 | `.tool-versions` 언어 런타임·`@oss` 오프라인 번들 고정 및 저장소별 단일 담당자 관리 | [`EC-37`](https://arxiv.org/pdf/2610.30157) · [`EC-71`](https://arxiv.org/pdf/2204.04008) · [`EC-72`](https://arxiv.org/pdf/2104.06020) |
| 21 | [`dev-tools/github-governance`](https://github.com/coralstay/.github) | 거버넌스 · 승인 · 공급망 | `coralstay/.github` 3단계 규칙 집합, 초안 PR Copilot 리뷰 폴백·작성-검토 분리, Actions 40자리 해시 고정 | [`EC-44`](https://arxiv.org/pdf/2509.14745) · [`EC-47`](https://doi.org/10.1016/0005-1098%2883%2990046-8) · [`EC-68`](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf) · [`EC-69`](https://doi.org/10.1145/2491411.2491444) · [`EC-70`](https://arxiv.org/pdf/2509.01494) · [`EC-71`](https://arxiv.org/pdf/2204.04008) |
| 22 | [`enclave-ssh-queue`](https://github.com/coralstay/enclave-ssh-queue) | 거버넌스 · 승인 · 공급망 | Apple Secure Enclave 하드웨어 키, 1-depth 폭발 반경·3~5파일 슬라이싱 Diff 뷰어·Touch ID 승인 게이트 | [`EC-12`](https://doi.org/10.1145/362375.362389) · [`EC-16`](https://arxiv.org/pdf/2606.15549) · [`EC-47`](https://doi.org/10.1016/0005-1098%2883%2990046-8) · [`EC-68`](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf) · [`EC-69`](https://doi.org/10.1145/2491411.2491444) · [`EC-71`](https://arxiv.org/pdf/2204.04008) · [`EC-72`](https://arxiv.org/pdf/2104.06020) |
| 23 | [`homebrew-tap`](https://github.com/coralstay/homebrew-tap) | 거버넌스 · 승인 · 공급망 | macOS 앱·명령줄 도구(`enclave-ssh-queue`) Homebrew Cask 서명·해시 고정 배포 | [`EC-71`](https://arxiv.org/pdf/2204.04008) · [`EC-72`](https://arxiv.org/pdf/2104.06020) |
| 24 | [`dev-tools/ebpf-wire-to-code-tracer`](https://github.com/coralstay/ebpf-wire-to-code-tracer) | 시스템 관측 · 배포 · 비용 | `kray`: 리눅스 커널 `L2 XDP~L7 Uprobe` 단일 `req_id` 나노초 지연 추적·상시 히스토그램·Zero-Drop SLA | [`EC-54`](https://doi.org/10.1145/2408776.2408794) · [`EC-55`](https://raw.githubusercontent.com/tohojo/xdp-paper/master/xdp-the-express-data-path.pdf) · [`EC-56`](https://doi.org/10.1145/3603269.3604823) · [`EC-71`](https://arxiv.org/pdf/2204.04008) · [`EC-72`](https://arxiv.org/pdf/2104.06020) |
| 25 | [`canary-rollout-lab`](https://github.com/coralstay/canary-rollout-lab) | 시스템 관측 · 배포 · 비용 | Google Cloud Run v2 점진적 카나리 배포 제어 엔진(`1→5→25→50%`)·자동 롤백·14대 배포 시나리오 | [`EC-54`](https://doi.org/10.1145/2408776.2408794) · [`EC-57`](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf) · [`EC-58`](https://doi.org/10.1145/3292500.3330722) · [`EC-62`](https://doi.org/10.1145/2491411.2491431) |
| 26 | [`pg-orm-boundary-lab`](https://github.com/coralstay/pg-orm-boundary-lab) | 영속성 · 실전 서비스 | `PostgreSQL 18 × Hibernate 7` 6축 영속성 경계 분리 실험(클라우드 비용 중단·미검증 투명 공개 아카이브) | [`EC-59`](https://doi.org/10.1145/1620585.1620587) · [`EC-60`](https://hyperloop-rails.github.io/220-HowNotStructure.pdf) · [`EC-62`](https://doi.org/10.1145/2491411.2491431) |
| 27 | [`toy-project/settlebook`](https://github.com/coralstay/settlebook) | 영속성 · 실전 서비스 | 외식 다점포 배달 매출 정산·불변 복식부기 원장·`FORCE RLS`·4자 대사·`origin/main` PIT 변이 84.20%(`SERIALIZABLE SSI` 미사용) | [`EC-18`](https://arxiv.org/pdf/2501.12862) · [`EC-24`](https://arxiv.org/pdf/2510.12702) · [`EC-46`](https://arxiv.org/pdf/2506.12286) · [`EC-59`](https://doi.org/10.1145/1620585.1620587) · [`EC-61`](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf) · [`EC-62`](https://doi.org/10.1145/2491411.2491431) |
| 28 | [`toy-project/erp-toy`](https://github.com/coralstay/erp-toy) | 영속성 · 실전 서비스 | `C# .NET 8`·`Oracle 23ai`·`Blazor`·`CoreWCF` 전사적 자원 관리(ERP) 설계·규격 저장소(`origin/main` 설계 문서 14종, 구현 코드 0줄) | [`EC-24`](https://arxiv.org/pdf/2510.12702) · [`EC-59`](https://doi.org/10.1145/1620585.1620587) · [`EC-61`](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf) · [`EC-62`](https://doi.org/10.1145/2491411.2491431) |
| 29 | [`toy-project/react-next-spring-postgresql-terraform-aws`](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws) | 영속성 · 실전 서비스 | `Next.js`·`Spring Boot`·`PostgreSQL`·`Terraform`·`AWS` 풀스택 게시판 실증 워크로드 | [`EC-46`](https://arxiv.org/pdf/2506.12286) · [`EC-60`](https://hyperloop-rails.github.io/220-HowNotStructure.pdf) · [`EC-62`](https://doi.org/10.1145/2491411.2491431) |
| 30 | [`toy-project/pdf-flow-markdown`](https://github.com/coralstay/pdf-flow-markdown) | 문서 파싱 · 읽기 흐름 | 이미지 기반 PDF 사람 기준 읽기 흐름(`Reading Flow`) 보존 표준 중간 표현(`flow.ir.v1`)·`OmniDocBench` 통제 평가 | [`EC-29`](https://aclanthology.org/2025.findings-naacl.176.pdf) · [`EC-63`](https://arxiv.org/pdf/2206.01062) · [`EC-64`](https://arxiv.org/pdf/2412.07626) · [`EC-65`](https://aclanthology.org/2023.emnlp-main.846.pdf) |
| 31 | [`toy-project/pdf-flow-server`](https://github.com/coralstay/pdf-flow-server) | 문서 파싱 · 읽기 흐름 | 악성 PDF·`TarSlip` 방어, 순수 코어·비동기 파이프라인 기반 포터블 마크다운(`.pmd.md`) 변환 실운영 서버 | [`EC-12`](https://doi.org/10.1145/362375.362389) · [`EC-18`](https://arxiv.org/pdf/2501.12862) · [`EC-46`](https://arxiv.org/pdf/2506.12286) · [`EC-63`](https://arxiv.org/pdf/2206.01062) · [`EC-64`](https://arxiv.org/pdf/2412.07626) · [`EC-65`](https://aclanthology.org/2023.emnlp-main.846.pdf) |
| 32 | [`freeride`](https://github.com/coralstay/freeride) | 지식 코드화 · 실행 가능 카타 (실험 1) | 기술 원서 234권·표준 649건을 17개 실행 가능 수련 과제(Kata)·검증 테스트로 전환하는 연합 마스터 | [`EC-19`](https://arxiv.org/pdf/2506.09289) · [`EC-28`](https://arxiv.org/pdf/2305.16291) · [`EC-29`](https://aclanthology.org/2025.findings-naacl.176.pdf) · [`EC-30`](https://arxiv.org/pdf/2612.07455) · [`EC-48`](https://doi.org/10.1016/0165-6074%2885%2990032-8) |
| 33 | [`freeride/doctree`](https://github.com/coralstay/doctree) | 지식 코드화 · 실행 가능 카타 (실험 1) | `freeride` 단일 정본 컨트롤러 CLI(고정 문자열 `grep -rnFI` 검색 · `@snippet` 검증 · 10줄 `AGENTS.md`; `Lucene BM25` 미구현) | [`EC-15`](https://arxiv.org/pdf/2602.11988) · [`EC-28`](https://arxiv.org/pdf/2305.16291) · [`EC-29`](https://aclanthology.org/2025.findings-naacl.176.pdf) · [`EC-30`](https://arxiv.org/pdf/2612.07455) · [`EC-42`](https://doi.org/10.1145/237432.237434) |
| 34 | [`freeride/handcrafted-python`](https://github.com/coralstay/handcrafted-python) | 지식 코드화 · 실행 가능 카타 (실험 1) | 파이썬·AI 카타 5계층 검증 및 Apple Vision OCR·2단 VLM 문서 전사 실험 트랙 | [`EC-19`](https://arxiv.org/pdf/2506.09289) · [`EC-29`](https://aclanthology.org/2025.findings-naacl.176.pdf) · [`EC-30`](https://arxiv.org/pdf/2612.07455) · [`EC-64`](https://arxiv.org/pdf/2412.07626) · [`EC-65`](https://aclanthology.org/2023.emnlp-main.846.pdf) |
| 35 | [`freeride/coding-style-refactoring-principles`](https://github.com/coralstay/coding-style-refactoring-principles) | 지식 코드화 · 실행 가능 카타 (실험 1) | 클린 코드·리팩토링·단위 테스트 원서 35권 기반 다언어 실행 가능 카타 트랙 | [`EC-28`](https://arxiv.org/pdf/2305.16291) · [`EC-45`](https://arxiv.org/pdf/2603.28592) · [`EC-49`](https://arxiv.org/pdf/2405.20551) · [`EC-50`](https://doi.org/10.1109/TSE.2011.41) |
| 36 | [`freeride/databases`](https://github.com/coralstay/databases) | 지식 코드화 · 실행 가능 카타 (실험 1) | 7대 데이터베이스·SQL 원서 18종 및 락 안전 테이블 리팩토링 실행 가능 카타 트랙 | [`EC-28`](https://arxiv.org/pdf/2305.16291) · [`EC-59`](https://doi.org/10.1145/1620585.1620587) · [`EC-60`](https://hyperloop-rails.github.io/220-HowNotStructure.pdf) · [`EC-62`](https://doi.org/10.1145/2491411.2491431) |
| 37 | [`freeride/handcrafted-cpp`](https://github.com/coralstay/handcrafted-cpp) | 지식 코드화 · 실행 가능 카타 (실험 1) | C/C++20·23·리눅스 시스템·성능 분석 원서 실행 가능 카타 트랙 | [`EC-28`](https://arxiv.org/pdf/2305.16291) · [`EC-54`](https://doi.org/10.1145/2408776.2408794) · [`EC-55`](https://raw.githubusercontent.com/tohojo/xdp-paper/master/xdp-the-express-data-path.pdf) · [`EC-72`](https://arxiv.org/pdf/2104.06020) |
| 38 | [`freeride/handcrafted-java`](https://github.com/coralstay/handcrafted-java) | 지식 코드화 · 실행 가능 카타 (실험 1) | `Java 25` 언어 명세·JVM·동시성·Spring·영속성 원서 실행 가능 카타 트랙 | [`EC-28`](https://arxiv.org/pdf/2305.16291) · [`EC-59`](https://doi.org/10.1145/1620585.1620587) · [`EC-60`](https://hyperloop-rails.github.io/220-HowNotStructure.pdf) |
| 39 | [`freeride/cloud-devops`](https://github.com/coralstay/cloud-devops) | 지식 코드화 · 실행 가능 카타 (실험 1) | 클라우드 인프라·CI/CD·IaC·관측성 원서 실행 가능 카타 트랙 | [`EC-26`](https://arxiv.org/pdf/2501.07531) · [`EC-28`](https://arxiv.org/pdf/2305.16291) · [`EC-57`](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf) · [`EC-71`](https://arxiv.org/pdf/2204.04008) |
| 40 | [`freeride/networking`](https://github.com/coralstay/networking) | 지식 코드화 · 실행 가능 카타 (실험 1) | `L2~L7`·`TCP/IP`·`HTTP/1.1·2·3`·`TLS`·소켓·패킷 분석 원서·RFC 실행 가능 카타 트랙 | [`EC-28`](https://arxiv.org/pdf/2305.16291) · [`EC-54`](https://doi.org/10.1145/2408776.2408794) · [`EC-55`](https://raw.githubusercontent.com/tohojo/xdp-paper/master/xdp-the-express-data-path.pdf) · [`EC-56`](https://doi.org/10.1145/3603269.3604823) |
| 41 | [`freeride/software-architecture`](https://github.com/coralstay/software-architecture) | 지식 코드화 · 실행 가능 카타 (실험 1) | 소프트웨어 아키텍처·분산 시스템 트레이드오프·진화적 아키텍처 원서 실행 가능 카타 트랙 | [`EC-28`](https://arxiv.org/pdf/2305.16291) · [`EC-52`](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf) · [`EC-53`](https://www.foundationdb.org/files/fdb-paper.pdf) · [`EC-61`](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf) |
| 42 | [`dev-tools/omnivim`](https://github.com/coralstay/omnivim) | 지식 코드화 · 실행 가능 카타 (실험 1) | IDE·Vim/Neovim 단축키 일원화 및 22개 챕터 144개 자동 채점·복원 반복 수련 트랙 | [`EC-28`](https://arxiv.org/pdf/2305.16291) · [`EC-48`](https://doi.org/10.1016/0165-6074%2885%2990032-8) |
| 43 | [`central-docs`](https://github.com/coralstay/central-docs) | 허브 · 감사 (원격 공개 아카이브) | 실험 프롬프트 시계열(5,217건 · 63세션), 소프트웨어 공학 의사결정 기록(995건), 보유 도서 234권 서지 검증 중앙 아카이브 | [`EC-15`](https://arxiv.org/pdf/2602.11988) · [`EC-41`](https://arxiv.org/pdf/2607.01953) · [`EC-43`](https://arxiv.org/pdf/2507.09089) · [`EC-66`](https://doi.org/10.1109/ICSE.2019.00122) |
| 44 | [`github-gardenning`](https://github.com/coralstay/github-gardenning) | 허브 · 감사 (원격 공개 아카이브) | 다중 저장소 읽기 전용 관측, 3x3 운영 매트릭스, 프롬프트-코드 인과 분석 및 회귀 추적 관측 저장소 | [`EC-43`](https://arxiv.org/pdf/2507.09089) · [`EC-44`](https://arxiv.org/pdf/2509.14745) · [`EC-45`](https://arxiv.org/pdf/2603.28592) · [`EC-66`](https://doi.org/10.1109/ICSE.2019.00122) |
| 45 | [`Backlog.md`](https://github.com/coralstay/Backlog.md) *(포크)* | 공개 포크 · 협업 참조 | 사람과 AI 에이전트 간 Git 기반 태스크·드래프트 인계 백로그 도구 포크 | [`EC-04`](https://arxiv.org/pdf/2603.21489) · [`EC-14`](https://arxiv.org/pdf/2503.18666) |
| 46 | [`langgraph`](https://github.com/coralstay/langgraph) *(포크)* | 공개 포크 · 에이전트 프레임워크 참조 | 상태 그래프 기반 내결함 에이전트 런타임(LangGraph) 비교·참조 포크 | [`EC-01`](https://arxiv.org/pdf/2512.08296) · [`EC-02`](https://arxiv.org/pdf/2503.13657) · [`EC-08`](https://arxiv.org/pdf/2502.13965) |
| 47 | [`llama_index`](https://github.com/coralstay/llama_index) *(포크)* | 공개 포크 · 문서 검색 참조 | AI 문서 파싱·검색 증강 생성(LlamaIndex) 비교·참조 포크 | [`EC-29`](https://aclanthology.org/2025.findings-naacl.176.pdf) · [`EC-64`](https://arxiv.org/pdf/2412.07626) |
| 48 | `upkeep` *(비공개)* | 거버넌스 · 승인 · 공급망 | 비공개 계정·키·서명·에이전트 규칙 동기화 및 운영 보안 기준선 관리 | [`EC-12`](https://doi.org/10.1145/362375.362389) · [`EC-16`](https://arxiv.org/pdf/2606.15549) · [`EC-71`](https://arxiv.org/pdf/2204.04008) |
| 49 | `infra-cost-radar` *(비공개)* | 시스템 관측 · 배포 · 비용 | 16종 클라우드 플랫폼 배포 자원 자동 탐색 및 월별·12개월 비용 가드레일 감시 앱 | [`EC-40`](https://arxiv.org/pdf/2601.06007) · [`EC-57`](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf) |

---

## 관련 문서 바로가기

- [대문 · 대립쌍 5선 · 72편 링크 지도](../README.md) · [방법론 · 기업 사례 (02)](02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [적대적 감사 원장 (03)](03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) · [이론 · 가설 (04)](04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) · [읽기 전략 가이드 (05)](05-READING_STRATEGY_AND_NOTES_GUIDE.md)
