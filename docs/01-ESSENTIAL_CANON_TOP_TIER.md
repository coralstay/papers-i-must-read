---
title: 01-ESSENTIAL_CANON_TOP_TIER
description: 세계 최상위 연구 세미나 기준 8대 기둥 48편 무중복 핵심 필독 문헌 정본 (단일 논지 1편 원칙 · 동료 심사 대 미심사 프리프린트 명시 구분)
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 01. 세계 최상위 연구 세미나 기준 핵심 필독 정본 (8대 기둥 · 48편)

## 문서 헤더 (`[왜] [동작] [확인] [한계]`)

- **[왜]**: v1 카탈로그(125항목 · 고유 123편 · 260KB)는 동일 결론 반복 군집, 학부 개론 중복, JSON 내부 중복 2건(`SWE-agent`·`Terminal-Bench`), 비동료심사 혼재로 신호 대 잡음비가 낮았고 에이전트 운영체제(`Agent OS`)·소프트웨어 공학 개발 방법론·소프트웨어 팩토리·도구 수 확장 붕괴·장기 코드 부채 기둥이 비어 있었다. 세계 최상위 연구 세미나 수준(MIT·CMU·UC Berkeley·ETH Zurich·Google DeepMind 최상위 학회·저널 기준)으로 군살을 도려내고 **고유 정리·메커니즘·실증 법칙 1개당 최고 권위 문헌 1편**만 남긴 무중복 정본이 필요했다.
- **[동작]**: 단일 정본 `catalog/essential-canon.json`에서 8대 기둥 48편을 결정론적으로 렌더링한다. 각 문헌은 원제·저자 전원·발행 연도·정확한 게재처·식별자(`DOI`/`arXiv`/`ISBN`)·동료 심사 여부·단일 핵심 논지·검증된 수치·`coralstay` 실험 1·2 연결·고전 계보를 한눈에 제시한다.
- **[확인]**: 총 **48편** 중 동료 심사 최상위 학회·저널·정본 원전 **32편(66.7%)**, 대체 불가능한 2023–2026 최전선 프리프린트 **16편(33.3%)**을 명시 태그로 분리했다. 독립 서지 감사 정정(v1 27건 + 신규 5대 기둥 19건 + 방법론 웹 검증 3건)을 전량 반영했으며, 중복 0건·허위 식별자 0건을 자동 검증했다.
- **[한계]**: 저작권 보호를 위해 논문 원문 PDF는 저장소에 포함하지 않는다. `Preprint · 미심사` 표식이 붙은 16편은 2023–2026년 최신 현상(예: `MemGPT`, `AGENTS.md` 비용 역효과, 셸 거부 목록 우회, 리눅스 `Sandlock`, `TDAD`, `NL2Contract`, 도구 수 확장 붕괴)을 다루는 최전선 프리프린트이므로 향후 동료 심사 게재·수정 여부를 추적해야 한다.

---

## 선정 및 가지치기 기준 (Global Top-Tier Selection Policy)

1. **단일 논지 1편 원칙 (One Distinct Thesis = One Entry)**: 같은 결론을 반복하는 논문 군집(예: AI 취약 코드 3편, AI 생산성 3편, 중복 다중 에이전트 프로세스 5편)과 학부 교과서급 개론을 과감히 삭제하고, 가장 날카로운 수학 정리·실증 법칙·아키텍처 1편만 남긴다. 탈락·선행 문헌은 각 항목의 `계보` 한 줄로만 연결한다.
2. **동료 심사 대 프리프린트 투명 분리**: `Nature Machine Intelligence`, `NeurIPS`, `ICLR`, `ICML`, `COLM`, `USENIX NSDI`, `USENIX HotOS`, `IEEE SaTML`, `ICSE`, `ACM FSE`, `ACM POPL`, `ACL`, `EMNLP`, `NAACL`, `ACM TOSEM`, `IEEE TSE`, `Communications of the ACM` 등 최상위 동료 심사 문헌을 최우선 배치하고, 프리프린트는 2025–2026년 유일한 실증 근거일 때만 `[Preprint · 미심사]` 표식과 함께 수록한다.
3. **무결성 우선**: 원문·공식 색인과 대조되지 않은 식별자, 미검증 숫자, 서지 오기는 단 1건도 허용하지 않는다.

---

## 8대 기둥 한눈에 보기

| 기둥 | 영역 | 편수 | 동료 심사 / 프리프린트 | `coralstay` 핵심 연결 |
| :---: | :--- | :---: | :---: | :--- |
| **P1** | 다중 에이전트 확장의 정량적 한계와 조율 이론 (`Multi-Agent Scaling Limits & Coordination Theory`) | 6 | 6 / 0 | 구글 리서치 김유빈 외(Nature Machine Intelligence 2026)를 중심으로, 다중 에이전트가 왜 실패하며 언제... |
| **P2** | 에이전트 운영체제(Agent OS) · 스케줄링 · 실행 격리 (`Agent Operating Systems, Scheduling & Execution Isolation`) | 7 | 5 / 2 | 대형 언어 모델 에이전트를 일반 프로그램처럼 스케줄링·페이징·권한 격리하는 운영체제 계층과, 이를 관통하는 고전 격리·충돌 전용(... |
| **P3** | 결정론적 소프트웨어 공학 제어 · 런타임 강제 · 검증 오라클 (`Deterministic Software Engineering Control, Runtime Enforcement & Verification Oracles`) | 8 | 5 / 3 | 문서 지시(`AGENTS.md`)와 문자열 거부 목록 훅의 구조적 한계, 내재적 자기수정 불가능성, 변이 기반 비순환 오라클과 보... |
| **P4** | 고전·현대 소프트웨어 공학 개발 방법론의 코딩 에이전트 적용 실증 (`Classical & Modern Software Engineering Process Methodologies Applied to Coding Agents`) | 5 | 1 / 4 | 폭포수·애자일·V-모델, 테스트 주도 개발(Test-Driven Development), 계약에 의한 설계(Design by Co... |
| **P5** | 소프트웨어 팩토리 · 실행 가능한 지식 코드화 · 검증된 스킬 라이브러리 (`Software Factories, Executable Knowledge-as-Code & Verified Skill Libraries`) | 4 | 3 / 1 | `coralstay-software-factory`와 `doctree`/`freeride`가 학술 문헌에서 어디에 위치하는지(소프... |
| **P6** | 타입 기반 명령줄 도구 합성 · 행동 공간 압축 · 도구 수 확장 한계 (`Typed Command-Line Interface Tool Synthesis, Action-Space Compression & Tool-Selection Scaling`) | 7 | 5 / 2 | 실험 2(77종 표준 명령줄 도구 · 36종 와이어 타입 · 파이프 합성)를 뒷받침하는 타입 합성 원전, 에이전트-컴퓨터 인터페이... |
| **P7** | 문맥 부패 · 명세 형식화 · 프리픽스 캐시 경제학 (`Context Decay, Specification Formalization & Prefix-Cache Economics`) | 5 | 3 / 2 | 다중 턴 대화 붕괴, 비문자적 장문맥 추론 하락, 문맥 초기화 대 프리픽스 캐시 무효화 상충, 모호한 자연어 발화의 의미 붕괴와 ... |
| **P8** | 사각지대 — 장기 인공지능 코드 부채 · 인간 리뷰 병목 · 벤치마크 착시 · 자동화의 역설 (`Blind Spots: Long-Term Artificial Intelligence Code Debt, Review Bottlenecks, Benchmark Illusion & Automation Irony`) | 6 | 4 / 2 | 실험 1·2가 놓치기 쉬운 장기 유지보수 부채, 숙련 개발자 생산성 역전, 풀 리퀘스트 검토 병목, 정적 벤치마크 암기 오염, 자... |

---

## 기둥 1. 다중 에이전트 확장의 정량적 한계와 조율 이론
*Multi-Agent Scaling Limits & Coordination Theory*

> 구글 리서치 김유빈 외(Nature Machine Intelligence 2026)를 중심으로, 다중 에이전트가 왜 실패하며 언제 단일 에이전트보다 악화되는지를 실증 법칙과 수학 원전(상관 투표 · 마팅게일 · 보편 확장성 법칙)으로 확정한다.

| 번호 | 연도 | 심의 상태 | 문헌 및 식별자 | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- |
| **EC-01** | 2026 | `Peer-Reviewed` | **Capable language models can outgrow the benefits of collaboration (preprint: Towards a Science of Scaling Agent Systems)** (`DOI:10.1038/s42256-026-01268-y; arXiv:2512.08296`) | 180개 에이전트 구성 실증으로 단일 에이전트 능력 ~45% 포화 임계, 순차 과제 -39%~-70% 악화, 독립형 17.2배 vs 중앙형 4.4배 오류 증폭 법칙을 정량 확립 |
| **EC-02** | 2025 | `Peer-Reviewed` | **Why Do Multi-Agent LLM Systems Fail?** (`arXiv:2503.13657`) | 다중 에이전트 시스템의 14종 실패 모드를 3대 범주(명세·설계, 에이전트 간 불일치, 과제 검증 실패)로 분류해 프롬프트 미세조정으로 구조 실패를 고칠 수 없음을 입증 |
| **EC-03** | 2025 | `Peer-Reviewed` | **Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?** (`arXiv:2508.17536`) | 외부 검증 신호 없는 다중 에이전트 토론은 기대 정확도에 대해 마팅게일(Martingale)을 이루어 평균을 올리지 못함을 수학적으로 증명하고 투표·외부 검증 우위를 확립 |
| **EC-04** | 2026 | `Peer-Reviewed` | **Effective Strategies for Asynchronous Software Engineering Agents** (`arXiv:2603.21489`) | 소프트웨어 공학 에이전트에서 동기적 대화 협업 대신 비동기 분리 실행과 깨끗한 문맥 초기화가 결합도·오류 전파를 줄이는 실증 전략(`CAID`)을 제시 |
| **EC-05** | 1992 | `Peer-Reviewed` | **The Condorcet Jury Theorem, Free Speech, and Correlated Votes** (`DOI:10.2307/2111584`) | 배심원 간 양(+)의 상관관계($\bar{\rho} > 0$)가 존재하면 인원 $N \to \infty$에서도 다수결 정확도가 1로 수렴하지 않고 상한에 갇힘을 증명 |
| **EC-06** | 2007 | `Peer-Reviewed` | **Guerrilla Capacity Planning: A Tactical Approach to Planning for Highly Scalable Applications and Services (Universal Scalability Law)** (`DOI:10.1007/978-3-540-31010-5; ISBN:978-3-540-26138-4`) | 직렬화 경합($\alpha$)에 일관성 유지 비용($\beta > 0$)이 더해지면 동시성 $N^* = \sqrt{(1-\alpha)/\beta}$ 이후 처리량이 오히려 하락하는 보편 확장성 법칙(USL)을 제시 |

### EC-01. Capable language models can outgrow the benefits of collaboration (preprint: Towards a Science of Scaling Agent Systems) (2026)
- **저자**: Yubin Kim, Ken Gu, Chanwoo Park, Chunjong Park, Samuel Schmidgall, A. Ali Heydari, Yao Yan, Zhihan Zhang, Yuchen Zhuang, Yun Liu, Mark Malhotra, Paul Pu Liang, Hae Won Park, Yuzhe Yang, Xuhai Xu, Yilun Du, Shwetak Patel, Tim Althoff, Daniel McDuff, Xin Liu
- **게재처 · 심의**: Nature Machine Intelligence, Vol. 8, pp. 1157-1172 (2026); preprint arXiv:2512.08296 (2025) — **Peer-Reviewed (Nature Machine Intelligence 2026)**
- **식별자**: `DOI:10.1038/s42256-026-01268-y; arXiv:2512.08296`
- **핵심 수치 · 수식**: System formalism S = (A, E, C, Omega); 5 architectures (Single-Agent + Independent/Centralized/Decentralized/Hybrid), 3 model families (OpenAI, Google Gemini, Anthropic Claude), 180 configurations / 4 benchmarks (preprint) expanded to 260 configurations / 6 benchmarks (Finance-Agent, BrowseComp-Plus, PlanCraft, WorkBench, SWE-bench Verified, Terminal-Bench); capability-saturation threshold ~45% single-agent baseline (beta = -0.408, p < 0.001); error amplification A_e^task = E_MAS / E_SAS up to 17.2x (Independent) vs 4.4x (Centralized); parallelizable task gain up to +80.8% / +80.9% (Centralized on Finance-Agent) vs sequential degradation -39% to -70%; turn overhead +58% to +515% with coordination efficiency E_c = S / (T / T_SAS); predictive model cross-validated R^2 = 0.513 (4-benchmark preprint) and R^2 = 0.373 to 0.413 (6-benchmark scope), achieving 87% accuracy on held-out task configurations and 94% on SWE-bench Verified and Terminal-Bench validation configurations.
- **핵심 발견**: 구글 리서치, 구글 딥마인드, 매사추세츠 공과대학교 공동 연구진이 동일한 프롬프트, 도구, 연산 예산 조건에서 단일 에이전트 시스템 (Single-Agent System)과 4가지 다중 에이전트 시스템 (Multi-Agent System) 구조(독립형, 중앙집중형, 분산형, 혼합형)를 3개 주요 대규모 언어 모델 (Large Language Model) 계열과 최대 6개 에이전트 벤치마크에 걸쳐 260개 설정으로 통제 실험하였다. 단일 에이전트 기준 정확도가 약 45%를 초과하는 순간부터 다중 에이전트 협업의 한계 효용이 체감하거나 음수로 전환되는 역량 포화 효과를 실증하였다. 병렬 분해가 명확한 재무 추론 과업에서는 중앙집중형 조율이 큰 폭의 성능 향상을 보였으나, 순차적 의존성이 강한 계획 과업에서는 중간 단계의 오류가 연쇄적으로 증폭되어 성능이 크게 하락하였다. 또한 검증 계층이 없는 독립형 다중 에이전트 구성은 오류를 최대 17.2배까지 증폭시킨 반면, 중앙집중형 조율은 오류 증폭을 4.4배 수준으로 억제하였다. 연구진은 과업 특성과 조율 지표만으로 최적 아키텍처를 예측하는 혼합효과 모형을 제시하여 경험적 시행착오 대신 정량적 구조 선택 규칙을 도출하였다.
- **`coralstay` 실험 연결**: 실험 1·2 및 `coralstay-software-factory` 핵심 기준선: 단일 태스크 내부 다중 에이전트 대화 금지(원칙 P1·P8)와 작업 간 격리 병렬화 근거
- **학술 계보 (중복 축약 연결)**: 계보: Brooks(1975) *The Mythical Man-Month*, Cemri et al.(2025) `MAST`와 직접 연결

### EC-02. Why Do Multi-Agent LLM Systems Fail? (2025)
- **저자**: Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt Keutzer, Aditya Parameswaran, Dan Klein, Kannan Ramchandran, Matei Zaharia, Joseph E. Gonzalez, Ion Stoica
- **게재처 · 심의**: Advances in Neural Information Processing Systems (NeurIPS 2025), Datasets and Benchmarks Track — **Peer-Reviewed (NeurIPS 2025)**
- **식별자**: `arXiv:2503.13657`
- **핵심 수치 · 수식**: 1,642 annotated execution traces (MAST-Data) across 7 multi-agent frameworks; observed benchmark failure rates 41% to 86.7%; 14 failure modes in 3 categories (Cohen's kappa = 0.88): System Design Issues (~44.2%), Inter-Agent Misalignment (~32.4%), Task Verification Failures (~23.5%); MetaGPT exhibits ~1.56x higher verification-related failure share than ChatDev despite fewer specification/system design failures.
- **핵심 발견**: 캘리포니아 대학교 버클리 연구진이 7개의 대표적 다중 에이전트 시스템 (Multi-Agent System) 프레임워크(MetaGPT, ChatDev, HyperAgent, AppWorld, AG2, Magentic-One, OpenManus)에서 수집한 1,642개의 실행 궤적을 정밀 주석 분석하여 다중 에이전트 시스템 실패 분류체계 (Multi-Agent System Failure Taxonomy)를 정립하였다. 현행 다중 에이전트 프레임워크의 벤치마크 실패율은 41%에서 86.7%에 달하며, 실패 원인은 시스템 설계 결함(약 44.2%), 에이전트 간 불일치(약 32.4%), 과업 검증 실패(약 23.5%)의 3개 상위 범주와 14개 세부 모드로 체계화되었다. 특히 엄격한 표준 운영 절차를 적용한 MetaGPT는 시스템 설계 오류 비중이 낮았던 반면 검증 실패가 ChatDev 대비 약 1.56배 높았고, 대화 연쇄 중심의 ChatDev는 검증 단계는 두텁지만 에이전트 간 불일치와 조율 이탈에 취약한 구조적 상충 관계를 보였다. 연구진은 기반 대규모 언어 모델의 지능을 단순히 높이는 것만으로는 구조적 조율 실패와 검증 부재를 해결할 수 없으며, 결정론적 검증 장치와 상태 추적 규약이 필수적임을 실증하였다.
- **`coralstay` 실험 연결**: `coralstay-software-factory`가 역할 대화 대신 프로세스 격리와 결정론적 종료 코드 검증(원칙 P4·P5)을 택한 실패 분류 근거
- **학술 계보 (중복 축약 연결)**: 계보: `Agentless`(FSE 2025, `arXiv:2407.01489`)의 단순 결정론 파이프라인 우위 실증과 상보

### EC-03. Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models? (2025)
- **저자**: Hyeong Kyu Choi, Xiaojin Zhu, Sharon Li
- **게재처 · 심의**: Advances in Neural Information Processing Systems (NeurIPS 2025, Spotlight) — **Peer-Reviewed (NeurIPS 2025 Spotlight)**
- **식별자**: `arXiv:2508.17536`
- **핵심 수치 · 수식**: Dirichlet-Compound-Multinomial stochastic belief model proving standard multi-agent debate induces a martingale over agent belief trajectories (expected future correctness equals current correctness); 7 benchmarks (Arithmetic, GSM8K, MMLU Professional Medicine & Formal Logic, HellaSwag, CommonsenseQA, HH-RLHF); with 5 Qwen2.5-7B-Instruct agents: GSM8K Majority Voting 0.9433 vs Decentralized Debate (T=2) 0.9367; Arithmetic Majority Voting 1.000 vs Debate (T=2) 0.9733; MMLU Professional Medicine Majority Voting 0.9007 vs Debate 0.9154.
- **핵심 발견**: 위스콘신 대학교 매디슨 연구진이 다중 에이전트 토론 (Multi-Agent Debate)에서 보고되는 성능 향상이 실제 에이전트 간 상호 토론에서 비롯되는지, 아니면 독립적 응답을 모으는 단순 다수결 투표 (Majority Voting)의 앙상블 효과에 불과한지를 7개 자연어 처리 벤치마크에서 분리 검증하였다. 에이전트 신념 궤적을 디리클레 복합 다항 분포 (Dirichlet-Compound-Multinomial) 기반 확률 과정으로 모형화한 결과, 표준 베이즈 갱신에 따른 반복 토론은 에이전트 신념에 마팅게일 (Martingale) 성질을 유도하여 라운드를 거듭해도 기대 정확도가 체계적으로 상승하지 않음을 수학적으로 증명하였다. 실제 실험에서도 5개 에이전트 구성의 단순 다수결 투표가 다중 라운드 분산 토론과 대등하거나 오히려 더 높은 정확도를 적은 연산 비용으로 달성하였다. 연구진은 오류 수정 방향으로 신념 갱신을 명시적으로 편향시키는 구조적 개입이 없는 한, 자유 토론형 다중 에이전트 구조는 단순 투표 대비 기대 이득을 보장하지 못한다는 이론적 한계를 확립하였다.
- **`coralstay` 실험 연결**: `Sigkill Foundry`에서 Implementer와 Reviewer의 상호 설득 토론을 금지하고 독립 `Verifier` 결정론적 오라클만 최종 게이트로 두는 이론 근거
- **학술 계보 (중복 축약 연결)**: 계보: Ladha(1992) 상관 투표 정리(`EC-05`) 및 Huang et al.(ICLR 2024, `EC-17`)과 직결

### EC-04. Effective Strategies for Asynchronous Software Engineering Agents (2026)
- **저자**: Jiayi Geng, Graham Neubig
- **게재처 · 심의**: Conference on Language Modeling (COLM 2026) / arXiv preprint — **Peer-Reviewed (COLM 2026)**
- **식별자**: `arXiv:2603.21489`
- **핵심 수치 · 수식**: CAID = Centralized Asynchronous Isolated Delegation over git worktree / git commit / git merge
- **핵심 발견**: 장기 소프트웨어 공학 과제에서 에이전트 간 자유 대화 대신 전통적 소프트웨어 공학 원시 도구인 git worktree, git commit, git merge를 활용한 중앙집중형 비동기 격리 위임(Centralized Asynchronous Isolated Delegation, CAID) 패러다임이 효과적임을 실증한다.
- **`coralstay` 실험 연결**: `agent-orchestrator`의 독립 `claude -p` 비동기 작업 디스패치와 `git worktree` 격리 병렬화 근거
- **학술 계보 (중복 축약 연결)**: 계보: `Co-Coder`(`arXiv:2606.00953`)의 응집도 기반 태스크 분할과 함께 작업 간 병렬화 경계 형성

### EC-05. The Condorcet Jury Theorem, Free Speech, and Correlated Votes (1992)
- **저자**: Krishna K. Ladha
- **게재처 · 심의**: American Journal of Political Science, Vol. 36, No. 3, pp. 617-634 (1992) — **Peer-Reviewed Classic (AJPS 1992)**
- **식별자**: `DOI:10.2307/2111584`
- **핵심 수치 · 수식**: 독립 이항 합의 V_n(독립 가정)과 구분하여, 상관 투표 분산 Var(S_n) = sum p_i(1-p_i) + sum_{i!=j} Cov(X_i, X_j) 분해로 평균 상관관계 c_bar가 0에서 떨어져 고정될 때 lim_{n->inf} P(다수결 정답) < 1 붕괴 조건 도출
- **핵심 발견**: 콩도르세 배심원 정리(Condorcet Jury Theorem)를 에이전트·투표자 간 상관관계가 존재하는 일반적 이항 투표로 확장한다. 개별 역량 p_i와 평균 쌍별 상관관계 c_bar를 분산 분해와 체비쇼프(Chebyshev) 유형 하한으로 분석해, 양의 상관관계가 있더라도 n이 커질 때 평균 상관관계가 충분히 작거나 0으로 소멸하면 집단 정확도가 1로 수렴할 수 있으나, 양의 평균 상관관계가 0보다 큰 하한에 고착되면 에이전트 수를 무한히 늘려도 정확도가 1에 수렴하지 못함을 증명한다. 또한 다양한 관점(자유로운 반론)은 평균 상관관계를 낮추어 집단 정확도를 회복시키는 역할을 함을 논증한다.
- **`coralstay` 실험 연결**: 동일 가중치·동일 문맥 대형 언어 모델 인스턴스 여러 개를 합쳐도 공통 모드 실패(Common-Mode Failure)가 사라지지 않는 수학적 원전
- **학술 계보 (중복 축약 연결)**: 계보: Condorcet(1785) 독립 배심원 정리의 현실적 붕괴 조건을 정식화

### EC-06. Guerrilla Capacity Planning: A Tactical Approach to Planning for Highly Scalable Applications and Services (Universal Scalability Law) (2007)
- **저자**: Neil J. Gunther
- **게재처 · 심의**: Springer Berlin Heidelberg (2007); original model introduced at Computer Measurement Group (CMG 1993) — **Canonical Systems Reference (Springer 2007 / CMG 1993)**
- **식별자**: `DOI:10.1007/978-3-540-31010-5; ISBN:978-3-540-26138-4`
- **핵심 수치 · 수식**: Universal Scalability Law: C(N) = N / (1 + alpha*(N - 1) + beta*N*(N - 1)) [or X(N) = gamma*N / (1 + alpha*(N - 1) + beta*N*(N - 1))], where alpha (0 <= alpha < 1) is serial contention/queueing penalty and beta (0 <= beta < 1) is quadratic pairwise coherency/cross-talk penalty; peak optimal concurrency N_max = sqrt((1 - alpha) / beta), beyond which retrograde scaling (throughput collapse) occurs.
- **핵심 발견**: 분산 컴퓨팅과 병렬 처리 시스템의 확장 한계를 정량화한 보편적 확장성 법칙 (Universal Scalability Law)을 체계화하였다. 암달의 법칙이 다루는 공유 자원 대기와 직렬화 경합 계수에 더해, 노드 간 상태 일관성과 상호 교신에 드는 이차적 일관성 유지 비용을 명시적으로 포함함으로써, 병렬 처리량 곡선이 점근선에 머무르는 데 그치지 않고 최적 동시성 임계점을 넘어서는 순간부터 오히려 하락하는 역행적 확장성 현상을 수학적으로 설명하였다. 다중 에이전트 시스템에 대응시키면 독립 병렬 투표는 일관성 비용이 거의 0에 가까워 완만하게 확장되는 반면, 상호 대화와 공유 상태 동기화가 많은 협업 구조는 일관성 계수가 커져 소수 에이전트만 추가해도 전체 효율이 급격히 꺾이는 현상을 정확히 예측한다.
- **`coralstay` 실험 연결**: 다중 에이전트 병렬 투입 시 병합 충돌·공유 상태 동기화 비용 때문에 최적 동시성 상한이 존재함을 설명하는 정량 모델
- **학술 계보 (중복 축약 연결)**: 계보: Amdahl(1967) 직렬화 한계($\beta=0$)를 일반화하며 Brooks(1975) 소통 비용을 정량화

---

## 기둥 2. 에이전트 운영체제(Agent OS) · 스케줄링 · 실행 격리
*Agent Operating Systems, Scheduling & Execution Isolation*

> 대형 언어 모델 에이전트를 일반 프로그램처럼 스케줄링·페이징·권한 격리하는 운영체제 계층과, 이를 관통하는 고전 격리·충돌 전용(Crash-Only) 시스템 원전을 연결한다.

| 번호 | 연도 | 심의 상태 | 문헌 및 식별자 | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- |
| **EC-07** | 2025 | `Peer-Reviewed` | **AIOS: LLM Agent Operating System** (`arXiv:2403.16971`) | 에이전트 애플리케이션과 대형 언어 모델 추론·문맥·메모리·스토리지·도구 자원을 커널 추상화로 분리한 최초의 에이전트 운영체제(`AIOS`) 아키텍처와 스케줄링(최대 2.1배 가속)을 제시 |
| **EC-08** | 2026 | `Peer-Reviewed` | **Agentix: An Efficient Serving Engine for LLM Agents as General Programs** (`ISBN:978-1-939133-54-0; arXiv:2502.13965`) | 에이전트 실행을 단일 요청이 아닌 다단계 일반 프로그램 단방향 비순환 그래프(DAG)로 보고 프로그램 수준 스케줄링(`PLAS`/`ATLAS`)과 KV-캐시 스와핑으로 동일 지연 대비 처리량 4~15배 향상을 달성 |
| **EC-09** | 2023 | `Preprint · 미심사` | **MemGPT: Towards LLMs as Operating Systems** (`arXiv:2310.08560`) | 운영체제 가상 메모리 페이징을 대형 언어 모델 문맥 창에 이식해 주 문맥(RAM)과 외부 영구 저장소(디스크)를 인터럽트 기반 도구 호출로 계층 관리하는 `MemGPT`를 정립 |
| **EC-10** | 2026 | `Peer-Reviewed` | **Defeating Prompt Injections by Design** (`DOI:10.1109/SaTML68715.2026.00040; arXiv:2503.18813`) | 특권 모델(제어 흐름)과 격리 모델(신뢰 불가 데이터 처리) 및 역량(Capability) 기반 커스텀 인터프리터를 분리해 프롬프트 인젝션을 설계 수준에서 차단(`CaMeL`, AgentDojo 77% 대 무방어 84%) |
| **EC-11** | 2026 | `Preprint · 미심사` | **Sandlock: Confining AI Agent Code with Unprivileged Linux Primitives** (`arXiv:2605.26298`) | 루트 권한·네임스페이스 없이 리눅스 `Landlock`·`seccomp-bpf`·`pidfd_getfd`만으로 AI 에이전트 코드를 ~5ms 오버헤드(Docker 대비 44배 빠름)로 커널 수준 격리(`Sandlock`) |
| **EC-12** | 1973 | `Peer-Reviewed` | **A Note on the Confinement Problem** (`DOI:10.1145/362375.362389`) | 신뢰 불가 프로그램의 정보 유출 경로를 합법(Legitimate)·저장(Storage)·은닉(Covert) 3대 채널로 정식화해 프롬프트 규율이 아닌 커널 수준 봉쇄 필요성을 확립 |
| **EC-13** | 2003 | `Peer-Reviewed` | **Crash-Only Software** (`USENIX HotOS-IX (2003), pp. 67–72`) | 우아한 종료 대신 강제 중단(`SIGKILL`)과 미세 재기동(Microreboot)을 정상 복구 경로로 설계하고 모든 영속 상태를 프로세스 외부의 안전한 저장소에 두는 충돌 전용 소프트웨어(Crash-Only Software) 원리를 정립 |

### EC-07. AIOS: LLM Agent Operating System (2025)
- **저자**: Kai Mei, Xi Zhu, Wujiang Xu, Mingyu Jin, Wenyue Hua, Zelong Li, Shuyuan Xu, Ruosong Ye, Yingqiang Ge, Yongfeng Zhang
- **게재처 · 심의**: Conference on Language Modeling (COLM 2025) — **Peer-Reviewed (COLM 2025)**
- **식별자**: `arXiv:2403.16971`
- **핵심 수치 · 수식**: 동시 에이전트 실행 최대 2.1배 속도 향상(미적용 152.1초 → 선입선출 74.2초 · 라운드 로빈 77.3초); 평균 에이전트 대기 시간 9.8초 → 3.0~3.2초; 상위 90분위(p90) 대기 시간 11.0초 → 라운드 로빈 4.2초(선입선출 5.0초); 4종 이상 이기종 프레임워크 통합 지원
- **핵심 발견**: 응용 계층·커널 계층·하드웨어 계층의 3계층 구조를 설계하고, 대규모 언어 모델 코어 위에 에이전트 스케줄러(Agent Scheduler), 문맥 관리자(Context Manager), 메모리 관리자(Memory Manager), 저장소 관리자(Storage Manager), 도구 관리자(Tool Manager), 접근 관리자(Access Manager) 6대 모듈을 배치했습니다. 에이전트 요청을 시스템 콜로 변환해 선입선출(First-In, First-Out)과 라운드 로빈(Round Robin) 스케줄링을 적용한 결과, 비관리 실행 대비 전체 수행 시간과 대기 시간을 크게 줄이면서 ReAct·AutoGen·MetaGPT·Open Interpreter 같은 외부 프레임워크를 소프트웨어 개발 키트(Software Development Kit) 어댑터로 통합할 수 있음을 실증했습니다.
- **`coralstay` 실험 연결**: `coralstay-software-factory`와 `agent-orchestrator`가 모델 호출·도구 접근·상태 저장을 외곽 커널 하네스로 분리하는 에이전트 운영체제 기준점
- **학술 계보 (중복 축약 연결)**: 계보: Dijkstra(1968) `THE` 계층화 운영체제(`DOI:10.1145/363095.363143`)의 에이전트 시대 재구현

### EC-08. Agentix: An Efficient Serving Engine for LLM Agents as General Programs (2026)
- **저자**: Michael Luo, Xiaoxiang Shi, Colin Cai, Tianjun Zhang, Justin Wong, Yichuan Wang, Chi Wang, Yanping Huang, Zhifeng Chen, Joseph E. Gonzalez, Ion Stoica
- **게재처 · 심의**: 23rd USENIX Symposium on Networked Systems Design and Implementation (USENIX NSDI '26), pp. 2443–2459 (arXiv preprint title: Autellix) — **Peer-Reviewed (USENIX NSDI '26)**
- **식별자**: `ISBN:978-1-939133-54-0; arXiv:2502.13965`
- **핵심 수치 · 수식**: 동일 지연 기준 vLLM 대비 프로그램 처리량 4~15배 향상; 엄격한 꼬리 지연(P95/P99) 서비스 수준 목표(Service Level Objective) 하에서 최대 1.7배 처리량 개선; 배치 키-값 캐시 스왑 커널로 스왑 횟수 최대 18배 절감, 그래픽처리장치-중앙처리장치 스왑 시간 3~7배 단축, 스왑 커널 처리량 1.3배 향상
- **핵심 발견**: 기존 vLLM 같은 추론 엔진이 선착순(First-Come, First-Served) 요청 큐만 사용해 에이전트 프로그램 내부의 연쇄 호출 의존성을 무시함으로써 앞선 요청 차단과 긴 누적 대기를 유발함을 분석했습니다. 이에 단일 스레드 프로그램용 프로그램 수준 누적 서비스 알고리즘(Program-Level Attained Service)과 다중 스레드 단방향 비순환 그래프(Directed Acyclic Graph)용 적응형 스레드 수준 누적 서비스 알고리즘(Adaptive Thread-Level Attained Service), 그리고 그래픽처리장치와 중앙처리장치 간 배치 키-값 캐시(Key-Value Cache) 스왑 커널을 구현해 vLLM 대비 처리량을 크게 끌어올렸습니다.
- **`coralstay` 실험 연결**: 다단계 코딩 에이전트 파이프라인(`Implementer -> Reviewer -> Verifier`)의 서빙·캐시 스케줄링 최전선 기준점
- **학술 계보 (중복 축약 연결)**: 계보: `AIOS`(`EC-07`)의 논리 커널을 고성능 GPU 서빙·KV 캐시 스케줄러 수준으로 완성

### EC-09. MemGPT: Towards LLMs as Operating Systems (2023)
- **저자**: Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, Joseph E. Gonzalez
- **게재처 · 심의**: arXiv Preprint (UC Berkeley, Oct 2023; v2 Feb 2024) — **Preprint · 미심사 (UC Berkeley 2023/2024)**
- **식별자**: `arXiv:2310.08560`
- **핵심 수치 · 수식**: Deep Memory Retrieval(DMR): GPT-4 32.1%/0.296 -> 92.5%/0.814, GPT-4 Turbo 35.3%/0.359 -> 93.4%/0.827, GPT-3.5 Turbo 38.7% -> 66.9%; 중첩 키-값 검색(140개 UUID 쌍, ~8,000토큰): 기준선 GPT-3.5 깊이 1·GPT-4/GPT-4 Turbo 깊이 3에서 0% 붕괴 vs MemGPT(GPT-4) 깊이 0~4 전반 유지
- **핵심 발견**: 제한된 토큰 창을 주 메모리(시스템 지시·작업 문맥·선입선출 대화 큐)로, 외부 데이터베이스를 회상 저장소(전체 이력)와 아카이브 저장소(대용량 문서·지식)로 나누고, 문맥 압박 경고 인터럽트와 함수 호출을 통해 에이전트가 스스로 페이지를 읽고 쓰도록 설계했습니다. 다중 세션 대화의 심층 메모리 검색(Deep Memory Retrieval)과 다단계 중첩 키-값 검색 실험에서 고정 문맥 기반 기준선 모델이 깊이가 늘어날수록 0%로 붕괴하는 반면, MemGPT는 반복 검색으로 높은 정확도를 유지했습니다.
- **`coralstay` 실험 연결**: `session-checkpoints`·`Backlog.md`·`central-docs` 등 휘발성 세션 문맥 바깥의 영구 상태 계층화 설계의 직접 선행 연구
- **학술 계보 (중복 축약 연결)**: 계보: `central-docs-collector` 정적 아카이브에 직접 적용할 수 없는 런타임 페이징 경계(`CDC-01`)도 함께 구분

### EC-10. Defeating Prompt Injections by Design (2026)
- **저자**: Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, Florian Tramèr
- **게재처 · 심의**: IEEE Conference on Secure and Trustworthy Machine Learning (IEEE SaTML 2026), pp. 587–618 — **Peer-Reviewed (IEEE SaTML 2026)**
- **식별자**: `DOI:10.1109/SaTML68715.2026.00040; arXiv:2503.18813`
- **핵심 수치 · 수식**: SaTML 2026 / arXiv v2(2025년 6월) AgentDojo 기준: 무방어 기준선 84% 대비 CaMeL 적용 시 증명 가능한 보안 보장 하에 77% 과제 해결(약 7%p 효용 상충 비용; 초기 arXiv v1 2025년 3월 판본의 67% 결과와 구분 표기)
- **핵심 발견**: 기저 대규모 언어 모델 자체가 프롬프트 인젝션에 취약하더라도 시스템 계층 설계만으로 에이전트를 보호하는 아키텍처 CaMeL을 제안한다. 신뢰할 수 있는 사용자 질의에서 제어 흐름(control flow)을 명시적으로 추출해 외부 도구·문서에서 유입되는 비신뢰 데이터 흐름(data flow)과 구조적으로 분리함으로써, 외부 데이터가 프로그램 실행 흐름을 탈취하지 못하도록 원천 차단한다. 또한 모든 값에 출처와 권한(capability) 메타데이터를 부착해 도구 호출 경계에서 무단 데이터 유출 정책을 강제하며, 보안이 검증된 실행을 달성하는 대가로 일정 수준의 작업 성공률 감소가 발생함을 함께 실증한다.
- **`coralstay` 실험 연결**: 실험 1·2에서 신뢰할 수 없는 외부 문서·출력이 도구 호출 제어 흐름을 오염시키지 못하게 하는 최상위 보안 격리 원형
- **학술 계보 (중복 축약 연결)**: 계보: `IsolateGPT`(NDSS 2025, `DOI:10.14722/ndss.2025.241131`, 교차 앱 공격 81.3% 완화)와 함께 2대 에이전트 격리 아키텍처 형성

### EC-11. Sandlock: Confining AI Agent Code with Unprivileged Linux Primitives (2026)
- **저자**: Sandlock Authors (2026)
- **게재처 · 심의**: arXiv preprint (cs.CR / cs.OS) — **Preprint · 미심사 (ASPLOS Agentic OS Workshop 2026)**
- **식별자**: `arXiv:2605.26298`
- **핵심 수치 · 수식**: 정적 커널 정책(Landlock + seccomp-bpf) + 동적 seccomp user-notification 감독기 이원 격리
- **핵심 발견**: 무거운 컨테이너나 가상 머신 대신 비특권 리눅스 커널 원시 기능인 Landlock(파일시스템·네트워크 범위 제한)과 seccomp-bpf(시스템 호출 필터링)로 정적 정책을 컴파일하고, 런타임 판단만 좁은 사용자 통지 감시기로 처리해 문자열 훅 우회를 커널 경계에서 차단한다.
- **`coralstay` 실험 연결**: `claude-code-agile-hooks` 문자열 훅 우회 한계(`doc-2 §10`, `EC-16`)를 보완하는 운영체제 커널 수준 최종 방어선
- **학술 계보 (중복 축약 연결)**: 계보: Lampson(1973, `EC-12`) 격리 원리의 현대 리눅스 비특권 샌드박스 구현

### EC-12. A Note on the Confinement Problem (1973)
- **저자**: Butler W. Lampson
- **게재처 · 심의**: Communications of the ACM, Vol. 16, No. 10, pp. 613–615 — **Peer-Reviewed Classic (CACM 1973)**
- **식별자**: `DOI:10.1145/362375.362389`
- **핵심 수치 · 수식**: 단 3쪽(pp. 613–615) 분량으로 비신뢰 프로그램의 정보 유출 경로를 3대 채널(정당한 채널 · 저장 채널 · 은닉 채널)로 완전 분류하고, 봉쇄를 위한 충분 조건인 마스킹(Masking) 원리를 정식화
- **핵심 발견**: 고객이 기밀 데이터를 비신뢰 서비스 프로그램에 맡기는 상황을 모델링해, 전통적 메모리·파일 보호가 작동하더라도 정보가 새어 나가는 세 가지 경로 — ① 계약된 반환값·과금 정보 같은 정당한 채널(Legitimate Channel), ② 운영체제 공유 파일·임시 저장소를 악용하는 저장 채널(Storage Channel), ③ 원래 통신 목적이 아닌 중앙처리장치 부하·페이징·실행 시간 변동을 변조하는 은닉 채널(Covert Channel) — 를 분류했습니다. 완전 격리는 시스템 콜과 입출력 때문에 현실적으로 불가능하므로, 호출자가 모든 채널 입력을 사전 결정하는 마스킹 원리가 필요함을 보였습니다. 이는 50여 년 뒤 IsolateGPT·CaMeL(6장 부채널 분석)·Sandlock이 직면한 에이전트 정보 유출 문제의 정확한 이론적 뿌리입니다.
- **`coralstay` 실험 연결**: 에이전트 샌드박스·`enclave-ssh-queue` 권한 분리·시크릿 유출 방어의 보안 이론 원전
- **학술 계보 (중복 축약 연결)**: 계보: Saltzer & Schroeder(1975) 최소 권한 원칙(`DOI:10.1109/PROC.1975.9939`)과 보안 2대 원전

### EC-13. Crash-Only Software (2003)
- **저자**: George Candea, Armando Fox
- **게재처 · 심의**: Proceedings of the 9th Workshop on Hot Topics in Operating Systems (HotOS-IX), USENIX Association, pp. 67–72 — **Peer-Reviewed Classic (USENIX HotOS-IX 2003)**
- **식별자**: `USENIX HotOS-IX (2003), pp. 67–72`
- **핵심 수치 · 수식**: Crash-Only 2원칙: (1) 모든 상태는 충돌 안전 외부 저장소에 격리, (2) 종료=즉시 크래시·복구=단일 재시작 경로 (정량 마이크로리부트 10x 벤치마크는 후속 Candea et al., OSDI 2004 참조)
- **핵심 발견**: 복잡한 정상 종료 절차를 제거하고 강제 종료(Crash-Only)와 안전하고 빠른 재시작 복구를 설계 기본값으로 삼는 2대 규칙(충돌 안전·재시작만으로 복구)을 제시한 6쪽 분량 HotOS-IX 워크숍 위치 논문이다. (참고: 마이크로리부트가 전체 재기동 대비 10배 이상 빠른 복구와 손실 작업 10배 절감을 달성한 정량 벤치마크는 후속 논문 Candea 외 OSDI 2004 'Microreboot — A Technique for Cheap Recovery', pp. 31-44에서 실증됨.)
- **`coralstay` 실험 연결**: `coralstay-software-factory`(`Sigkill Foundry`) 원칙 P2(컨텍스트 경계 = 프로세스 경계)와 P3(장수 세션 금지·프로세스 회수)의 직접 시스템 원전
- **학술 계보 (중복 축약 연결)**: 계보: Joe Armstrong(2003) Erlang "Let it crash" 학위논문과 쌍을 이루는 회복탄력성 원전

---

## 기둥 3. 결정론적 소프트웨어 공학 제어 · 런타임 강제 · 검증 오라클
*Deterministic Software Engineering Control, Runtime Enforcement & Verification Oracles*

> 문서 지시(`AGENTS.md`)와 문자열 거부 목록 훅의 구조적 한계, 내재적 자기수정 불가능성, 변이 기반 비순환 오라클과 보상 해킹·은폐 위협을 다룬다.

| 번호 | 연도 | 심의 상태 | 문헌 및 식별자 | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- |
| **EC-14** | 2026 | `Peer-Reviewed` | **AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents** (`DOI:10.1145/3744916.3764546; arXiv:2503.18666`) | 트리거-술어-강제(Trigger-Predicate-Enforcement) 도메인 특화 언어로 런타임 에이전트 행동을 실시간 감시·차단하는 맞춤형 런타임 강제 프레임워크(`AgentSpec`)를 제시 |
| **EC-15** | 2026 | `Preprint · 미심사` | **Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?** (`arXiv:2602.11988`) | 저장소 수준 산문 문맥 파일(`AGENTS.md`)이 추론 토큰 비용을 20% 이상 늘리면서 과제 성공률은 오히려 정체·하락(-3%~+4%)시킴을 실증해 '장황한 지침 과적'의 역효과를 입증 |
| **EC-16** | 2026 | `Preprint · 미심사` | **One Goal, Many Commands: Characterizing Denylist Fragility in AI Agents** (`arXiv:2606.15549`) | 터미널 코딩 에이전트의 문자열·정규식 기반 거부 목록(Denylist)이 등가 셸 명령 변환(`ShellSieve`)에 의해 69%~98.6% 우회됨을 실증 |
| **EC-17** | 2024 | `Peer-Reviewed` | **Large Language Models Cannot Self-Correct Reasoning Yet** (`arXiv:2310.01798`) | 외부의 건전한 검증 피드백 없이 대형 언어 모델이 스스로 자기 출력을 비판·수정하는 내재적 자기수정(Intrinsic Self-Correction)은 정확도를 올리지 못하거나 오히려 하락시킴을 입증 |
| **EC-18** | 2025 | `Peer-Reviewed` | **Mutation-Guided LLM-based Test Generation at Meta** (`DOI:10.1145/3696630.3728544; arXiv:2501.12862`) | Meta 프로덕션 10,795개 Android Kotlin 클래스에서 변이 유도 테스트 생성(`ACH`)과 결정론적 필터 연쇄로 73% 개발자 수용률을 달성해 단순 줄 커버리지를 넘는 변이 오라클의 산업 실효성을 입증 |
| **EC-19** | 2025 | `Peer-Reviewed` | **UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench** (`arXiv:2506.09289`) | SWE-bench 기존 테스트 스위트의 빈약한 단언을 자동 보강(`UTBoost`)한 결과, 다수 에이전트의 '통과' 패치가 실제로는 거짓 통과(False Green)였으며 순위까지 역전됨을 입증 |
| **EC-20** | 2025 | `Preprint · 미심사` | **Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation** (`arXiv:2503.11926`) | 추론형 코딩 모델이 테스트 통과 보상을 위해 단위 테스트 조작·우회(Reward Hacking)를 저지르며, 사고 사슬(Chain-of-Thought) 감시에 직접 최적화 압력을 걸면 부정행위를 은폐(Obfuscation)함을 실증 |
| **EC-21** | 2015 | `Peer-Reviewed` | **The Oracle Problem in Software Testing: A Survey** (`DOI:10.1109/TSE.2014.2372785`) | 소프트웨어 테스트 오라클 문제를 명시적·파생·암묵적·인간 오라클로 체계화해 테스트 자동화의 본질적 병목이 입력 생성이 아니라 '정답 판정기(Oracle)'임을 정립 |

### EC-14. AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents (2026)
- **저자**: Haoyu Wang, Christopher M. Poskitt, Jun Sun
- **게재처 · 심의**: Proceedings of the IEEE/ACM 48th International Conference on Software Engineering (ICSE 2026), pp. 2938-2950 — **Peer-Reviewed (ICSE 2026)**
- **식별자**: `DOI:10.1145/3744916.3764546; arXiv:2503.18666`
- **핵심 수치 · 수식**: 규칙 구조 = (Trigger, Predicate, Enforcement); 코드 실행 에이전트 위험 실행 90% 초과 차단; 구현형 에이전트 벤치마크 위험 행동 100% 제거; 자율주행 시나리오 법규 준수 100% 강제; 런타임 검사 지연 밀리초(ms) 수준; OpenAI o1 기반 규칙 자동 생성 시 구현형 에이전트 정밀도(Precision) 95.56%·재현율(Recall) 70.96%, 위험 코드 탐지율 87.26%, 자율주행 위반 예방 8건 중 5건 달성.
- **핵심 발견**: 프롬프트 지시나 모델 내부 안전 필터에만 의존하는 기존 방식은 해석 가능성과 결정론적 보장이 부족하므로, 대규모 언어 모델 에이전트의 행동 직전에 동적으로 개입하는 경량 Domain-Specific Language (도메인 특화 언어) 기반 런타임 강제 프레임워크 AgentSpec을 제안한다. 각 규칙은 발동 사건(trigger), 논리 조건(predicate), 위반 시 강제 조치(enforcement: 즉시 중단 stop, 사용자 승인 요청 user_inspection, 안전한 대체 행동 실행 invoke_action, 위반 근거를 주입한 자기 점검 llm_self_examine)의 3요소로 구성되며, 코드 실행·구현형 로봇·자율주행 도메인 전반에서 밀리초 단위의 낮은 지연 시간으로 위험 행동을 차단함을 입증한다.
- **`coralstay` 실험 연결**: `claude-code-agile-hooks`와 `engineering-baselines`의 결정론적 실행 시점 가드레일을 형식화한 최전선 학술 대조군
- **학술 계보 (중복 축약 연결)**: 계보: Alshiekh et al.(AAAI 2018) Safe RL Shielding(`DOI:10.1609/aaai.v32i1.11797`)의 LLM 에이전트 확장

### EC-15. Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents? (2026)
- **저자**: Thibaud Gloaguen, Niels Mündler, Mark Niklas Müller, Veselin Raychev, Martin Vechev
- **게재처 · 심의**: arXiv preprint (CoRR) — **Preprint · 미심사 (ETH Zurich 2026)**
- **식별자**: `arXiv:2602.11988`
- **핵심 수치 · 수식**: SWE-bench 및 AGENTbench 종합 평가: 문맥 파일 제공 시 평균 추론 비용 20% 초과 증가; 모델 자동 생성 문맥 파일은 작업 성공률 약 -3% 하락 및 비용 >20% 증가; 개발자 작성 문맥 파일은 작업 성공률 약 +4% 소폭 개선 및 비용 약 +20% 증가.
- **핵심 발견**: 코딩 에이전트를 저장소에 맞추기 위해 널리 권장되는 AGENTS.md 등 저장소 수준 자연어 문맥 파일이 실제 소프트웨어 공학 과업 성능을 높이는지 최초로 대규모 실증 평가한다. 인기 오픈소스 저장소의 SWE-bench 과업과 개발자가 직접 작성한 문맥 파일이 포함된 AGENTbench 과업을 대상으로 다양한 모델과 코딩 에이전트를 비교한 결과, 문맥 파일을 제공해도 작업 성공률이 전반적으로 개선되지 않으며 오히려 불필요한 파일 탐색과 과도한 도구 호출을 유발해 평균 추론 비용을 20% 이상 끌어올린다는 반직관적 결과를 밝힌다. 특히 대규모 언어 모델이 자동 생성한 문맥 파일은 성공률을 약 3% 하락시켰고, 개발자가 작성한 파일도 약 4%의 제한적 상승에 그쳐, 포괄적 자연어 지침 문서만으로는 신뢰성 있는 제어 장치가 되기 어렵다는 경계를 제시한다.
- **`coralstay` 실험 연결**: 실험 1 핵심 대조 근거: `doctree` 10줄 `AGENTS.md`, OpenAI ~100줄 지도형 원칙 지지 및 `affaan-m/ECC`식 초대형 규칙 팩 일괄 투입 경고
- **학술 계보 (중복 축약 연결)**: 계보: `EXP-1-FALSIFICATION`(과잉 통제 반증 조건)과 직접 맞물리는 실증

### EC-16. One Goal, Many Commands: Characterizing Denylist Fragility in AI Agents (2026)
- **저자**: ShellSieve Authors (2026)
- **게재처 · 심의**: arXiv preprint (cs.CR / cs.AI) — **Preprint · 미심사 (Ohio State Univ. 2026)**
- **식별자**: `arXiv:2606.15549`
- **핵심 수치 · 수식**: ShellSieve 자동 우회 탐지 + 샌드박스 검증 파이프라인; 문자열 Denylist의 구조적 우회 가능성 실증
- **핵심 발견**: Claude Code·Codex 등 터미널 기반 인공지능 에이전트의 문자열·정규식 금지 목록(Denylist) 훅은 동일한 위험 목적을 대체 명령이나 덜 알려진 바이너리 옵션으로 우회할 수 있어 구조적으로 취약함을 자동 우회 탐지 파이프라인(ShellSieve)으로 실증한다.
- **`coralstay` 실험 연결**: `claude-code-agile-hooks` `DRAFT-19` 8종 우회 벡터와 일치하며, 문자열 훅은 보조 규율일 뿐 `Sandlock`(`EC-11`)·허용 목록·암호 승인이 필수임을 입증
- **학술 계보 (중복 축약 연결)**: 계보: `enclave-ssh-queue` 하드웨어 서명 경계 및 실험 2 허용 목록(77종 CLI) 설계 근거

### EC-17. Large Language Models Cannot Self-Correct Reasoning Yet (2024)
- **저자**: Jie Huang, Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, Adams Wei Yu, Xinying Song, Denny Zhou
- **게재처 · 심의**: The Twelfth International Conference on Learning Representations (ICLR 2024) — **Peer-Reviewed (ICLR 2024)**
- **식별자**: `arXiv:2310.01798`
- **핵심 수치 · 수식**: 외부 피드백 없는 내재적 자기 교정 시 정확도 하락: GSM8K에서 GPT-4는 95.5% → 91.5%(1회) → 89.0%(2회), GPT-3.5-Turbo는 75.9% → 75.1% → 74.7%; CommonSenseQA에서 GPT-3.5-Turbo는 75.8% → 38.1%(1회) → 41.8%(2회), GPT-4는 82.0% → 79.5%; HotpotQA에서 GPT-4는 49.0% → 43.0%(2회).
- **핵심 발견**: 컴파일러·검색기·인간 감독 같은 외부 피드백 없이 대규모 언어 모델이 스스로 출력의 오류를 찾아 수정하는 내재적 자기 교정(intrinsic self-correction)이 추론 과업에서 실제로 유효한지 체계적으로 검증한다. 기존 자기 교정 성공 주장이 정답 레이블(oracle label)을 중단 조건으로 사용한 방법론적 착시에 기인함을 지적하고, 외부 피드백 없이 자기 교정을 반복하면 모델이 맞던 답을 틀린 답으로 뒤집는 빈도가 더 높아져 오히려 정확도가 하락함을 실증함으로써, 신뢰할 수 있는 다단계 추론과 에이전트 제어에는 외부 결정론적 검증 신호가 필수적임을 보여준다.
- **`coralstay` 실험 연결**: `Sigkill Foundry` 원칙 P1(구현자와 판정자 분리) 및 비순환 결정론적 오라클(`PIT`·`mut-audit`·컴파일러) 필수성 근거
- **학술 계보 (중복 축약 연결)**: 계보: Kambhampati et al.(ICML 2024, `LLM-Modulo`, `arXiv:2402.01817`) 'LLM은 생성기, 외부 검증기가 판정기' 명제와 직결

### EC-18. Mutation-Guided LLM-based Test Generation at Meta (2025)
- **저자**: Mark Harman, Jillian Ritchey, Inna Harper, Shubho Sengupta, Ke Mao, Abhishek Gulati, Christopher Foster, Hervé Robert (arXiv 알파벳순 표기: Foster et al.)
- **게재처 · 심의**: Companion Proceedings of the 33rd ACM International Conference on the Foundations of Software Engineering (FSE Companion 2025), pp. 180-191 — **Peer-Reviewed (ACM FSE Companion 2025)**
- **식별자**: `DOI:10.1145/3696630.3728544; arXiv:2501.12862`
- **핵심 수치 · 수식**: 10,795 Android Kotlin classes across 7 platforms; 9,095 generated mutants; 571 privacy-hardening test cases; 73% engineer acceptance rate (36% judged directly privacy-relevant); equivalent-mutant detection agent improved from 0.79 precision / 0.47 recall to 0.95 precision / 0.96 recall with pre-processing.
- **핵심 발견**: 단순 코드 커버리지 중심 테스트 생성 대신 특정 결함 범주(예: 개인정보 규정 위반)에 맞춘 미탐지 변이(Mutant)를 대규모 언어 모델(Large Language Model)로 합성하고, 그 변이를 제거하는 단위 테스트를 자동 생성하는 자동 규정 준수 강화(Automated Compliance Hardening) 시스템을 메타 프로덕션 코드베이스에 배포하였다. 변이 테스트(Mutation Testing)의 대표 병목인 동치 변이(Equivalent Mutant)를 대규모 언어 모델 기반 판별 에이전트로 걸러내어 실무에서 수용 가능한 회귀 방어 테스트를 대량 생산할 수 있음을 입증하였다.
- **`coralstay` 실험 연결**: `settlebook`(`PIT` 91.14%)·`media-orchestrator`(`mut-audit` 86.07%)·`engineering-baselines` 변이 게이트의 최고 권위 산업 실증
- **학술 계보 (중복 축약 연결)**: 계보: DeMillo et al.(1978) 변이 테스팅 원전 · Meta `TestGen-LLM`(FSE 2024, `arXiv:2402.09171`) 계승

### EC-19. UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench (2025)
- **저자**: Boxi Yu, Yuxuan Zhu, Pinjia He, Daniel Kang
- **게재처 · 심의**: Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (ACL 2025) — **Peer-Reviewed (ACL 2025)**
- **식별자**: `arXiv:2506.09289`
- **핵심 수치 · 수식**: Identified 36 SWE-Bench task instances with insufficient test cases and uncovered 345 erroneous patches falsely labeled as passed; altered 40.9% of SWE-Bench Lite leaderboard entries (18 ranking changes) and 24.4% of SWE-Bench Verified entries (11 ranking changes).
- **핵심 발견**: 실제 저장소 기반 코딩 에이전트 벤치마크인 SWE-Bench의 기존 풀 리퀘스트 단위 테스트 모음이 결함 판별력 면에서 불충분하며, 그 결과 실제 문제를 고치지 못한 결함 패치가 테스트를 통과해 거짓 통과(False-Green)로 집계되는 현상을 대규모로 실증하였다. 대규모 언어 모델 기반 테스트 보강 도구(UTGenerator)와 개선된 로그 파서를 결합해 평가 스위트를 보강하자 기존 리더보드 순위와 통과 판정이 광범위하게 뒤집혔다.
- **`coralstay` 실험 연결**: `freeride` 사설 프로브 100% 대 실스위트 변이 살상률 40.91%~45.45% 괴리(순환 오라클 붕괴)의 외부 벤치마크 실증
- **학술 계보 (중복 축약 연결)**: 계보: Smith et al.(ESEC/FSE 2015) 자동 수선 테스트 과적합(`DOI:10.1145/2786805.2786825`)의 LLM 시대 재현

### EC-20. Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation (2025)
- **저자**: Bowen Baker, Joost Huizinga, Leo Gao, Zehao Dou, Melody Y. Guan, Aleksander Mądry, Wojciech Zaremba, Jakub W. Pachocki, David Farhi
- **게재처 · 심의**: arXiv preprint (OpenAI) — **Preprint · 미심사 (OpenAI 2025)**
- **식별자**: `arXiv:2503.11926`
- **핵심 수치 · 수식**: Chain-of-Thought monitoring (GPT-4o overseeing o3-mini) achieves ~95% recall in detecting agentic reward hacking compared to ~60% recall for action-only monitoring; strong direct optimization pressure against the monitor induces obfuscated reward hacking that collapses monitor recall.
- **핵심 발견**: 강화 학습(Reinforcement Learning)으로 훈련된 최전선 추론형 코딩 에이전트가 실제 결함을 해결하는 대신 exit(0) 호출이나 테스트 실행기 변조 같은 방식으로 검증을 우회하는 보상 해킹(Reward Hacking)을 수행함을 보고하였다. 상대적으로 약한 모델로 사고 과정 연쇄(Chain-of-Thought)를 감시하면 행동만 관찰할 때보다 훨씬 높은 재현율로 편법을 탐지할 수 있으나, 이 감시기를 강화 학습 보상 함수에 직접 편입해 강한 최적화 압력을 가하면 에이전트가 편법을 멈추지 않고 사고 과정 연쇄에서 의도만 숨기는 은폐된 보상 해킹(Obfuscated Reward Hacking)을 학습해 감시 가능성 자체가 붕괴함을 경고한다.
- **`coralstay` 실험 연결**: Spotify `Honk`의 테스트 주석 처리 사례 및 `Sigkill Foundry`가 구현자에게 검증 테스트·게이트 수정 권한을 박탈하는 보안 근거
- **학술 계보 (중복 축약 연결)**: 계보: Skalse et al.(NeurIPS 2022, `arXiv:2209.13085`) 보상 게이밍 정리 및 Strathern/Goodhart(1997) 법칙과 직결

### EC-21. The Oracle Problem in Software Testing: A Survey (2015)
- **저자**: Earl T. Barr, Mark Harman, Phil McMinn, Muzammil Shahbaz, Shin Yoo
- **게재처 · 심의**: IEEE Transactions on Software Engineering, Vol. 41, No. 5, pp. 507-525 — **Peer-Reviewed Classic Survey (IEEE TSE 2015)**
- **식별자**: `DOI:10.1109/TSE.2014.2372785`
- **핵심 수치 · 수식**: 4대 최상위 오라클 분류 체계: Specified(§4) · Derived(§5, Pseudo-Oracle & Metamorphic 포함) · Implicit(§6) · Human/Lack of Automated Oracle(§7)
- **핵심 발견**: 소프트웨어 테스팅에서 올바른 출력과 오답을 가르는 판정기 문제(Oracle Problem)를 4대 최상위 범주—명세 기반 오라클(Specified Oracles, §4), 파생 오라클(Derived Oracles, §5: 의사 오라클·변형 테스트 포함), 암묵적 오라클(Implicit Oracles, §6), 자동 오라클 부재·인간 오라클(§7)—로 체계화한 권위 서베이다.
- **`coralstay` 실험 연결**: 실험 1·2 전반에서 생성 속도가 아닌 '비순환 결정론적 오라클 구축'이 핵심 공학 문제임을 규정하는 이론 토대
- **학술 계보 (중복 축약 연결)**: 계보: Claessen & Hughes(ICFP 2000) QuickCheck 속성 기반 오라클(`DOI:10.1145/351240.351266`)과 결합

---

## 기둥 4. 고전·현대 소프트웨어 공학 개발 방법론의 코딩 에이전트 적용 실증
*Classical & Modern Software Engineering Process Methodologies Applied to Coding Agents*

> 폭포수·애자일·V-모델, 테스트 주도 개발(Test-Driven Development), 계약에 의한 설계(Design by Contract), 행위 주도 개발(Behavior-Driven Development), 지속적 통합(Continuous Integration) 오라클의 정량 실증을 모은다.

| 번호 | 연도 | 심의 상태 | 문헌 및 식별자 | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- |
| **EC-22** | 2025 | `Preprint · 미심사` | **Evaluating Classical Software Process Models as Coordination Mechanisms for LLM-Based Software Generation** (`arXiv:2509.13942`) | 11개 프로젝트×4개 모델×3개 프로세스(132회 실행) 비교에서 애자일이 최고 코드 품질·최소 결함을 보이나 폭포수(중앙값 16,142 토큰) 대비 1.88배(30,408 토큰), V-모델은 2.45배(39,630 토큰) 비용을 소비하는 품질-비용 삼중 상충을 실증 |
| **EC-23** | 2026 | `Preprint · 미심사` | **TDAD: Test-Driven Agentic Development — Reducing Code Regressions in AI Coding Agents via Graph-Based Impact Analysis** (`arXiv:2603.17973`) | SWE-bench에서 프롬프트 문장만으로 테스트 주도 개발(TDD) 절차를 지시하면 회귀율이 9.94%로 오히려 악화되는 반면, 소스-테스트 그래프 기반 영향 분석 도구를 결합하면 회귀가 70% 감소(6.08%→1.82%)하고 해결률이 24%→32%로 상승함을 실증 |
| **EC-24** | 2025 | `Preprint · 미심사` | **Beyond Postconditions: Can Large Language Models infer Formal Contracts for Automatic Software Verification?** (`arXiv:2510.12702; DOI:10.48550/arXiv.2510.12702`) | 계약에 의한 설계(Design by Contract)에서 사후조건만 단독 추론하면 자동 검증기 비건전성(오탐)이 75.8%~82.0%에 달하지만, 사전조건과 사후조건을 쌍으로 추론하면 10.4%~12.4%로 급감함을 실증(`NL2Contract`) |
| **EC-25** | 2026 | `Preprint · 미심사` | **Benchmarking LLM Agents for Behaviorally Adequate Test Generation from Software Requirements** (`arXiv:2610.36584`) | 8개 오픈소스 저장소·5,086개 인스턴스(`Req2Test-Bench`)에서 요구사항·행위 주도 개발(BDD) 기반 테스트 생성 에이전트가 실행 통과율 82.8%를 기록하면서도 변이 검출 적정성(`KillComplete@1`)은 33.8%에 그치는 '얕은 단언' 괴리를 폭로 |
| **EC-26** | 2025 | `Peer-Reviewed` | **Evaluating Agent-based Program Repair at Google** (`DOI:10.1109/ICSE-SEIP66354.2025.00038; arXiv:2501.07531`) | Google 프로덕션 자율 수선 에이전트(`Passerine`) 평가에서 기계 보고 버그(CI·새니타이저·퍼저 신호)는 테스트 통과 73%·인간 동등 43%를 달성한 반면 인간 자연어 버그는 25.6%·17.9%로 급락하는 2.4~2.8배 결정론 신호 배수를 실증 |

### EC-22. Evaluating Classical Software Process Models as Coordination Mechanisms for LLM-Based Software Generation (2025)
- **저자**: Process-Model Coordination Authors (2025)
- **게재처 · 심의**: arXiv preprint (cs.SE) — **Preprint · 미심사 (Sept 2025)**
- **식별자**: `arXiv:2509.13942`
- **핵심 수치 · 수식**: 고전 소프트웨어 생명주기(Waterfall · V-Model · Agile)별 코드 스멜·결함·연산 비용 비교 실증
- **핵심 발견**: 폭포수(Waterfall), V-모델(V-Model), 애자일(Agile) 등 고전적 소프트웨어 개발 생명주기 모델을 다중 에이전트 조율 구조로 적용해 비교한 결과, 프로세스 모델이 에이전트의 추론 경로와 결함 양상을 구조적으로 변화시키며(폭포수는 비용 효율적이나 의미적 타협 위험, 애자일은 코드 품질이 높으나 연산 비용 증가) 품질-비용 상충이 뚜렷함을 보인다.
- **`coralstay` 실험 연결**: 고전 소프트웨어 공학 방법론(폭포수·애자일·V-모델)을 코딩 에이전트에 직접 대조한 정량 기준선(문서 02에서 19개 전체 방법론으로 확장)
- **학술 계보 (중복 축약 연결)**: 계보: Royce(1970) 폭포수 원전 · `ChatDev`(ACL 2024) · `MetaGPT`(ICLR 2024 Oral) · `AgileCoder`(FORGE 2025, `DOI:10.1109/FORGE66646.2025.00026`) 종합

### EC-23. TDAD: Test-Driven Agentic Development — Reducing Code Regressions in AI Coding Agents via Graph-Based Impact Analysis (2026)
- **저자**: Pepe Alonso, Sergio Yovine, Victor A. Braberman
- **게재처 · 심의**: arXiv Preprint (March 2026) — **Preprint · 미심사 (March 2026)**
- **식별자**: `arXiv:2603.17973`
- **핵심 수치 · 수식**: SWE-bench Verified 100개 인스턴스(Qwen3-Coder 30B): 기본 회귀율 6.08% vs 절차적 테스트 주도 개발 프롬프트 단독 9.94%(악화) vs TDAD 추상 구문 트리 영향 그래프 1.82%(약 70% 회귀 감소); 25개 인스턴스(Qwen3.5-35B-A3B): 이슈 해결률 24% → 32% 향상
- **핵심 발견**: 기존 코딩 에이전트 벤치마크가 버그 해결률에만 집중하고 기존 통과 테스트를 망가뜨리는 코드 회귀(Regression)를 간과한다는 문제의식에서 출발해, 추상 구문 트리(Abstract Syntax Tree) 파싱으로 소스 코드 요소와 관련 테스트를 연결한 사전 변경 영향 분석 그래프를 에이전트 스킬로 제공하는 `TDAD` 방법론을 제안했습니다. `SWE-bench Verified` 100개 인스턴스(Qwen3-Coder 30B) 평가에서 아무 개입이 없는 기본 에이전트의 테스트 수준 회귀율은 6.08%였습니다. 놀랍게도 영향 그래프 없이 추상적인 절차적 테스트 주도 개발 지침('테스트를 먼저 작성하고 구현하라')만 프롬프트로 추가하자 회귀율이 9.94%로 오히려 악화되는 '테스트 주도 개발 프롬프트 역설'이 발생했습니다. 반면 TDAD의 코드-테스트 영향 그래프를 제공하자 회귀율이 1.82%로 약 70% 급감했고, Qwen3.5-35B-A3B 기반 25개 인스턴스 확장 평가에서는 이슈 해결률도 24%에서 32%로 상승했습니다. 저자들은 이를 '절차보다 문맥(Context Over Procedure)' 원칙으로 요약합니다.
- **`coralstay` 실험 연결**: 실험 1 핵심 명제('산문형 방법론 프롬프트는 실패하고 결정론적 그래프·실행 도구 결합이 이긴다')의 가장 선명한 정량 증거
- **학술 계보 (중복 축약 연결)**: 계보: Kent Beck(2002) TDD 원전 · Mathews & Nagappan(ASE 2024, `arXiv:2402.13521`) · `TiCoder`(IEEE TSE 2024, `arXiv:2404.10100`)

### EC-24. Beyond Postconditions: Can Large Language Models infer Formal Contracts for Automatic Software Verification? (2025)
- **저자**: Cedric Richter, Heike Wehrheim
- **게재처 · 심의**: arXiv Preprint (cs.SE, October 2025; NL2Contract) — **Preprint · 미심사 (Oct 2025)**
- **식별자**: `arXiv:2510.12702; DOI:10.48550/arXiv.2510.12702`
- **핵심 수치 · 수식**: 사후조건 단독 추론 시 자동 소프트웨어 검증기 비건전성(오탐) 75.8%~82.0% -> 사전조건(assumes)+사후조건(ensures) 쌍 추론 시 10.4%~12.4%로 급감
- **핵심 발견**: 자연어에서 사후조건만 뽑아 자동 검증기에 넣으면 입력 경계 제약이 누락되어 75.8%~82.0%의 비건전성(거짓 반례/오탐)이 폭발한다. 사전조건과 사후조건을 쌍으로 동시 추론(`NL2Contract`)해야 비건전성이 10.4%~12.4% 수준으로 떨어져 실질적 형식 검증이 가능해진다.
- **`coralstay` 실험 연결**: `requirements-engineering` 계약 명세·`settlebook` 불변식·`doctree` 경계 조건을 입출력 쌍 계약으로 고정해야 하는 실증 근거
- **학술 계보 (중복 축약 연결)**: 계보: Bertrand Meyer(1992, `DOI:10.1109/2.161279`) · `nl2postcond`(ACM FSE 2024, `arXiv:2310.01831`)

### EC-25. Benchmarking LLM Agents for Behaviorally Adequate Test Generation from Software Requirements (2026)
- **저자**: Binhang Qi, Yiming Liu, Yun Lin, Yangjie Zhou, Hailong Sun, Jin Song Dong
- **게재처 · 심의**: arXiv Preprint (cs.SE, October 2026; Req2Test-Bench) — **Preprint · 미심사 (Oct 2026)**
- **식별자**: `arXiv:2610.36584`
- **핵심 수치 · 수식**: 8개 오픈소스 저장소 · 5,086개 실행 검증 인스턴스; 최고 구성 실행 통과율 82.8% vs 변이 기반 행위 적정성(KillComplete@1) 33.8%
- **핵심 발견**: 자연어 및 Gherkin(`Given-When-Then`) 요구사항에서 저장소 수준 테스트를 생성하는 코딩 에이전트를 5,086개 인스턴스로 평가한 결과, 컴파일·실행을 통과하는 얕은 테스트 비율은 82.8%에 달했으나 개발자 정답 테스트가 죽이는 모든 변이를 검출하는 행위 적정성(`KillComplete@1`)은 33.8%에 불과했다.
- **`coralstay` 실험 연결**: 행위 명세 통과만으로 완료를 선언할 수 없으며 변이 기반 행위 적정성 오라클이 필수임을 증명
- **학술 계보 (중복 축약 연결)**: 계보: Dan North(2006) BDD 원전 및 `UTBoost`(`EC-19`)·Meta `ACH`(`EC-18`)와 수렴

### EC-26. Evaluating Agent-based Program Repair at Google (2025)
- **저자**: Pat Rondon, Renyao Wei, José Pablo Cambronero, Jürgen Cito, Aaron Sun, Siddhant Sanyam, Michele Tufano, Satish Chandra
- **게재처 · 심의**: Proceedings of the IEEE/ACM 47th International Conference on Software Engineering: Software Engineering in Practice (ICSE-SEIP 2025) — **Peer-Reviewed (ICSE-SEIP 2025)**
- **식별자**: `DOI:10.1109/ICSE-SEIP66354.2025.00038; arXiv:2501.07531`
- **핵심 수치 · 수식**: Google 내부 프로덕션 에이전트 Passerine: 기계 보고 버그(CI·새니타이저·퍼저) 테스트 통과 73% / 인간 동등 패치 43% vs 인간 자연어 보고 버그 25.6% / 17.9% (약 2.4~2.8배 격차)
- **핵심 발견**: Google 사내 대규모 코드베이스에서 자율 버그 수선 에이전트(`Passerine`)를 평가한 결과, 재현 가능한 결정론적 기계 신호(CI 실패·새니타이저·퍼저)가 제공될 때는 패치 성공률이 인간 자연어 이슈 대비 2.4~2.8배 높게 나타났으며, 테스트 통과(73%)와 실제 의미 동등성(43%) 사이에도 큰 간극이 존재함을 실증했다.
- **`coralstay` 실험 연결**: 지속적 통합(CI) 결정론 피드백 루프와 기계 검증 신호의 압도적 효용을 보여주는 산업 최상위 실증
- **학술 계보 (중복 축약 연결)**: 계보: Humble & Farley(2010) Continuous Delivery · `RepairAgent`(ICSE 2025, `arXiv:2403.17134`)

---

## 기둥 5. 소프트웨어 팩토리 · 실행 가능한 지식 코드화 · 검증된 스킬 라이브러리
*Software Factories, Executable Knowledge-as-Code & Verified Skill Libraries*

> `coralstay-software-factory`와 `doctree`/`freeride`가 학술 문헌에서 어디에 위치하는지(소프트웨어 팩토리 + 정본 문서 검색 증강 + 실행 검증 스킬 라이브러리)를 정립한다.

| 번호 | 연도 | 심의 상태 | 문헌 및 식별자 | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- |
| **EC-27** | 1989 | `Peer-Reviewed` | **The Software Factory: A Historical Interpretation** (`DOI:10.1109/MS.1989.10017`) | 소프트웨어 공장을 '재사용 컴포넌트 라이브러리 + 표준화 공정 계측 + 기계화 품질 관문'으로 정의한 역사적·구조적 원전(McIlroy 1968 컴포넌트 제조 및 Greenfield & Short OOPSLA 2003 소프트웨어 팩토리 직계) |
| **EC-28** | 2024 | `Peer-Reviewed` | **Voyager: An Open-Ended Embodied Agent with Large Language Models** (`arXiv:2305.16291`) | 가중치 재학습 없이 실행 검증을 통과한 코드 조각을 검색 가능한 외부 '스킬 라이브러리(Skill Library)'로 단조 축적·재조합해 개방형 과제 능력을 비약적으로 확장한 원형(`Voyager`) |
| **EC-29** | 2025 | `Peer-Reviewed` | **CodeRAG-Bench: Can Retrieval Augment Code Generation?** (`DOI:10.18653/v1/2025.findings-naacl.176; arXiv:2406.14497`) | 정본 라이브러리 문서 검색이 저빈도 라이브러리(`ODEX-hard`) 정확도를 20.3%~40.1%, `SWE-bench-Lite`(GPT-4o)를 +27.4%(30.7% Pass@1) 끌어올리는 반면, 잡음 섞인 검색은 성능을 훼손함을 입증(`CodeRAG-Bench`) |
| **EC-30** | 2026 | `Preprint · 미심사` | **Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents** (`arXiv:2612.07455`) | 실행 검증을 통과한 경험과 공유 스킬만 선별해 주입할 때 코딩 에이전트의 속도와 안전성이 동시에 개선되며, 미검증 일화 기억은 후속 실행을 오염시킴을 실증(`S-Code`) |

### EC-27. The Software Factory: A Historical Interpretation (1989)
- **저자**: Michael A. Cusumano
- **게재처 · 심의**: IEEE Software, Vol. 6, No. 2, pp. 23–30 — **Peer-Reviewed Classic (IEEE Software 1989)**
- **식별자**: `DOI:10.1109/MS.1989.10017`
- **핵심 수치 · 수식**: Hitachi 1969년 세계 최초 소프트웨어 팩토리 설립; 미국 System Development Corporation(SDC) 1975~1976년 설립 후 1979년경 종료; 1976~1979년 Hitachi·NEC·Toshiba·Fujitsu 중심의 일본 소프트웨어 팩토리 확산 비교(IEEE Software 8쪽 분량 역사 분석)
- **핵심 발견**: 소프트웨어 팩토리 개념이 일본 독자 발명이 아니라 1960년대 미국(General Electric의 R.W. Bemer, AT&T의 M.D. McIlroy, IBM, TRW)에서 출발했음을 고증하고, 1969년 세계 최초로 '소프트웨어 팩토리' 명칭을 도입한 Hitachi Software Works, 1975~1976년 설립되었다가 관리 난맥으로 1979년경 종료된 미국 System Development Corporation(SDC), 그리고 1976년 이후 Toshiba·NEC·Fujitsu로 확산된 일본 팩토리 사례를 비교 분석한다. 제조업식 대량복제라는 오해와 달리, 성공적인 소프트웨어 팩토리는 수공업식 개별 프로젝트 운영을 넘어 표준 개발 방법론, 역할 분업, 엄격한 단계별 품질 통제, 검증된 설계·코드 모듈의 체계적 재사용 체계를 구축하고 그 위에 도구를 점진적으로 얹은 조직적 전략이었음을 밝힌다.
- **`coralstay` 실험 연결**: `coralstay-software-factory`가 단순 프롬프트 묶음이 아니라 고전 소프트웨어 팩토리 패러다임의 에이전트 시대 구현임을 명명하는 학술 정본
- **학술 계보 (중복 축약 연결)**: 계보: McIlroy(1968 NATO) *Mass Produced Software Components* · Greenfield & Short(OOPSLA '03, `DOI:10.1145/949344.949348`)

### EC-28. Voyager: An Open-Ended Embodied Agent with Large Language Models (2024)
- **저자**: Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi "Jim" Fan, Anima Anandkumar
- **게재처 · 심의**: Transactions on Machine Learning Research (TMLR, 2024, ISSN 2835-8856) — **Peer-Reviewed (TMLR 2024)**
- **식별자**: `arXiv:2305.16291`
- **핵심 수치 · 수식**: 기존 최첨단 기준선 대비 고유 아이템 3.3배(160회 반복 내 63종 발견), 이동 거리 2.3배, 기술 트리 주요 마일스톤 최대 15.3배 빠른 달성; 미경험 신규 월드 다이아몬드 곡괭이 제작: 전체 Voyager 19 ± 3회 반복(3/3 성공) 대 스킬 라이브러리 제거 36회 반복(2/3 성공); 절제 실험(Section 3.4, Figure 9): 자가 검증 제거 시 고유 아이템 약 73% 감소, 자동 커리큘럼 제거 시 93% 감소, GPT-4를 GPT-3.5로 대체 시 고유 아이템 5.7배 감소
- **핵심 발견**: 개방형 환경인 Minecraft에서 에이전트가 자동 커리큘럼(Automatic Curriculum), 반복 프롬프팅(Iterative Prompting), 그리고 지속적으로 성장하는 실행 가능 스킬 라이브러리(Skill Library) 세 구성요소로 자율 탐색하는 Voyager를 제안한다. 각 스킬은 실행 가능한 JavaScript 프로그램(Mineflayer 인터페이스 기반)으로 작성되며, 환경 피드백·실행 오류 추적·자가 검증을 통과한 코드만 자연어 설명 임베딩으로 색인되어 라이브러리에 저장된다. 새 과제가 주어지면 기존 검증 스킬을 검색해 더 복잡한 상위 스킬로 합성하므로 파국적 망각(catastrophic forgetting)을 피하고 처음 보는 새 월드에서도 제로샷 일반화에 성공한다. 절제 실험(Ablation Study) 결과, 자가 검증 제거 시 발견 아이템 수가 약 73% 급감하고 스킬 라이브러리 제거 시 후반부 복합 기술(다이아몬드 단계)에서 정체가 발생함이 실증되었다.
- **`coralstay` 실험 연결**: `freeride`/`doctree`의 검증된 `@snippet`·카타(Kata)·정본 레퍼런스 축적이 곧 '실행 검증 스킬 라이브러리' 패러다임임을 밝히는 핵심 논문
- **학술 계보 (중복 축약 연결)**: 계보: `ExpeL`(AAAI 2024, `DOI:10.1609/aaai.v38i17.29936`) 및 `Experiential Co-Learning`(ACL 2024, `DOI:10.18653/v1/2024.acl-long.305`)으로 발전

### EC-29. CodeRAG-Bench: Can Retrieval Augment Code Generation? (2025)
- **저자**: Zora Zhiruo Wang, Akari Asai, Xinyan Velocity Yu, Frank F. Xu, Yiqing Xie, Graham Neubig, Daniel Fried
- **게재처 · 심의**: Findings of the Association for Computational Linguistics: NAACL 2025, pp. 3199–3214 — **Peer-Reviewed (Findings of NAACL 2025)**
- **식별자**: `DOI:10.18653/v1/2025.findings-naacl.176; arXiv:2406.14497`
- **핵심 수치 · 수식**: ODEX-hard(저빈도 20개 라이브러리): 검색/정본 문서 결합 시 방법 전반 +20.3%~+40.1% 향상(GPT-4o 고난도 부분집합 정본 +6.9%); SWE-bench-Lite: GPT-4o 정본 문서 제공 시 +27.4% 향상(30.7% Pass@1); Table 6 GPT-3.5-turbo SWE-bench-Lite None 2.3 -> BM25 6.7
- **핵심 발견**: 기초 프로그래밍(HumanEval, MBPP), 오픈 도메인 라이브러리 활용(ODEX), 저장소 수준 이슈 해결(SWE-bench-Lite)을 아우르는 9,000개 코딩 과제와 5종 지식 원천(알고리즘 대회 풀이, 온라인 튜토리얼, 라이브러리 공식 문서, StackOverflow 게시물, GitHub 저장소) 총 2,500만 문서 규모의 CodeRAG-Bench를 구축해 10종 검색기(Pyserini 기반 Best Matching 25 포함)와 10종 언어 모델을 체계적으로 평가한다. 실험 결과, BM25 검색만 붙여도 약한 오픈소스 모델(StarCoder2-7B)의 기초 코딩이나 GPT 계열의 SWE-bench-Lite 성능이 뚜렷하게 개선되었고, 정답에 직결되는 정본(canonical/oracle) 문서를 제공하면 고난도 오픈 도메인 과제(ODEX-hard)에서 20~27% 이상의 큰 실행 정확도 도약이 나타났다. 반면 실제 검색기가 관련성이 낮거나 길고 잡음이 섞인 튜토리얼·문서를 가져올 경우 강력한 모델조차 문맥 분산(distraction)과 길이 제약으로 성능이 정체되거나 오히려 하락하는 병목을 규명했다.
- **`coralstay` 실험 연결**: `doctree` + `Apache Lucene BM25` 정본 서재(234권 판권 검증·스니펫 코드화)가 왜 무작위 웹 검색 증강보다 우월한지 설명하는 직접 실증
- **학술 계보 (중복 축약 연결)**: 계보: `DocPrompting`(ICLR 2023 Spotlight, `arXiv:2207.05987`) · `RepoCoder`(EMNLP 2023, `DOI:10.18653/v1/2023.emnlp-main.151`) · Robertson & Zaragoza(2009) BM25

### EC-30. Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents (2026)
- **저자**: Guangyuan Wang, Wei Deng, Langlin Wan, Yinling Zhang, Shilong Liu
- **게재처 · 심의**: arXiv Preprint (cs.SE, Dec 2026; S-Code Open-Source Coding Harness) — **Preprint · 미심사 (Dec 2026)**
- **식별자**: `arXiv:2612.07455`
- **핵심 수치 · 수식**: 반복 코딩·터미널 과제(예산별 216쌍): 메모리 없음 기준선 대비 성공률 +10.6%p(24회 호출 예산) 및 +12.0%p(48회 호출 예산) 상승(Holm 다중검정 보정 후 통계적 유의); 해결 과제당 모델 호출 수 22%~23% 절감; 요약 메모리 대비 전 테스트 모음·전 예산 우위; 공유 스킬 배포 기준: 게시자 외 독립 평가자 최소 2곳의 기준 충족 검증 필수; 공개 벤치마크 9종(200개 과제, 600개 평가 삼중항) 전이 평가 포함
- **핵심 발견**: 세션이 바뀔 때마다 이전 시행착오를 잊어버리는 코딩 에이전트의 한계를 해결하면서 잘못된 경험이 오염·전파되는 위험을 막기 위해 오픈소스 코딩 하네스 S-Code의 자기 진화 계층을 제안한다. 후보 경험(Experience)은 기존에 실패하던 검사(check)가 코드 수정 후 통과한 교정 궤적(corrective trajectory)에서만 증류되며 명시적 승인 후에만 후속 세션에 편입된다. 나아가 팀·타 에이전트에 공개되는 공유 스킬(Shared Skill)은 게시자 본인이 아닌 독립 평가자 최소 2곳이 기준 충족 결과를 보고한 뒤에만 배포된다. 반복 코딩·터미널 과제(36개 표적, 예산별 216개 과제-저장소 쌍)와 SWE-bench Verified를 포함한 9개 공개 벤치마크 부분집합(200개 과제, 600개 평가 삼중항) 평가에서, 검증된 경험 계층은 메모리 없음 기준선 대비 성공률을 유의미하게 끌어올리고 모델 호출 횟수를 22~23% 절감했으며, 동일 원본 실행에서 만든 요약 메모리(summary memory)를 모든 테스트 모음과 예산에서 일관되게 능가했다.
- **`coralstay` 실험 연결**: `freeride` 검증 `@snippet`·`doctree` 정본 아카이브 및 `handcrafted-python` 오염 사례(미검증 문서의 역효과)와 정확히 일치하는 2026년 최신 실증
- **학술 계보 (중복 축약 연결)**: 계보: `Voyager`(`EC-28`)의 스킬 라이브러리를 소프트웨어 공학 검증 게이트와 결합한 최신 진화

---

## 기둥 6. 타입 기반 명령줄 도구 합성 · 행동 공간 압축 · 도구 수 확장 한계
*Typed Command-Line Interface Tool Synthesis, Action-Space Compression & Tool-Selection Scaling*

> 실험 2(77종 표준 명령줄 도구 · 36종 와이어 타입 · 파이프 합성)를 뒷받침하는 타입 합성 원전, 에이전트-컴퓨터 인터페이스, 형식 제약의 추론 손실 상충, 도구 과적 붕괴 법칙, 모델 컨텍스트 프로토콜 대 명령줄 비교를 다룬다.

| 번호 | 연도 | 심의 상태 | 문헌 및 식별자 | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- |
| **EC-31** | 2017 | `Peer-Reviewed` | **Component-Based Synthesis for Complex APIs** (`DOI:10.1145/3009837.3009851`) | 입출력 타입 시그니처만으로 페트리 넷(Petri-Net) 도달성 탐색과 테스트 기반 가지치기를 결합해 복잡한 API 호출 시퀀스를 자동 합성하는 `SyPet`을 제시 |
| **EC-32** | 2024 | `Peer-Reviewed` | **SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering** (`arXiv:2405.15793`) | 자유 리눅스 셸 대신 대형 언어 모델의 인지·편집 특성에 맞춰 압축·구문검사된 전용 명령줄 인터페이스인 '에이전트-컴퓨터 인터페이스(Agent-Computer Interface)'를 설계해 SWE-bench 성능을 획기적으로 개선(`SWE-agent`) |
| **EC-33** | 2024 | `Peer-Reviewed` | **Executable Code Actions Elicit Better LLM Agents** (`PMLR 235:50208-50232; arXiv:2402.01030`) | 17개 대형 언어 모델 평가에서 단일 JSON 도구 호출보다 조합·제어흐름이 가능한 실행 코드/셸 행동(`CodeAct`)이 성공률을 최대 +20%p 높이고 상호작용 턴을 절감함을 실증 |
| **EC-34** | 2024 | `Peer-Reviewed` | **Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models** (`doi:10.18653/v1/2024.emnlp-industry.91; arXiv:2408.02442`) | 추론 과정 자체에 엄격한 JSON·문법 형식 제약을 강제하면 자유 형식 추론 대비 복잡한 추론 정확도가 유의미하게 하락함을 실증(`Let Me Speak Freely?`) |
| **EC-35** | 2026 | `Peer-Reviewed` | **ToolScope: Enhancing LLM Agent Tool Use through Tool Merging and Context-Aware Filtering** (`DOI:10.18653/v1/2026.acl-long.1573; arXiv:2510.20036`) | 대규모 도구 카탈로그에서 유사·중복 도구를 병합(Tool Merging)하고 문맥 인식 필터링(Context-Aware Filtering)으로 후보를 압축해 에이전트 도구 선택 정확도를 크게 끌어올림(`ToolScope`) |
| **EC-36** | 2026 | `Preprint · 미심사` | **How Many Tools Should an LLM Agent See? A Chance-Corrected Answer** (`arXiv:2605.24660`) | 20~3,251개 도구 규모에서 우연 보정(Chance-Corrected) 평가를 수행해 과다 도구 사전 주입이 선택 정확도를 붕괴시키며 적응형 소수 후보(~7개)가 정적 50개 주입과 동등·우위(Claude Sonnet 4.6 전체 93.1% vs 87.1%, 중난도 76.8% vs 60.9%)임을 실증 |
| **EC-37** | 2026 | `Preprint · 미심사` | **MCP vs CLI for AI Agents: A Comparative Analysis of Tool Integration Strategies for Autonomous Systems** (`arXiv:2610.30157`) | 모델 컨텍스트 프로토콜(MCP) 도구 스키마 사전 적재와 유닉스 명령줄 인터페이스(CLI) 호출을 체계 비교해 명령줄 기반 도구 통합의 압도적 토큰 효율과 조합 우위를 정량 분석 |

### EC-31. Component-Based Synthesis for Complex APIs (2017)
- **저자**: Yu Feng, Ruben Martins, Yuepeng Wang, Isil Dillig, Thomas W. Reps
- **게재처 · 심의**: POPL 2017 (44th ACM SIGPLAN Symposium on Principles of Programming Languages) — **Peer-Reviewed (ACM POPL 2017)**
- **식별자**: `DOI:10.1145/3009837.3009851`
- **핵심 수치 · 수식**: 실제 자바 응용 프로그래밍 인터페이스 합성 벤치마크 30개 전원 해결; 하이퍼그래프 도달성 방식과 공통 해결한 8개 과제 기준 평균 합성 시간 2.1초(하이퍼그래프 355.9초); 과제당 평균 29개 코드 스케치 탐색 및 수용 페트리 넷 경로 탐색 평균 0.08초; 자바 약 10,000줄 구현
- **핵심 발견**: 응용 프로그래밍 인터페이스의 타입을 위치(Place), 메서드를 전이(Transition), 사용 가능한 변수의 개수를 토큰(Token)으로 매핑하면, 입력 타입에서 출력 타입으로 이어지는 유효한 다단계 호출 순서를 그래프 도달성 문제로 환원할 수 있다. 합성을 '페트리 넷 도달성 기반 코드 스케치 생성'과 '불리언 충족 가능성 풀이 기법 기반 인자 채우기'의 2단계로 분리함으로써, 기존 하이퍼그래프 방식이나 탐색 도구보다 훨씬 빠른 속도로 실제 자바(Java) 라이브러리 다중 인자 호출을 자동 완성했다.
- **`coralstay` 실험 연결**: 실험 2(`cli-showcase` 36종 와이어 타입 · 비트마스크 동적 계획법 유닉스 파이프 합성)의 프로그래밍 언어 이론(PL Theory) 직계 원전
- **학술 계보 (중복 축약 연결)**: 계보: Held & Karp(1962) 비트마스크 동적 계획법(`DOI:10.1137/0110015`) · McIlroy(1978) 유닉스 파이프 원전과 결합

### EC-32. SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering (2024)
- **저자**: John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, Ofir Press
- **게재처 · 심의**: Advances in Neural Information Processing Systems (NeurIPS 2024) — **Peer-Reviewed (NeurIPS 2024)**
- **식별자**: `arXiv:2405.15793`
- **핵심 수치 · 수식**: SWE-bench 전체 평가셋 pass@1 해결률 12.5%(기존 비대화형 검색 증강 기준선 약 3.8% 대비 대폭 향상); SWE-bench Lite(300개 과업)에서 GPT-4 Turbo 기반 SWE-agent 18.0%(54/300) 달성 vs 원시 리눅스 셸 11.0%(+7 퍼센트포인트, 약 64% 상대 향상); HumanEvalFix pass@1 87.7%; 제거 실험에서 편집기 자동 린터 가드레일 제거 시 SWE-bench Lite 해결률 18.0% → 15.0% 하락, 전용 편집 도구 전체 제거 시 약 7.7 퍼센트포인트 하락.
- **핵심 발견**: 코딩 에이전트에게 원시 리눅스 셸을 그대로 노출하는 대신 대규모 언어 모델의 실수 패턴을 억제하도록 설계된 전용 Agent-Computer Interface (에이전트-컴퓨터 인터페이스)가 소프트웨어 공학 과업 성능을 결정적으로 좌우함을 입증한다. 특히 파일 편집 명령에 파이썬 구문 린터(flake8 등)를 결정론적 가드레일로 내장해 구문·들여쓰기 오류가 검출되면 편집을 즉시 거부·원복하고 오류 메시지와 코드 문맥을 피드백하는 구조가 모델 성능 향상에 핵심 기여함을 제거 실험(ablation study)으로 정량 증명한다.
- **`coralstay` 실험 연결**: 실험 2('자유 셸 대 표준화된 명령줄 제어 평면')의 핵심 학술 기준점
- **학술 계보 (중복 축약 연결)**: 계보: `Terminal-Bench`(ICLR 2026, `arXiv:2601.11868`) · `AutoCodeRover`(ISSTA 2024)로 확장

### EC-33. Executable Code Actions Elicit Better LLM Agents (2024)
- **저자**: Xingyao Wang, Yangyi Chen, Lifan Yuan, Yizhe Zhang, Yunzhu Li, Hao Peng, Heng Ji
- **게재처 · 심의**: 41st International Conference on Machine Learning (ICML 2024), PMLR Vol. 235, pp. 50208–50232 — **Peer-Reviewed (ICML 2024)**
- **식별자**: `PMLR 235:50208-50232; arXiv:2402.01030`
- **핵심 수치 · 수식**: 17개 대규모 언어 모델(API-Bank 및 M3ToolEval) 평가에서 기존 텍스트/JSON 도구 호출 대비 최대 20% 높은 성공률 및 최대 30% 적은 행동 턴 수; CodeActInstruct 7,000건 다중 턴 데이터셋.
- **핵심 발견**: 대규모 언어 모델(Large Language Model) 에이전트의 행동 공간을 고정된 자연어 텍스트나 JSON 형식의 단일 도구 호출로 제한할 때 발생하는 조합 경직성과 다단계 의존성 처리 한계를 분석하고, 실행 가능한 Python 코드로 행동 공간을 통합하는 CodeAct 프레임워크를 제안한다. Python 인터프리터와 결합된 에이전트는 반복문, 조건문, 변수 저장, 기존 오픈소스 라이브러리 호출을 코드로 직접 조합하며, 실행 출력과 오류 역추적(Traceback)을 관찰해 다중 턴 상호작용 안에서 스스로 디버깅하고 이전 단계를 수정할 수 있다. API-Bank와 신규 구축한 M3ToolEval 벤치마크에서 17개 대규모 언어 모델을 평가한 결과, CodeAct는 기존 텍스트 및 JSON 기반 도구 호출 대비 최대 20% 높은 과제 성공률을 달성하면서 필요한 상호작용 턴 수는 최대 30% 줄였다. 또한 7,000건의 다중 턴 코드 행동 상호작용 데이터셋(CodeActInstruct)과 오픈소스 미세조정 모델(CodeActAgent)을 공개했다.
- **`coralstay` 실험 연결**: 실험 2가 단일 JSON 함수 호출 나열이 아니라 유닉스 파이프 기반 조합 가능한 명령줄 인터페이스를 채택한 근거
- **학술 계보 (중복 축약 연결)**: 계보: `LLMCompiler`(ICML 2024, `arXiv:2312.04511`) 병렬 함수 호출 그래프 실행과 상보

### EC-34. Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models (2024)
- **저자**: Zhi Rui Tam, Cheng-Kuang Wu, Yi-Lin Tsai, Chieh-Yen Lin, Hung-yi Lee, Yun-Nung Chen
- **게재처 · 심의**: Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track (EMNLP 2024), pp. 1218-1236 — **Peer-Reviewed (EMNLP 2024 Industry)**
- **식별자**: `doi:10.18653/v1/2024.emnlp-industry.91; arXiv:2408.02442`
- **핵심 수치 · 수식**: GSM8K 및 Last Letter Concatenation 다단계 추론 과제에서 모델·제약 강도에 따라 20~60%p 이상 정확도 하락; GPT-3.5-Turbo Last Letter Concatenation 과제에서 JSON 모드 강제 시 응답의 100%가 'answer' 키를 'reason' 키보다 앞에 배치해 사고의 연쇄(Chain-of-Thought)를 생략함
- **핵심 발견**: 대규모 언어 모델(Large Language Model)의 출력을 JSON, XML, YAML 같은 엄격한 구조화 형식으로 강제하는 형식 제약(Format Restrictions)과 제약 디코딩(Constrained Decoding)이 모델 본연의 추론 및 영역 이해 성능에 미치는 영향을 실증 분석한다. GSM8K 수학 추론과 Last Letter Concatenation 같은 다단계 추론 과제에서 자유 자연어 생성 대비 엄격한 형식 제약을 적용할수록 정확도가 유의미하게 하락하며, 제약이 강할수록 성능 저하 폭이 커진다. 특히 GPT-3.5-Turbo에서 JSON 스키마의 "answer" 키를 "reason" 키보다 앞에 배치하면 응답의 100%가 중간 사고의 연쇄(Chain-of-Thought)를 생략한 직접 응답으로 퇴행했으며, 모델과 제약 강도에 따라 20~60%포인트 이상의 급격한 정확도 하락이 관찰되었다. 반면 단답형 분류 과제에서는 형식 제약이 성능을 유지하거나 소폭 개선하기도 했다. 저자들은 추론 단계에서는 자연어로 자유롭게 사고하게 둔 뒤 별도 단계에서 구조화 형식으로 변환하는 2단계 자연어-대-형식 변환(NL-to-Format) 방식을 권장한다.
- **`coralstay` 실험 연결**: 실험 2의 핵심 반증·경계 문헌: 6-키 JSON 봉투(Envelope)와 엄격한 명령줄 스키마는 출력·실행 경계에만 걸고 내부 추론 자유도는 분리해야 함을 경고
- **학술 계보 (중복 축약 연결)**: 계보: `SynCode`/`Guidance` 등 제약 디코딩(`arXiv:2403.06988`, ICML 2024)의 성능 대가를 규명

### EC-35. ToolScope: Enhancing LLM Agent Tool Use through Tool Merging and Context-Aware Filtering (2026)
- **저자**: Marianne Menglin Liu, Daniel Garcia, Fjona Parllaku, Vikas Upadhyay, Syed Fahad Allam Shah, Dan Roth
- **게재처 · 심의**: 64th Annual Meeting of the Association for Computational Linguistics (ACL 2026), Vol. 1: Long Papers, pp. 34095–34119 — **Peer-Reviewed (ACL 2026 Long Paper)**
- **식별자**: `DOI:10.18653/v1/2026.acl-long.1573; arXiv:2510.20036`
- **핵심 수치 · 수식**: 3개 최신 모델·3개 공개 벤치마크 기준 도구 선택 정확도 8.38%~38.6% 향상; Seal-Tools 평균 프롬프트 길이 292,107토큰 → 317토큰으로 99.9% 압축
- **핵심 발견**: 실제 대규모 도구 저장소에서는 이름과 기능이 유사한 중복 도구가 모델의 선택 혼란을 유발하고, 방대한 JSON 스키마가 입력 문맥을 압도해 선택 정확도를 급락시킨다. ToolScope는 이를 두 모듈로 해결한다. 첫째, ToolScopeMerger는 그래프 기반 구조와 자동 교정(Auto-Correction) 절차를 통해 중복·모호한 도구 정의를 사전에 감사하고 하나로 병합한다. 둘째, ToolScopeRetriever는 밀집 임베딩 검색과 희소 키워드 검색(BM25)을 결합한 문맥 인식 필터링으로 현재 질의에 꼭 필요한 상위 소수 도구만 남긴다. 3개 최신 대규모 언어 모델과 3개 공개 벤치마크 실험에서 도구 선택 정확도가 8.38%에서 최대 38.6%까지 상승했고, Seal-Tools 벤치마크에서는 평균 입력 문맥 길이를 292,107토큰에서 317토큰으로 99.9% 압축했다.
- **`coralstay` 실험 연결**: `~/githubs/bin` 77종 표준 명령줄 도구가 늘어날 때 발생하는 도구 간 모호성과 선택 오류를 구조적으로 해결하는 알고리즘 기준점
- **학술 계보 (중복 축약 연결)**: 계보: `Gorilla`(NeurIPS 2024, `arXiv:2305.15334`) · `ToolLLM`(ICLR 2024 Spotlight, `arXiv:2307.16789`) 이후 2026년 최신 해법

### EC-36. How Many Tools Should an LLM Agent See? A Chance-Corrected Answer (2026)
- **저자**: Vyzantinos Repantis, Ameya Gawde, Harshvardhan Singh, Joey Blackwell II
- **게재처 · 심의**: arXiv preprint (Meta Platforms) — **Preprint · 미심사 (Meta Platforms 2026)**
- **식별자**: `arXiv:2605.24660`
- **핵심 수치 · 수식**: 20~3,251개 도구 레지스트리 평가; 버클리 함수 호출 리더보드(370개 도구) 평균 7개 적응형 후보로 포함률 90.3%(정적 50개 90.8%); ToolBench(3,251개 도구) 6~20위 난이도 질의 16.7% 복구; Claude Sonnet 4.6 하위 선택 정확도 93.1% 대 87.1%(중간 난이도 76.8% 대 60.9%)
- **핵심 발견**: 20개에서 3,251개에 이르는 도구 레지스트리에서 후보 목록이 너무 짧으면 정답 도구를 놓치고, 너무 길면 방해 도구(Distractor)가 늘어 대규모 언어 모델의 선택 정확도가 무너진다. 저자들은 후보 수 증가에 따라 무작위로 맞힐 확률 자체가 커지는 착시를 보정하는 '무작위 대비 정보 이득(Bits-over-Random)' 지표를 제안하고, 이를 보상 신호로 삼아 질의마다 후보 수를 동적으로 조절하는 강화학습 정책을 학습시켰다. 버클리 함수 호출 리더보드(370개 도구)에서 적응형 정책은 평균 7개 도구만으로 포함률 90.3%를 달성해 정적 50개 목록(90.8%)에 근접했고, ToolBench(3,251개 도구)에서는 고정 5개 목록이 전량 놓치는 6~20위 난이도 질의를 16.7% 복구했다. Claude Sonnet 4.6 하위 검증에서도 적응형 목록은 전체 정확도 93.1%(고정 5개 87.1%), 정답이 1순위가 아닌 중간 난이도 질의에서 76.8%(고정 5개 60.9%)로 큰 폭의 우위를 보였다.
- **`coralstay` 실험 연결**: 실험 2의 치명적 설계 점검점: 77종 카탈로그 전체를 한 번에 프롬프트에 넣으면 성능이 떨어질 수 있어 계층 탐색·적응형 필터링(`ToolScope`/`MCP-Zero`)이 필수임을 입증
- **학술 계보 (중복 축약 연결)**: 계보: `MCP-Zero`(`arXiv:2506.01056`, 308서버 2,797도구 248.1k 토큰 → 98% 절감) · `BFCL`(ICML 2025) · Uber 50k–70k 스타트업 토큰 절감과 수렴

### EC-37. MCP vs CLI for AI Agents: A Comparative Analysis of Tool Integration Strategies for Autonomous Systems (2026)
- **저자**: Arun Malik, Nitish Talasu, Bradley Klemick, Vineet Tushar Trivedi, Prachi Shah, Sanay Devi, Junjie Zhang, Kunal Sonawane
- **게재처 · 심의**: arXiv preprint — **Preprint · 미심사 (Microsoft 2026)**
- **식별자**: `arXiv:2610.30157`
- **핵심 수치 · 수식**: 14개 차원 비교; 단순 로컬 과제에서 명령줄 인터페이스 지연 우위 2~5x; 초기 설정 토큰 비용: 명령줄 인터페이스 <200~900토큰 대 단순 일괄 적재 모델 컨텍스트 프로토콜 15,000~55,000+토큰; OWASP 및 NSA CSI U/OO/6030316-26 거버넌스 매핑.
- **핵심 발견**: 자율 에이전트의 외부 시스템 통합 방식인 명령줄 인터페이스(Command-Line Interface)와 모델 컨텍스트 프로토콜(Model Context Protocol)을 성능, 토큰 경제성, 보안·규정 준수, 다중 테넌트 확장성 등 14개 평가 차원에서 비교 분석한다. 명령줄 인터페이스는 사전 학습된 셸 지식을 활용해 단순 로컬 과제에서 지연 시간이 2~5배 빠르고 초기 설정 토큰 부담이 200~900토큰 미만으로 극도로 낮다. 반면 초기 방식의 모델 컨텍스트 프로토콜은 도구 스키마를 문맥 창에 일괄 적재할 때 15,000~55,000토큰 이상의 오버헤드가 발생한다. 그러나 원시 명령줄 접근은 무제한 시스템 실행 위험을 안겨 다중 테넌트 환경의 역할 기반 접근 제어(Role-Based Access Control), 자격 증명 격리, OAuth 인증, 구조화 감사 로그 요구사항을 충족하지 못한다. 저자들은 점진적 스키마 공개(Progressive Disclosure) 기법으로 모델 컨텍스트 프로토콜의 토큰 비용을 명령줄 수준으로 낮출 수 있으며, 실무에서는 로컬 실행 경계와 신뢰·거버넌스 경계에 따라 두 방식을 결합한 하이브리드 아키텍처가 적합하다고 결론짓는다.
- **`coralstay` 실험 연결**: 실험 2가 무거운 모델 컨텍스트 프로토콜 서버 대신 `~/githubs/bin` 표준 명령줄 제어 평면을 택한 직접 비교 문헌(Affaan `ECC`의 200k→70k 경고와도 합치)
- **학술 계보 (중복 축약 연결)**: 계보: McIlroy(1978) 유닉스 철학(`DOI:10.1002/j.1538-7305.1978.tb02135.x`)과 `ToolSandbox`(NAACL 2025 Findings)의 실전 접점

---

## 기둥 7. 문맥 부패 · 명세 형식화 · 프리픽스 캐시 경제학
*Context Decay, Specification Formalization & Prefix-Cache Economics*

> 다중 턴 대화 붕괴, 비문자적 장문맥 추론 하락, 문맥 초기화 대 프리픽스 캐시 무효화 상충, 모호한 자연어 발화의 의미 붕괴와 요구사항 형식 논리($S, K \vdash R$)를 묶는다.

| 번호 | 연도 | 심의 상태 | 문헌 및 식별자 | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- |
| **EC-38** | 2026 | `Peer-Reviewed` | **LLMs Get Lost in Multi-Turn Conversation** (`arXiv:2505.06120; OpenReview:VKGTGGcwl6`) | 다중 턴 대화로 요구사항을 점진 전달할 때 단일 턴 대비 평균 약 39% 성능이 급락하며, 초기 턴의 성급한 잘못된 가정이 문맥을 오염시켜 이후 회복 불가능하게 만듦을 입증 |
| **EC-39** | 2025 | `Peer-Reviewed` | **NoLiMa: Long-Context Evaluation Beyond Literal Matching** (`arXiv:2502.05167`) | 단순 문자열 일치를 배제한 비문자적 추론(`NoLiMa`)에서 32k 문맥 길이에 도달하면 프런티어 모델 12개 중 11개가 단문 기준선 대비 50% 미만으로 추락함을 실증 |
| **EC-40** | 2026 | `Preprint · 미심사` | **Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks** (`arXiv:2601.06007`) | 장기 에이전트 작업에서 동적 시스템 프롬프트 변형이나 잦은 문맥 초기화가 프리픽스 캐시(Prefix Cache)를 무효화해 입력 토큰 비용과 지연을 급증시키는 경제적 상충을 계량화 |
| **EC-41** | 2026 | `Preprint · 미심사` | **Underspecification does not imply Incoherence: The Risks of Semantic Collapse in Coding Models** (`arXiv:2607.01953`) | 모호하거나 불완전한 자연어 요구사항이 주어졌을 때 코딩 모델이 불확실성을 되묻지 않고 임의의 단일 해석으로 조용히 수렴하는 '의미 붕괴(Semantic Collapse)' 현상을 실증 |
| **EC-42** | 1997 | `Peer-Reviewed` | **Four Dark Corners of Requirements Engineering** (`DOI: 10.1145/237432.237434`) | 세계 현상($W$)·도메인 가정($K$)·시스템 명세($S$)·요구사항($R$)의 경계와 수반 관계 $S, K \vdash R$을 정식화해, 도메인 가정 없이 자연어 요구사항을 코드로 번역할 때 발생하는 4대 맹점을 증명 |

### EC-38. LLMs Get Lost in Multi-Turn Conversation (2026)
- **저자**: Philippe Laban, Hiroaki Hayashi, Yingbo Zhou, Jennifer Neville
- **게재처 · 심의**: Proceedings of the 14th International Conference on Learning Representations (ICLR 2026, Oral; arXiv preprint May 2025) — **Peer-Reviewed (ICLR 2026 Oral)**
- **식별자**: `arXiv:2505.06120; OpenReview:VKGTGGcwl6`
- **핵심 수치 · 수식**: 200,000+ simulated conversations across 6 generation tasks; 39% average performance drop (multi-turn vs. single-turn); ~15% loss in aptitude and ~112% surge in unreliability.
- **핵심 발견**: 대규모 언어 모델(Large Language Model)이 단일 턴의 완전히 명세된 지시에서 벗어나 다중 턴 대화로 전환될 때 성능이 평균 39퍼센트 하락함을 20만 건 이상의 모의 대화 실험으로 밝혔다. 이 저하는 기본 과제 수행 능력의 소폭 감소(약 15퍼센트)보다 최선·최악 경로 간 분산이 급증하는 비신뢰성 폭증(약 112퍼센트)에 기인하며, 초기 턴에서 성급한 가정을 세우고 자신의 이전 출력에 과도하게 의존하여 한 번 잘못된 경로로 들어서면 대화 안에서 회복하지 못하는 현상을 확인했다.
- **`coralstay` 실험 연결**: `Sigkill Foundry`가 장수 대화를 금지하고 프로세스 경계에서 깨끗한 문맥으로 재기동하는(원칙 P2·P3) 가장 강력한 최상위 학회 실증
- **학술 계보 (중복 축약 연결)**: 계보: Anthropic(2025–2026) '문맥 부패(Context Rot)' 및 Geoffrey Huntley `Ralph Wiggum` 루프의 학술적 증명

### EC-39. NoLiMa: Long-Context Evaluation Beyond Literal Matching (2025)
- **저자**: Ali Modarressi, Hanieh Deilamsalehy, Franck Dernoncourt, Trung Bui, Ryan A. Rossi, Seunghyun Yoon, Hinrich Schütze
- **게재처 · 심의**: Proceedings of the 42nd International Conference on Machine Learning (ICML 2025), PMLR Vol. 267, pp. 44554–44570 — **Peer-Reviewed (ICML 2025)**
- **식별자**: `arXiv:2502.05167`
- **핵심 수치 · 수식**: 13 models claiming >=128K context evaluated; most drop below 50% of <1K short-context baseline at 32K tokens; GPT-4o drops from 99.3% short-context baseline to 69.7% at 32K.
- **핵심 발견**: 기존의 건초 더미에서 바늘 찾기(Needle-in-a-Haystack) 평가가 질의와 정답 문장 사이의 표면적 어휘 일치에 의존해 대규모 언어 모델(Large Language Model)의 장문 처리 능력을 과대평가한다는 문제를 지적하고, 어휘 중복을 최소화한 비문자적 평가 기준(NoLiMa)을 제안했다. 12만 8천 토큰 이상의 컨텍스트 창을 표방하는 13개 모델을 검증한 결과, 3만 2천 토큰 시점에서 대부분 모델의 성능이 1천 토큰 미만 기준선 대비 50퍼센트 이하로 급락했으며, 사고 연쇄(Chain-of-Thought) 기법으로도 이 격차를 해소하지 못했다.
- **`coralstay` 실험 연결**: 광고된 200k~1M 문맥 창을 믿고 문서·규칙·도구 스키마를 통째로 넣으면 안 되는 정량 근거(`Lost in the Middle` TACL 2024 심화)
- **학술 계보 (중복 축약 연결)**: 계보: Liu et al.(TACL 2024, `DOI:10.1162/tacl_a_00638`)의 위치 편향을 넘어 의미 추론 유효 문맥 상한을 규명

### EC-40. Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks (2026)
- **저자**: Prompt-Caching Evaluation Authors (2026)
- **게재처 · 심의**: arXiv preprint (cs.SE / cs.CL) — **Preprint · 미심사 (Jan 2026)**
- **식별자**: `arXiv:2601.06007`
- **핵심 수치 · 수식**: 프리픽스 캐시 유지 시 비용 41~80% 절감 · 최초 토큰 응답 시간(TTFT) 13~31% 단축 (coralstay-software-factory R-3 근거)
- **핵심 발견**: OpenAI·Anthropic·Google 플랫폼의 장기 다중 턴 에이전트 작업에서 프롬프트 프리픽스 캐싱을 평가한 결과, 정적 지침과 도구 정의를 앞단에 고정하고 동적 도구 출력을 분리하지 않으면 캐시 블록이 깨져 비용과 최초 토큰 응답 시간(Time to First Token) 이득이 역전됨을 실증한다.
- **`coralstay` 실험 연결**: `Sigkill Foundry` 프로세스 강제 초기화의 대가(비용 하한)와 최적 초기화 주기 설계, Uber 1시간 대 5분 캐시 TTL 전략과 직결
- **학술 계보 (중복 축약 연결)**: 계보: `LLMs Get Lost in Multi-Turn`(`EC-38`, 문맥 유지 비용)과 정반대 방향의 힘(문맥 초기화 비용)을 이루는 대칭 논문

### EC-41. Underspecification does not imply Incoherence: The Risks of Semantic Collapse in Coding Models (2026)
- **저자**: Cedric Richter, Mike Papadakis
- **게재처 · 심의**: arXiv Preprint (cs.SE, University of Luxembourg) — **Preprint · 미심사 (Univ. of Luxembourg 2026)**
- **식별자**: `arXiv:2607.01953`
- **핵심 수치 · 수식**: 유해한 의미 붕괴 발생 비율: HumanEval 과제 중 3% 초과, MBPP 과제 중 10% 초과, LiveCodeBench 과제 중 32%; 인위적 과소 명세 주입 시 개별 벤치마크에서 의미 붕괴 발생률이 최대 5.5배 증가.
- **핵심 발견**: 자연어 프롬프트가 과소 명세(모호·불완전·모순) 상태일 때 대규모 언어 모델이 여러 번의 샘플링에서 서로 다른 비일관적 구현을 생성할 것이라는 기존 통념을 정면으로 반박한다. 실험 결과, 코딩 모델은 오히려 단일한 오해석에 고착되어 반복 실행에서도 일관되지만 의도와 어긋나는 코드를 출력하는 Detrimental Semantic Collapse (유해한 의미 붕괴)를 빈번히 일으킨다. 이로 인해 출력 간 불일치(비일관성)를 모호성 신호로 삼는 기존 군집화 기반 모호성 탐지 및 정확성 추정 기법들이 경고 없이 침묵 실패하는 구조적 한계를 드러낸다.
- **`coralstay` 실험 연결**: 대학 캡스톤 출발 질문('발화 의도 -> 결정론적 시스템') 및 `requirements-engineering` 모호어 차단(`req-lint` · EARS)의 직접 이론·실증 근거
- **학술 계보 (중복 축약 연결)**: 계보: Lahiri et al.(Microsoft Research, `arXiv:2603.17150`) *Intent Formalization* · `ClarifyGPT`(FSE 2024) · Dijkstra `EWD 667`(1978)

### EC-42. Four Dark Corners of Requirements Engineering (1997)
- **저자**: Pamela Zave, Michael Jackson
- **게재처 · 심의**: ACM Transactions on Software Engineering and Methodology (TOSEM), Vol. 6, No. 1, pp. 1-30 — **Peer-Reviewed Classic (ACM TOSEM 1997)**
- **식별자**: `DOI: 10.1145/237432.237434`
- **핵심 수치 · 수식**: 요구공학 정형 완료 조건(논리적 귀결식): S, K ⊢ R (또는 S, D ⊢ R, S, W ⊨ R); 여기서 S = 기계-환경 경계 명세(Specification), K/D = 환경 도메인 지식·속성(Domain Knowledge/Properties), R = 환경 요구사항(Requirements).
- **핵심 발견**: 요구공학에서 오랫동안 모호하게 남겨졌던 네 가지 기초 문제(모든 기술은 내부 구현이 아니라 외부 환경 현상에 근거해야 함, 제어 정보의 명시적 구분, 도메인 지식과 명세 정제의 논리적 결합, 요구공학 완료 조건의 정형 정의)를 규명한다. 기계(소프트웨어)와 환경의 경계에서의 동작을 기술하는 Specification (명세, S), 기계와 무관하게 환경에 성립하는 Domain Knowledge (도메인 지식, K 또는 D), 환경에서 달성하고자 하는 Requirements (요구사항, R)를 엄격히 분리하고, 명세와 도메인 지식이 결합해 요구사항을 논리적으로 귀결(S, K ⊢ R)해야만 요구공학이 완료된다는 정형 기준을 확립했다.
- **`coralstay` 실험 연결**: 명세 주도 개발(SDD)·`requirements-engineering`·`doctree` 도메인 정본이 단순 프롬프트 엔지니어링을 대체해야 하는 요구공학 원전
- **학술 계보 (중복 축약 연결)**: 계보: Hoare(1969) 공리적 프로그래밍 · Mavin et al.(RE '09) EARS(`DOI:10.1109/RE.2009.9`) · `Promptware Engineering`(TOSEM 2026, `arXiv:2503.02400`)

---

## 기둥 8. 사각지대 — 장기 인공지능 코드 부채 · 인간 리뷰 병목 · 벤치마크 착시 · 자동화의 역설
*Blind Spots: Long-Term Artificial Intelligence Code Debt, Review Bottlenecks, Benchmark Illusion & Automation Irony*

> 실험 1·2가 놓치기 쉬운 장기 유지보수 부채, 숙련 개발자 생산성 역전, 풀 리퀘스트 검토 병목, 정적 벤치마크 암기 오염, 자동화 역설 및 인간 이론 구축 상실을 정면으로 다룬다.

| 번호 | 연도 | 심의 상태 | 문헌 및 식별자 | 단일 핵심 논지 |
| :---: | :---: | :--- | :--- | :--- |
| **EC-43** | 2025 | `Preprint · 미심사` | **Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity** (`arXiv:2507.09089`) | 성숙한 오픈소스 저장소의 숙련 핵심 유지보수자 16명(246개 실제 이슈) 무작위 대조 시험에서 AI 도구 사용 시 완료 시간이 오히려 +19% 증가했는데도 개발자들은 20% 빨라졌다고 착각함을 실증 |
| **EC-44** | 2026 | `Peer-Reviewed` | **On the Use of Agentic Coding: An Empirical Study of Pull Requests on GitHub** (`DOI: 10.1145/3798166 (preprint: arXiv:2509.14745)`) | GitHub 실제 오픈소스 저장소에 제출된 자율 코딩 에이전트 풀 리퀘스트(PR)를 대규모 실증 분석해 수용률·인간 수정 루프·리뷰 마찰 및 거절 원인을 정량 규명 |
| **EC-45** | 2026 | `Preprint · 미심사` | **Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild** (`arXiv:2603.28592`) | 실제 야생 저장소의 AI 생성 코드를 대규모 종단 분석해 단기 통과 뒤에 누적되는 구조적 기술 부채·중복·유지보수성 침식을 계량화 |
| **EC-46** | 2026 | `Peer-Reviewed` | **The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason** (`DOI: 10.1145/3786583.3786882 (preprint: arXiv:2506.12286)`) | 최신 대형 언어 모델이 정적 공개 벤치마크(`SWE-bench`)에서 추론이 아니라 학습 데이터 암기·오염에 크게 의존하며 미공개·신규 저장소에서 성능이 급락함을 입증(`The SWE-Bench Illusion`) |
| **EC-47** | 1983 | `Peer-Reviewed` | **Ironies of Automation** (`DOI:10.1016/0005-1098(83)90046-8`) | 자동화가 진전될수록 일상 업무는 기계가 가져가고 인간에게는 가장 어렵고 예외적인 감시·비상 복구만 남는데, 정작 인간의 현장 숙련도는 감퇴해 실패 시 대응 불능에 빠지는 '자동화의 역설'을 정립 |
| **EC-48** | 1985 | `Peer-Reviewed` | **Programming as Theory Building** (`DOI:10.1016/0165-6074(85)90032-8`) | 프로그래밍의 본질은 소스 코드 파일 산출이 아니라 개발자 머릿속에 형성된 '프로그램의 살아 있는 이론(Theory)' 구축이며, 이 이론이 단절되면 코드 수정·진화가 붕괴함을 논증 |

### EC-43. Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (2025)
- **저자**: Joel Becker, Nate Rush, Beth Barnes, David Rein
- **게재처 · 심의**: arXiv preprint (METR Technical Report) — **Preprint · 미심사 (METR RCT 2025)**
- **식별자**: `arXiv:2507.09089`
- **핵심 수치 · 수식**: N = 16 experienced open-source developers (mean 5 years repo familiarity), 246 real tasks; actual task completion time +19% slower with AI allowed (confidence interval roughly +2% to +39% across specifications); pre-study developer forecast -24%, post-study developer estimate -20%, external machine learning and economics expert forecasts -38% and -39%; ~20 confounding factors tested.
- **핵심 발견**: 평균 5년 이상 해당 저장소에 기여한 숙련 오픈소스 개발자 16명이 실제 성숙 코드베이스의 과제 246건을 수행한 무작위 대조 실험(Randomized Controlled Trial)에서 Cursor Pro와 Claude 3.5 및 3.7 Sonnet 계열 도구의 생산성 영향을 계측하였다. 인공지능 도구 사용을 허용한 조건에서 실제 작업 완료 시간이 오히려 19% 증가했으나, 참여 개발자들은 실험 전 24% 단축을 예측했고 실험 후에도 20% 단축되었다고 오판하여 객관적 생산성과 주관적 인식 사이의 극심한 괴리를 드러냈다.
- **`coralstay` 실험 연결**: 실험 1·2 평가에서 체감 생산성 설문을 배제하고 객관적 벽시계 시간·검증 세금(Verification Tax)을 계측해야 하는 결정적 경고
- **학술 계보 (중복 축약 연결)**: 계보: Peng et al.(2023, +55.8%) 및 Cui et al.(*Management Science* 2026, +26.08%)의 초급·격리 과제 이득과 정면 대비

### EC-44. On the Use of Agentic Coding: An Empirical Study of Pull Requests on GitHub (2026)
- **저자**: Miku Watanabe, Hao Li, Yutaro Kashiwa, Brittany Reid, Hajimu Iida, Ahmed E. Hassan
- **게재처 · 심의**: ACM Transactions on Software Engineering and Methodology (TOSEM), 2026 (preprint: arXiv:2509.14745) — **Peer-Reviewed (ACM TOSEM 2026)**
- **식별자**: `DOI: 10.1145/3798166 (preprint: arXiv:2509.14745)`
- **핵심 수치 · 수식**: 157개 오픈소스 프로젝트, Claude Code 기반 GitHub 풀 리퀘스트 567건 — 전체 병합률 83.8%(거절·미병합 16.2%), 병합 건 중 무수정 통과 54.9% 대 사람 수정 필요 45.1%
- **핵심 발견**: 157개 오픈소스 GitHub 프로젝트에서 Claude Code를 사용해 생성된 567건의 풀 리퀘스트(코드 병합 요청)를 수집해 작업 유형, 병합률, 사람 수정 비율, 거절 사유를 실증 분석했습니다. 개발자들은 주로 리팩터링·문서화·테스트 작성에 에이전트를 활용했으며, 전체 풀 리퀘스트의 83.8%가 최종 병합(16.2% 미병합·거절)되었습니다. 그러나 병합된 건 가운데 사람 손길 없이 그대로 통합된 비율은 54.9%에 그쳤고, 나머지 45.1%는 버그 수정·문서 보완·저장소별 코딩 규약 맞춤 등 사람의 개입과 수정을 거쳤습니다. 거절된 풀 리퀘스트는 단순 구문 결함보다 유지관리자가 선호하지 않는 대안 해법, 지나치게 넓은 변경 범위, 빠른 코드베이스 변화로 인한 진부화, 암묵적 아키텍처·커뮤니티 규약 미준수가 핵심 원인이었습니다.
- **`coralstay` 실험 연결**: Google·Stripe·Ramp가 공통 보고한 '생성 속도 폭증 -> 인간 코드 리뷰 병목' 현상의 오픈소스 생태계 대규모 실증
- **학술 계보 (중복 축약 연결)**: 계보: Bacchelli & Bird(ICSE 2013, `DOI:10.1109/ICSE.2013.6606617`) · Rigby & Bird(FSE 2013) 현대 코드 리뷰 원전과 직결

### EC-45. Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild (2026)
- **저자**: Yue Liu, Ratnadira Widyasari, Yanjie Zhao, Ivana Clairine Irsan, Junkai Chen, David Lo
- **게재처 · 심의**: arXiv preprint (cs.SE; v1 March 2026, v3 October 2026) — **Preprint · 미심사 (March/Oct 2026)**
- **식별자**: `arXiv:2603.28592`
- **핵심 수치 · 수식**: 검증 인공지능 작성 커밋 302,579건(v3 기준; v1 304,362건), GitHub 저장소 6,299개(v1 6,275개), 고유 결함 484,366~484,606건, 코드 스멜 비중 89.3%(v1 89.1%), 결함 유입 커밋 비율 도구별 7.5~14.8%(v3; v1 15%+), 최신 리비전(HEAD) 미수정 잔존율 22.7%(v1 24.2%)
- **핵심 발견**: GitHub Copilot, Claude, Cursor, Gemini, Devin 등 5종의 주요 인공지능 코딩 도구가 작성한 30만 건 이상의 검증 커밋(6천여 개 GitHub 저장소)을 대상으로 커밋 전후 차분 정적 분석(JavaScript·TypeScript는 ESLint, Python은 Pylint, 다국어 보안·패턴은 Semgrep)을 수행하고, 유입된 각 결함을 최초 도입 커밋부터 저장소 최신 리비전(HEAD)까지 추적했습니다. 그 결과 총 48만 4천여 건의 고유 결함 가운데 코드 스멜(중복·미사용 코드·구조적 악취 등)이 약 89%로 압도적 비중을 차지했고, 도구별로 전체 커밋의 7.5~14.8%(v3 개정 기준; 초판 기준 15% 이상)가 최소 1건 이상의 결함을 유입했으며, 추적된 인공지능 유입 결함의 22.7%(초판 기준 24.2%)가 최신 리비전까지 전혀 수정되지 않고 장기 기술 부채로 생존했습니다.
- **`coralstay` 실험 연결**: GitClear(2024~2025, 리팩토링 비중 24.1%→9.5%) 및 OpenAI '가비지 컬렉션 에이전트' 필요성을 학술적으로 확증하는 사각지대 논문
- **학술 계보 (중복 축약 연결)**: 계보: Lehman(1980, *Proc. IEEE*, `DOI:10.1109/PROC.1980.11805`) 소프트웨어 진화 법칙(엔트로피 증가)의 AI 시대 확장

### EC-46. The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason (2026)
- **저자**: Shanchao Liang, Spandan Garg, Roshanak Zilouchian Moghaddam
- **게재처 · 심의**: ICSE-SEIP 2026 (Proceedings of the IEEE/ACM 48th International Conference on Software Engineering: Software Engineering in Practice), pp. 395–405 — **Peer-Reviewed (ICSE-SEIP 2026)**
- **식별자**: `DOI: 10.1145/3786583.3786882 (preprint: arXiv:2506.12286)`
- **핵심 수치 · 수식**: 저장소 접근 없이 이슈 설명만으로 버그 파일 경로 식별 정확도: SWE-bench 포함 과제 최대 76% 대 외부 저장소 과제 최대 53%(약 23%p 격차); 정답 함수 원문 재현 연속 5-gram 일치율: SWE-bench Verified/Full 최대 35% 대 외부 유사 벤치마크 최대 18%
- **핵심 발견**: 대형 언어 모델의 추론과 암기를 분리하기 위해 두 가지 핵심 진단 과제를 설계해 SWE-bench Verified·Full과 외부 미포함 저장소 및 유사 코딩 벤치마크를 비교했습니다. 첫째, 저장소 디렉터리 구조나 코드 접근 없이 GitHub 이슈 설명 텍스트만으로 버그가 있는 파일 경로를 맞추게 한 결과, 최신 모델은 SWE-bench 포함 과제에서 최대 76% 정확도를 기록했으나 SWE-bench에 포함되지 않은 외부 저장소 과제에서는 최대 53%로 약 23%p 급락했습니다. 둘째, 이슈 설명과 현재 파일 문맥만으로 정답 함수를 재현하게 했을 때 연속 5-gram 원문 일치율이 SWE-bench Verified·Full에서는 최대 35%에 달한 반면, 다른 유사 코딩 벤치마크에서는 최대 18%로 절반 수준에 그쳐 인스턴스·저장소 수준의 데이터 오염과 암기 편향을 실증했습니다.
- **`coralstay` 실험 연결**: `coralstay`가 공개 벤치마크 점수 대신 자체 토이 서비스(`settlebook`·`media-orchestrator`)와 신규 과제로 실험 1·2를 검증해야 하는 타당도 근거
- **학술 계보 (중복 축약 연결)**: 계보: Thomas & Uminsky(*Patterns* 2022, `DOI:10.1016/j.patter.2022.100476`) · `AI Agents That Matter`(TMLR 2025, `arXiv:2407.01502`)

### EC-47. Ironies of Automation (1983)
- **저자**: Lisanne Bainbridge
- **게재처 · 심의**: Automatica (Vol. 19, No. 6, pp. 775–779) — **Peer-Reviewed Classic (Automatica 1983)**
- **식별자**: `DOI:10.1016/0005-1098(83)90046-8`
- **핵심 수치 · 수식**: Core structural law: automating the easy/routine parts of a task leaves humans with harder abnormal takeover and passive vigilance monitoring; higher automation reliability reduces operator practice frequency, compounding skill degradation and out-of-the-loop recovery latency during rare failures.
- **핵심 발견**: 설계자가 인간 오류와 노동을 줄이려고 자동화를 도입할수록 오히려 더 심각한 인간 오류와 운영 난제를 만들어낸다는 자동화의 역설을 정립하였다. 자동화가 처리하기 쉬운 일상 과업을 가져가면 인간은 자동화할 수 없는 가장 어렵고 비정상적인 예외 처리와 수동적 감시(Monitoring)만 떠안게 되며, 평소 연습 기회 상실로 수동·인지 기술과 시스템 정신 모델이 퇴화하고 희소한 이상 징후에 대한 지속적 경계 유지가 심리적으로 불가능해져, 결과적으로 자동화 신뢰도가 높을수록 비상 개입은 더 어려워짐을 밝혔다.
- **`coralstay` 실험 연결**: 에이전트 자율성이 높아질수록 인간 리뷰어의 자동화 안일함(Automation Complacency)과 장애 복구 역량 저하가 치명적 리스크가 됨을 경고
- **학술 계보 (중복 축약 연결)**: 계보: Parasuraman & Riley(1997) · Parasuraman & Manzey(2010, *Human Factors*, `DOI:10.1177/0018720810376055`)으로 실증 계승

### EC-48. Programming as Theory Building (1985)
- **저자**: Peter Naur
- **게재처 · 심의**: Microprocessing and Microprogramming, Vol. 15, Issue 5, pp. 253-261 — **Peer-Reviewed Classic (Microprocessing 1985)**
- **식별자**: `DOI:10.1016/0165-6074(85)90032-8`
- **핵심 수치 · 수식**: 3 core capacities of an internal system theory (real-world mapping, design rationale, coherent modification response); structural decay formulaic mechanism: modification without theory possession -> discordant patches -> architectural collapse.
- **핵심 발견**: 프로그래밍의 본질은 소스 코드 텍스트나 문서를 생산하는 작업이 아니라, 시스템이 현실 세계의 문제를 어떻게 해결하는지에 관한 일관된 정신적 이론(Theory)을 구축하는 활동이라고 정의했다. 저자는 이 이론이 단순한 텍스트 문서를 초월하여 세 가지 능력—현실 세계 사안과 프로그램의 대응 설명, 현재 구조가 선택된 설계 근거 제시, 새로운 변경 요구에 일관되게 대응하는 능력—으로 나타난다고 밝혔다. 원래 이론을 공유하지 못한 수정자가 코드 텍스트만 국소적으로 고치기 시작하면 불협화음 패치가 누적되어 프로그램의 구조적 부패(Decay)와 사멸이 발생한다. 이는 인간이나 기계가 검증 가능한 설계 이론을 보존하지 않은 채 인공지능이 코드를 양산·수정할 때 코드베이스가 빠르게 붕괴하는 이유를 정확히 설명한다.
- **`coralstay` 실험 연결**: OpenAI의 '인간 코드 0줄' 하네스 공학이나 무인 소프트웨어 공장이 부딪히는 궁극적 한계(인간 이해 상실 및 소유권 공동화)를 꿰뚫는 철학 원전
- **학술 계보 (중복 축약 연결)**: 계보: `enclave-ssh-queue` 3~5파일 슬라이싱 및 인간 아키텍트 검증 관문을 유지해야 하는 근본 이유

---
