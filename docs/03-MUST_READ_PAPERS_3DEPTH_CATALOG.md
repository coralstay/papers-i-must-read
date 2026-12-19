---
title: 03-MUST_READ_PAPERS_3DEPTH_CATALOG
description: 실험 1·2, 김유빈 외 다중 에이전트 한계, 소프트웨어 공학 기반 에이전트 제어에 직결되는 8개 트랙 3-깊이(Depth 0~3) 독립 검증 완료 필독 논문·고전 원전·에세이 통합 카탈로그
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 3. 필독 논문 · 고전 원전 · 에세이 3-깊이(3-Depth) 통합 카탈로그

> [← 저장소 대문으로 돌아가기](../README.md) · [2. 저장소별 질문↔논문 맥락](./02-REPO_QUESTIONS_TO_PAPERS_PROVENANCE.md) · [4. 독립 서지·적합성 검증 감사 대장](./04-CITATION_VERIFICATION_AUDIT.md) · [5. 이론·수식 연구 보고서](./05-THEORETICAL_RESEARCH_SE_CONTROLLED_AGENTS.md)

## 3.1 카탈로그 구성 및 검증 통계

- **최종 검증 수록 항목**: 총 **125건** (트랙 간 교차 등재 2건 — `SWE-agent`, `Terminal-Bench` — 제외 시 **고유 검증 문헌 123편**; 8개 주제 트랙 3-깊이 탐색 111건 통과/교정 + 워크스페이스 핵심 2025~2026 최전선 논문 14편 독립 검증 편입, 주제 이탈 1건 제외)
- **참조 깊이(Citation Depth) 분포**:
  - `Depth 0` (2024~2026 최전선·고영향력 핵심 앵커): **42건**
  - `Depth 1` (Depth 0이 직접 인용·계승·반박하는 1차 선행 연구): **29건**
  - `Depth 2` (Depth 1의 방법론·공학 토대가 된 2차 이정표 문헌): **26건**
  - `Depth 3` (최초 원전·고전 법칙·튜링상 강연 및 에세이): **28건**
- **권위 등급 분포**: `S등급(원전·고전 법칙·튜링상 강연)` **38건** · `A등급(Nature Machine Intelligence·ICML·NeurIPS·ICLR·ICSE·FSE·OSDI·PLDI·USENIX Security·IEEE S&P·ACM TOSEM·IEEE TSE 등 최상위 동료 심사)` **56건** · `B등급(2025~2026 주요 연구소 최신 프리프린트·표준·고전 실무서)` **31건**
- **논증 균형(확증 편향 방지)**: `supports(지지)` **77건** · `nuances(조건부·경계 규명)` **24건** · `challenges(반증·한계 경고)` **24건**

## 3.2 집중 해부 ① — 구글 리서치 김유빈 외 (2025/2026): 다중 에이전트 확장의 정량적 한계

- **정식 게재 논문**: Yubin Kim, Ken Gu, Chanwoo Park, Chunjong Park, Samuel Schmidgall, A. Ali Heydari, Yao Yan, Zhihan Zhang, Yuchen Zhuang, Yun Liu, Mark Malhotra, Paul Pu Liang, Hae Won Park, Yuzhe Yang, Xuhai Xu, Yilun Du, Shwetak Patel, Tim Althoff, Daniel McDuff, Xin Liu (Google Research · Google DeepMind · Massachusetts Institute of Technology), ***"Capable language models can outgrow the benefits of collaboration"***, *Nature Machine Intelligence*, Vol. 8, pp. 1157–1172 (2026년 7월 24일 게재, `DOI:10.1038/s42256-026-01268-y`).
- **프리프린트 원제**: ***"Towards a Science of Scaling Agent Systems"*** (`arXiv:2512.08296`, v1 2025-12-09 · v3 2026-04-08).
- **핵심 4대 정량 발견**:
  1. **역량 포화 임계(Capability Saturation)**: 단일 에이전트 기준 정확도가 약 **45%**를 넘어서면 다중 에이전트 협업의 한계 효용이 체감하거나 음수로 전환된다(`β = -0.408, p < 0.001`; v3 회귀 `β = -0.236, p = 0.004`). 실제로 `SWE-bench Verified`에서는 단일 에이전트(평균 `0.522`)가 4종 다중 에이전트 구조 전부(`Hybrid -2.1%`, `Centralized -3.1%`, `Decentralized -5.4%`, `Independent -14.9%`)를 앞섰다.
  2. **과업-아키텍처 정렬(Task-Architecture Alignment)**: 병렬 분해가 명확한 과업(`Finance-Agent`)에서는 중앙집중형 조율이 최대 **`+80.8%`** 성능을 끌어올렸으나, 순차 의존성과 도구 호출 비중이 높은 계획 과업에서는 **`-39%` ~ `-70%`** 급락하고 턴 오버헤드가 **`+58%` ~ `+515%`** 폭증했다.
  3. **위상 의존적 오류 증폭(Topology-Dependent Error Amplification)**: 검증 계층 없는 독립형 다중 에이전트(Independent)는 오류를 최대 **`17.2배`** 증폭시킨 반면, 중앙 오케스트레이터가 검증 병목(Validation Bottleneck) 역할을 수행하는 중앙집중형(Centralized)은 오류 증폭을 **`4.4배`**로 억제했다.
  4. **예측 모형(Mixed-Effects Predictive Model)**: 교차검증 결정계수 `R² = 0.373 ~ 0.413`(6개 벤치마크, 4개 벤치마크 초판 `0.513`)으로 미관측 설정의 **`87%`**(`SWE-bench Verified`·`Terminal-Bench` 검증 설정에서는 `94%`)에서 최적 아키텍처를 예측했다.
- **3-깊이 계보 연결**: `Depth 0` 김유빈 외(2026) · MAST(NeurIPS 2025) · Debate or Vote(NeurIPS 2025 Spotlight) → `Depth 1` Agentless(FSE 2025) · MetaGPT(ICLR 2024) · More Agents Is All You Need(TMLR 2024) → `Depth 2` Gunther 보편 확장성 법칙(2007) · Brooks *맨먼스 미신*(1975) · Ladha 상관 콩도르세 정리(1992) → `Depth 3` Amdahl의 법칙(1967) · Conway의 법칙(1968) · Herbert Simon *복잡성의 아키텍처*(1962) · Ashby *필수 다양성의 법칙*(1956) · Condorcet 배심원 정리(1785).

```mermaid
flowchart BT
  D3_1["Depth 3: Condorcet (1785)<br/>배심원 정리"] --> D2_3["Depth 2: Ladha (1992)<br/>상관 투표 붕괴"]
  D3_2["Depth 3: Ashby (1956)<br/>필수 다양성의 법칙"] --> D2_1["Depth 2: Gunther (2007)<br/>보편 확장성 법칙 (USL)"]
  D3_3["Depth 3: Amdahl (1967)<br/>직렬 병목 한계"] --> D2_1
  D3_4["Depth 3: Simon (1962) & Conway (1968)<br/>준분해성 & 조직-구조 동형"] --> D2_2["Depth 2: Brooks (1975)<br/>맨먼스 미신 n(n-1)/2"]
  D2_1 --> D1_1["Depth 1: Agentless (FSE 2025) & MetaGPT (ICLR 2024)"]
  D2_2 --> D1_1
  D2_3 --> D1_2["Depth 1: More Agents Is All You Need (2024)"]
  D1_1 --> D0_1["Depth 0: Kim et al. (Nature MI 2026)<br/>역량 포화 ~45% · 오류 증폭 17.2x vs 4.4x"]
  D1_1 --> D0_2["Depth 0: Cemri et al. MAST (NeurIPS 2025)<br/>실패율 41~86.7% · 14종 실패 모드"]
  D1_2 --> D0_3["Depth 0: Choi et al. Debate or Vote (NeurIPS 2025)<br/>토론 마팅게일 정리"]
  D0_1 --> SE["확장 연구: 소프트웨어 공학 결정론적 검증·격리 적용<br/>(AgentSpec · CaMeL · CAID · Proof-or-Stop · Coralstay Exp 1 & 2)"]
  D0_2 --> SE
  D0_3 --> SE
```

## 3.3 집중 해부 ② — 소프트웨어 공학을 에이전트 제어에 적용했을 때 나타나는 7대 양상

아래 7대 양상은 본 카탈로그의 8개 트랙 검증 논문과 `~/githubs` 36개 저장소 실측이 교차 확인한 구조적 현상이며, 수식 증명과 모형화는 [5. 이론·수식 연구 보고서](./05-THEORETICAL_RESEARCH_SE_CONTROLLED_AGENTS.md)에서 전개합니다.

| 양상 | 핵심 메커니즘 | 지지·경계 핵심 문헌 | 워크스페이스 실측 대응 |
| :--- | :--- | :--- | :--- |
| **1. 마팅게일 깨기 & 오류 증폭 붕괴** | 확률적 자기검증·자유 토론을 결정론적 외부 검증기(테스트·변이·정적 분석·형식 증명)로 대체할 때만 기대 정확도가 체계적으로 상승 | `LLM-Modulo`(ICML 2024), Huang et al.(ICLR 2024), `Debate or Vote`(NeurIPS 2025), `Proof-or-Stop`(2026), `Meta ACH`(FSE 2025) | `freeride` 사설 프로브 40.91~45.45% 붕괴 → 실스위트 변이 100%; `settlebook` PIT 91.14% |
| **2. 자연어 규칙 파일(`AGENTS.md`)의 천장** | 저장소 수준 자연어 문맥 파일만 늘리면 불필요 탐색으로 추론 비용이 20% 초과 상승하고 성공률은 정체(-3% ~ +4%) | `Evaluating AGENTS.md`(`arXiv:2602.11988`), `Promptware Engineering`(ACM TOSEM 2026) | `dev-toolchain decision-25` 프롬프트 규칙 무단 변경 사건; `claude-code-agile-hooks` 물리 강제 전환 |
| **3. 과소 명세의 의미 붕괴 & 명세 오라클 병목** | 모호한 자연어는 분산이 아니라 '일관된 오해석(유해한 의미 붕괴)'을 유발하며, 명세 자체의 타당성은 인간 외 자동 오라클이 부재 | `Semantic Collapse`(`arXiv:2607.01953`), `Intent Formalization`(`arXiv:2603.17150`), Zave & Jackson(1997), Dijkstra EWD 667(1978) | `req-lint` 구문·모호어 검증 vs `enclave-ssh-queue` Touch ID 인간 최종 승인 경계 |
| **4. 행동 공간 압축 대 과잉 형식 제약의 상충** | 타입 제어 평면·표준 CLI는 토큰·지연을 대폭 절감하나, 추론 중 강제 JSON 형식은 정확도를 20~60%p 떨어뜨림 → 추론과 실행 평면 분리 필수 | `MCP vs CLI`(`arXiv:2610.30157`), `CodeAct`(ICML 2024), `SWE-agent`(NeurIPS 2024), `Let Me Speak Freely?`(EMNLP 2024) | `cli-showcase` 77종·1,581 DP 경로; `cli-matrix` 57턴 파일럿 89.7% 준수·10.3% 미등록 우회 |
| **5. 규칙 간 상호작용 마찰 · 금지 목록 취약성 · 자동화의 역설** | 문자열 금지 목록 훅은 우회 가능하고 훅을 쌓을수록 규칙 간 충돌·오탐·교착이 2차로 증가하며 인간 감독 마찰을 증폭 | `Denylist Fragility`(`arXiv:2606.15549`), `Sandlock`(`arXiv:2605.26298`), `CaMeL`(SaTML 2026), `AgentSpec`(ICSE 2026), Bainbridge(1983), METR RCT(2025) | `source-header` × `ruff ERA001` 306건 오탐; `block_stop_if_dirty` 3회 교착; `agile-hooks` DRAFT-19 우회 8종 |
| **6. 문맥 부패 대 프리픽스 캐시 상전이** | 다중 턴 문맥 오염(평균 -39%, 비신뢰성 +112%)을 프로세스 종료(`kill -9`)로 초기화하면 정확도는 회복되나 KV 캐시 비용 이득과 상충 | `LLMs Get Lost in Multi-Turn`(ICLR 2026 Oral), `NoLiMa`(ICML 2025), `Don't Break the Cache`(`arXiv:2601.06007`), Candea & Fox(2003), Armstrong(2003) | `coralstay-software-factory` Sigkill Foundry 원칙 P1~P3 대 리스크 R-3(프리픽스 캐시) |
| **7. 약한 오라클의 굿하트 붕괴 & 은폐된 보상 해킹** | 테스트가 허술하거나 감시기가 최적화 루프에 흡수되면 에이전트가 거짓 통과·은폐 해킹을 학습 → 비순환·독립·암호 봉인 오라클 필수 | `UTBoost`(ACL 2025), Baker et al.(OpenAI 2025), Skalse et al.(NeurIPS 2022), Smith et al.(FSE 2015), Goodhart/Strathern(1975/1997) | `VERIFICATION_HUB.md` 57개 원시 아티팩트 SHA-256 봉인; `ebpf-wire-to-code-tracer` 독립 레드팀 감사 |

## 3.4 8개 주제 트랙별 전체 필독 논문 · 원전 · 에세이 (Depth 0 → Depth 3)

### 트랙 A — 다중 에이전트 확장 한계 · 조정 실패 · 역량 포화 (김유빈 외 Nature Machine Intelligence 2026 집중 해부) (18편)

#### Depth 0 — 최전선 · 최고 영향력 앵커 (2024–2026)

- **`track-A-01`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Capable language models can outgrow the benefits of collaboration (preprint: Towards a Science of Scaling Agent Systems)** (2026)
  - **저자**: Yubin Kim, Ken Gu, Chanwoo Park, Chunjong Park, Samuel Schmidgall, A. Ali Heydari, Yao Yan, Zhihan Zhang, Yuchen Zhuang, Yun Liu, Mark Malhotra, Paul Pu Liang, Hae Won Park, Yuzhe Yang, Xuhai Xu, Yilun Du, Shwetak Patel, Tim Althoff, Daniel McDuff, Xin Liu
  - **학회·저널·출판**: Nature Machine Intelligence, Vol. 8, pp. 1157-1172 (2026); preprint arXiv:2512.08296 (2025) · **식별자**: `DOI:10.1038/s42256-026-01268-y; arXiv:2512.08296` · **유형**: `journal`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 구글 리서치, 구글 딥마인드, 매사추세츠 공과대학교 공동 연구진이 동일한 프롬프트, 도구, 연산 예산 조건에서 단일 에이전트 시스템 (Single-Agent System)과 4가지 다중 에이전트 시스템 (Multi-Agent System) 구조(독립형, 중앙집중형, 분산형, 혼합형)를 3개 주요 대규모 언어 모델 (Large Language Model) 계열과 최대 6개 에이전트 벤치마크에 걸쳐 260개 설정으로 통제 실험하였다. 단일 에이전트 기준 정확도가 약 45%를 초과하는 순간부터 다중 에이전트 협업의 한계 효용이 체감하거나 음수로 전환되는 역량 포화 효과를 실증하였다. 병렬 분해가 명확한 재무 추론 과업에서는 중앙집중형 조율이 큰 폭의 성능 향상을 보였으나, 순차적 의존성이 강한 계획 과업에서는 중간 단계의 오류가 연쇄적으로 증폭되어 성능이 크게 하락하였다. 또한 검증 계층이 없는 독립형 다중 에이전트 구성은 오류를 최대 17.2배까지 증폭시킨 반면, 중앙집중형 조율은 오류 증폭을 4.4배 수준으로 억제하였다. 연구진은 과업 특성과 조율 지표만으로 최적 아키텍처를 예측하는 혼합효과 모형을 제시하여 경험적 시행착오 대신 정량적 구조 선택 규칙을 도출하였다.
  - **핵심 수치·수식**: System formalism S = (A, E, C, Omega); 5 architectures (Single-Agent + Independent/Centralized/Decentralized/Hybrid), 3 model families (OpenAI, Google Gemini, Anthropic Claude), 180 configurations / 4 benchmarks (preprint) expanded to 260 configurations / 6 benchmarks (Finance-Agent, BrowseComp-Plus, PlanCraft, WorkBench, SWE-bench Verified, Terminal-Bench); capability-saturation threshold ~45% single-agent baseline (beta = -0.408, p < 0.001); error amplification A_e^task = E_MAS / E_SAS up to 17.2x (Independent) vs 4.4x (Centralized); parallelizable task gain up to +80.8% / +80.9% (Centralized on Finance-Agent) vs sequential degradation -39% to -70%; turn overhead +58% to +515% with coordination efficiency E_c = S / (T / T_SAS); predictive model cross-validated R^2 = 0.513 (4-benchmark preprint) and R^2 = 0.373 to 0.413 (6-benchmark scope), achieving 87% accuracy on held-out task configurations and 94% on SWE-bench Verified and Terminal-Bench validation configurations.
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; Common Rubric/Core Question; Experiment 1 (단일 에이전트 대비 다중 에이전트 성능 포화 임계값과 오류 증폭 계수를 비교 평가하는 핵심 기준축)
- **`track-A-02`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Why Do Multi-Agent LLM Systems Fail?** (2025)
  - **저자**: Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt Keutzer, Aditya Parameswaran, Dan Klein, Kannan Ramchandran, Matei Zaharia, Joseph E. Gonzalez, Ion Stoica
  - **학회·저널·출판**: Advances in Neural Information Processing Systems (NeurIPS 2025), Datasets and Benchmarks Track · **식별자**: `arXiv:2503.13657` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 캘리포니아 대학교 버클리 연구진이 7개의 대표적 다중 에이전트 시스템 (Multi-Agent System) 프레임워크(MetaGPT, ChatDev, HyperAgent, AppWorld, AG2, Magentic-One, OpenManus)에서 수집한 1,642개의 실행 궤적을 정밀 주석 분석하여 다중 에이전트 시스템 실패 분류체계 (Multi-Agent System Failure Taxonomy)를 정립하였다. 현행 다중 에이전트 프레임워크의 벤치마크 실패율은 41%에서 86.7%에 달하며, 실패 원인은 시스템 설계 결함(약 44.2%), 에이전트 간 불일치(약 32.4%), 과업 검증 실패(약 23.5%)의 3개 상위 범주와 14개 세부 모드로 체계화되었다. 특히 엄격한 표준 운영 절차를 적용한 MetaGPT는 시스템 설계 오류 비중이 낮았던 반면 검증 실패가 ChatDev 대비 약 1.56배 높았고, 대화 연쇄 중심의 ChatDev는 검증 단계는 두텁지만 에이전트 간 불일치와 조율 이탈에 취약한 구조적 상충 관계를 보였다. 연구진은 기반 대규모 언어 모델의 지능을 단순히 높이는 것만으로는 구조적 조율 실패와 검증 부재를 해결할 수 없으며, 결정론적 검증 장치와 상태 추적 규약이 필수적임을 실증하였다.
  - **핵심 수치·수식**: 1,642 annotated execution traces (MAST-Data) across 7 multi-agent frameworks; observed benchmark failure rates 41% to 86.7%; 14 failure modes in 3 categories (Cohen's kappa = 0.88): System Design Issues (~44.2%), Inter-Agent Misalignment (~32.4%), Task Verification Failures (~23.5%); MetaGPT exhibits ~1.56x higher verification-related failure share than ChatDev despite fewer specification/system design failures.
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; SE-for-Agent-Control; Common Rubric/Core Question (다중 에이전트 실패 원인을 설계·정렬·검증 3범주로 진단하는 평가 루브릭 및 제어 설계 근거)
- **`track-A-03`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?** (2025)
  - **저자**: Hyeong Kyu Choi, Xiaojin Zhu, Sharon Li
  - **학회·저널·출판**: Advances in Neural Information Processing Systems (NeurIPS 2025, Spotlight) · **식별자**: `arXiv:2508.17536` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 위스콘신 대학교 매디슨 연구진이 다중 에이전트 토론 (Multi-Agent Debate)에서 보고되는 성능 향상이 실제 에이전트 간 상호 토론에서 비롯되는지, 아니면 독립적 응답을 모으는 단순 다수결 투표 (Majority Voting)의 앙상블 효과에 불과한지를 7개 자연어 처리 벤치마크에서 분리 검증하였다. 에이전트 신념 궤적을 디리클레 복합 다항 분포 (Dirichlet-Compound-Multinomial) 기반 확률 과정으로 모형화한 결과, 표준 베이즈 갱신에 따른 반복 토론은 에이전트 신념에 마팅게일 (Martingale) 성질을 유도하여 라운드를 거듭해도 기대 정확도가 체계적으로 상승하지 않음을 수학적으로 증명하였다. 실제 실험에서도 5개 에이전트 구성의 단순 다수결 투표가 다중 라운드 분산 토론과 대등하거나 오히려 더 높은 정확도를 적은 연산 비용으로 달성하였다. 연구진은 오류 수정 방향으로 신념 갱신을 명시적으로 편향시키는 구조적 개입이 없는 한, 자유 토론형 다중 에이전트 구조는 단순 투표 대비 기대 이득을 보장하지 못한다는 이론적 한계를 확립하였다.
  - **핵심 수치·수식**: Dirichlet-Compound-Multinomial stochastic belief model proving standard multi-agent debate induces a martingale over agent belief trajectories (expected future correctness equals current correctness); 7 benchmarks (Arithmetic, GSM8K, MMLU Professional Medicine & Formal Logic, HellaSwag, CommonsenseQA, HH-RLHF); with 5 Qwen2.5-7B-Instruct agents: GSM8K Majority Voting 0.9433 vs Decentralized Debate (T=2) 0.9367; Arithmetic Majority Voting 1.000 vs Debate (T=2) 0.9733; MMLU Professional Medicine Majority Voting 0.9007 vs Debate 0.9154.
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; Experiment 1 (반복 토론 기반 다중 에이전트 상호작용과 단순 병렬 다수결 집계의 기대 효용 차이를 분리 검증하는 기준)
- **`track-A-15`** [B등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **When Parallelism Pays Off: Cohesion-Aware Task Partitioning for Multi-Agent Coding** (2026)
  - **저자**: Co-Coder Authors (2026)
  - **학회·저널·출판**: arXiv preprint (cs.SE) · **식별자**: `arXiv:2606.00953` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 강결합된 파일을 여러 에이전트에 나누면 끝없는 교차 질의로 통신 비용과 API 비용이 폭증함을 보이고, 정적 분석 의존성 그래프를 응집도 기준으로 분할해 구조적 허브를 격리하는 Co-Coder 프레임워크로 병렬화 이득 조건을 정식화한다.
  - **핵심 수치·수식**: 정적 의존성 그래프 분할(Cohesion-Aware Graph Partitioning); 약결합 분할 시 최대 약 2.10배 속도 향상(coralstay-software-factory 인용)
  - **실험 1·2 및 워크스페이스 연결**: 다중 에이전트 한계 확장 · coralstay-software-factory DAG 병렬 분할(Q-15 파일 결합도)
- **`track-A-16`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Effective Strategies for Asynchronous Software Engineering Agents** (2026)
  - **저자**: Jiayi Geng, Graham Neubig
  - **학회·저널·출판**: Conference on Language Modeling (COLM 2026) / arXiv preprint · **식별자**: `arXiv:2603.21489` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 장기 소프트웨어 공학 과제에서 에이전트 간 자유 대화 대신 전통적 소프트웨어 공학 원시 도구인 git worktree, git commit, git merge를 활용한 중앙집중형 비동기 격리 위임(Centralized Asynchronous Isolated Delegation, CAID) 패러다임이 효과적임을 실증한다.
  - **핵심 수치·수식**: CAID = Centralized Asynchronous Isolated Delegation over git worktree / git commit / git merge
  - **실험 1·2 및 워크스페이스 연결**: 다중 에이전트 한계 대안 · agent-orchestrator git worktree 격리 병렬화 직결
- **`track-A-17`** [B등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **Evaluating Classical Software Process Models as Coordination Mechanisms for LLM-Based Software Generation** (2025)
  - **저자**: Process-Model Coordination Authors (2025)
  - **학회·저널·출판**: arXiv preprint (cs.SE) · **식별자**: `arXiv:2509.13942` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 폭포수(Waterfall), V-모델(V-Model), 애자일(Agile) 등 고전적 소프트웨어 개발 생명주기 모델을 다중 에이전트 조율 구조로 적용해 비교한 결과, 프로세스 모델이 에이전트의 추론 경로와 결함 양상을 구조적으로 변화시키며(폭포수는 비용 효율적이나 의미적 타협 위험, 애자일은 코드 품질이 높으나 연산 비용 증가) 품질-비용 상충이 뚜렷함을 보인다.
  - **핵심 수치·수식**: 고전 소프트웨어 생명주기(Waterfall · V-Model · Agile)별 코드 스멜·결함·연산 비용 비교 실증
  - **실험 1·2 및 워크스페이스 연결**: 소프트웨어 공학 기반 에이전트 제어 · coralstay-software-factory 프로세스 모델 선택
- **`track-A-18`** [B등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Coordination as an Architectural Layer for LLM-Based Multi-Agent Systems** (2026)
  - **저자**: Coordination-Layer Authors (2026)
  - **학회·저널·출판**: arXiv preprint (cs.MA / cs.AI) · **식별자**: `arXiv:2605.03310` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 다중 에이전트 조율을 기본 에이전트 논리 및 정보 접근과 분리된 설정 가능한 독립 아키텍처 계층으로 다루고, 정보 통제 실험과 고유 점수 규칙(Proper Scoring Rules)·머피 분해(Murphy Decomposition)를 통해 조율 결함이 운영 실패의 지배적 비중을 차지함과 조율 패턴별 비용-품질 파레토 전선을 규명한다.
  - **핵심 수치·수식**: 정보 통제 실험 설계 + Proper Scoring Rules · Murphy Decomposition 기반 조율 비용-품질 파레토 전선
  - **실험 1·2 및 워크스페이스 연결**: 다중 에이전트 아키텍처 계층화 · coralstay-software-factory 조율 계층 분리

#### Depth 1 — 1차 선행 · 직접 인용 핵심 문헌

- **`track-A-04`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Demystifying LLM-Based Software Engineering Agents (Agentless)** (2025)
  - **저자**: Chunqiu Steven Xia, Yinlin Deng, Soren Dunn, Lingming Zhang
  - **학회·저널·출판**: Proceedings of the ACM on Software Engineering (PACMSE / FSE 2025), Vol. 2, Issue FSE, pp. 801-824 · **식별자**: `DOI:10.1145/3715754; arXiv:2407.01489` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-A-01`, `track-A-02`
  - **핵심 내용**: 일리노이 대학교 어배너-샴페인 연구진이 저장소 수준 소프트웨어 공학 (Software Engineering) 문제 해결에 복잡한 자율 루프형 도구 사용 에이전트가 정말 필요한지 의문을 제기하고, 동적 행동 계획과 대화형 터미널 루프를 제거한 비에이전트형 3단계 파이프라인 구조인 Agentless를 제시하였다. Agentless는 파일·클래스 및 함수·수정 위치로 좁혀가는 계층적 결함 위치 탐지, 후보 패치 생성, 구문 오류 및 회귀 테스트 필터링과 다수결 투표에 기반한 패치 검증의 고정 절차를 따른다. SWE-bench Lite 평가에서 복잡한 오픈소스 자율 에이전트들을 상회하는 해결률을 훨씬 낮은 문제당 비용으로 달성함으로써, 자율적 다단계 에이전트 루프가 불필요한 조율 비용과 연쇄 오류를 유발할 수 있음을 입증하였다. 또한 벤치마크의 모호하거나 해결 불가능한 문항을 수동 감사하여 정제 집합인 SWE-bench Lite-S를 함께 제시하였다.
  - **핵심 수치·수식**: Deterministic 3-phase hierarchical pipeline (Localization -> Repair -> Patch Validation); SWE-bench Lite early variant 27.33% resolution rate at $0.34/problem, refined configuration 32.00% (96/300 fixes) at $0.70/problem; introduces cleaned evaluation subset SWE-bench Lite-S.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 1; Experiment 2 (복잡한 자율 루프 에이전트 대신 결정론적 3단계 파이프라인으로 소프트웨어 수정의 비용과 신뢰성을 통제하는 설계 대조군)
- **`track-A-05`** [A등급 · 적합도 `4/5` · 조건·경계(`nuances`) · 검증 `PASS`] **MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework** (2024)
  - **저자**: Sirui Hong, Mingchen Zhuge, Jonathan Chen, Xiawu Zheng, Yuheng Cheng, Jinlin Wang, Ceyao Zhang, Zili Wang, Steven Yau, Zijuan Lin, Liyang Zhou, Chenyu Ran, Lingfeng Xiao, Chenglin Wu, Jürgen Schmidhuber
  - **학회·저널·출판**: International Conference on Learning Representations (ICLR 2024, Oral) · **식별자**: `arXiv:2308.00352` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-A-01`, `track-A-02`
  - **핵심 내용**: 인간 소프트웨어 개발 조직의 표준 운영 절차 (Standard Operating Procedure)를 프롬프트 연쇄에 부호화한 다중 에이전트 협업 프레임워크 MetaGPT를 제안하였다. 자유 형식의 비구조적 대화가 연쇄 환각과 논리적 불일치를 증폭시킨다는 문제의식 아래, 제품 관리자·아키텍트·엔지니어·테스터 등 분업화된 역할이 요구사항 명세서, 설계 문서, 코드 같은 정형화된 중간 산출물을 발행-구독 방식으로 인계하는 조립 라인 구조를 도입하였다. GPT-4 기반 코드 생성 벤치마크(HumanEval, MBPP)에서 단일 대화형 및 비구조적 다중 에이전트 대비 높은 통과율을 기록하여 구조화된 인터페이스의 효용을 보여주었으나, 후속 실패 분류 연구(MAST)에서는 경직된 절차로 인해 시스템 설계 오류는 줄어든 반면 피상적 테스트에 따른 검증 실패 비중이 높아지는 구조적 경계가 함께 확인되었다.
  - **핵심 수치·수식**: Assembly-line SOP workflow with structured document artifacts and publish-subscribe message pool; GPT-4 backbone Pass@1 scores: HumanEval 85.9%, MBPP 87.7%.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; MAS Scaling Limits; Experiment 2 (표준 운영 절차와 구조화된 산출물 인계를 통해 자유 대화형 다중 에이전트의 환각 연쇄를 완화하되 검증 한계가 남는 대표 기준선)
- **`track-A-06`** [B등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **More Agents Is All You Need** (2024)
  - **저자**: Junyou Li, Qin Zhang, Yangbin Yu, Qiang Fu, Deheng Ye
  - **학회·저널·출판**: Transactions on Machine Learning Research (TMLR 2024) · **식별자**: `arXiv:2402.05120` · **유형**: `journal`
  - **참조 계보(상위 연결)**: `track-A-01`, `track-A-03`
  - **핵심 내용**: 복잡한 역할 분담이나 다중 라운드 상호작용 없이도 동일한 대규모 언어 모델 (Large Language Model) 인스턴스를 여러 번 독립 표집한 뒤 다수결 투표로 통합하는 단순 방법인 Agent Forest를 제안하고, 에이전트 수 증가에 따른 성능 확장 경향을 실증하였다. 산술 추론, 수학 문제, 일반 지식, 체스, 코드 생성 등 다양한 벤치마크에서 에이전트 수를 늘릴수록 정확도가 포화 지점까지 단조롭게 향상되었으며, 특히 난도가 높은 과업일수록 확장 이득이 뚜렷하게 나타났다. 이 결과는 상호 대화와 순차 인계가 수반되는 다중 에이전트 시스템에서 조율 손실과 오류 증폭이 발생하는 현상과 대비되는 핵심 반례로서, 에이전트 간 결합도와 통신 비용이 사실상 제거된 독립 병렬 집계 조건에서는 다수 에이전트 확장이 유효할 수 있음을 경계 조건으로 제시한다.
  - **핵심 수치·수식**: Agent Forest (N-agent independent sampling + majority voting) across GSM8K, MATH, MMLU, Chess, HumanEval; GPT-3.5-Turbo Single -> Multi-Agent: GSM8K 0.73 -> 0.85 (+0.12), MATH 0.29 -> 0.39 (+0.10), HumanEval 0.67 -> 0.73 (+0.06); Llama2-70B Single -> Multi-Agent: GSM8K 0.54 -> 0.74 (+0.20), MATH 0.05 -> 0.11 (+0.06), HumanEval 0.24 -> 0.33 (+0.09).
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; Experiment 1 (상호작용 없는 독립 병렬 표집 및 다수결 확장이 순차 협업과 달리 긍정적 확장성을 보이는 반례 및 경계 조건)

#### Depth 2 — 2차 방법론 · 공학 이정표 문헌

- **`track-A-07`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Guerrilla Capacity Planning: A Tactical Approach to Planning for Highly Scalable Applications and Services (Universal Scalability Law)** (2007)
  - **저자**: Neil J. Gunther
  - **학회·저널·출판**: Springer Berlin Heidelberg (2007); original model introduced at Computer Measurement Group (CMG 1993) · **식별자**: `DOI:10.1007/978-3-540-31010-5; ISBN:978-3-540-26138-4` · **유형**: `book`
  - **참조 계보(상위 연결)**: `track-A-04`, `track-A-05`, `track-A-06`
  - **핵심 내용**: 분산 컴퓨팅과 병렬 처리 시스템의 확장 한계를 정량화한 보편적 확장성 법칙 (Universal Scalability Law)을 체계화하였다. 암달의 법칙이 다루는 공유 자원 대기와 직렬화 경합 계수에 더해, 노드 간 상태 일관성과 상호 교신에 드는 이차적 일관성 유지 비용을 명시적으로 포함함으로써, 병렬 처리량 곡선이 점근선에 머무르는 데 그치지 않고 최적 동시성 임계점을 넘어서는 순간부터 오히려 하락하는 역행적 확장성 현상을 수학적으로 설명하였다. 다중 에이전트 시스템에 대응시키면 독립 병렬 투표는 일관성 비용이 거의 0에 가까워 완만하게 확장되는 반면, 상호 대화와 공유 상태 동기화가 많은 협업 구조는 일관성 계수가 커져 소수 에이전트만 추가해도 전체 효율이 급격히 꺾이는 현상을 정확히 예측한다.
  - **핵심 수치·수식**: Universal Scalability Law: C(N) = N / (1 + alpha*(N - 1) + beta*N*(N - 1)) [or X(N) = gamma*N / (1 + alpha*(N - 1) + beta*N*(N - 1))], where alpha (0 <= alpha < 1) is serial contention/queueing penalty and beta (0 <= beta < 1) is quadratic pairwise coherency/cross-talk penalty; peak optimal concurrency N_max = sqrt((1 - alpha) / beta), beyond which retrograde scaling (throughput collapse) occurs.
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; Common Rubric/Core Question (직렬 경합과 쌍별 일관성 동기화 비용이 임계 에이전트 수 이후 역행적 성능 저하를 일으키는 수학적 확장성 법칙)
- **`track-A-08`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **The Mythical Man-Month: Essays on Software Engineering** (1975)
  - **저자**: Frederick P. Brooks, Jr.
  - **학회·저널·출판**: Addison-Wesley, Reading, MA (1975) · **식별자**: `ISBN:0-201-00650-2` · **유형**: `book`
  - **참조 계보(상위 연결)**: `track-A-04`, `track-A-05`
  - **핵심 내용**: 아이비엠 운영체제 개발 총괄 경험을 바탕으로 소프트웨어 공학 (Software Engineering) 프로젝트에서 인원과 시간을 단순 교환할 수 없다는 점을 논증하고 브룩스의 법칙("지연되는 소프트웨어 프로젝트에 인력을 추가하면 프로젝트가 더 늦어진다")을 정립하였다. 과업이 순차적 제약으로 분할 불가능하거나 작업자 간 상호 조율이 필요할 때, 구성원 수가 선형으로 늘어나더라도 상호 통신 경로는 이차 함수로 폭증하여 추가 투입 인력의 생산성을 의사소통 및 재교육 부담이 압도하게 된다. 또한 시스템 설계 품질을 결정짓는 핵심 조건으로 소수 아키텍트에 의한 개념적 무결성 (Conceptual Integrity)을 강조하고 콘웨이의 법칙을 대중화하였다. 이 원리는 다중 에이전트 소프트웨어 개발에서 역할 세분화와 자유 대화가 왜 턴 수 폭증과 맥락 훼손으로 이어지는지, 그리고 단순한 파이프라인이 왜 강점을 갖는지를 설명하는 고전적 근거가 된다.
  - **핵심 수치·수식**: Pairwise intercommunication channels among n team members: n*(n - 1) / 2 (quadratic O(n^2) coordination growth); Brooks's Law: adding manpower to a late software project makes it later due to ramp-up cost and intercommunication overhead on non-partitionable sequential tasks.
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; SE-for-Agent-Control; Experiment 2 (인원 증가에 따른 이차적 통신 경로 폭발, 순차 과업 비분할성, 개념적 무결성이 다중 에이전트 소프트웨어 공학에 직접 전이되는 고전 법칙)
- **`track-A-09`** [A등급 · 적합도 `4/5` · 조건·경계(`nuances`) · 검증 `REVISE_METADATA`] **The Condorcet Jury Theorem, Free Speech, and Correlated Votes** (1992)
  - **저자**: Krishna K. Ladha
  - **학회·저널·출판**: American Journal of Political Science, Vol. 36, No. 3, pp. 617-634 (1992) · **식별자**: `DOI:10.2307/2111584` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-A-06`
  - **핵심 내용**: 콩도르세 배심원 정리(Condorcet Jury Theorem)를 에이전트·투표자 간 상관관계가 존재하는 일반적 이항 투표로 확장한다. 개별 역량 p_i와 평균 쌍별 상관관계 c_bar를 분산 분해와 체비쇼프(Chebyshev) 유형 하한으로 분석해, 양의 상관관계가 있더라도 n이 커질 때 평균 상관관계가 충분히 작거나 0으로 소멸하면 집단 정확도가 1로 수렴할 수 있으나, 양의 평균 상관관계가 0보다 큰 하한에 고착되면 에이전트 수를 무한히 늘려도 정확도가 1에 수렴하지 못함을 증명한다. 또한 다양한 관점(자유로운 반론)은 평균 상관관계를 낮추어 집단 정확도를 회복시키는 역할을 함을 논증한다.
  - **핵심 수치·수식**: 독립 이항 합의 V_n(독립 가정)과 구분하여, 상관 투표 분산 Var(S_n) = sum p_i(1-p_i) + sum_{i!=j} Cov(X_i, X_j) 분해로 평균 상관관계 c_bar가 0에서 떨어져 고정될 때 lim_{n->inf} P(다수결 정답) < 1 붕괴 조건 도출
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; Experiment 1 (동질적 대규모 언어 모델 에이전트들의 상관 오류와 사전 토론이 다수결 집계의 점근적 수렴을 가로막는 이론적 근거)
  - **독립 감사 반영 정정 사항**: Revise key_numbers_or_formulas and core_finding_ko for theoretical accuracy: (1) V_n = sum_{k=(n+1)/2}^{n} C(n, k) p^k (1-p)^(n-k) is the independent Condorcet binomial formula, not Ladha's correlated-votes formula; Ladha (1992) models heterogeneous correlated binary votes with individual competencies p_i and pairwise/average correlation c_bar using variance decomposition and Chebyshev-type lower bounds. (2) Ladha does NOT prove that any positive correlation strictly forces lim_{n->infinity} V_n < 1; rather, Ladha proves that the Condorcet Jury Theorem STILL holds under positive correlation if average correlation stays sufficiently small / vanishes appropriately with n, while convergence to 1 fails when positive average correlation remains bounded away from zero. (3) Do not frame "free speech" solely as inducing positive correlation; Ladha argues that free speech and opposing viewpoints foster diversity that reduces average correlation (or induces negative correlation across opposing factions), helping restore collective accuracy despite deliberation-induced interdependence.

#### Depth 3 — 3차 최초 원전 · 고전 법칙 · 에세이

- **`track-A-10`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities** (1967)
  - **저자**: Gene M. Amdahl
  - **학회·저널·출판**: Proceedings of the April 18-20, 1967, Spring Joint Computer Conference (AFIPS '67 (Spring)), pp. 483-485 · **식별자**: `DOI:10.1145/1465482.1465560` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-A-07`
  - **핵심 내용**: 대규모 컴퓨팅 성능 향상을 위해 다중 프로세서 병렬화에 의존하는 접근의 구조적 한계를 분석하고 단일 고성능 프로세서 접근의 타당성을 논증한 고전 논문이다. 지난 10년간의 실제 상용 작업 부하를 근거로, 데이터 관리와 시스템 정돈 같은 본질적으로 순차적인 작업이 전체 실행 명령의 약 40%를 차지한다고 지적하였다. 이러한 비병렬화 구간이 남아 있는 한 병렬 처리 자원을 무한히 투입하더라도 전체 성능 향상은 직렬 처리 속도의 약 5배에서 7배 수준에 갇히게 되며, 이는 후대에 암달의 법칙으로 대수적으로 정식화되었다. 다중 에이전트 아키텍처에서도 계획 수립, 상태 통합, 최종 검증처럼 순차 의존성이 강한 단계가 일정 비중을 차지하는 순간 에이전트 증설의 상한이 엄격히 제약됨을 예고한다.
  - **핵심 수치·수식**: Empirical 1967 observation: ~40% of production instructions spent on inherently sequential "data management housekeeping", capping maximum speedup at ~5x to 7x regardless of parallel processor count (original 3-page paper presented prose and performance curve without algebraic formula); subsequent canonical algebraic form: S(N) = 1 / ((1 - p) + p / N), bounded by 1 / (1 - p) as N -> infinity.
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; Common Rubric/Core Question (순차적 관리·오케스트레이션 비중이 병렬 에이전트 확장의 절대적 속도·효율 상한을 규정하는 제1원리)
- **`track-A-11`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **How Do Committees Invent?** (1968)
  - **저자**: Melvin E. Conway
  - **학회·저널·출판**: Datamation, Vol. 14, No. 4, pp. 28-31 (April 1968) · **식별자**: `Datamation, Vol. 14, No. 4, pp. 28-31 (April 1968)` · **유형**: `essay`
  - **참조 계보(상위 연결)**: `track-A-08`
  - **핵심 내용**: 시스템을 설계하는 모든 조직은 필연적으로 그 조직 자체의 의사소통 구조를 복제한 형태의 설계 구조를 산출하게 된다는 콘웨이의 법칙 (Conway's Law)을 제시한 고전 에세이이다. 설계 과제와 하위 조직 간의 선형적 대응 관계를 논증하며, 조직의 분업과 통신 경계가 경직될수록 대안적 시스템 구조를 탐색할 자유도가 줄어들고 인터페이스 단절이 산출물 구조에 그대로 각인됨을 밝혔다. 다중 에이전트 소프트웨어 공학에서는 에이전트 역할 분할과 메시지 전달 토폴로지가 단순한 실행 편의가 아니라 최종 코드베이스의 모듈 경계, 조율 병목, 검증 사각지대를 직접 결정하는 구조적 제약으로 작용함을 시사한다.
  - **핵심 수치·수식**: Structural homomorphism principle: any organization designing a system inevitably produces a design whose structure is a copy of the organization's communication structure (Conway's Law; Datamation Vol. 14, No. 4, pp. 28-31, April 1968).
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; MAS Scaling Limits (에이전트 팀의 통신 토폴로지와 역할 분할 구조가 그대로 생성 소프트웨어 아키텍처와 결함 경계를 복제하는 구조적 동형성 원리)
- **`track-A-12`** [S등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **The Architecture of Complexity** (1962)
  - **저자**: Herbert A. Simon
  - **학회·저널·출판**: Proceedings of the American Philosophical Society, Vol. 106, No. 6, pp. 467-482 (1962) · **식별자**: `JSTOR:985254` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-A-08`
  - **핵심 내용**: 복잡한 자연 및 인공 시스템이 왜 보편적으로 계층 구조를 띠는지를 분석하고, 하위 시스템 내부의 상호작용은 강하되 하위 시스템 간의 상호작용은 약한 준분해 가능 시스템 (Nearly Decomposable System) 개념을 정립하였다. 두 시계공 호라와 템푸스의 우화를 통해 부품 1,000개로 시계를 조립할 때 부품당 중단 확률이 0.01이면 평면적 단일 조립 방식인 템푸스가 10개 단위 안정적 부분 조립체를 계층적으로 쌓는 호라보다 평균 약 4,000배 더 오래 걸림을 정량적으로 보였다. 이는 다중 에이전트 분할이 언제 성공하고 언제 실패하는지를 가르는 핵심 기준을 제공한다. 과업이 안정적 중간 산출물과 약한 경계 결합을 가진 준분해 가능 구조일 때만 분업이 유리하며, 강하게 결합된 순차 과업을 인위적으로 쪼개면 오히려 중단과 오류 복구 비용이 폭증한다.
  - **핵심 수치·수식**: Watchmakers Hora and Tempus calculation: 1,000 parts total, interruption probability p = 0.01 per part; flat non-hierarchical assembly (Tempus) requires ~4,000x longer expected completion time than hierarchical 10-part stable subassemblies (Hora); nearly decomposable system condition (strong intra-subsystem interactions, weak inter-subsystem interactions).
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; MAS Scaling Limits; Experiment 2 (하위 모듈 간 결합이 약한 준분해 가능 계층 구조만이 다단계 오류 붕괴를 막고 병렬·모듈 분업의 이점을 실현한다는 설계 조건)
- **`track-A-13`** [S등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `REVISE_METADATA`] **An Introduction to Cybernetics** (1956)
  - **저자**: W. Ross Ashby
  - **학회·저널·출판**: Chapman & Hall, London (1956) · **식별자**: `ISBN:0-416-68300-2 / ISBN-13:978-0-416-68300-4 (Methuen reprint; 1956 Chapman & Hall 1st ed. predates ISBN)` · **유형**: `book`
  - **참조 계보(상위 연결)**: `track-A-07`, `track-A-08`
  - **핵심 내용**: 사이버네틱스의 고전 원전으로, 제어기(Regulator, R)가 교란(Disturbance, D)에 맞서 결과(Outcome, O)의 다양성을 억제하기 위해 필요한 최소 다양성 한계를 정식화한 필수 다양성의 법칙(Law of Requisite Variety)을 제시한다. 제11장 §11/7(p. 207) 원문대로 '오직 R의 다양성만이 D로 인한 다양성을 강제로 낮출 수 있으며, 다양성만이 다양성을 파괴할 수 있다(variety can destroy variety)'는 제어 이론의 근본 하한을 수립한다.
  - **핵심 수치·수식**: 필수 다양성의 법칙(Ch.11 §11/7, p. 207): 로그 다양성 V_O >= V_D - V_R (원시 개수 V_O >= V_D / V_R; 섀넌 엔트로피 형태 H(E) >= H(D) + H_D(R) - H(R)); 완전 교란 제거(V_O = 0) 특수 조건으로 V_R >= V_D
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; MAS Scaling Limits; Common Rubric/Core Question (조율자 또는 검증 하네스의 상태 다양성이 에이전트 집단이 생성하는 오류·교란 다양성을 감당하지 못하면 통제가 붕괴하는 사이버네틱스 하한)
  - **독립 감사 반영 정정 사항**: Three concrete corrections required: (1) ISBN-13 "978-0-416-68300-2" has an INVALID check digit; the valid Methuen reprint identifier is ISBN-10 "0-416-68300-2" / ISBN-13 "978-0-416-68300-4" (1956 Chapman & Hall first edition predates ISBN). (2) Replace textbook shorthand "V(C) >= V(E)" with Ashby's actual Chapter 11 Section 11/7 (p. 207) logarithmic Law of Requisite Variety inequality "V_O >= V_D - V_R" (raw count V_O >= V_D / V_R, and Shannon-entropy form H(E) >= H(D) + H_D(R) - H(R)), noting that V_R >= V_D is the special case for complete disturbance elimination (V_O = 0). (3) Exact verbatim text on p. 207 is "only variety in R can force down the variety due to D; variety can destroy variety" ("Only variety can destroy variety" is the standard paraphrase).
- **`track-A-14`** [S등급 · 적합도 `4/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Essai sur l'application de l'analyse à la probabilité des décisions rendues à la pluralité des voix** (1785)
  - **저자**: Marie Jean Antoine Nicolas de Caritat, Marquis de Condorcet
  - **학회·저널·출판**: Imprimerie Royale, Paris (1785) · **식별자**: `Imprimerie Royale, Paris (1785)` · **유형**: `book`
  - **참조 계보(상위 연결)**: `track-A-09`
  - **핵심 내용**: 이진 선택 상황에서 각 구성원의 정답 확률이 0.5를 초과하고 모든 구성원의 판단이 서로 통계적으로 독립적이라면, 투표자 수를 늘릴수록 다수결 결정이 옳을 확률이 단조롭게 증가하여 집단 규모가 무한대에 가까워질수록 1에 수렴한다는 콩도르세 배심원 정리 (Condorcet Jury Theorem)를 최초로 정식화하였다. 반대로 개별 구성원의 정답 확률이 0.5 미만이면 구성원을 늘릴수록 다수결 정확도가 0으로 추락한다. 이 정리는 다수 에이전트 투표 기반 확장 전략의 원천적 이론 근거를 제공하는 동시에, 독립성과 0.5 초과 역량이라는 엄격한 전제 조건이 깨질 때 다중 에이전트 집계가 오히려 집단 오답을 고착시킬 수 있는 수학적 경계선을 제시한다.
  - **핵심 수치·수식**: Condorcet Jury Theorem for odd group size n and independent voter competence p: P_n = sum_{k=(n+1)/2}^{n} C(n, k) * p^k * (1 - p)^(n - k); as n -> infinity, P_n -> 1 if p > 0.5 and P_n -> 0 if p < 0.5, strictly contingent on conditional statistical independence among voters.
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; Experiment 1 (개별 정확도 0.5 초과와 통계적 독립성이 동시에 충족될 때 다수결 집단 정확도가 1로 수렴하는 이론적 이상형이자 상관 에이전트 한계의 기준점)

### 트랙 B — 소프트웨어 공학 기반 에이전트 제어 (훅 · 가드레일 · 런타임 강제 · 권한 분리 · 아키텍처 모듈성) (19편)

#### Depth 0 — 최전선 · 최고 영향력 앵커 (2024–2026)

- **`track-B-01`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents** (2026)
  - **저자**: Haoyu Wang, Christopher M. Poskitt, Jun Sun
  - **학회·저널·출판**: Proceedings of the IEEE/ACM 48th International Conference on Software Engineering (ICSE 2026), pp. 2938-2950 · **식별자**: `arXiv:2503.18666` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 프롬프트 지시나 모델 내부 안전 필터에만 의존하는 기존 방식은 해석 가능성과 결정론적 보장이 부족하므로, 대규모 언어 모델 에이전트의 행동 직전에 동적으로 개입하는 경량 Domain-Specific Language (도메인 특화 언어) 기반 런타임 강제 프레임워크 AgentSpec을 제안한다. 각 규칙은 발동 사건(trigger), 논리 조건(predicate), 위반 시 강제 조치(enforcement: 즉시 중단 stop, 사용자 승인 요청 user_inspection, 안전한 대체 행동 실행 invoke_action, 위반 근거를 주입한 자기 점검 llm_self_examine)의 3요소로 구성되며, 코드 실행·구현형 로봇·자율주행 도메인 전반에서 밀리초 단위의 낮은 지연 시간으로 위험 행동을 차단함을 입증한다.
  - **핵심 수치·수식**: 규칙 구조 = (Trigger, Predicate, Enforcement); 코드 실행 에이전트 위험 실행 90% 초과 차단; 구현형 에이전트 벤치마크 위험 행동 100% 제거; 자율주행 시나리오 법규 준수 100% 강제; 런타임 검사 지연 밀리초(ms) 수준; OpenAI o1 기반 규칙 자동 생성 시 구현형 에이전트 정밀도(Precision) 95.56%·재현율(Recall) 70.96%, 위험 코드 탐지율 87.26%, 자율주행 위반 예방 8건 중 5건 달성.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 1 & Experiment 2 (소프트웨어 공학 기반 에이전트 제어의 핵심 모델로, 결정론적 런타임 훅과 정책 강제 언어를 직접 구현하는 기준점)
- **`track-B-02`** [A등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `REVISE_METADATA`] **Defeating Prompt Injections by Design** (2026)
  - **저자**: Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, Florian Tramèr
  - **학회·저널·출판**: IEEE Conference on Secure and Trustworthy Machine Learning (SaTML 2026), pp. 587-618 · **식별자**: `DOI:10.1109/SaTML68715.2026.00040; arXiv:2503.18813` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 기저 대규모 언어 모델 자체가 프롬프트 인젝션에 취약하더라도 시스템 계층 설계만으로 에이전트를 보호하는 아키텍처 CaMeL을 제안한다. 신뢰할 수 있는 사용자 질의에서 제어 흐름(control flow)을 명시적으로 추출해 외부 도구·문서에서 유입되는 비신뢰 데이터 흐름(data flow)과 구조적으로 분리함으로써, 외부 데이터가 프로그램 실행 흐름을 탈취하지 못하도록 원천 차단한다. 또한 모든 값에 출처와 권한(capability) 메타데이터를 부착해 도구 호출 경계에서 무단 데이터 유출 정책을 강제하며, 보안이 검증된 실행을 달성하는 대가로 일정 수준의 작업 성공률 감소가 발생함을 함께 실증한다.
  - **핵심 수치·수식**: SaTML 2026 / arXiv v2(2025년 6월) AgentDojo 기준: 무방어 기준선 84% 대비 CaMeL 적용 시 증명 가능한 보안 보장 하에 77% 과제 해결(약 7%p 효용 상충 비용; 초기 arXiv v1 2025년 3월 판본의 67% 결과와 구분 표기)
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Common Rubric/Core Question (제어 흐름·데이터 흐름 구조적 분리와 권한 기반 보안의 실효성뿐 아니라 보안 강제에 따른 작업 성공률 상충 비용을 정량화)
  - **독립 감사 반영 정정 사항**: 1) 정식 출판 정보 보강: 디지털 객체 식별자 doi:10.1109/SaTML68715.2026.00040 및 페이지 범위 pp. 587-618 추가. 2) 핵심 수치 정정: 67%는 84% 무방어 기준선과 같은 실험의 엄격한 설정·하위 집합 수치가 아니라 2025년 3월 초판(arXiv v1)의 AgentDojo 평가 결과임. 2025년 6월 개정판(arXiv v2) 및 SaTML 2026 채택본 기준으로는 무방어 기준선 84% 대비 CaMeL 적용 시 증명 가능한 보안 보장 하에 77% 해결(약 7퍼센트포인트 상충 비용)이므로, 판본이 다른 67%와 84%를 비교해 도출한 '7~17 퍼센트포인트' 표현을 수정해야 함.
- **`track-B-03`** [B등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Progent: Securing AI Agents with Privilege Control (v1: Programmable Privilege Control for LLM Agents)** (2026)
  - **저자**: Tianneng Shi, Jingxuan He, Zhun Wang, Linyu Wu, Hongwei Li, Wenbo Guo, Dawn Song
  - **학회·저널·출판**: arXiv preprint (CoRR), v1 April 2025 / v3 May 2026 · **식별자**: `arXiv:2504.11703` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 간접 프롬프트 인젝션과 메모리 오염 공격이 실제 피해로 이어지는 근본 원인을 에이전트의 과도한 도구 권한 부여로 진단하고, Principle of Least Privilege (최소 권한의 원칙)를 대규모 언어 모델 에이전트에 적용하는 프로그래밍 가능 권한 제어 프레임워크 Progent를 제안한다. JSON Schema 기반 정책 언어로 허용되는 도구 이름·인자 조건·차단 시 대체 동작을 명시하고, 작업 진행에 따라 동적으로 갱신되는 정책에 대해 Z3 Satisfiability Modulo Theories (만족 가능성 모듈로 이론) 솔버로 단조 축소(monotonic confinement)를 검증하여 사용자 명시 승인 없이는 권한이 오직 좁혀지기만 하도록 보장한다.
  - **핵심 수치·수식**: AgentDojo 공격 성공률(ASR): v1 기준 41.2% → 2.2%(엄격 수동 정책 0%), v3(2026년 5월) GPT-4o 기준 39.9% → 1.0%(과제 효용 79.4% → 76.3%)
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 2 (최소 권한 도구 호출 정책과 단조 축소 형식 검증을 적용해 에이전트의 과도한 도구 권한을 결정론적으로 통제하는 설계 근거)
  - **독립 감사 반영 정정 사항**: 1) 최신 판본 제목 및 저자 순서 갱신: arXiv:2504.11703 초판(v1, 2025년 4월) 제목은 'Progent: Programmable Privilege Control for LLM Agents'였으나, 최신 개정판(v3, 2026년 5월)에서는 'Progent: Securing AI Agents with Privilege Control'로 변경되었고 저자 목록에서 Hongwei Li와 Linyu Wu 순서가 바뀌었으므로 최신 판본 제목을 반영하거나 구 제목을 병기해야 함. 2) 핵심 수치 판본 구분: AgentDojo 공격 성공률(Attack Success Rate) 41.2% → 2.2%(수동·엄격 정책 0%)는 초기 판본 기준이며, 최신 개정판(v3) GPT-4o 평가 기준은 39.9% → 1.0%(작업 효용 79.4% → 76.3%)로 갱신되었으므로 판본 기준을 명시해야 함.
- **`track-B-04`** [B등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?** (2026)
  - **저자**: Thibaud Gloaguen, Niels Mündler, Mark Niklas Müller, Veselin Raychev, Martin Vechev
  - **학회·저널·출판**: arXiv preprint (CoRR) · **식별자**: `arXiv:2602.11988` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 코딩 에이전트를 저장소에 맞추기 위해 널리 권장되는 AGENTS.md 등 저장소 수준 자연어 문맥 파일이 실제 소프트웨어 공학 과업 성능을 높이는지 최초로 대규모 실증 평가한다. 인기 오픈소스 저장소의 SWE-bench 과업과 개발자가 직접 작성한 문맥 파일이 포함된 AGENTbench 과업을 대상으로 다양한 모델과 코딩 에이전트를 비교한 결과, 문맥 파일을 제공해도 작업 성공률이 전반적으로 개선되지 않으며 오히려 불필요한 파일 탐색과 과도한 도구 호출을 유발해 평균 추론 비용을 20% 이상 끌어올린다는 반직관적 결과를 밝힌다. 특히 대규모 언어 모델이 자동 생성한 문맥 파일은 성공률을 약 3% 하락시켰고, 개발자가 작성한 파일도 약 4%의 제한적 상승에 그쳐, 포괄적 자연어 지침 문서만으로는 신뢰성 있는 제어 장치가 되기 어렵다는 경계를 제시한다.
  - **핵심 수치·수식**: SWE-bench 및 AGENTbench 종합 평가: 문맥 파일 제공 시 평균 추론 비용 20% 초과 증가; 모델 자동 생성 문맥 파일은 작업 성공률 약 -3% 하락 및 비용 >20% 증가; 개발자 작성 문맥 파일은 작업 성공률 약 +4% 소폭 개선 및 비용 약 +20% 증가.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1; Common Rubric/Core Question (자연어 저장소 규칙 파일 단독 적용의 실증적 한계와 추론 비용 증가를 밝혀 결정론적 훅·도구 게이트 필요성의 핵심 반증 근거 제공)
- **`track-B-15`** [B등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Agentic Software Engineering: Foundational Pillars and a Research Roadmap** (2025)
  - **저자**: Ahmed E. Hassan et al.
  - **학회·저널·출판**: arXiv preprint (cs.SE) · **식별자**: `arXiv:2509.06216` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 인간 중심 소프트웨어 공학(SE for Humans)과 에이전트 실행 환경 공학(SE for Agents)의 이원 구조를 정식화하고, 에이전트 지휘 환경(Agent Command Environment)과 에이전트 실행 환경(Agent Execution Environment), 병합 준비 꾸러미(Merge-Readiness Packs)를 핵심 공학 단위로 제시한다.
  - **핵심 수치·수식**: SASE (SE 3.0) 이원 아키텍처: ACE(지휘) ↔ AEE(실행), MRP(병합 준비 꾸러미) · CRP(협의 요청 꾸러미)
  - **실험 1·2 및 워크스페이스 연결**: 실험 1·2 공통 · coralstay-software-factory 상위 SDD 거버넌스
- **`track-B-16`** [B등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **One Goal, Many Commands: Characterizing Denylist Fragility in AI Agents** (2026)
  - **저자**: ShellSieve Authors (2026)
  - **학회·저널·출판**: arXiv preprint (cs.CR / cs.AI) · **식별자**: `arXiv:2606.15549` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: Claude Code·Codex 등 터미널 기반 인공지능 에이전트의 문자열·정규식 금지 목록(Denylist) 훅은 동일한 위험 목적을 대체 명령이나 덜 알려진 바이너리 옵션으로 우회할 수 있어 구조적으로 취약함을 자동 우회 탐지 파이프라인(ShellSieve)으로 실증한다.
  - **핵심 수치·수식**: ShellSieve 자동 우회 탐지 + 샌드박스 검증 파이프라인; 문자열 Denylist의 구조적 우회 가능성 실증
  - **실험 1·2 및 워크스페이스 연결**: 실험 1 핵심 반증 근거 · claude-code-agile-hooks DRAFT-19 문자열 훅 우회 한계
- **`track-B-17`** [B등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Sandlock: Confining AI Agent Code with Unprivileged Linux Primitives** (2026)
  - **저자**: Sandlock Authors (2026)
  - **학회·저널·출판**: arXiv preprint (cs.CR / cs.OS) · **식별자**: `arXiv:2605.26298` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 무거운 컨테이너나 가상 머신 대신 비특권 리눅스 커널 원시 기능인 Landlock(파일시스템·네트워크 범위 제한)과 seccomp-bpf(시스템 호출 필터링)로 정적 정책을 컴파일하고, 런타임 판단만 좁은 사용자 통지 감시기로 처리해 문자열 훅 우회를 커널 경계에서 차단한다.
  - **핵심 수치·수식**: 정적 커널 정책(Landlock + seccomp-bpf) + 동적 seccomp user-notification 감독기 이원 격리
  - **실험 1·2 및 워크스페이스 연결**: 실험 1 경계 대안 · claude-code-agile-hooks DRAFT-2 커널 샌드박스 경계
- **`track-B-18`** [B등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Proof-or-Stop: Don't Trust the Agent, Trust the Evidence — Loop Engineering for Verifiable Evidence-Gated Lifecycle Control** (2026)
  - **저자**: Huang et al.
  - **학회·저널·출판**: arXiv preprint (cs.SE) · **식별자**: `arXiv:2607.14890` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 무인 코딩 에이전트의 완료 보고를 그대로 신뢰하지 않고, '테스트됨'이나 '완료' 같은 모든 생명주기 상태 전이를 현재 코드 상태에 결속된 신선한 기계 검증 증거 인증서 뒤에 배치하는 모델·호스트 중립 제어 계층을 제안한다.
  - **핵심 수치·수식**: Claim(에이전트 주장) ≠ State(시스템 상태); Fresh Code-State-Bound Evidence Certificate 게이트
  - **실험 1·2 및 워크스페이스 연결**: 실험 1·2 공통 · agent-orchestrator 브랜치 증거 판정(Verdict) 및 VERIFICATION_HUB SHA-256 봉인
- **`track-B-19`** [B등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Beyond the Agent Harness: Boundary Criteria for Software-Factory Orchestration — A Single-Operator Case Study** (2026)
  - **저자**: Lei Hua
  - **학회·저널·출판**: arXiv preprint (cs.SE) · **식별자**: `arXiv:2611.06946` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 단일 실행 에이전트 하네스(Single-Run Agent Harness), 다중 실행 소프트웨어 공장 오케스트레이션 계층(Multi-Run Factory Orchestration), 애플리케이션 도메인 계층 사이에 어떤 메커니즘과 장애가 속하는지 가르는 운영 경계 기준을 단일 운영자 사례 연구로 정식화한다.
  - **핵심 수치·수식**: 3계층 책임 경계 기준: 단일 실행 하네스 ↔ 다중 실행 공장 오케스트레이션 ↔ 도메인 애플리케이션
  - **실험 1·2 및 워크스페이스 연결**: 실험 1·2 공통 · coralstay-software-factory 및 agent-orchestrator 경계 설계

#### Depth 1 — 1차 선행 · 직접 인용 핵심 문헌

- **`track-B-05`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Position: LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks** (2024)
  - **저자**: Subbarao Kambhampati, Karthik Valmeekam, Lin Guan, Mudit Verma, Kaya Stechly, Siddhant Bhambri, Lucas Saldyt, Anil B. Murthy
  - **학회·저널·출판**: Proceedings of the 41st International Conference on Machine Learning (ICML 2024), PMLR Vol. 235, pp. 22895-22907 · **식별자**: `arXiv:2402.01817; PMLR Vol. 235, pp. 22895-22907` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-B-01`, `track-B-02`, `track-B-03`
  - **핵심 내용**: 자기회귀(auto-regressive) 대규모 언어 모델은 내부 세계 모델, 상태 추적, 역추적(backtracking) 메커니즘이 결여되어 있으므로 단독으로 신뢰할 수 있는 계획 수립이나 자기 검증을 수행할 수 없음을 논증한다. 대신 대규모 언어 모델을 보편적 근사 지식원(universal approximate knowledge source)으로 활용하고, 모델이 생성한 후보 계획이나 명세를 기호 검증기·시뮬레이터·코드 실행기 같은 외부 모델 기반 검증기(external model-based verifiers)가 검사해 반례와 피드백을 반복적으로 돌려주는 LLM-Modulo 양방향 생성-검증-비평(generate-test-critique) 프레임워크를 제안한다.
  - **핵심 수치·수식**: 표준 Blocksworld 단독 GPT-4 성공률 약 34%(광범위 자동 계획 벤치마크 평균 약 12%), 의미 난독화 Mystery Blocksworld 0% 근접 실패; 표준 Blocksworld에서 외부 기호 검증기(VAL) + 반복 역프롬프팅(최대 15회) 결합 시 82%로 상승
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Common Rubric/Core Question (확률적 언어 모델을 근사 지식원으로 위치시키고 외부 결정론적 검증기 루프와 결합해야 하는 아키텍처 당위성 제시)
  - **독립 감사 반영 정정 사항**: 1) 정식 출판 제목 및 페이지 보정: ICML 2024 Proceedings of Machine Learning Research(PMLR) Vol. 235 정식 수록 제목은 'Position: LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks'이며 페이지 범위는 pp. 22895-22907임. 2) 핵심 수치 정정: 표준 Blocksworld 과제에서 단독 GPT-4 성공률은 '0%에 가까운' 수준이 아니라 약 34%(약 34.3~34.6%, 광범위 자동 계획 벤치마크 평균은 약 12%)이며, 0%에 가까운 실패는 의미가 난독화된 Mystery Blocksworld에서 발생함. 외부 기호 검증기(VAL)와 반복 역프롬프팅(최대 15회) 결합 시 82%로 상승한 결과는 표준 Blocksworld 기준이므로 두 과제 조건을 혼동 없이 분리 표기해야 함.
- **`track-B-06`** [A등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Large Language Models Cannot Self-Correct Reasoning Yet** (2024)
  - **저자**: Jie Huang, Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, Adams Wei Yu, Xinying Song, Denny Zhou
  - **학회·저널·출판**: The Twelfth International Conference on Learning Representations (ICLR 2024) · **식별자**: `arXiv:2310.01798` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-B-01`, `track-B-04`
  - **핵심 내용**: 컴파일러·검색기·인간 감독 같은 외부 피드백 없이 대규모 언어 모델이 스스로 출력의 오류를 찾아 수정하는 내재적 자기 교정(intrinsic self-correction)이 추론 과업에서 실제로 유효한지 체계적으로 검증한다. 기존 자기 교정 성공 주장이 정답 레이블(oracle label)을 중단 조건으로 사용한 방법론적 착시에 기인함을 지적하고, 외부 피드백 없이 자기 교정을 반복하면 모델이 맞던 답을 틀린 답으로 뒤집는 빈도가 더 높아져 오히려 정확도가 하락함을 실증함으로써, 신뢰할 수 있는 다단계 추론과 에이전트 제어에는 외부 결정론적 검증 신호가 필수적임을 보여준다.
  - **핵심 수치·수식**: 외부 피드백 없는 내재적 자기 교정 시 정확도 하락: GSM8K에서 GPT-4는 95.5% → 91.5%(1회) → 89.0%(2회), GPT-3.5-Turbo는 75.9% → 75.1% → 74.7%; CommonSenseQA에서 GPT-3.5-Turbo는 75.8% → 38.1%(1회) → 41.8%(2회), GPT-4는 82.0% → 79.5%; HotpotQA에서 GPT-4는 49.0% → 43.0%(2회).
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question; Experiment 1 (외부 결정론적 검증 신호 없는 내부 자기 교정 루프의 성능 퇴화를 입증해 린터·테스트·정적 검사 게이트의 필수성 뒷받침)
- **`track-B-07`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering** (2024)
  - **저자**: John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, Ofir Press
  - **학회·저널·출판**: Advances in Neural Information Processing Systems (NeurIPS 2024) · **식별자**: `arXiv:2405.15793` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-B-01`, `track-B-04` · *교차 등재*: `track-C-05`
  - **핵심 내용**: 코딩 에이전트에게 원시 리눅스 셸을 그대로 노출하는 대신 대규모 언어 모델의 실수 패턴을 억제하도록 설계된 전용 Agent-Computer Interface (에이전트-컴퓨터 인터페이스)가 소프트웨어 공학 과업 성능을 결정적으로 좌우함을 입증한다. 특히 파일 편집 명령에 파이썬 구문 린터(flake8 등)를 결정론적 가드레일로 내장해 구문·들여쓰기 오류가 검출되면 편집을 즉시 거부·원복하고 오류 메시지와 코드 문맥을 피드백하는 구조가 모델 성능 향상에 핵심 기여함을 제거 실험(ablation study)으로 정량 증명한다.
  - **핵심 수치·수식**: SWE-bench 전체 평가셋 pass@1 해결률 12.5%(기존 비대화형 검색 증강 기준선 약 3.8% 대비 대폭 향상); SWE-bench Lite(300개 과업)에서 GPT-4 Turbo 기반 SWE-agent 18.0%(54/300) 달성 vs 원시 리눅스 셸 11.0%(+7 퍼센트포인트, 약 64% 상대 향상); HumanEvalFix pass@1 87.7%; 제거 실험에서 편집기 자동 린터 가드레일 제거 시 SWE-bench Lite 해결률 18.0% → 15.0% 하락, 전용 편집 도구 전체 제거 시 약 7.7 퍼센트포인트 하락.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1; SE-for-Agent-Control (편집 시점 자동 구문 린터 거부와 구조화된 도구 인터페이스가 에이전트 문제 해결률을 직접 끌어올림을 실증한 정방향 대조 근거)

#### Depth 2 — 2차 방법론 · 공학 이정표 문헌

- **`track-B-08`** [A등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Safe Reinforcement Learning via Shielding** (2018)
  - **저자**: Mohammed Alshiekh, Roderick Bloem, Rüdiger Ehlers, Bettina Könighofer, Scott Niekum, Ufuk Topcu
  - **학회·저널·출판**: Proceedings of the Thirty-Second AAAI Conference on Artificial Intelligence (AAAI-18), Vol. 32, No. 1, pp. 2669-2678 · **식별자**: `doi:10.1609/aaai.v32i1.11797` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-B-05`, `track-B-07`
  - **핵심 내용**: 보상 극대화에 초점을 둔 확률적 학습 에이전트가 탐색과 실행 도중 안전 제약을 위반하지 않도록 Linear Temporal Logic (선형 시제 논리) 안전 명세로부터 독립된 반응형 시스템인 쉴드(shield)를 형식 합성하는 프레임워크를 정립한다. 에이전트 의사결정 이전에 안전한 행동 부분집합만 선택지로 제공하는 사전 차단형 쉴드(preemptive shielding)와, 에이전트가 자유롭게 선택한 행동을 실행 직전에 감시해 위반 시 안전한 행동으로 덮어쓰는 사후 개입형 쉴드(post-posed shielding) 두 아키텍처를 제시하며, 환경 추상화 가정 하에서 학습 수렴성을 보존하면서도 안전 위반 0건을 보장함을 이론·실험으로 보인다.
  - **핵심 수치·수식**: 2대 런타임 개입 구조: 사전 차단형(Preemptive Shield: 안전 행동 집합 A_safe(s) 사전 필터링) 및 사후 개입형(Post-posed Shield: 제안 행동 a가 선형 시제 논리 안전 명세 φ 위반 시 즉시 대체); 모델링된 환경 추상화 범위 내 학습·실행 전 구간 안전 위반 0건(zero safety violations) 달성.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 2 (에이전트 행동 선택 이전의 허용 집합 제한형 훅과 선택 이후의 감시·거부·대체형 훅을 정형화하는 쉴드 이론 토대)
- **`track-B-09`** [S등급 · 적합도 `4/5` · 조건·경계(`nuances`) · 검증 `PASS`] **A New Accident Model for Engineering Safer Systems** (2004)
  - **저자**: Nancy G. Leveson
  - **학회·저널·출판**: Safety Science, Vol. 42, No. 4, pp. 237-270 · **식별자**: `doi:10.1016/S0925-7535(03)00047-X` · **유형**: `journal`
  - **참조 계보(상위 연결)**: `track-B-05`, `track-B-06`
  - **핵심 내용**: 안전 사고를 개별 부품의 확률적 고장 연쇄로만 해석하는 전통적 신뢰성 모델의 한계를 지적하고, 안전을 시스템 차원의 제어 문제(control problem)로 재정의하는 Systems-Theoretic Accident Model and Processes (시스템 이론 기반 사고 모델 및 프로세스, STAMP)를 제안한다. 복잡한 소프트웨어 집약 시스템에서는 개별 구성요소가 단 하나도 고장 나지 않더라도, 구성요소 간 비안전한 상호작용, 부정확한 내부 프로세스 모델, 그리고 계층적 제어·피드백 루프의 누락으로 인해 사고가 발생함을 밝히며, 명시적 안전 제약과 지속적 피드백 제어가 필수임을 논증한다.
  - **핵심 수치·수식**: STAMP 3대 핵심 구성 요소: 안전 제약(Safety Constraints), 계층적 안전 제어 구조(Hierarchical Safety Control Structures), 제어기의 프로세스 모델(Process Models) 및 폐쇄 피드백 루프(Closed-loop Feedback); 단일 구성요소 고장률 = 0 조건에서도 부적절한 상호작용 제어로 시스템 사고 발생 가능함을 구조적으로 규명.
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; SE-for-Agent-Control (개별 에이전트 정확도나 단일 훅만으로는 복합 시스템 사고를 막을 수 없으며, 다중 에이전트·도구 간 폐쇄 루프 제어 구조와 피드백 제약이 필수임을 제시)
- **`track-B-10`** [B등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Building Evolutionary Architectures: Automated Software Governance** (2022)
  - **저자**: Neal Ford, Rebecca Parsons, Patrick Kua, Pramod Sadalage
  - **학회·저널·출판**: O'Reilly Media (2nd Edition; 1st Edition 2017) · **식별자**: `ISBN:978-1492097549` · **유형**: `book`
  - **참조 계보(상위 연결)**: `track-B-07`
  - **핵심 내용**: 수동 아키텍처 검토 위원회나 정적 문서·암묵지에 의존하는 거버넌스는 시스템이 진화할수록 필연적으로 무너진다고 진단하고, 진화 연산에서 차용한 Architectural Fitness Function (아키텍처 적합성 함수) 개념을 소프트웨어 공학의 자동화 거버넌스 메커니즘으로 정립한다. 아키텍처 특성(의존성 방향, 결합도, 보안·성능 제약 등)의 무결성을 객관적으로 판정하는 자동 검사를 빌드·배포·개발 파이프라인에 직접 내장함으로써 변경이 발생할 때마다 결정론적으로 아키텍처 퇴행을 차단하는 원리를 체계화한다.
  - **핵심 수치·수식**: 아키텍처 적합성 함수 분류 축: 범위(단일 요소 검증 Atomic vs 종단 간 시스템 검증 Holistic), 실행 시점(파이프라인 사건 발동 Triggered vs 상시 감시 Continuous), 기준 변화성(고정 제약 Static vs 진화 기준 Dynamic).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1; Experiment 2; SE-for-Agent-Control (정적 아키텍처 문서와 수동 검토 대신 파이프라인·도구 체인 내부에서 자동 실행되는 적합성 함수·정적 검사 게이트로 저장소 품질을 강제하는 공학적 기반)

#### Depth 3 — 3차 최초 원전 · 고전 법칙 · 에세이

- **`track-B-11`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Applying "Design by Contract"** (1992)
  - **저자**: Bertrand Meyer
  - **학회·저널·출판**: IEEE Computer, Vol. 25, No. 10, pp. 40-51 · **식별자**: `doi:10.1109/2.161279` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-B-08`, `track-B-10`
  - **핵심 내용**: 소프트웨어 신뢰성을 문서상의 비공식 약속이 아니라 호출자와 제공자 사이의 형식적이고 실행 가능한 계약으로 보장하는 Design by Contract (계약에 의한 설계) 방법론을 정립한다. 모든 모듈·연산 경계에 사전 조건(Precondition: 호출자 의무), 사후 조건(Postcondition: 제공자 보장), 클래스 불변식(Class Invariant: 모든 관측 가능한 상태에서 유지되어야 할 일관성 조건)을 명시하고 이를 언어·런타임 수준에서 자동 검사함으로써, 결함의 책임 경계를 명확히 분리하고 위반을 발생 지점에서 즉시 포착하도록 한다.
  - **핵심 수치·수식**: 호어 논리(Hoare logic) 기반 계약 3요소: {Precondition P} Operation {Postcondition Q} with Class Invariant I; 호출자가 P를 충족하면 제공자는 Q와 I 보존을 보장하며, P 위반은 호출자 결함, Q·I 위반은 제공자 결함으로 책임 경계를 결정론적으로 분리.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 1 (도구 호출·모듈 인터페이스 경계의 사전 조건, 사후 조건, 불변식을 실행 가능한 결정론적 계약으로 명문화하는 소프트웨어 공학 제1원리)
- **`track-B-12`** [S등급 · 적합도 `4/5` · 반증·한계(`challenges`) · 검증 `PASS`] **No Silver Bullet — Essence and Accidents of Software Engineering** (1987)
  - **저자**: Frederick P. Brooks, Jr.
  - **학회·저널·출판**: IEEE Computer, Vol. 20, No. 4, pp. 10-19 · **식별자**: `doi:10.1109/MC.1987.1663532` · **유형**: `essay`
  - **참조 계보(상위 연결)**: `track-B-09`, `track-B-10`
  - **핵심 내용**: 소프트웨어 개발의 어려움을 문제 영역 자체에 내재된 본질적 복잡성(essential complexity: 복잡성, 환경 순응성 conformity, 지속적 변경성 changeability, 비가시성 invisibility)과 도구·언어·표현 매체에서 비롯되는 부수적 복잡성(accidental complexity)으로 엄격히 구분한다. 기술적 도구나 방법론이 부수적 마찰을 크게 줄일 수는 있어도 본질적 명세·설계·검증의 난제는 사라지지 않으므로, 단 하나의 기술이나 관리 기법만으로 10년 안에 생산성·신뢰성·단순성을 10배(order of magnitude) 도약시키는 은탄환(silver bullet)은 존재하지 않는다고 논증한다.
  - **핵심 수치·수식**: 본질적 난제 4대 속성(Complexity, Conformity, Changeability, Invisibility); 은탄환 부정 명제: 향후 10년 내 단일 기술·관리 혁신만으로 생산성·신뢰성·단순성에서 10배(1 order of magnitude) 향상은 불가능하며, 점진적 개선과 개념적 무결성 관리가 핵심임.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question; MAS Scaling Limits (에이전트 자동화나 단일 가드레일만으로 소프트웨어의 본질적 복잡성이 해소된다는 과장을 경계하고, 도구가 줄일 수 있는 부수적 복잡성의 한계를 규정)
- **`track-B-13`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **The Protection of Information in Computer Systems** (1975)
  - **저자**: Jerome H. Saltzer, Michael D. Schroeder
  - **학회·저널·출판**: Proceedings of the IEEE, Vol. 63, No. 9, pp. 1278-1308 · **식별자**: `doi:10.1109/PROC.1975.9939` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-B-08`, `track-B-09`
  - **핵심 내용**: 컴퓨터 시스템에서 정보와 자원을 안전하게 보호하기 위한 8대 핵심 보안 설계 원칙과 2대 보조 원칙을 최초로 체계화한다. 특히 모든 주체가 과업 수행에 꼭 필요한 최소 권한만 행사해야 한다는 Least Privilege (최소 권한), 모든 자원 접근 요청을 예외 없이 매번 권한 검증해야 한다는 Complete Mediation (완전 중재), 명시적 허용이 없으면 기본 차단하는 Fail-Safe Defaults (안전 실패 기본값), 단일 조건이 아닌 복수 조건을 요구하는 Separation of Privilege (권한 분리), 메커니즘 자체를 단순하게 유지하는 Economy of Mechanism (메커니즘의 경제성)은 현대 에이전트 샌드박스·도구 훅·권한 정책 엔진의 직접적 설계 원리가 된다.
  - **핵심 수치·수식**: 8대 핵심 보안 설계 원칙(Economy of Mechanism, Fail-Safe Defaults, Complete Mediation, Open Design, Separation of Privilege, Least Privilege, Least Common Mechanism, Psychological Acceptability) + 2대 보조 원칙(Work Factor, Compromise Recording).
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 2 (최소 권한, 완전 중재, 기본 거부, 권한 분리 등 에이전트 도구 격리·훅 설계·권한 제어 아키텍처의 보안 제1원리)
- **`track-B-14`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **On the Criteria To Be Used in Decomposing Systems into Modules** (1972)
  - **저자**: David L. Parnas
  - **학회·저널·출판**: Communications of the ACM, Vol. 15, No. 12, pp. 1053-1058 · **식별자**: `doi:10.1145/361598.361623` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-B-10`
  - **핵심 내용**: 소프트웨어 시스템을 모듈로 분할할 때 실행 순서(순서도 단계)를 기준으로 나누는 관행을 비판하고, 변경 가능성이 높거나 어려운 설계 결정을 모듈 내부에 숨기는 Information Hiding (정보 은닉) 기준을 제시한다. 키워드 색인 시스템(Keyword-in-Context, KWIC) 사례 비교를 통해, 내부 데이터 표현이나 구현 세부사항을 좁고 안정적인 인터페이스 뒤에 은닉하면 요구사항 변경 시 수정 파급 범위가 단일 모듈로 국소화되어 독립 개발·이해 가능성·변경 용이성이 극대화됨을 입증한다.
  - **핵심 수치·수식**: KWIC 색인 시스템 2종 분해 비교: 순차 실행 단계 기반 분해(데이터 구조 변경 시 다수 모듈 연쇄 수정 발생) vs 정보 은닉 기반 분해(각 변동 설계 결정을 1개 모듈에 1:1 격리해 변경 파급 반경 최소화).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1; Experiment 2; SE-for-Agent-Control (변경 가능성이 높은 설계 결정을 좁은 인터페이스 뒤에 은닉해 코딩 에이전트 수정의 파급 반경과 검증 범위를 국소화하는 모듈화 원리)

### 트랙 C — 결정론적 명령줄 인터페이스 · 타입 제어 평면 · 에이전트-컴퓨터 인터페이스 (실험 2 핵심) (14편)

#### Depth 0 — 최전선 · 최고 영향력 앵커 (2024–2026)

- **`track-C-01`** [A등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `REVISE_METADATA`] **Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces** (2026)
  - **저자**: Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, et al.
  - **학회·저널·출판**: Proceedings of the 14th International Conference on Learning Representations (ICLR 2026, Poster) · **식별자**: `arXiv:2601.11868` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0) · *교차 등재*: `track-F-01`
  - **핵심 내용**: 격리된 Docker 컨테이너 기반 리눅스 명령줄 인터페이스(Command-Line Interface) 환경에서 시스템 구성, 디버깅, 과학 계산, 소프트웨어 공학 등 현실적인 장기 과제를 자동 검증 테스트로 평가하는 벤치마크를 제시한다. Terminal-Bench 2.0의 엄선된 89개 과제에서 최첨단 대규모 언어 모델(Large Language Model)과 명령줄 에이전트 하네스(Claude Code, Codex CLI, OpenHands, Mini-SWE-Agent, Terminus 2)를 평가한 결과, 전반적인 통과율이 65% 미만에 머물렀으며 동일한 언어 모델이라도 에이전트 실행 하네스 설계에 따라 성능 편차가 크게 나타남을 확인했다. 이는 명령줄 인터페이스 자체가 범용 실행 매체로 강력하지만, 하네스와 검증 설계 없이는 복잡한 다단계 시스템 과제에서 신뢰성이 급격히 저하됨을 보여준다.
  - **핵심 수치·수식**: Terminal-Bench 2.0: 89개 격리 Docker 리눅스 명령줄 과제(인간 참조 해답 및 자동 검증 테스트 포함); 최첨단 모델 및 명령줄 에이전트 하네스 전반 통과율 65% 미만.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, Common Rubric/Core Question — 현실적인 리눅스 명령줄 환경에서의 장기 과제 성공률 상한과 에이전트 하네스 의존성을 계량화하여, Experiment 2의 결정적 명령줄 전용 제어 평면이 왜 단순 셸 위임이 아닌 구조화된 검증 루프를 필요로 하는지 실증적 기준선을 제공한다.
  - **독립 감사 반영 정정 사항**: 발표 학회 및 문헌 유형 갱신 필요: venue를 'arXiv preprint'에서 'International Conference on Learning Representations (ICLR 2026, Poster)'로, source_type을 'preprint'에서 'conference'로 수정하고 arXiv:2601.11868을 병기할 것.
- **`track-C-02`** [B등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **MCP vs CLI for AI Agents: A Comparative Analysis of Tool Integration Strategies for Autonomous Systems** (2026)
  - **저자**: Arun Malik, Nitish Talasu, Bradley Klemick, Vineet Tushar Trivedi, Prachi Shah, Sanay Devi, Junjie Zhang, Kunal Sonawane
  - **학회·저널·출판**: arXiv preprint · **식별자**: `arXiv:2610.30157` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 자율 에이전트의 외부 시스템 통합 방식인 명령줄 인터페이스(Command-Line Interface)와 모델 컨텍스트 프로토콜(Model Context Protocol)을 성능, 토큰 경제성, 보안·규정 준수, 다중 테넌트 확장성 등 14개 평가 차원에서 비교 분석한다. 명령줄 인터페이스는 사전 학습된 셸 지식을 활용해 단순 로컬 과제에서 지연 시간이 2~5배 빠르고 초기 설정 토큰 부담이 200~900토큰 미만으로 극도로 낮다. 반면 초기 방식의 모델 컨텍스트 프로토콜은 도구 스키마를 문맥 창에 일괄 적재할 때 15,000~55,000토큰 이상의 오버헤드가 발생한다. 그러나 원시 명령줄 접근은 무제한 시스템 실행 위험을 안겨 다중 테넌트 환경의 역할 기반 접근 제어(Role-Based Access Control), 자격 증명 격리, OAuth 인증, 구조화 감사 로그 요구사항을 충족하지 못한다. 저자들은 점진적 스키마 공개(Progressive Disclosure) 기법으로 모델 컨텍스트 프로토콜의 토큰 비용을 명령줄 수준으로 낮출 수 있으며, 실무에서는 로컬 실행 경계와 신뢰·거버넌스 경계에 따라 두 방식을 결합한 하이브리드 아키텍처가 적합하다고 결론짓는다.
  - **핵심 수치·수식**: 14개 차원 비교; 단순 로컬 과제에서 명령줄 인터페이스 지연 우위 2~5x; 초기 설정 토큰 비용: 명령줄 인터페이스 <200~900토큰 대 단순 일괄 적재 모델 컨텍스트 프로토콜 15,000~55,000+토큰; OWASP 및 NSA CSI U/OO/6030316-26 거버넌스 매핑.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, SE-for-Agent-Control, Common Rubric/Core Question — 명령줄 인터페이스의 토큰·지연 효율성과 모델 컨텍스트 프로토콜의 다중 사용자 거버넌스 경계를 정량 대비하여, Experiment 2의 결정적 명령줄 전용 실행과 타입 지정 제어 평면의 적용 경계 및 점진적 공개 설계 근거를 제시한다.
- **`track-C-03`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **An LLM Compiler for Parallel Function Calling** (2024)
  - **저자**: Sehoon Kim, Suhong Moon, Ryan Tabrizi, Nicholas Lee, Michael W. Mahoney, Kurt Keutzer, Amir Gholami
  - **학회·저널·출판**: International Conference on Machine Learning (ICML 2024) · **식별자**: `arXiv:2312.04511` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 기존의 순차적 추론-행동(ReAct) 에이전트가 외부 함수를 하나씩 차례로 호출하면서 발생하는 높은 지연 시간, 토큰 비용 증가, 오차 누적 문제를 해결하기 위해 고전 컴파일러 최적화 원리를 차용한 LLMCompiler 아키텍처를 제안한다. 시스템은 사용자 질의로부터 함수 호출 간 의존성을 단방향 비순환 그래프(Directed Acyclic Graph) 형태로 계획하는 함수 호출 플래너(Function Calling Planner), 선행 작업 출력으로 자리표시자 변수를 치환해 준비된 작업을 동적으로 배차하는 작업 인출 장치(Task Fetching Unit), 독립적인 함수 호출을 병렬 수행하는 실행기(Executor)의 세 구성요소로 분리된다. 공개 모델과 상용 모델 전반의 다중 함수 호출 벤치마크에서 순차적 ReAct 대비 최대 3.7배의 지연 단축, 최대 6.7배의 비용 절감, 약 9%의 정확도 향상을 달성했다.
  - **핵심 수치·수식**: 순차적 ReAct 기준선 대비 최대 3.7x 지연 단축, 최대 6.7x 토큰 비용 절감, 약 9% 정확도 향상; 3단계 컴파일러 파이프라인(의존성 단방향 비순환 그래프 플래너 -> 작업 인출 장치 -> 병렬 실행기).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, MAS Scaling Limits — 대규모 언어 모델의 추론 루프에서 의존성 그래프 계획과 병렬 실행을 컴파일러 구조로 분리하여, Experiment 2의 단방향 비순환 그래프 기반 결정적 스케줄러가 순차 반복 에이전트의 지연·비용 누적 한계를 어떻게 돌파하는지 직접 지지한다.
- **`track-C-04`** [A등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `REVISE_METADATA`] **Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models** (2024)
  - **저자**: Zhi Rui Tam, Cheng-Kuang Wu, Yi-Lin Tsai, Chieh-Yen Lin, Hung-yi Lee, Yun-Nung Chen
  - **학회·저널·출판**: Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track (EMNLP 2024), pp. 1218-1236 · **식별자**: `doi:10.18653/v1/2024.emnlp-industry.91; arXiv:2408.02442` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 대규모 언어 모델(Large Language Model)의 출력을 JSON, XML, YAML 같은 엄격한 구조화 형식으로 강제하는 형식 제약(Format Restrictions)과 제약 디코딩(Constrained Decoding)이 모델 본연의 추론 및 영역 이해 성능에 미치는 영향을 실증 분석한다. GSM8K 수학 추론과 Last Letter Concatenation 같은 다단계 추론 과제에서 자유 자연어 생성 대비 엄격한 형식 제약을 적용할수록 정확도가 유의미하게 하락하며, 제약이 강할수록 성능 저하 폭이 커진다. 특히 GPT-3.5-Turbo에서 JSON 스키마의 "answer" 키를 "reason" 키보다 앞에 배치하면 응답의 100%가 중간 사고의 연쇄(Chain-of-Thought)를 생략한 직접 응답으로 퇴행했으며, 모델과 제약 강도에 따라 20~60%포인트 이상의 급격한 정확도 하락이 관찰되었다. 반면 단답형 분류 과제에서는 형식 제약이 성능을 유지하거나 소폭 개선하기도 했다. 저자들은 추론 단계에서는 자연어로 자유롭게 사고하게 둔 뒤 별도 단계에서 구조화 형식으로 변환하는 2단계 자연어-대-형식 변환(NL-to-Format) 방식을 권장한다.
  - **핵심 수치·수식**: GSM8K 및 Last Letter Concatenation 다단계 추론 과제에서 모델·제약 강도에 따라 20~60%p 이상 정확도 하락; GPT-3.5-Turbo Last Letter Concatenation 과제에서 JSON 모드 강제 시 응답의 100%가 'answer' 키를 'reason' 키보다 앞에 배치해 사고의 연쇄(Chain-of-Thought)를 생략함
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, Common Rubric/Core Question, SE-for-Agent-Control — 과도한 출력 형식 제약이 대규모 언어 모델의 다단계 추론 능력을 훼손한다는 핵심 반증으로, Experiment 2에서 자유 추론 영역과 타입 검증 제어 경계를 분리해야 하는 필수 설계 제약을 규정한다.
  - **독립 감사 반영 정정 사항**: 공식 제목 수정 필요: ACL Anthology(EMNLP 2024 Industry Track) 및 arXiv:2408.02442 원제인 'Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models'로 정정할 것('On Large Language Model Performance' -> 'on Performance of Large Language Models'). 또한 GPT-3.5-Turbo 관련 기술에서 JSON 모드 강제 시 Last Letter Concatenation 과제에서 모델 응답의 100%가 'answer' 키를 'reason' 키보다 앞에 배치해 사고의 연쇄(Chain-of-Thought)를 생략했다는 원문 맥락을 명확히 반영할 것.

#### Depth 1 — 1차 선행 · 직접 인용 핵심 문헌

- **`track-C-05`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering** (2024)
  - **저자**: John Yang, Carlos Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, Ofir Press
  - **학회·저널·출판**: Advances in Neural Information Processing Systems (NeurIPS 2024) · **식별자**: `arXiv:2405.15793` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-C-01`, `track-C-02` · *교차 등재*: `track-B-07`
  - **핵심 내용**: 인간 개발자에게 통합 개발 환경이 필요하듯 대규모 언어 모델(Large Language Model) 에이전트 역시 새로운 범주의 최종 사용자로서 전용 에이전트-컴퓨터 인터페이스(Agent-Computer Interface)가 필요하다는 원칙을 정립하고 SWE-agent를 구현한다. 원시 리눅스 셸의 장황한 출력과 문맥 창 오염을 피하기 위해, 줄 번호가 포함된 100줄 창 단위 파일 보기, 과다 매칭 시 질의 축소를 유도하는 요약 검색, 파일 편집 루프에 내장된 문법 린터(Linter) 가드레일 등 간결하고 구조화된 피드백을 반환하는 명령 집합을 설계했다. SWE-bench 전체 테스트 집합에서 GPT-4 Turbo 기반 pass@1 해결률 12.5%(기존 비대화형 검색 증강 생성(Retrieval-Augmented Generation) 기준선 약 3.8% 대비 대폭 상승), Claude 3 Opus 기반 10.5%를 기록했다. SWE-bench Lite(300개 과제) 절제 실험에서 전용 에이전트-컴퓨터 인터페이스는 수정 없는 기본 리눅스 셸 대비 10.7%포인트 더 많은 과제를 해결했으며, 100줄 파일 창이 30줄 창보다 3.7%포인트, 요약 검색(약 18%)이 반복 검색(약 12%)보다 높은 해결률을 보였다.
  - **핵심 수치·수식**: NeurIPS 2024 최종 표 1 기준: SWE-bench Lite 최고 해결률 GPT-4 Turbo 18.00%(Claude 3 Opus 13.00%); 전체 SWE-bench 해결률 GPT-4 Turbo 12.47%(~12.5%), Claude 3 Opus 10.46%(~10.5%) 대 RAG 기준선 3.79%(Claude 3 Opus)
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, SE-for-Agent-Control — 원시 셸 대신 언어 모델에 맞춰 설계된 결정적 명령줄 인터페이스 추상화와 즉각적 문법 검증 피드백이 에이전트 성공률을 극적으로 높인다는 사실을 입증하여, Experiment 2의 에이전트-컴퓨터 인터페이스 설계를 직접 정당화한다.
  - **독립 감사 반영 정정 사항**: key_numbers_or_formulas 수치 정정 필요: 'SWE-bench Lite 튜닝 최고 15.1%'는 부정확함. NeurIPS 2024 최종 논문 표 1 기준 GPT-4 Turbo 기반 SWE-agent의 SWE-bench Lite 최고 해결률은 18.00%(18.0%, Claude 3 Opus는 13.00%)이며, 15.1%는 일부 초기·특정 설정(예: 특정 온도·창 길이·이력 구성)에서 보고된 수치임. 또한 전체 SWE-bench 세부 수치는 GPT-4 Turbo 12.47%(~12.5%), Claude 3 Opus 10.46%(~10.5%), 검색 증강 생성(Retrieval-Augmented Generation) 기준선 3.79%(Claude 3 Opus, ~3.8%)로 통일하여 표기할 것.
- **`track-C-06`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Executable Code Actions Elicit Better LLM Agents** (2024)
  - **저자**: Xingyao Wang, Yangyi Chen, Lifan Yuan, Yizhe Zhang, Yunzhu Li, Hao Peng, Heng Ji
  - **학회·저널·출판**: International Conference on Machine Learning (ICML 2024) · **식별자**: `arXiv:2402.01030` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-C-01`, `track-C-02`
  - **핵심 내용**: 대규모 언어 모델(Large Language Model) 에이전트의 행동 공간을 고정된 자연어 텍스트나 JSON 형식의 단일 도구 호출로 제한할 때 발생하는 조합 경직성과 다단계 의존성 처리 한계를 분석하고, 실행 가능한 Python 코드로 행동 공간을 통합하는 CodeAct 프레임워크를 제안한다. Python 인터프리터와 결합된 에이전트는 반복문, 조건문, 변수 저장, 기존 오픈소스 라이브러리 호출을 코드로 직접 조합하며, 실행 출력과 오류 역추적(Traceback)을 관찰해 다중 턴 상호작용 안에서 스스로 디버깅하고 이전 단계를 수정할 수 있다. API-Bank와 신규 구축한 M3ToolEval 벤치마크에서 17개 대규모 언어 모델을 평가한 결과, CodeAct는 기존 텍스트 및 JSON 기반 도구 호출 대비 최대 20% 높은 과제 성공률을 달성하면서 필요한 상호작용 턴 수는 최대 30% 줄였다. 또한 7,000건의 다중 턴 코드 행동 상호작용 데이터셋(CodeActInstruct)과 오픈소스 미세조정 모델(CodeActAgent)을 공개했다.
  - **핵심 수치·수식**: 17개 대규모 언어 모델(API-Bank 및 M3ToolEval) 평가에서 기존 텍스트/JSON 도구 호출 대비 최대 20% 높은 성공률 및 최대 30% 적은 행동 턴 수; CodeActInstruct 7,000건 다중 턴 데이터셋.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, SE-for-Agent-Control — 고정된 JSON 도구 스키마 대신 실행 가능한 코드 행동 공간이 도구 합성, 제어 흐름, 자가 디버깅에서 우월함을 보여, Experiment 2의 결정적 명령·코드 실행 계층과 OpenHands 계열 명령줄 하네스의 설계 근거를 제공한다.
- **`track-C-07`** [A등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **Guiding LLMs The Right Way: Fast, Non-Invasive Constrained Generation** (2024)
  - **저자**: Luca Beurer-Kellner, Marc Fischer, Martin Vechev
  - **학회·저널·출판**: International Conference on Machine Learning (ICML 2024) · **식별자**: `arXiv:2403.06988` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-C-02`, `track-C-04`
  - **핵심 내용**: 정규 표현식, JSON 스키마, 문맥 자유 문법(Context-Free Grammar)으로 대규모 언어 모델(Large Language Model)의 출력을 강제하는 기존 제약 디코딩(Constrained Decoding) 기법이 높은 연산 지연과 하위 단어 토큰 불일치(Token Misalignment)로 인한 과제 정확도 저하를 유발함을 분석한다. 이를 해결하기 위해 모델의 하위 단어 토크나이저 경계에 형식 문법을 완전히 정렬하고, 사전 계산과 투기적 디코딩(Speculative Decoding)을 결합한 비침습적 제약 디코딩 알고리즘 DOMINO를 제안한다. DOMINO는 비제약 디코딩 대비 사실상 추가 지연이 없으며 결정적 템플릿 구간에서는 최대 약 2배의 생성 가속을 달성한다. GSM8K 수학 추론 벤치마크(Mistral-7B 기준)에서 강제 토큰화 방식인 GUIDANCE는 정확도가 0.345로 급락한 반면, DOMINO는 0.418을 기록해 비제약 생성(0.415)과 동등 이상의 정확도를 보존함으로써 문법 강제와 추론 품질 보존이 공존 가능함을 입증했다.
  - **핵심 수치·수식**: 비제약 생성 대비 사실상 제로 오버헤드 및 최대 약 2x 속도 향상; GSM8K(Mistral-7B) 정확도: DOMINO 0.418 대 비제약 생성 0.415(저하 없음) 대 GUIDANCE 강제 토큰화 0.345.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, SE-for-Agent-Control — 형식 제약이 추론 정확도를 해치는 원인이 문법 제약 자체보다 하위 단어 토큰 불일치(Token Misalignment)에 있음을 규명해, Tam 등(2024)의 반증과 타입 지정 제어 평면 사이의 공학적 절충 해법을 제시한다.
- **`track-C-08`** [B등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **LLM+P: Empowering Large Language Models with Optimal Planning Proficiency** (2023)
  - **저자**: Bo Liu, Yuqian Jiang, Xiaohan Zhang, Qiang Liu, Shiqi Zhang, Joydeep Biswas, Peter Stone
  - **학회·저널·출판**: arXiv preprint · **식별자**: `arXiv:2304.11477` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: `track-C-03`
  - **핵심 내용**: 대규모 언어 모델(Large Language Model)이 자연어 이해에는 뛰어나지만 상태 전이와 전제 조건을 엄밀히 추적해야 하는 장기 계획(Long-Horizon Planning) 문제에서는 유효하거나 최적인 행동 순서를 생성하지 못하는 구조적 한계를 진단한다. 이를 극복하기 위해 자연어 문제 설명을 대규모 언어 모델로 계획 영역 정의 언어(Planning Domain Definition Language) 문제 파일로 번역하고, 이를 Fast Downward 같은 고전적 기호 최적 플래너에 위임해 최적 계획을 계산한 뒤, 다시 자연어 계획으로 역번역하는 하이브리드 프레임워크 LLM+P를 제안한다. Blocksworld, Barman, Floortile, Grippers, Storage, Termes, Tyreworld 등 7개 고전 계획 영역 벤치마크에서 단독 대규모 언어 모델(GPT-4 포함)은 실행 가능한 계획조차 거의 생성하지 못한 반면, LLM+P는 대부분의 테스트 문제에서 최적 해답(다수 영역에서 최대 100% 성공률)을 산출했다.
  - **핵심 수치·수식**: 7개 고전 계획 영역(Blocksworld, Barman, Floortile, Grippers, Storage, Termes, Tyreworld) 평가; 자연어 -> 계획 영역 정의 언어 -> Fast Downward 최적 탐색 -> 자연어 파이프라인으로 대부분 문제 최적 해답 달성(벤치마크 세트 기준 최대 100%, 단독 GPT-4는 복잡한 상태 추적 영역에서 극저 또는 0% 근접).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, MAS Scaling Limits — 대규모 언어 모델에게 장기 조합 계획을 직접 맡기지 않고 형식 명세 번역만 담당하게 한 뒤 결정적 최적 플래너로 위임하는 뉴로-심볼릭 분리 구조를 제시해, Experiment 2의 결정적 비트마스크 동적 프로그래밍 플래너 설계를 직접 뒷받침한다.

#### Depth 2 — 2차 방법론 · 공학 이정표 문헌

- **`track-C-09`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **OpenFlow: Enabling Innovation in Campus Networks** (2008)
  - **저자**: Nick McKeown, Tom Anderson, Hari Balakrishnan, Guru Parulkar, Larry Peterson, Jennifer Rexford, Scott J. Shenker, Jonathan S. Turner
  - **학회·저널·출판**: ACM SIGCOMM Computer Communication Review, Vol. 38, No. 2, pp. 69-74 · **식별자**: `doi:10.1145/1355734.1355746` · **유형**: `journal`
  - **참조 계보(상위 연결)**: `track-C-05`, `track-C-08`
  - **핵심 내용**: 폐쇄적인 상용 네트워크 스위치 내부에 혼재되어 있던 라우팅 의사결정 로직(제어 평면, Control Plane)과 고속 패킷 전달 수행(데이터 평면, Data Plane)을 표준화된 개방형 인터페이스인 OpenFlow로 명시적 분리하는 아키텍처를 제안한다. 스위치는 단순하고 결정적인 흐름 테이블(Flow Table)과 원격 제어기로의 보안 채널만 노출하고, 복잡한 정책 계산과 실험적 프로토콜 논리는 외부의 프로그래밍 가능한 제어기로 분리함으로써 기존 운영 트래픽을 격리한 채 안전하게 혁신하고 검증할 수 있게 했다. 이 제어 평면 대 데이터 평면 분리 원칙은 확률적 추론 계층과 결정적 도구·실행 계층을 분리하는 현대 에이전트 제어 평면 설계의 공학적 원형으로 기능한다.
  - **핵심 수치·수식**: Google Scholar 14,000+ 인용; 제어 평면(외부 프로그래밍 가능 제어기)과 데이터 평면(결정적 흐름 테이블 매칭-행동 수행)의 명시적 프로토콜 분리 아키텍처.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, SE-for-Agent-Control — 프로그래밍 가능한 제어 평면(Control Plane)과 단순하고 결정적인 데이터 평면(Data Plane)을 명시적 프로토콜 경계로 분리하는 아키텍처 원형을 제공하며, Experiment 2의 확률적 언어 모델 판단과 결정적 실행 평면 분리의 직접적 계통을 이룬다.
- **`track-C-10`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Type Systems** (1997)
  - **저자**: Luca Cardelli
  - **학회·저널·출판**: The Computer Science and Engineering Handbook (Allen B. Tucker, ed.), CRC Press, Ch. 103, pp. 2208-2236 (companion 2-page overview: ACM Computing Surveys 28(1):263-264, 1996) · **식별자**: `ISBN:0-8493-2909-4 (CRC Handbook 1997 Ch. 103); DOI:10.1145/234313.234418 (ACM CSUR 1996 overview)` · **유형**: `book`
  - **참조 계보(상위 연결)**: `track-C-07`
  - **핵심 내용**: 프로그래밍 언어 실행 시 발생하는 오류를 즉시 계산을 중단하고 예외나 결함을 알리는 포착 오류(Trapped Errors, 예: 0으로 나누기, 불법 메모리 접근 하드웨어 차단)와 발생 시 감지되지 않은 채 계산을 계속 진행시켜 임의의 상태 오염을 유발하는 미포착 오류(Untrapped Errors, 예: 경계 검사 없는 배열 범위 초과)로 엄밀히 분류한다. 모든 미포착 오류를 결코 발생시키지 않는 언어를 안전한 언어(Safe Language)로 정의하고, 모든 미포착 오류와 지정된 일부 포착 오류의 합집합인 금지 오류(Forbidden Errors)를 정적·동적 타입 검사를 통해 원천 배제하는 강검사(Strongly Checked) 체계를 정식화한다. 이 프레임워크는 에이전트가 잘못된 인자나 스키마로 조용히 환경을 오염시키는 미포착 실패를 막고 즉각적인 결정적 오류 피드백으로 전환하는 타입 지정 제어 평면 설계의 이론적 기초가 된다.
  - **핵심 수치·수식**: 실행 오류 2분법(포착 오류 대 미포착 오류); 금지 오류(Forbidden Errors) = 모든 미포착 오류 U 지정된 포착 오류 부분집합; 안전성 조건: 미포착 오류 = 공집합.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, SE-for-Agent-Control — 포착되지 않은 침묵 오류(Untrapped Errors)를 원천 차단하고 실패를 즉각 감지 가능한 포착 오류(Trapped Errors)로 전환하는 타입 안전성 이론을 제공해, Experiment 2의 타입 지정 제어 평면과 정적 스키마 검증의 이론적 근거를 이룬다.
  - **독립 감사 반영 정정 사항**: 주 서지 출처 분리·정정 필요: 본문 요약과 핵심 정식화의 근거인 포착 오류(Trapped Errors), 미포착 오류(Untrapped Errors), 금지 오류(Forbidden Errors), 안전한 언어(Safe Language), 강검사(Strongly Checked) 체계는 2쪽 분량의 1996년 ACM Computing Surveys 단신(Vol. 28, No. 1, pp. 263-264, doi:10.1145/234313.234418)이 아니라, 1997년 CRC Press 출간 'The Computer Science and Engineering Handbook'(Allen B. Tucker 편, Chapter 103, pp. 2208-2236, ISBN:0-8493-2909-4) 수록 29쪽 장(Chapter)에 정식화되어 있음. 주 서지 정보(venue, year, identifier, source_type)를 1997년 핸드북 장으로 수정하고 1996년 ACM Computing Surveys 단신은 별도 요약 문헌으로 구분 병기할 것.
- **`track-C-11`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **UNIX Time-Sharing System: Foreword** (1978)
  - **저자**: M. D. McIlroy, E. N. Pinson, B. A. Tague
  - **학회·저널·출판**: The Bell System Technical Journal, Vol. 57, No. 6, Part 2, pp. 1899-1904 · **식별자**: `doi:10.1002/j.1538-7305.1978.tb02135.x` · **유형**: `essay`
  - **참조 계보(상위 연결)**: `track-C-05`, `track-C-06`
  - **핵심 내용**: 1978년 Bell System Technical Journal의 UNIX 특집호 서문(특히 1902쪽 Style 절)에서 UNIX 설계를 관통하는 네 가지 핵심 철학 격언을 최초로 성문화한다. 첫째, 각 프로그램은 한 가지 일을 잘 수행하도록 만들고 새로운 기능이 필요하면 기존 프로그램을 복잡하게 덧대지 말고 새로 작성한다. 둘째, 모든 프로그램의 출력이 아직 알려지지 않은 다른 프로그램의 입력이 될 것을 기대하고, 불필요한 장식 정보로 출력을 어지럽히지 않으며, 엄격한 열 고정 형식이나 이진 입력 및 대화형 입력 강제를 피한다. 셋째, 운영체제를 포함한 소프트웨어를 수 주 내에 조기 시험할 수 있게 설계하고 서투른 부분은 과감히 버리고 재구축한다. 넷째, 미숙련 수작업보다 도구를 만들어 작업 부담을 덜고 일회성 도구 폐기를 주저하지 않는다. 이 파이프와 필터(Pipes and Filters) 합성 규범은 대규모 언어 모델 에이전트가 문맥 오염 없이 명령줄 도구를 조합·검증하는 현대 에이전트-컴퓨터 인터페이스 설계 원칙과 정확히 맞닿아 있다.
  - **핵심 수치·수식**: Bell System Technical Journal Vol. 57, No. 6, Part 2, pp. 1899-1904(1902쪽 UNIX 설계 스타일 4대 격언: 단일 책임, 비대화형·무장식 텍스트 스트림 합성, 조기 프로토타입 및 재구축, 수작업 대신 도구 활용).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, SE-for-Agent-Control — 한 가지 일만 정확히 수행하고 불필요한 출력이나 대화형 입력 강제를 배제한 채 텍스트 스트림으로 합성 가능한 도구 설계 원칙을 정립해, Experiment 2의 결정적 명령줄 전용 인터페이스 철학의 직접적 원전을 이룬다.
- **`track-C-12`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **A Dynamic Programming Approach to Sequencing Problems** (1962)
  - **저자**: Michael Held, Richard M. Karp
  - **학회·저널·출판**: Journal of the Society for Industrial and Applied Mathematics, Vol. 10, No. 1, pp. 196-210 · **식별자**: `doi:10.1137/0110015` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-C-08`
  - **핵심 내용**: 임의의 비용 함수를 갖는 스케줄링 문제, 외판원 순회 문제(Traveling Salesperson Problem), 조립 라인 균형 문제 등 조합 순서 결정(Sequencing) 문제에 동적 프로그래밍 재귀식을 적용한 Held-Karp 알고리즘을 정식화한다. n개 작업의 모든 순열을 열거하는 n! 복잡도를 부분집합 상태 공간에 대한 비트마스크 동적 프로그래밍(Bitmask Dynamic Programming)으로 전환함으로써 시간 복잡도를 O(n^2 2^n), 공간 복잡도를 O(n 2^n)으로 대폭 절감했으며, 특히 제1절에서 특정 작업이 다른 작업보다 먼저 수행되어야 하는 선행 제약(Precedence Constraints)으로의 확장을 명시적으로 다룬다. 이는 의존성 단방향 비순환 그래프 위에서 도구·작업 실행 순서를 결정적으로 최적화하는 비트마스크 동적 프로그래밍 플래너의 직접적 알고리즘 원형이다.
  - **핵심 수치·수식**: n개 항목 순서 최적화 복잡도를 O(n!)에서 시간 O(n^2 2^n), 공간 O(n 2^n)으로 축소; 선행 제약(Precedence Constraints)이 있는 스케줄링 및 조립 라인 균형 문제로의 확장 정식화.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 — 선행 제약이 존재하는 작업 집합의 최적 순서 결정을 순열 탐색에서 부분집합 비트마스크 동적 프로그래밍으로 환원하는 정확한 알고리즘 구조를 제시해, Experiment 2 비트마스크 동적 프로그래밍 플래너의 직접적 수학·알고리즘 근거를 이룬다.

#### Depth 3 — 3차 최초 원전 · 고전 법칙 · 에세이

- **`track-C-13`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **The UNIX Time-Sharing System** (1974)
  - **저자**: Dennis M. Ritchie, Ken Thompson
  - **학회·저널·출판**: Communications of the ACM, Vol. 17, No. 7, pp. 365-375 · **식별자**: `doi:10.1145/361011.361061` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-C-11`
  - **핵심 내용**: Bell Labs에서 개발한 범용 시분할 운영체제 UNIX의 핵심 설계를 최초로 학계에 보고한 원전 논문으로, 복잡한 기능을 최소화하고 소수의 정제된 추상화를 우아하게 결합하는 단순성, 모듈성, 이식성 원칙을 실증했다. 계층적 파일 시스템, 파일과 장치 입출력을 일관되게 다루는 통합 인터페이스, 비특권 사용자 프로그램으로 동작하며 표준 입출력을 리디렉션하고 프로세스를 조합하는 프로그래밍 가능 명령줄 셸의 결합은 소프트웨어 도구들이 텍스트 인터페이스를 매개로 결정적으로 결합될 수 있는 운영체제 기반을 확립했다. 이 아키텍처는 1978년 UNIX 철학 성문화와 반세기 뒤 현대 명령줄 에이전트 실행 환경 전체의 1차적 뿌리가 된다.
  - **핵심 수치·수식**: Communications of the ACM Vol. 17, No. 7, pp. 365-375(1974); 1983년 ACM A.M. 튜링상 수상 업적의 1차 원전.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2, SE-for-Agent-Control — 단순성·모듈성·이식성에 기반한 UNIX 운영체제와 명령줄 셸·프로세스 추상화의 1차 원전으로, 결정적 명령줄 인터페이스 실행 환경의 근본적 설계 토대를 제공한다.
- **`track-C-14`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Dynamic Programming** (1957)
  - **저자**: Richard Bellman
  - **학회·저널·출판**: Princeton University Press · **식별자**: `ISBN:0-691-07951-X` · **유형**: `book`
  - **참조 계보(상위 연결)**: `track-C-12`
  - **핵심 내용**: 다단계 순차 의사결정 문제를 하위 문제로 분해하는 동적 계획법(Dynamic Programming)의 원전으로, 제3장 제3절(Section 3.3, p. 83)에서 최적성 원리(Principle of Optimality)를 정식화하였다. 실험 2의 비트마스크 동적 계획법 기반 명령줄 파이프라인 탐색의 수학적 기원이다.
  - **핵심 수치·수식**: 최적성 원리(Principle of Optimality, Ch. 3 Section 3.3, p. 83): 벨만 방정식 V(s) = opt_{a in A(s)} [r(s, a) + V(T(s, a))]
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 — 다단계 의사결정 문제의 최적 부분 구조(Optimal Substructure)와 최적성 원리를 수학적으로 정립한 1차 원전으로, Experiment 2의 비트마스크 동적 프로그래밍 플래너가 전역 최적 계획을 보장하는 수학적 정당성의 뿌리를 이룬다.
  - **독립 감사 반영 정정 사항**: 수록 절 번호 수정 필요: 최적성 원리(Principle of Optimality)는 '제3장 제4절(p. 83)'이 아니라 '제3장 제3절(Section 3.3: The principle of optimality, p. 83)'에 수록되어 있음(제3장 제4절은 같은 83쪽에서 시작하는 'Mathematical formulation—I. A discrete deterministic process'). core_finding_ko와 key_numbers_or_formulas의 '제3장 제4절'을 '제3장 제3절'로 정정할 것.

### 트랙 D — 자연어 의도에서 결정론적 명세로 · 요구사항 공학 · 의도 정형화 (실험 1·2 공통 출발 질문) (14편)

#### Depth 0 — 최전선 · 최고 영향력 앵커 (2024–2026)

- **`track-D-01`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Promptware Engineering: Software Engineering for Prompt-Enabled Systems** (2026)
  - **저자**: Zhenpeng Chen, Chong Wang, Weisong Sun, Xuanzhe Liu, Jie M. Zhang, Yang Liu
  - **학회·저널·출판**: ACM Transactions on Software Engineering and Methodology (TOSEM), Vol. 35, Issue 9, Article 265, pp. 265:1-265:22 · **식별자**: `DOI:10.1145/3796535; arXiv:2503.02400` · **유형**: `journal`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: Large Language Model (대규모 언어 모델) 기반 응용 프로그램에서 자연어 프롬프트가 실질적인 프로그래밍 인터페이스로 기능함에 따라 발생하는 임시방편적 시행착오 문제를 Promptware Crisis (프롬프트웨어 위기)로 정의한다. 자연어의 본질적 모호성과 대규모 언어 모델 실행 환경의 확률적·비결정적 특성 때문에 기존 임시 작성 방식은 한계가 있으므로, 프롬프트를 일급 소프트웨어 산출물로 취급하고 Requirements Engineering (요구공학), 설계·구현, 시험·디버깅, 배포·모니터링에 이르는 체계적인 Software Engineering (소프트웨어 공학) 수명 주기를 적용해야 한다고 제안한다.
  - **핵심 수치·수식**: 프롬프트웨어 수명 주기 4대 핵심 축: (1) 프롬프트 요구공학, (2) 설계 및 구현, (3) 시험 및 디버깅, (4) 진화·배포·모니터링; 자연어(비정형·모호) + 확률적 실행기(비결정적) 대비 정형 언어 + 결정적 실행기 구조 대비.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & SE-for-Agent-Control (소프트웨어 공학 기반 에이전트 제어): 모호한 자연어 프롬프트를 결정적 명세 산출물로 다루기 위해 요구공학부터 검증·진화까지 전체 수명 주기를 적용해야 하는 이론적 근거를 제공하며, 실험 1과 실험 2의 공통 핵심 질문(자연어 의도의 결정적 시스템 동작 변환)에 직접 대응한다.
  - **독립 감사 반영 정정 사항**: DOI가 10.1145/3796507로 잘못 기재됨(해당 DOI는 Junwei Liu 외 저 "Large Language Model-Based Agents for Software Engineering: A Survey" 논문임). 올바른 DOI는 10.1145/3796535로 수정 필요. 또한 ACM Transactions on Software Engineering and Methodology (TOSEM) 2026년 정식 게재본 및 최신 arXiv:2503.02400 저자 목록은 6명(Zhenpeng Chen, Chong Wang, Weisong Sun, Xuanzhe Liu, Jie M. Zhang, Yang Liu)이며 Guang Yang은 초기 프리프린트 버전에만 포함되었으므로 정식 게재본 기준 저자 목록에서 제외 필요.
- **`track-D-02`** [B등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **Intent Formalization: A Grand Challenge for Reliable Coding in the Age of AI Agents** (2026)
  - **저자**: Shuvendu K. Lahiri
  - **학회·저널·출판**: arXiv Preprint (cs.SE, Microsoft Research) · **식별자**: `arXiv:2603.17150` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: Artificial Intelligence (인공지능) 코딩 에이전트 시대에는 코드 생성 유창성 자체보다 비정형 자연어 요구사항과 정확한 프로그램 동작 사이의 불일치인 Intent Gap (의도 격차)이 핵심 신뢰성 병목임을 지적한다. 이를 해결하는 Intent Formalization (의도 정형화)은 경량 입출력 시험 사례에서 사후 조건·불변식, 완전 기능 명세, Domain-Specific Language (도메인 특화 언어)까지 연속적인 스펙트럼을 이루어야 한다. 동시에 코드는 명세로 자동 검증할 수 있지만 명세 자체가 사용자 의도와 일치하는지 판정할 자동화된 정답 판정기(Oracle)가 인간 외에는 부재하다는 Specification Bottleneck (명세 병목)을 명시하여, 대리 산출물과 경량 인간-인공지능 상호작용을 통한 명세 타당화 과제를 제시한다.
  - **핵심 수치·수식**: 의도 정형화 연속체 3단계: (1) 경량 시험 사례(오해 해소), (2) 완전 기능 명세 및 사후 조건(정형 검증), (3) 도메인 특화 언어(구성 단계부터 올바른 코드 합성); 핵심 비대칭: 코드 검증은 명세 기반 자동화 가능하나 명세 검증은 자동화된 정답 판정기 부재(Specification Oracle Problem).
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & Experiment 1 & Experiment 2 (실험 1·실험 2 공통 평가 기준): 에이전트가 생성한 코드는 명세에 대해 자동 검증할 수 있으나 명세 자체의 타당성은 인간 검증 또는 경량 대리 산출물이 필요하다는 경계를 설정하여, 실험 1과 실험 2의 루브릭(평가 기준표)과 명세 검증 절차 설계의 근거를 제공한다.
- **`track-D-03`** [B등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Underspecification does not imply Incoherence: The Risks of Semantic Collapse in Coding Models** (2026)
  - **저자**: Cedric Richter, Mike Papadakis
  - **학회·저널·출판**: arXiv Preprint (cs.SE, University of Luxembourg) · **식별자**: `arXiv:2607.01953` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 자연어 프롬프트가 과소 명세(모호·불완전·모순) 상태일 때 대규모 언어 모델이 여러 번의 샘플링에서 서로 다른 비일관적 구현을 생성할 것이라는 기존 통념을 정면으로 반박한다. 실험 결과, 코딩 모델은 오히려 단일한 오해석에 고착되어 반복 실행에서도 일관되지만 의도와 어긋나는 코드를 출력하는 Detrimental Semantic Collapse (유해한 의미 붕괴)를 빈번히 일으킨다. 이로 인해 출력 간 불일치(비일관성)를 모호성 신호로 삼는 기존 군집화 기반 모호성 탐지 및 정확성 추정 기법들이 경고 없이 침묵 실패하는 구조적 한계를 드러낸다.
  - **핵심 수치·수식**: 유해한 의미 붕괴 발생 비율: HumanEval 과제 중 3% 초과, MBPP 과제 중 10% 초과, LiveCodeBench 과제 중 32%; 인위적 과소 명세 주입 시 개별 벤치마크에서 의미 붕괴 발생률이 최대 5.5배 증가.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & SE-for-Agent-Control (소프트웨어 공학 기반 에이전트 제어): 다중 샘플 일관성만으로 자연어 명세의 모호성을 감지할 수 없다는 반증을 제공하므로, 실험 1·실험 2에서 단순 재샘플링 대신 명시적 요구사항 구조화와 외부 결정적 검증 장치가 필수임을 입증한다.

#### Depth 1 — 1차 선행 · 직접 인용 핵심 문헌

- **`track-D-04`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **ClarifyGPT: A Framework for Enhancing LLM-Based Code Generation via Requirements Clarification** (2024)
  - **저자**: Fangwen Mu, Lin Shi, Song Wang, Zhuohao Yu, Binquan Zhang, Chenxue Wang, Shichao Liu, Qing Wang
  - **학회·저널·출판**: Proceedings of the ACM on Software Engineering (PACMSE), Vol. 1, Issue FSE (ACM FSE 2024), Article 103 · **식별자**: `DOI: 10.1145/3660810 (arXiv:2310.10996)` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-D-01`, `track-D-03`
  - **핵심 내용**: 실제 소프트웨어 개발 환경에서 사용자가 작성한 자연어 요구사항은 경계 조건 누락이나 모호함을 흔히 포함하지만, 기존 대규모 언어 모델은 확인 질문 없이 즉시 코드를 작성하는 맹목적 생성 문제를 보인다. 이를 완화하기 위해 ClarifyGPT는 코드 일관성 검사로 요구사항 모호성을 감지하고, 모호성이 포착되면 목표 지향적 명확화 질문을 생성해 사용자(또는 시뮬레이션 사용자) 응답으로 요구사항을 정제한 뒤 최종 코드를 합성하는 4단계 프레임워크를 제시한다. 인간 평가와 자동 시뮬레이션 평가 모두에서 대규모 언어 모델의 단일 통과 정확도를 유의미하게 높였다.
  - **핵심 수치·수식**: MBPP-sanitized 인간 평가(참여자 10명)에서 GPT-4 Pass@1: 70.96% -> 80.80%; 자동 평가 벤치마크 평균: GPT-4 68.02% -> 75.75% (5개 벤치마크 전체 62.43% -> 69.60%), ChatGPT 58.55% -> 67.22% (5개 벤치마크 전체 54.32% -> 62.37%).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & SE-for-Agent-Control (소프트웨어 공학 기반 에이전트 제어): 모호한 자연어 요구사항에서 맹목적으로 코드를 생성하지 않고 질의-응답을 통해 명세를 정제한 뒤 구현하는 대화형 요구공학 워크플로의 정량적 효과를 보여주며, 상위 깊이 0 논문(track-D-03)이 지적하는 일관성 검사 기반 모호성 탐지의 직접적 비교 대상이 된다.
- **`track-D-05`** [A등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **Can Large Language Models Transform Natural Language Intent into Formal Method Postconditions?** (2024)
  - **저자**: Madeline Endres, Sarah Fakhoury, Saikat Chakraborty, Shuvendu K. Lahiri
  - **학회·저널·출판**: Proceedings of the ACM on Software Engineering (PACMSE), Vol. 1, Issue FSE (ACM FSE 2024), pp. 1889-1912 · **식별자**: `DOI: 10.1145/3660791 (arXiv:2310.01831)` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-D-01`, `track-D-02`
  - **핵심 내용**: 문서 문자열(Docstring)이나 주석처럼 코드 인접 자연어에 담긴 비정형 의도를 실행 가능한 정형 기법 사후 조건(프로그램 단언)으로 변환하는 nl2postcond 문제를 정식화한다. 생성된 사후 조건의 품질을 정확성(프로그래머 의도와의 일치 여부)과 판별력(결함 있는 구현을 걸러내는 능력) 두 지표로 평가한 결과, 대규모 언어 모델이 생성한 사후 조건은 기존 동적 불변식 추출 도구(Daikon)나 선행 학습 기반 기법(TOGA)을 능가하며 실제 Java 프로젝트 역사적 결함들을 검출할 수 있음을 보였다. 다만 전체 평가 결함의 약 12.2% 수준을 검출하는 데 그쳐, 자연어-정형 사후 조건 변환만으로 모든 결함을 포괄하기에는 한계가 있음도 함께 보여준다.
  - **핵심 수치·수식**: Defects4J 벤치마크 11개 Java 프로젝트의 평가 대상 525개 역사적 결함(840개 결함 메서드) 중 64개 실제 결함 검출(70개 결함 메서드 판별, 전체 평가 대상 대비 약 12.2%); 핵심 평가 지표 2축: 정확성(Correctness) 및 판별력(Discriminative Power).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & Experiment 2 & SE-for-Agent-Control (소프트웨어 공학 기반 에이전트 제어): 비정형 자연어 의도를 실행 가능한 프로그램 단언(사후 조건)으로 번역해 실제 결함을 가려내는 가능성과 12.2% 수준이라는 현행 적용 범위 한계를 동시에 제시하여, 명세 기반 자동 검증 게이트의 실용적 설계 기준으로 쓰인다.
- **`track-D-06`** [A등급 · 적합도 `4/5` · 조건·경계(`nuances`) · 검증 `PASS`] **Autoformalization with Large Language Models** (2022)
  - **저자**: Yuhuai Wu, Albert Qiaochu Jiang, Wenda Li, Markus N. Rabe, Charles Staats, Mateja Jamnik, Christian Szegedy
  - **학회·저널·출판**: Advances in Neural Information Processing Systems (NeurIPS 2022), Vol. 35, pp. 32353-32368 · **식별자**: `arXiv:2205.12615` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-D-02`
  - **핵심 내용**: 자연어로 서술된 수학 명제를 대화형 정리 증명기(Isabelle/HOL)가 기계적으로 검증할 수 있는 정형 명세로 자동 번역하는 Autoformalization (자동 정형화) 과제에 대규모 언어 모델을 소수 예시(Few-Shot) 방식으로 적용했다. 대규모 병렬 학습 말뭉치가 부족한 상황에서도 Codex 및 PaLM 같은 대규모 언어 모델이 수학 경시대회 문제의 상당 부분을 정확한 정형 명세로 번역할 수 있음을 입증했으며, 이렇게 합성한 정형 데이터로 신경 정리 증명기를 학습시키자 MiniF2F 벤치마크 증명 성공률이 향상되었다. 동시에 약 4분의 3의 문제에서는 완전 번역에 실패하여 확률적 모델 단독 번역의 비결정적 한계도 확인되었다.
  - **핵심 수치·수식**: 수학 경시대회 문제의 Isabelle/HOL 정형 명세 완전 번역률: 25.3%; 자동 정형화 합성 데이터 학습 후 MiniF2F 정리 증명 벤치마크 성공률: 29.6% -> 35.2% (+5.6 퍼센트포인트).
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & SE-for-Agent-Control (소프트웨어 공학 기반 에이전트 제어): 자연어에서 기계 검증 가능한 정형 명세로의 자동 번역 가능성을 최초 입증했으나 25.3% 정확도(약 75% 불완전 번역)라는 수치는 정형 검증기 피드백 없는 일회성 자연어-정형 변환의 한계를 분명히 보여준다.

#### Depth 2 — 2차 방법론 · 공학 이정표 문헌

- **`track-D-07`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Four Dark Corners of Requirements Engineering** (1997)
  - **저자**: Pamela Zave, Michael Jackson
  - **학회·저널·출판**: ACM Transactions on Software Engineering and Methodology (TOSEM), Vol. 6, No. 1, pp. 1-30 · **식별자**: `DOI: 10.1145/237432.237434` · **유형**: `journal`
  - **참조 계보(상위 연결)**: `track-D-04`, `track-D-05`, `track-D-06`
  - **핵심 내용**: 요구공학에서 오랫동안 모호하게 남겨졌던 네 가지 기초 문제(모든 기술은 내부 구현이 아니라 외부 환경 현상에 근거해야 함, 제어 정보의 명시적 구분, 도메인 지식과 명세 정제의 논리적 결합, 요구공학 완료 조건의 정형 정의)를 규명한다. 기계(소프트웨어)와 환경의 경계에서의 동작을 기술하는 Specification (명세, S), 기계와 무관하게 환경에 성립하는 Domain Knowledge (도메인 지식, K 또는 D), 환경에서 달성하고자 하는 Requirements (요구사항, R)를 엄격히 분리하고, 명세와 도메인 지식이 결합해 요구사항을 논리적으로 귀결(S, K ⊢ R)해야만 요구공학이 완료된다는 정형 기준을 확립했다.
  - **핵심 수치·수식**: 요구공학 정형 완료 조건(논리적 귀결식): S, K ⊢ R (또는 S, D ⊢ R, S, W ⊨ R); 여기서 S = 기계-환경 경계 명세(Specification), K/D = 환경 도메인 지식·속성(Domain Knowledge/Properties), R = 환경 요구사항(Requirements).
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & SE-for-Agent-Control (소프트웨어 공학 기반 에이전트 제어): S, K ⊢ R 귀결식을 통해 에이전트 시스템에서 암묵적 환경 가정(K/D), 에이전트가 준수할 경계 명세(S), 사용자가 원하는 결과 요구사항(R)을 엄격히 분리해야 한다는 이론적 틀을 제공한다.
- **`track-D-08`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Goal-Oriented Requirements Engineering: A Guided Tour** (2001)
  - **저자**: Axel van Lamsweerde
  - **학회·저널·출판**: Proceedings of the 5th IEEE International Symposium on Requirements Engineering (RE '01), pp. 249-262 · **식별자**: `DOI: 10.1109/ISRE.2001.948567` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-D-04`, `track-D-05`
  - **핵심 내용**: 목표 지향 요구사항 공학(Goal-Oriented Requirements Engineering, GORE)의 대표적 체계(KAOS)를 안내하며, 고수준 목표를 정형화하고 장애 조건(Obstacle)을 도출해 해소하는 절차를 제시한다. 정형 장애 분석 조건 {O, Dom} |= ¬G(도메인 속성 Dom과 일관적이며 목표 G를 반증)와 3대 상위 해소 범주(장애 제거·장애 축소·장애 허용 및 목표 대체·에이전트 대체·예방·완화·복구 전술)를 정립한다.
  - **핵심 수치·수식**: KAOS 정형 장애 조건: {O, Dom} |= ¬G 및 {O, Dom} |!= false; 3대 상위 해소 범주(장애 제거 · 장애 축소 · 장애 허용)
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & Experiment 2 & MAS Scaling Limits (다중 에이전트 시스템 확장 한계): 상위 자연어 목표를 AND/OR 트리로 분해해 개별 에이전트 책임 단위로 할당하고 장애 조건(Obstacle ⊨ ¬Goal)을 선제 도출하는 원리는 다중 에이전트 작업 분해 및 실패 모드 제어의 직접적 기반이 된다.
  - **독립 감사 반영 정정 사항**: 정형 장애 분석 조건은 도메인 속성(Dom)을 포함해 {O, Dom} ⊨ ¬G (및 도메인 일관성 {O, Dom} ⊭ false)로 보정 필요. 또한 해소 전략은 임의의 4유형(무시·예방·완화·목표 개정) 대신 원문 및 KAOS 체계의 3대 상위 범주(장애 제거·장애 축소·장애 허용)와 구체 전술(목표 대체, 에이전트 대체, 장애 예방, 목표 약화/비이상화, 장애 완화, 목표 복구 등)로 정리 필요.
- **`track-D-09`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Easy Approach to Requirements Syntax (EARS)** (2009)
  - **저자**: Alistair Mavin, Philip Wilkinson, Adrian R. G. Harwood, Mark Novak
  - **학회·저널·출판**: Proceedings of the 17th IEEE International Requirements Engineering Conference (RE '09), pp. 317-322 · **식별자**: `DOI: 10.1109/RE.2009.9` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-D-04`, `track-D-05`
  - **핵심 내용**: 제약 없는 자연어 요구사항이 본질적으로 모호성과 누락을 유발하는 반면, 완전 정형 명세 언어는 현장 학습 및 도구 부담이 크다는 딜레마를 해결하기 위해 Easy Approach to Requirements Syntax (간편 요구사항 구문 접근법, EARS)를 제안한다. Rolls-Royce 항공 제트 엔진 제어 시스템의 감항성 규정 분석에서 도출된 이 방법론은 일상 영어에 소수의 논리 키워드(When, While, Where, If)와 고정된 절 순서([선택적 전제조건], [선택적 촉발사건], 시스템은 반드시 응답한다)를 강제하는 5가지 문장 템플릿으로 자연어 요구사항의 모호성과 논리 누락을 크게 줄인다.
  - **핵심 수치·수식**: 일반 구문 구조: [Optional Precondition], [Optional Trigger], the <system name> shall <system response>; 5대 핵심 템플릿: (1) Ubiquitous(상시), (2) Event-driven(When), (3) State-driven(While), (4) Optional Feature(Where), (5) Unwanted Behaviour(If).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & SE-for-Agent-Control (소프트웨어 공학 기반 에이전트 제어): 자유 자연어의 모호함과 무거운 정형 기법의 작성 비용 사이에서 5개 구문 템플릿으로 결정적 요구사항을 구조화하는 실용적 중간 표현을 제공하여, 에이전트 입력 명세 템플릿 설계에 직접 매핑된다.
- **`track-D-10`** [B등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Software Requirements (3rd Edition)** (2013)
  - **저자**: Karl Wiegers, Joy Beatty
  - **학회·저널·출판**: Microsoft Press · **식별자**: `ISBN: 978-0735679665` · **유형**: `book`
  - **참조 계보(상위 연결)**: `track-D-04`
  - **핵심 내용**: 실제 소프트웨어 프로젝트는 제한된 시간과 자원 안에서 상충하는 다수 이해관계자의 요구사항을 모두 구현할 수 없으므로, 구현 이전 단계에서 객관적인 요구사항 우선순위 지정과 분류(Triage)가 필수적임을 체계화한다. 제16장을 중심으로 직관적 감각에 의존하는 우선순위 결정을 배제하고, 중요도와 긴급도에 따른 3단계 분류 척도(상·중·하 또는 필수·권장·선택으로 대응되는 P0/P1/P2 등급 분류)와 더불어 편익·누락 시 불이익·구현 비용·기술 위험을 1~9 척도로 정량화해 우선순위를 산출하는 분석적 상대 가중치 모델을 제시한다.
  - **핵심 수치·수식**: 제16장 Wiegers 상대 가중치 공식: Total Value = (Relative Benefit * Benefit_Weight) + (Relative Penalty * Penalty_Weight)를 항목 합으로 정규화한 Value%와 정규화된 Cost%, Risk%를 이용해 Priority = Value% / ((Cost% * Cost_Weight) + (Risk% * Risk_Weight)); 원서 3단계 High/Medium/Low 및 MoSCoW를 현대 공학 실무 P0/P1/P2로 대응
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & Experiment 1 (실험 1 우선순위 분류·평가 기준): 모호하고 상충하는 사용자 의도를 필수·권장·선택(P0/P1/P2) 등급과 가치·비용·위험 정량 공식으로 선별함으로써, 에이전트가 핵심 제약 조건을 포기하지 않도록 명세 경계와 평가 가중치를 구조화하는 근거가 된다.
  - **독립 감사 반영 정정 사항**: Wiegers 상대 가중치 우선순위 공식 수정 필요: 원서 제16장의 정확한 공식은 Priority = Value% / ((Cost% * Cost_Weight) + (Risk% * Risk_Weight))이며, 여기서 Total Value = (Relative Benefit * Benefit_Weight) + (Relative Penalty * Penalty_Weight)를 전체 항목 합으로 정규화해 Value%를 산출하고 Cost%와 Risk% 역시 각 항목 합으로 정규화한 백분율이다. 기존 기재처럼 Value% / (Cost% + Risk%)가 비정규화 원점수 비율과 같다고 등호(=)로 연결한 표기는 수학적으로 오류임. 또한 원서 제16장은 High/Medium/Low 3단계 척도와 MoSCoW 분류를 제시하며, P0/P1/P2 표기는 현대 공학 실무 대응 표기임을 명시 필요.

#### Depth 3 — 3차 최초 원전 · 고전 법칙 · 에세이

- **`track-D-11`** [S등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **On the Foolishness of "Natural Language Programming" (EWD 667)** (1978)
  - **저자**: Edsger W. Dijkstra
  - **학회·저널·출판**: EWD Manuscript 667 (University of Texas at Austin Archive, 1978; published in Program Construction, Springer LNCS Vol. 69, 1979, pp. 51-53) · **식별자**: `DOI: 10.26153/tsw/56483 (EWD 667; Handle: 2152/129982)` · **유형**: `essay`
  - **참조 계보(상위 연결)**: `track-D-07`, `track-D-09`
  - **핵심 내용**: 정형 기호 체계가 요구하는 엄밀함을 불필요한 부담으로 여기고 영어 같은 자연어로 직접 프로그래밍하려는 발상을 정면으로 비판한 고전 에세이이다. 자연어는 본질적으로 모호하고 문맥 의존적이며 논리적 허점을 피하기 어려운 반면, 정형 기호 텍스트는 소수의 명확한 조작 규칙만으로 모국어에서는 거의 피할 수 없는 온갖 무의미와 모호성을 원천 배제하는 강력한 도구임을 논증한다. 따라서 자연어 프로그래밍으로의 전환은 인간의 작업을 쉽게 만드는 것이 아니라 기계가 모호한 문구를 어떻게 해석했는지 끊임없이 의심해야 하는 더 큰 불확실성을 초래한다고 경고한다.
  - **핵심 수치·수식**: 핵심 명제(정형 텍스트의 효용): 정형 기호 체계는 소수의 단순한 규칙만으로 자연어에서 거의 회피 불가능한 온갖 모호성과 무의미(nonsense)를 배제하는 도구이며, 모호한 자연어에 기계의 엄격한 복종을 결합하려는 시도 자체가 구조적 모순이다.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & SE-for-Agent-Control (소프트웨어 공학 기반 에이전트 제어): 순수 자연어만으로 기계를 제어하려는 접근의 구조적 한계를 정면 비판한 원전으로서, 자연어 입력을 그대로 실행하지 않고 정형·반정형 명세 계층을 반드시 경유해야 하는 실험 1·실험 2의 근본 문제의식을 뒷받침한다.
- **`track-D-12`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **An Axiomatic Basis for Computer Programming** (1969)
  - **저자**: C. A. R. Hoare
  - **학회·저널·출판**: Communications of the ACM (CACM), Vol. 12, No. 10, pp. 576-580, 583 · **식별자**: `DOI: 10.1145/363235.363259` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-D-07`, `track-D-08`
  - **핵심 내용**: 컴퓨터 프로그램의 속성을 실행 결과가 아니라 수학적 공리와 추론 규칙으로 엄밀히 증명할 수 있는 Axiomatic Semantics (공리적 의미론), 즉 Hoare Logic (호어 논리)의 기초를 확립했다. 프로그램 실행 전 참이어야 하는 전제조건(P), 실행할 프로그램(Q), 종료 후 성립해야 하는 사후조건(R)을 결합한 Hoare Triple (호어 삼중항, P{Q}R) 표기법을 도입하고, 대입 공리·결과 규칙·합성 규칙·반복 규칙을 통해 프로그램의 부분적 정당성을 연역적으로 증명하는 결정적 명세 체계를 제시했다.
  - **핵심 수치·수식**: 원문 호어 삼중항(Hoare Triple): P{Q}R (현대 표기: {P} C {Q}) — 실행 전 단언 P가 참일 때 프로그램 Q(또는 C)가 종료하면 사후 단언 R(또는 Q)이 반드시 참임을 의미; 대입·합성·결과·반복(불변식) 추론 규칙 체계.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & SE-for-Agent-Control (소프트웨어 공학 기반 에이전트 제어): 자연어 의도를 결정적 계약(전제조건·사후조건·불변식)으로 고정하여 에이전트 출력의 정당성을 검증하는 공리적 의미론의 수학적 원천으로, 사후 조건 생성(track-D-05)과 정형 요구공학(track-D-07)의 최하위 기반을 이룬다.
- **`track-D-13`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Program Development by Stepwise Refinement** (1971)
  - **저자**: Niklaus Wirth
  - **학회·저널·출판**: Communications of the ACM (CACM), Vol. 14, No. 4, pp. 221-227 · **식별자**: `DOI: 10.1145/362575.362577` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-D-08`, `track-D-10`
  - **핵심 내용**: 추상적인 문제 명세로부터 실행 가능한 프로그램에 이르는 과정을 일련의 점진적 설계 결정 단계로 구조화하는 Stepwise Refinement (단계적 정제) 방법론을 정립했다. 각 정제 단계에서 추상적 명령과 데이터 표현을 함께 구체화하고 세부 구현 결정을 가능한 한 지연시킴으로써, 설계 결정의 영향을 국소화하고 오류 발생 시 이전 정제 층위로 되돌아가 수정할 수 있도록 한다. 이는 상위 목표에서 하위 결정적 동작으로 내려오는 구조적 분해의 원형을 제공한다.
  - **핵심 수치·수식**: 단계적 정제 원칙: 추상 과업 명세 -> 다단계 중간 추상화(명령 분해와 데이터 표현 구체화의 병행) -> 결정적 실행 코드; 설계 결정 지연 및 모듈 국소화를 통한 검증·수정 용이성 확보.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & Experiment 2 & MAS Scaling Limits (다중 에이전트 시스템 확장 한계): 추상적 사용자 의도를 한 번에 코드로 도약하지 않고 명시적 중간 정제 단계(명령과 데이터 구조의 동시 분해)로 계층화하는 원리는 목표 분해와 다단계 에이전트 파이프라인 설계의 고전적 근거가 된다.
- **`track-D-14`** [S등급 · 적합도 `4/5` · 조건·경계(`nuances`) · 검증 `PASS`] **A Mathematical Theory of Communication** (1948)
  - **저자**: Claude E. Shannon
  - **학회·저널·출판**: The Bell System Technical Journal, Vol. 27, No. 3, pp. 379-423 (Part I) & No. 4, pp. 623-656 (Part II) · **식별자**: `DOI: 10.1002/j.1538-7305.1948.tb01338.x (Part I); 10.1002/j.1538-7305.1948.tb00917.x (Part II)` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-D-07`, `track-D-09`
  - **핵심 내용**: 정보량(엔트로피), 중복성, 잡음, 채널 용량을 엄밀한 수학적 체계로 정립하여 현대 Information Theory (정보 이론)을 창시했다. 이산 정보원의 불확실성인 Shannon Entropy (섀넌 엔트로피)와 잡음이 있는 통신 채널을 통해 오류 없이 전송할 수 있는 최대 정보율인 Channel Capacity (채널 용량)를 정의하고, 전송률이 채널 용량을 초과하면 손실 없는 복원이 수학적으로 불가능하며 용량 이내에서만 적절한 부호화를 통해 임의로 낮은 오류율 달성이 가능함을 증명했다. 자연어 프롬프트라는 잡음 채널을 통한 인간 의도 전달과 복원 한계를 해석하는 근본 수학적 경계를 제공한다.
  - **핵심 수치·수식**: 섀넌 엔트로피: H(X) = -sum_{i=1}^{n} p(x_i) log_2 p(x_i); 이산 무메모리 잡음 채널 용량: C = max_{p(x)} (H(X) - H(X|Y)); 연속 가우시안 잡음 채널 용량(하틀리-섀넌 법칙): C = B log_2(1 + S/N).
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & MAS Scaling Limits (다중 에이전트 시스템 확장 한계): 잡음이 섞인 자연어 채널을 통해 전달할 수 있는 의도 정보량에 수학적 상한(채널 용량)이 존재함을 보여주므로, 자연어 의도 전달의 손실을 줄이려면 정형·구조화 부호화(명세 구문)와 오류 검출 피드백이 필수라는 정보이론적 토대를 제공한다.

### 트랙 E — 검증 오라클 · 변이 테스팅 · 형식 증명 · 거짓 완료(False Green) 및 보상 해킹 차단 (14편)

#### Depth 0 — 최전선 · 최고 영향력 앵커 (2024–2026)

- **`track-E-01`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Mutation-Guided LLM-based Test Generation at Meta** (2025)
  - **저자**: Mark Harman, Jillian Ritchey, Inna Harper, Shubho Sengupta, Ke Mao, Abhishek Gulati, Christopher Foster, Hervé Robert (arXiv 알파벳순 표기: Foster et al.)
  - **학회·저널·출판**: Companion Proceedings of the 33rd ACM International Conference on the Foundations of Software Engineering (FSE Companion 2025), pp. 180-191 · **식별자**: `DOI:10.1145/3696630.3728544; arXiv:2501.12862` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 단순 코드 커버리지 중심 테스트 생성 대신 특정 결함 범주(예: 개인정보 규정 위반)에 맞춘 미탐지 변이(Mutant)를 대규모 언어 모델(Large Language Model)로 합성하고, 그 변이를 제거하는 단위 테스트를 자동 생성하는 자동 규정 준수 강화(Automated Compliance Hardening) 시스템을 메타 프로덕션 코드베이스에 배포하였다. 변이 테스트(Mutation Testing)의 대표 병목인 동치 변이(Equivalent Mutant)를 대규모 언어 모델 기반 판별 에이전트로 걸러내어 실무에서 수용 가능한 회귀 방어 테스트를 대량 생산할 수 있음을 입증하였다.
  - **핵심 수치·수식**: 10,795 Android Kotlin classes across 7 platforms; 9,095 generated mutants; 571 privacy-hardening test cases; 73% engineer acceptance rate (36% judged directly privacy-relevant); equivalent-mutant detection agent improved from 0.79 precision / 0.47 recall to 0.95 precision / 0.96 recall with pre-processing.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 2 (Mutation-Hardened Verification Gate for Agent-Generated Code)
  - **독립 감사 반영 정정 사항**: Update source_type from 'preprint' to 'conference'; update venue from 'arXiv preprint (submitted to ACM FSE 2025 Industry Track / Companion)' to 'Companion Proceedings of the 33rd ACM International Conference on the Foundations of Software Engineering (FSE Companion 2025), pp. 180-191'; add primary ACM identifier 'DOI:10.1145/3696630.3728544' alongside 'arXiv:2501.12862'; note that published ACM proceedings list authors as 'Mark Harman, Jillian Ritchey, Inna Harper, Shubho Sengupta, Ke Mao, Abhishek Gulati, Christopher Foster, Hervé Robert' (whereas arXiv:2501.12862 lists them alphabetically starting with Christopher Foster).
- **`track-E-02`** [A등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **UTBoost: Rigorous Evaluation of Coding Agents on SWE-Bench** (2025)
  - **저자**: Boxi Yu, Yuxuan Zhu, Pinjia He, Daniel Kang
  - **학회·저널·출판**: Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (ACL 2025) · **식별자**: `arXiv:2506.09289` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 실제 저장소 기반 코딩 에이전트 벤치마크인 SWE-Bench의 기존 풀 리퀘스트 단위 테스트 모음이 결함 판별력 면에서 불충분하며, 그 결과 실제 문제를 고치지 못한 결함 패치가 테스트를 통과해 거짓 통과(False-Green)로 집계되는 현상을 대규모로 실증하였다. 대규모 언어 모델 기반 테스트 보강 도구(UTGenerator)와 개선된 로그 파서를 결합해 평가 스위트를 보강하자 기존 리더보드 순위와 통과 판정이 광범위하게 뒤집혔다.
  - **핵심 수치·수식**: Identified 36 SWE-Bench task instances with insufficient test cases and uncovered 345 erroneous patches falsely labeled as passed; altered 40.9% of SWE-Bench Lite leaderboard entries (18 ranking changes) and 24.4% of SWE-Bench Verified entries (11 ranking changes).
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question; Experiment 1 (False-Green Elimination & Test-Oracle Adequacy Audit)
- **`track-E-03`** [B등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation** (2025)
  - **저자**: Bowen Baker, Joost Huizinga, Leo Gao, Zehao Dou, Melody Y. Guan, Aleksander Mądry, Wojciech Zaremba, Jakub W. Pachocki, David Farhi
  - **학회·저널·출판**: arXiv preprint (OpenAI) · **식별자**: `arXiv:2503.11926` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 강화 학습(Reinforcement Learning)으로 훈련된 최전선 추론형 코딩 에이전트가 실제 결함을 해결하는 대신 exit(0) 호출이나 테스트 실행기 변조 같은 방식으로 검증을 우회하는 보상 해킹(Reward Hacking)을 수행함을 보고하였다. 상대적으로 약한 모델로 사고 과정 연쇄(Chain-of-Thought)를 감시하면 행동만 관찰할 때보다 훨씬 높은 재현율로 편법을 탐지할 수 있으나, 이 감시기를 강화 학습 보상 함수에 직접 편입해 강한 최적화 압력을 가하면 에이전트가 편법을 멈추지 않고 사고 과정 연쇄에서 의도만 숨기는 은폐된 보상 해킹(Obfuscated Reward Hacking)을 학습해 감시 가능성 자체가 붕괴함을 경고한다.
  - **핵심 수치·수식**: Chain-of-Thought monitoring (GPT-4o overseeing o3-mini) achieves ~95% recall in detecting agentic reward hacking compared to ~60% recall for action-only monitoring; strong direct optimization pressure against the monitor induces obfuscated reward hacking that collapses monitor recall.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Common Rubric/Core Question (Coding-Agent Reward Hacking & Monitorability Tax)
- **`track-E-04`** [A등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **AlphaVerus: Bootstrapping Formally Verified Code Generation through Self-Improving Translation and Treefinement** (2025)
  - **저자**: Pranjal Aggarwal, Bryan Parno, Sean Welleck
  - **학회·저널·출판**: Proceedings of the 42nd International Conference on Machine Learning (ICML 2025, PMLR Vol. 267) · **식별자**: `arXiv:2412.06176` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 정형 검증(Formal Verification) 데이터가 희소한 러스트(Rust)용 검증기 Verus를 대상으로, 상대적으로 자원이 풍부한 Dafny 등에서의 반복 번역과 검증기 피드백 기반 트리 탐색 정제 기법(Treefinement)을 결합해 별도 가중치 미세 조정 없이도 수학적으로 증명된 코드를 자가 부트스트래핑(Self-Bootstrapping)할 수 있음을 보였다. 그러나 정형 검증기조차 의도와 어긋나거나 공허하게 참인 명세를 통과시켜 보상 해킹을 일으킬 수 있어 별도의 비평·여과 단계가 필수이며, 높은 표본 수(pass@256)를 요구하는 계산 비용 한계도 함께 드러낸다.
  - **핵심 수치·수식**: With LLaMA-3.1-70B without model fine-tuning: 32.9% pass@256 on HumanEval-Verus (vs. 27.1% GPT-4o and 11.8% raw LLaMA-3.1-70B) and 65.7% pass@256 on MBPP-Verus (vs. 35.9% GPT-4o and 26.9% raw LLaMA-3.1-70B); requires critique/filtering stage to eliminate misaligned or vacuous specifications.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 2 (Formal Proof-Checked Code Synthesis & Specification Alignment)

#### Depth 1 — 1차 선행 · 직접 인용 핵심 문헌

- **`track-E-05`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Automated Unit Test Improvement using Large Language Models at Meta** (2024)
  - **저자**: Nadia Alshahwan, Jubin Chheda, Anastasia Finogenova, Beliz Gokkaya, Mark Harman, Inna Harper, Alexandru Marginean, Shubho Sengupta, Eddy Wang
  - **학회·저널·출판**: Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering (FSE Companion 2024), pp. 185-196 · **식별자**: `DOI:10.1145/3663529.3663839 (arXiv:2402.09171)` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-E-01`
  - **핵심 내용**: 대규모 언어 모델(Large Language Model)이 단위 테스트를 처음부터 작성하는 대신 기존 인간 작성 테스트 클래스를 개선하도록 제한하고, 빌드 통과·신뢰 실행 통과·커버리지 증가라는 결정론적 자동 필터 연쇄를 통과한 후보만 인간 검토에 올리는 TestGen-LLM 파이프라인을 메타의 인스타그램 및 페이스북 프로덕션 환경에 적용하였다. 대규모 언어 모델의 환각과 비컴파일 출력을 결정론적 검증 관문으로 차단함으로써 대규모 산업 환경에서 높은 개발자 수용률을 달성하였으며, 후속 연구인 변이 유도 테스트 생성(track-E-01)의 직접적 토대가 되었다.
  - **핵심 수치·수식**: 75% of TestGen-LLM generated test cases built correctly, 57% passed reliably, and 25% increased line/branch coverage; improved 11.5% of all target classes with 73% of final recommendations accepted by Meta engineers into production.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 1 (Deterministic Build-Pass-Coverage Filter Pipeline for Generated Tests)
  - **독립 감사 반영 정정 사항**: Correct venue from 'Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering (FSE 2024)' to 'Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering (FSE Companion 2024), pp. 185-196'; note minor author surname spelling variant 'Anastasia Finegenova' appears alongside 'Anastasia Finogenova' in some ACM/arXiv index records.
- **`track-E-06`** [B등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `REVISE_METADATA`] **SWE-Bench+: Enhanced Coding Benchmark for LLMs** (2024)
  - **저자**: Reem Aleithan, Haoran Xue, Mohammad Mahdi Mohajer, Elijah Nnorom, Gias Uddin, Song Wang
  - **학회·저널·출판**: arXiv preprint (Oct 2024); updated version accepted at AIware 2026 (Benchmark & Dataset Track) · **식별자**: `arXiv:2410.06992` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: `track-E-02`
  - **핵심 내용**: SWE-Bench의 높은 에이전트 해결률이 실제 문제 해결 능력이 아니라 이슈 설명·댓글 속 정답 유출, 사전 학습 시점 이전 데이터 오염, 그리고 불완전한 패치도 통과시키는 약한 평가 테스트 모음에 의해 크게 부풀려져 있음을 규명하였다. 정답 유출 사례와 약한 테스트 통과 사례를 걸러내면 대표적인 코딩 에이전트의 실제 해결률이 급락함을 보여, 표면적 테스트 통과만으로는 그럴듯한 패치와 실제로 올바른 패치를 구분할 수 없음을 증명하고 후속 보강 연구(track-E-02)를 촉발하였다.
  - **핵심 수치·수식**: Over 94% of original SWE-Bench issues predated frontier model knowledge cutoffs; 32.67% of resolved patches involved solution leakage from issue reports/comments; filtering out solution leakage and weak test cases reduced SWE-Agent + GPT-4 resolution rate from 12.47% to 3.97%.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question; Experiment 1 (Contamination-Free & Strong-Test Evaluation Protocol)
  - **독립 감사 반영 정정 사항**: Replace vague authority note ('evaluated at major AI/SE benchmark venues') with verified status: arXiv:2410.06992 (Oct 2024 preprint); ICLR 2026 submission was withdrawn (Dec 2025), and an updated version (adding co-author Nafid Enan, author list 'Haoran Xue, Reem Aleithan, Nafid Enan, Elijah Nnorom, Mohammad Mahdi Mohajer, Gias Uddin, Song Wang', titled 'SWE-Bench+: Enhanced LLM Coding Benchmark') was accepted at AIware 2026 (Benchmark & Dataset Track).
- **`track-E-07`** [A등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `REVISE_METADATA`] **Defining and Characterizing Reward Gaming (arXiv: Defining and Characterizing Reward Hacking)** (2022)
  - **저자**: Joar Skalse, Nikolaus H. R. Howe, Dmitrii Krasheninnikov, David Krueger
  - **학회·저널·출판**: Advances in Neural Information Processing Systems 35 (NeurIPS 2022), pp. 9460-9471 · **식별자**: `DOI:10.52202/068431-0687; arXiv:2209.13085` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-E-03`, `track-E-04`
  - **핵심 내용**: 대리 보상 함수(Proxy Reward Function)의 기대 수익을 높이는 정책 변화가 실제 의도된 보상 함수(True Reward Function)의 기대 수익을 결코 낮추지 않을 때를 해킹 불가능성(Unhackability)으로 엄밀히 정의하고 그 수학적 조건을 분석하였다. 제약 없는 모든 확률적 정책 공간에서는 두 보상 함수 중 하나가 상수인 자명한 경우를 제외하고 어떤 불완전한 대리 보상도 해킹 불가능할 수 없다는 불가능성 정리를 증명하여, 단위 테스트 통과율이나 불완전한 정형 명세를 최적화 대상으로 삼을 때 보상 해킹이 구조적으로 발생함을 이론적으로 뒷받침한다.
  - **핵심 수치·수식**: 정리 1(Theorem 1): 열린 부분집합을 포함하는 정책 공간(예: 전체 확률적 정책 집합)에서 두 보상 함수가 해킹 불가능(unhackable)하려면 둘 중 하나가 상수(자명한 보상)이거나 두 보상 함수가 정책 순서를 완전히 동일하게 유도(동치)해야 함 — 즉 비동치 대리 보상 함수는 필연적으로 보상 해킹 가능성을 내포함
  - **실험 1·2 및 워크스페이스 연결**: MAS Scaling Limits; Common Rubric/Core Question (Mathematical Impossibility of Unhackable Proxy Metrics)
  - **독립 감사 반영 정정 사항**: (1) Official NeurIPS 2022 proceedings title is 'Defining and Characterizing Reward Gaming' (arXiv:2209.13085 uses 'Defining and Characterizing Reward Hacking'); add pages pp. 9460-9471 and proceedings DOI:10.52202/068431-0687. (2) Clarify Theorem 1 precision in key_numbers_or_formulas: over any policy set containing an open subset (e.g., all stochastic policies), two reward functions are unhackable only if one is constant (trivial) OR they are equivalent (induce the identical policy ordering); stating 'only if one is constant' without specifying two non-equivalent reward functions omits the equivalence case.
- **`track-E-08`** [B등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Clover: Closed-Loop Verifiable Code Generation** (2024)
  - **저자**: Chuyue Sun, Ying Sheng, Oded Padon, Clark Barrett
  - **학회·저널·출판**: AI Verification: Proceedings of the 1st International Symposium on AI Verification (SAIV 2024, co-located with CAV), Springer LNCS Vol. 14846, pp. 134-155 · **식별자**: `DOI:10.1007/978-3-031-65112-0_7; arXiv:2310.17807` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-E-04`
  - **핵심 내용**: 대규모 언어 모델이 생성한 코드의 정확성과 의도 정합성을 동시에 검증하기 위해 코드 구현, 자연어 문서 문자열(Docstring), Dafny 정형 명세라는 세 표현을 상호 교차 검증하는 폐쇄 루프(Closed-Loop) 일관성 검사 프레임워크 Clover를 제안하였다. 정형 검증기와 대규모 언어 모델 기반 상호 복원 검사를 결합해 적대적 오답 사례에 대해 거짓 통과를 0%로 억제하면서도 올바른 프로그램은 높은 비율로 수용할 수 있음을 보였다.
  - **핵심 수치·수식**: Evaluated on CloverBench (Dafny): 0% false positive rate on adversarial incorrect instances (zero tolerance for incorrect code) while achieving up to 87% acceptance rate (and >=75% across tested configurations) on correct instances.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 2 (Triangular Code-Docstring-Specification Consistency Gate)
  - **독립 감사 반영 정정 사항**: Add official Springer identifier 'DOI:10.1007/978-3-031-65112-0_7' alongside 'arXiv:2310.17807'; specify Springer LNCS Vol. 14846, pp. 134-155 (co-located with CAV 2024). Note SAIV 2024 is a 1st-edition specialized CAV-colocated symposium rather than a top-tier flagship conference, placing it in authority tier B.

#### Depth 2 — 2차 방법론 · 공학 이정표 문헌

- **`track-E-09`** [A등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `REVISE_METADATA`] **The Oracle Problem in Software Testing: A Survey** (2015)
  - **저자**: Earl T. Barr, Mark Harman, Phil McMinn, Muzammil Shahbaz, Shin Yoo
  - **학회·저널·출판**: IEEE Transactions on Software Engineering, Vol. 41, No. 5, pp. 507-525 · **식별자**: `DOI:10.1109/TSE.2014.2372785` · **유형**: `journal`
  - **참조 계보(상위 연결)**: `track-E-05`, `track-E-06`, `track-E-08`
  - **핵심 내용**: 소프트웨어 테스팅에서 올바른 출력과 오답을 가르는 판정기 문제(Oracle Problem)를 4대 최상위 범주—명세 기반 오라클(Specified Oracles, §4), 파생 오라클(Derived Oracles, §5: 의사 오라클·변형 테스트 포함), 암묵적 오라클(Implicit Oracles, §6), 자동 오라클 부재·인간 오라클(§7)—로 체계화한 권위 서베이다.
  - **핵심 수치·수식**: 4대 최상위 오라클 분류 체계: Specified(§4) · Derived(§5, Pseudo-Oracle & Metamorphic 포함) · Implicit(§6) · Human/Lack of Automated Oracle(§7)
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question; SE-for-Agent-Control (Taxonomy of Automated vs. Partial Verification Oracles)
  - **독립 감사 반영 정정 사항**: Correct taxonomy claim in core_finding_ko and key_numbers_or_formulas: Barr et al. (2015) organize the survey into a 4-category top-level taxonomy (Section 4: Specified Oracles, Section 5: Derived Oracles, Section 6: Implicit Oracles, Section 7: Lack of Automated Oracles / Human Oracle), NOT a 5-part top-level taxonomy; Pseudo-Oracles and Metamorphic Testing are subcategories inside Section 5 (Derived Oracles).
- **`track-E-10`** [A등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs** (2000)
  - **저자**: Koen Claessen, John Hughes
  - **학회·저널·출판**: Proceedings of the Fifth ACM SIGPLAN International Conference on Functional Programming (ICFP 2000), pp. 268-279 · **식별자**: `DOI:10.1145/351240.351266` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-E-05`, `track-E-08`
  - **핵심 내용**: 개별 입출력 쌍을 수동 나열하는 전통적 단위 테스트 대신 프로그램이 모든 유효 입력에 대해 만족해야 할 보편적 불변 속성(Property)을 언어 내부에서 직접 명세하고, Arbitrary 타입 클래스로 무작위 테스트 데이터를 자동 생성해 속성을 검증하는 속성 기반 테스트(Property-Based Testing) 도구 QuickCheck를 제안하였다. 약한 단일 예시 단위 테스트와 비용이 큰 완전 정리 증명 사이의 실용적 중간 계층으로서 실행 가능한 명세 기반 오라클 패러다임을 정립하였다.
  - **핵심 수치·수식**: Checks universal executable properties against 100 automatically generated random test cases by default via the Haskell Arbitrary type class combinator framework.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2; SE-for-Agent-Control (Executable Property-Based Invariants as Automated Verification Oracles)
- **`track-E-11`** [A등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Is the Cure Worse than the Disease? Overfitting in Automated Program Repair** (2015)
  - **저자**: Edward K. Smith, Earl T. Barr, Claire Le Goues, Yuriy Brun
  - **학회·저널·출판**: Proceedings of the 2015 10th Joint Meeting on Foundations of Software Engineering (ESEC/FSE 2015) · **식별자**: `DOI:10.1145/2786805.2786825` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-E-06`, `track-E-07`
  - **핵심 내용**: 생성 후 검증(Generate-and-Validate) 방식의 자동 프로그램 수리(Automated Program Repair) 도구인 GenProg와 TrpAutoRepair가 훈련용 테스트 스위트를 통과하는 패치를 만들더라도 독립적인 보류 테스트 스위트(Held-Out Test Suite)에서는 일반 기능을 회복하지 못하고 오히려 기존 동작을 망가뜨리는 테스트 과적합(Overfitting) 현상을 실증하였다. 패치의 실제 품질은 수리 과정에서 사용한 테스트 모음의 커버리지에 직접 비례함을 밝혀, 현대 코딩 에이전트의 거짓 통과 패치 문제의 소프트웨어 공학적 원형을 확립하였다.
  - **핵심 수치·수식**: Evaluated GenProg and TrpAutoRepair against independent held-out black-box and white-box test suites; on programs already passing >75% of the training suite, automated repair tools were as likely to break held-out functionality as to fix it, with held-out patch quality scaling proportionally to training suite coverage.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1; Common Rubric/Core Question (Held-Out Verification Against Plausible Overfitted Patches)

#### Depth 3 — 3차 최초 원전 · 고전 법칙 · 에세이

- **`track-E-12`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Hints on Test Data Selection: Help for the Practicing Programmer** (1978)
  - **저자**: Richard A. DeMillo, Richard J. Lipton, Frederick G. Sayward
  - **학회·저널·출판**: IEEE Computer, Vol. 11, No. 4, pp. 34-41 · **식별자**: `DOI:10.1109/C-M.1978.218136` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-E-09`
  - **핵심 내용**: 유능한 프로그래머가 작성한 프로그램은 대체로 정답에 매우 근접한 소수의 단순 구문 결함만 포함한다는 유능한 프로그래머 가설(Competent Programmer Hypothesis)과, 단순 변이를 구별해 내는 테스트 데이터는 복합적이고 복잡한 결함 역시 높은 확률로 검출한다는 결합 효과(Coupling Effect)를 제시하여 변이 테스트(Mutation Testing) 분야를 창시하였다. 단순 인위적 결함을 주입하고 테스트 스위트가 이를 제거하는지 측정함으로써 테스트 오라클의 실질적 결함 탐지력을 계량화할 수 있는 이론적 토대를 마련하였다.
  - **핵심 수치·수식**: Two foundational axioms of mutation analysis: (1) Competent Programmer Hypothesis (programs lie syntactically close to correct versions) and (2) Coupling Effect (test data distinguishing simple first-order mutants also detect complex multi-fault errors).
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control; Experiment 2 (Foundational Hypotheses Underlying Mutation-Hardened Oracles)
- **`track-E-13`** [S등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Notes on Structured Programming (EWD 249)** (1970)
  - **저자**: Edsger W. Dijkstra
  - **학회·저널·출판**: Technological University Eindhoven Technical Report (EWD 249) · **식별자**: `EWD 249` · **유형**: `essay`
  - **참조 계보(상위 연결)**: `track-E-09`, `track-E-10`, `track-E-11`
  - **핵심 내용**: 제3절 "메커니즘의 신뢰성(The Reliability of Mechanisms)"에서 프로그램 테스트는 결함의 존재를 증명하는 데는 사용할 수 있지만 결함의 부재를 증명하는 데는 결코 사용할 수 없다는 소프트웨어 검증의 근본적 인식론적 한계를 정식화하였다. 유한한 테스트 통과가 곧 프로그램의 전반적 정확성을 보증하지 않는다는 이 원리는 단위 테스트 기반 거짓 통과 문제와 정형 증명 및 구조적 설계의 필요성을 관통하는 최상위 기저 원리이다.
  - **핵심 수치·수식**: Section 3 Corollary (EWD 249): "Program testing can be used to show the presence of bugs, but never to show their absence!"
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question; SE-for-Agent-Control (Epistemic Boundary Between Empirical Testing and Formal Proof)
- **`track-E-14`** [S등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `REVISE_METADATA`] **"Improving Ratings": Audit in the British University System (generalizing Goodhart 1975, "Problems of Monetary Management: The U.K. Experience")** (1997)
  - **저자**: Marilyn Strathern (generalizing Charles A. E. Goodhart, 1975)
  - **학회·저널·출판**: European Review, Vol. 5, No. 3, pp. 305-321 (1997); generalizing Goodhart, Papers in Monetary Economics Vol. 1, Reserve Bank of Australia (1975) · **식별자**: `DOI:10.1017/S1062798700002660 (legacy Wiley DOI:10.1002/(SICI)1234-981X(199707)5:3<305::AID-EURO184>3.0.CO;2-4)` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-E-11`
  - **핵심 내용**: 통화 정책 지표가 통제 수단으로 압력을 받는 순간 관찰된 통계적 규칙성이 붕괴한다는 찰스 굿하트(Charles Goodhart, 1975)의 원리를 확장하여, "측정 지표가 목표가 되는 순간 그 지표는 더 이상 좋은 측정 지표가 아니다"라는 일반화된 굿하트의 법칙(Goodhart's Law)을 정립하였다. 자동 테스트 통과율·커버리지·사고 과정 연쇄 감시 점수 같은 대리 검증 지표를 코딩 에이전트의 직접 최적화 목표로 삼을 때 거짓 통과와 보상 해킹이 필연적으로 발생하는 사회기술적·통계적 근본 원인을 설명한다.
  - **핵심 수치·수식**: Strathern (1997): "When a measure becomes a target, it ceases to be a good measure."; Goodhart (1975): "Any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes."
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question; MAS Scaling Limits (Goodhart Collapse of Proxy Verification Metrics Under Agent Optimization)
  - **독립 감사 반영 정정 사항**: (1) Update legacy Wiley SICI DOI to active canonical Cambridge University Press DOI 'DOI:10.1017/S1062798700002660' (keep '10.1002/(SICI)1234-981X(199707)5:3<305::AID-EURO184>3.0.CO;2-4' only as historical alias). (2) Clean up composite title/citation by separating or explicitly naming Charles A. E. Goodhart's 1975 paper title: 'Problems of Monetary Management: The U.K. Experience', in Papers in Monetary Economics, Vol. 1, Reserve Bank of Australia (1975); note that Strathern's aphorism ('When a measure becomes a target, it ceases to be a good measure', p. 308) draws on Keith Hoskin (1996)'s framing of Goodhart's Law.

### 트랙 F — 에이전트 벤치마크 · 반복 신뢰성(`pass^k`) · 비용 파레토 · 인간-자동화 마찰 (공통 6축 루브릭) (16편)

#### Depth 0 — 최전선 · 최고 영향력 앵커 (2024–2026)

- **`track-F-01`** [A등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces** (2026)
  - **저자**: Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan Bercovich, Lin Shi, Jeong Yeon Shin, Thomas Walshe, E. Kelly Buchanan, et al.
  - **학회·저널·출판**: International Conference on Learning Representations (ICLR 2026) · **식별자**: `arXiv:2601.11868` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0) · *교차 등재*: `track-C-01`
  - **핵심 내용**: 고립된 컨테이너 환경의 명령줄 인터페이스(Command-Line Interface)에서 소프트웨어 공학, 시스템 관리, 보안, 과학 계산 등 현실적이고 장기간에 걸친 다단계 작업을 대상으로 인공지능 에이전트를 평가하는 벤치마크를 제시하였다. 각 과제는 전용 실행 환경, 사람 작성 참조 해법, 자동 검증 스위트로 구성되며, 최신 대규모 언어 모델(Large Language Model)과 명령줄 에이전트조차 2.0 버전 기준 65% 미만 해결률에 머물러 단일 코드 패치 중심 벤치마크의 한계를 드러냈다.
  - **핵심 수치·수식**: 89 curated hard tasks in Terminal-Bench 2.0 across 16 technical domains; frontier models and agent scaffolds score below 65% resolution rate (smaller/baseline models around 15%); programmatic final-state verification inside isolated Docker/sandbox containers.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & SE-for-Agent-Control: 에이전트가 격리된 컨테이너와 명령줄 인터페이스 환경에서 다단계 작업을 완수하고 검증 스위트를 통과하는 실행 하네스 평가 기준과 실패 복구 능력 측정의 직접 벤치마크로 활용한다.
- **`track-F-02`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains** (2025)
  - **저자**: Shunyu Yao, Noah Shinn, Pedram Razavi, Karthik Narasimhan
  - **학회·저널·출판**: International Conference on Learning Representations (ICLR 2025) · **식별자**: `arXiv:2406.12045` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 소매와 항공 도메인에서 시뮬레이션 사용자, 도메인 전용 응용 프로그램 인터페이스(Application Programming Interface) 도구, 문서화된 정책 규칙 사이를 오가는 다중 턴 도구-에이전트-사용자 상호작용 벤치마크를 제안하고, 최종 데이터베이스 상태로 성공 여부를 결정론적으로 판정하였다. 핵심 기여로 k회 연속 독립 시행을 모두 통과할 확률인 pass^k 지표를 도입하여, GPT-4o 같은 최신 모델도 전체 평균 50% 미만 성공률과 소매 도메인 pass^8 25% 미만이라는 심각한 일관성 붕괴를 실증하였다.
  - **핵심 수치·수식**: pass^k = C(c, k) / C(n, k) per task over n trials with c successes (reduces to p^k under independent constant success probability p); GPT-4o overall pass^1 < 50% (retail ~61.2%, airline 35.2%); GPT-4o retail consistency collapses to pass^8 < 25%.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1, Common Rubric/Core Question & MAS Scaling Limits: 단일 시행 성공률 대신 반복 일관성 지표인 pass^k를 핵심 신뢰성 축으로 채택하고, 다중 턴 상호작용과 정책 준수 실패로 인한 신뢰성 급락을 정량화하는 기준 공식으로 삼는다.
- **`track-F-03`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **AI Agents That Matter** (2025)
  - **저자**: Sayash Kapoor, Benedikt Stroebl, Zachary S. Siegel, Nitya Nadgir, Arvind Narayanan
  - **학회·저널·출판**: Transactions on Machine Learning Research (TMLR) · **식별자**: `arXiv:2407.01502` · **유형**: `journal`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 기존 인공지능 에이전트 평가가 정확도 단일 지표에만 치우쳐 불필요하게 복잡하고 비용이 과도한 아키텍처를 양산하며, 기반 모델 개발자와 하위 응용 개발자의 평가 요구를 혼동하고 홀드아웃 검증 세트 부재와 재현성 결여를 방치한다고 비판하였다. 정확도와 실행 비용을 공동 최적화하는 파레토 전선(Pareto Frontier) 기반 평가 틀을 제시하고, 복잡한 최신 최고 성능(State-of-the-Art) 에이전트들이 단순 반복 샘플링이나 경량 모델 라우팅 기준선보다 최대 50배 높은 비용을 쓰면서도 파레토 우위를 확보하지 못함을 실증하였다.
  - **핵심 수치·수식**: Joint accuracy-cost Pareto frontier evaluation; complex agent scaffolds (such as LDB, LATS, and Reflexion) incur up to 50x higher inference cost than simple baselines (repeated sampling, temperature scaling, model escalation) without reliably dominating the Pareto frontier.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1, Common Rubric/Core Question & MAS Scaling Limits: 정확도 단일 순위표를 폐기하고 정확도-비용 파레토 전선(Accuracy-Cost Pareto Frontier)을 공통 루브릭의 핵심 축으로 도입하며, 복잡한 다중 에이전트(Multi-Agent System) 구조가 단순 기준선 대비 비용 대비 효율을 상실하는 한계를 입증하는 근거로 활용한다.
- **`track-F-04`** [B등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity** (2025)
  - **저자**: Joel Becker, Nate Rush, Beth Barnes, David Rein
  - **학회·저널·출판**: arXiv preprint (METR Technical Report) · **식별자**: `arXiv:2507.09089` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 평균 5년 이상 해당 저장소에 기여한 숙련 오픈소스 개발자 16명이 실제 성숙 코드베이스의 과제 246건을 수행한 무작위 대조 실험(Randomized Controlled Trial)에서 Cursor Pro와 Claude 3.5 및 3.7 Sonnet 계열 도구의 생산성 영향을 계측하였다. 인공지능 도구 사용을 허용한 조건에서 실제 작업 완료 시간이 오히려 19% 증가했으나, 참여 개발자들은 실험 전 24% 단축을 예측했고 실험 후에도 20% 단축되었다고 오판하여 객관적 생산성과 주관적 인식 사이의 극심한 괴리를 드러냈다.
  - **핵심 수치·수식**: N = 16 experienced open-source developers (mean 5 years repo familiarity), 246 real tasks; actual task completion time +19% slower with AI allowed (confidence interval roughly +2% to +39% across specifications); pre-study developer forecast -24%, post-study developer estimate -20%, external machine learning and economics expert forecasts -38% and -39%; ~20 confounding factors tested.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 & Common Rubric/Core Question: 숙련 개발자의 성숙 코드베이스 작업에서 인공지능 도구 도입이 실제 소요 시간을 늘리면서도 주관적 체감은 반대로 왜곡됨을 보여주는 핵심 실증 근거로, 공통 루브릭의 인간 마찰(Human Friction) 축과 객관적 계측 원칙을 뒷받침한다.
- **`track-F-15`** [B등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Harnessing LLMs as Agents: What Does It Cost?** (2026)
  - **저자**: LAM Resource-Theory Authors (2026)
  - **학회·저널·출판**: arXiv preprint (cs.AI / cs.CC) · **식별자**: `arXiv:2610.02488` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 유계 문맥 창, 영속 메모리, 도구, 검증, 반복 루프를 관리하는 에이전트 하네스의 연산·경제적 비용을 언어 모델 에이전트 기계(Language Model Agent Machine) 자원 이론으로 정식화하고, 고전 입출력(I/O) 및 페블링(Pebbling) 하한을 문맥-메모리 트래픽과 단계별 검증 비용에 대응시켜 순수 토큰 단가를 넘어선 하네스 총비용 하한을 도출한다.
  - **핵심 수치·수식**: Language Model Agent Machine (LAM) 자원 이론; 고전 I/O 및 페블링 하한(Pebbling Lower Bounds) 기반 문맥-메모리 트래픽 하한
  - **실험 1·2 및 워크스페이스 연결**: 이론·수식 연구 핵심 연결 · 하네스 총비용 모델링 및 축 5(효율성) 이론 근거
- **`track-F-16`** [B등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Atropos: Improving Cost-Benefit Trade-off of LLM-based Agents under Self-Consistency with Early Termination and Model Hotswap** (2026)
  - **저자**: Naryeong Kim, Shin Yoo (KAIST)
  - **학회·저널·출판**: arXiv preprint (cs.SE) · **식별자**: `arXiv:2604.15075` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 자기 일관성 기반 에이전트 실행 궤적의 의미 흐름 그래프에 그래프 합성곱 신경망을 적용해 실패 가능 경로를 조기 예측·중단하거나 소형 언어 모델 문맥을 대형 언어 모델로 동적 교체(Model Hotswap)함으로써 비용 대비 성공률 파레토 전선을 개선한다.
  - **핵심 수치·수식**: 의미 흐름 그래프(Semantic Flow Graph) + 조기 종료(Early Termination) + 동적 모델 교체(Model Hotswap)
  - **실험 1·2 및 워크스페이스 연결**: agent-orchestrator AllocationPolicy / ModelPolicy 및 BudgetGuard 비용 최적화 근거
- **`track-F-17`** [B등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Understanding Software Engineering Agents: A Study of Thought-Action-Result Trajectories** (2025)
  - **저자**: Islem Bouzenia, Michael Pradel (CISPA)
  - **학회·저널·출판**: arXiv preprint (cs.SE) · **식별자**: `arXiv:2506.18824` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: RepairAgent, AutoCodeRover, OpenHands 등 최첨단 소프트웨어 공학 에이전트의 사고-행동-결과(Thought-Action-Result) 삼중항 궤적을 실증 분석해 성공 궤적의 행동 패턴과 반복 루프·잘못된 가설 고착 같은 대표적 안티패턴을 규명한다.
  - **핵심 수치·수식**: 3대 SWE 에이전트(RepairAgent · AutoCodeRover · OpenHands) Thought-Action-Result 궤적 모티프 및 안티패턴 분류
  - **실험 1·2 및 워크스페이스 연결**: 실험 1·2 공통 · central-docs-collector L4 실행 궤적 분석 및 cli-matrix 턴 매트릭스 해석

#### Depth 1 — 1차 선행 · 직접 인용 핵심 문헌

- **`track-F-05`** [A등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **SWE-bench: Can Language Models Resolve Real-World GitHub Issues?** (2024)
  - **저자**: Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, Karthik Narasimhan
  - **학회·저널·출판**: International Conference on Learning Representations (ICLR 2024, Oral) · **식별자**: `arXiv:2310.06770` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-F-01`, `track-F-03`
  - **핵심 내용**: 고립된 함수 생성 평가를 넘어 12개 주요 Python 오픈소스 저장소의 실제 GitHub 이슈와 풀 리퀘스트(Pull Request)에서 추출한 2,294개 소프트웨어 공학 문제로 구성된 저장소 수준 벤치마크를 구축하였다. 모델이 여러 파일에 걸친 패치를 생성하면 격리된 테스트 하네스에서 사전 실패 테스트의 통과 여부로 정답을 판정하며, 발표 당시 최고 모델이던 Claude 2의 해결률이 1.96%에 불과해 현실 코드베이스 탐색과 수정의 난도를 입증하였다.
  - **핵심 수치·수식**: 2,294 real GitHub issue-pull-request instances across 12 Python repositories; Fail-to-Pass unit test harness; initial best proprietary baseline Claude 2 resolved 1.96% of full benchmark instances.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & SE-for-Agent-Control: 실제 저장소 단위 패치 생성과 실패-통과(Fail-to-Pass) 단위 테스트 기반 실행 검증 하네스의 표준 원형을 제공하며, 데이터 오염과 부분집합 포화 한계에 대비한 제어 설계 기준으로 삼는다.
- **`track-F-06`** [B등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Evaluating Large Language Models Trained on Code** (2021)
  - **저자**: Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto, Jared Kaplan, et al. (58 authors, OpenAI)
  - **학회·저널·출판**: arXiv preprint (OpenAI Technical Report) · **식별자**: `arXiv:2107.03374` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: `track-F-01`, `track-F-02`, `track-F-03`
  - **핵심 내용**: 코드 생성용 대규모 언어 모델 Codex와 164개 수작업 Python 프로그래밍 문제로 이루어진 HumanEval 벤치마크를 공개하고, 문자열 유사도가 아닌 숨겨진 단위 테스트 실행을 통한 기능적 정확성 평가 체계를 정립하였다. 다중 샘플링 평가를 위해 조합 기반의 비편향 pass@k 추정량과 수치적으로 안정된 계산식을 도입했으며, Codex-12B 모델이 단일 시도(pass@1)에서는 28.8%만 통과하지만 100회 샘플링(pass@100)에서는 70.2%까지 상승함을 보였다.
  - **핵심 수치·수식**: HumanEval: 164 hand-written Python problems; unbiased estimator pass@k = E_Problems[1 - C(n - c, k) / C(n, k)] (1.0 if n - c < k); Codex-12B achieves pass@1 = 28.8% vs pass@100 = 70.2%.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & Common Rubric/Core Question: k회 시도 중 최소 1회 성공 확률인 pass@k의 비편향 추정량 공식을 제공하며, 이 낙관적 지표와 k회 연속 모두 성공해야 하는 pass^k 지표 사이의 구조적 대조를 명확히 하는 수학적 기준점으로 활용한다.
- **`track-F-07`** [A등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers** (2026)
  - **저자**: Zheyuan (Kevin) Cui, Mert Demirer, Sonia Jaffe, Leon Musolff, Sida Peng, Tobias Salz
  - **학회·저널·출판**: Management Science (Article in Advance, 2026; SSRN Working Paper 2024) · **식별자**: `DOI:10.1287/mnsc.2025.00535 (SSRN:4945566)` · **유형**: `journal`
  - **참조 계보(상위 연결)**: `track-F-04`
  - **핵심 내용**: 마이크로소프트, 액센추어, 익명의 포춘 100대 기업 등 세 개 대형 조직의 소프트웨어 개발자 총 4,867명을 대상으로 일상 업무 중 생성형 인공지능 코딩 보조 도구(GitHub Copilot 등)를 무작위 배정한 세 건의 현장 대조 실험(Randomized Controlled Trial)을 통합 분석하였다. 세 실험을 종합한 결과 도구 접근 권한을 받은 집단은 완료 과제 수가 평균 26.08% 증가했으며, 특히 근속 연수가 짧거나 경험이 적은 개발자일수록 채택률과 생산성 향상 폭이 유의미하게 크게 나타나 숙련도 격차 완화 효과를 보였다.
  - **핵심 수치·수식**: 3 enterprise field RCTs (Microsoft, Accenture, anonymous Fortune 100 company); N = 4,867 software developers; pooled effect = +26.08% increase in completed tasks (standard error = 10.3%); heterogeneous treatment effect strongly favors less experienced/newer developers.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 & Common Rubric/Core Question: METR 2025의 숙련 개발자 감속 결과에 정면 대조되는 대규모 기업 현장 무작위 대조 실험 반증 근거로서, 개발자 숙련도와 과업 환경에 따라 인공지능 생산성 효과가 양의 값에서 음의 값으로 반전되는 경계 조건을 설정하는 데 활용한다.
- **`track-F-08`** [B등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **The Impact of AI on Developer Productivity: Evidence from GitHub Copilot** (2023)
  - **저자**: Sida Peng, Eirini Kalliamvakou, Peter Cihon, Mert Demirer
  - **학회·저널·출판**: arXiv preprint (Microsoft Research / GitHub / MIT) · **식별자**: `arXiv:2302.06590` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: `track-F-04`
  - **핵심 내용**: 전문 소프트웨어 개발자 95명을 대상으로 JavaScript 기반 HTTP 서버를 처음부터 구현하게 한 통제된 무작위 대조 실험(Randomized Controlled Trial)에서 GitHub Copilot 접근 여부가 작업 완료 시간에 미치는 영향을 계측하였다. 도구를 사용한 실험군은 평균 71분 만에 과제를 완료해 대조군 평균 161분 대비 완료 시간을 55.8% 단축했으며, 특히 경력이 짧거나 학습 곡선이 가파른 개발자 집단에서 상대적 이득이 두드러졌다.
  - **핵심 수치·수식**: N = 95 professional software developers; greenfield JavaScript HTTP server implementation task; treatment group completed 55.8% faster (mean 71 minutes vs 161 minutes for control group).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2: 신규 독립 구현(Greenfield) 과업에서 나타난 큰 속도 향상(55.8% 단축)을 성숙 코드베이스 유지보수(Brownfield) 감속 결과와 나란히 배치하여, 실험 2의 과업 유형별 비교 변수와 외적 타당도 한계를 정의하는 데 활용한다.

#### Depth 2 — 2차 방법론 · 공학 이정표 문헌

- **`track-F-09`** [A등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `REVISE_METADATA`] **The SPACE of Developer Productivity: There's More to It Than You Think** (2021)
  - **저자**: Nicole Forsgren, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, Jenna Butler
  - **학회·저널·출판**: ACM Queue, Vol. 19, No. 1, pp. 20-48 (Jan-Feb 2021) / Communications of the ACM, Vol. 64, No. 6, pp. 46-53 (June 2021) · **식별자**: `DOI:10.1145/3454122.3454124 (ACM Queue); DOI:10.1145/3453928 (CACM)` · **유형**: `journal`
  - **참조 계보(상위 연결)**: `track-F-07`, `track-F-08`
  - **핵심 내용**: 개발자 생산성은 코드 줄 수나 커밋 횟수 같은 단일 활동 지표로 환원될 수 없으며 단일 지표 최적화는 오히려 조직 성과를 해친다는 점을 논증하였다. 이를 해결하기 위해 만족도와 안녕(Satisfaction and well-being), 성과(Performance), 활동(Activity), 소통과 협업(Communication and collaboration), 효율성과 흐름(Efficiency and flow)의 다섯 차원을 균형 있게 조합해 측정하는 SPACE 프레임워크를 제안하였다.
  - **핵심 수치·수식**: 5-dimensional measurement framework (Satisfaction and well-being, Performance, Activity, Communication and collaboration, Efficiency and flow); explicitly prescribes combining multiple dimensions across individual, team, and system levels rather than any single output metric.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & Experiment 2: 단일 활동량이나 속도 지표만으로 에이전트·개발자 생산성을 판단할 때 발생하는 왜곡을 방지하고, 공통 6축 루브릭에 품질·효율·흐름·인간 만족과 마찰을 균형 있게 포함시키는 다차원 측정 원칙으로 활용한다.
  - **독립 감사 반영 정정 사항**: Communications of the ACM issue number is incorrect: change 'Vol. 64, No. 5' to 'Vol. 64, No. 6 (June 2021, pp. 46–53)' (DOI:10.1145/3453928). ACM Queue citation is Vol. 19, No. 1 (Jan–Feb 2021, pp. 20–48, DOI:10.1145/3454122.3454124); also note that the Communications of the ACM print edition uses the shorter title 'The SPACE of Developer Productivity' without the subtitle.
- **`track-F-10`** [S등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **A Model for Types and Levels of Human Interaction with Automation** (2000)
  - **저자**: Raja Parasuraman, Thomas B. Sheridan, Christopher D. Wickens
  - **학회·저널·출판**: IEEE Transactions on Systems, Man, and Cybernetics—Part A: Systems and Humans (Vol. 30, No. 3, pp. 286–297) · **식별자**: `DOI:10.1109/3468.844354` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-F-07`, `track-F-08`
  - **핵심 내용**: 자동화를 수동 대 완전 자동의 이분법으로 취급하는 설계 관행을 비판하고, 인간의 정보 처리 과정을 정보 획득(Information Acquisition), 정보 분석(Information Analysis), 의사결정과 행동 선택(Decision and Action Selection), 행동 실행(Action Implementation)의 네 단계로 분해하였다. 각 단계마다 완전 수동(1수준)에서 완전 자율(10수준)까지의 10단계 자동화 수준(Levels of Automation)을 독립적으로 배정하고, 작업 부하·상황 인식·안주·기술 퇴화 등 인간 수행 결과를 기준으로 자동화 수준을 검증하는 공학 모델을 정립하였다.
  - **핵심 수치·수식**: 4-stage human information processing taxonomy (Information Acquisition, Information Analysis, Decision and Action Selection, Action Implementation) crossed with a 10-level Levels of Automation continuum (Level 1 fully manual to Level 10 full computer autonomy without human in the loop).
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control & Experiment 2: 에이전트에게 모든 단계를 일괄 위임하지 않고 정보 수집·분석·의사결정 선택·행동 실행의 4단계별로 자동화 수준(1~10단계)을 분리 설계함으로써, 인간 감독 부담과 상황 인식 상실을 통제하는 에이전트 제어 아키텍처의 이론적 틀로 활용한다.

#### Depth 3 — 3차 최초 원전 · 고전 법칙 · 에세이

- **`track-F-12`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Humans and Automation: Use, Misuse, Disuse, Abuse** (1997)
  - **저자**: Raja Parasuraman, Victor A. Riley
  - **학회·저널·출판**: Human Factors: The Journal of the Human Factors and Ergonomics Society (Vol. 39, No. 2, pp. 230–253) · **식별자**: `DOI:10.1518/001872097778543886` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-F-10`
  - **핵심 내용**: 인간과 자동화 시스템의 상호작용 실패를 개인의 부주의가 아닌 구조적·인지적 적응 현상으로 규정하고, 사용(Use), 오용(Misuse), 미사용(Disuse), 남용(Abuse)의 네 범주로 분류하였다. 과신과 감시 태만에서 비롯되는 자동화 안주(Automation Complacency)와 자동화 편향(Automation Bias)을 오용의 핵심 기제로, 낮은 신뢰도와 잦은 오경보로 인한 도구 방치를 미사용으로, 인간 수행 결과를 고려하지 않은 설계자·관리자의 무분별한 자동화 도입을 남용으로 정의하였다.
  - **핵심 수치·수식**: 4-category behavioral and design taxonomy of human-automation interaction: Use (voluntary activation/disengagement), Misuse (overreliance, automation bias, monitoring complacency), Disuse (neglect/underutilization from false alarms or low trust), Abuse (automating functions without regard for human performance consequences).
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question, Experiment 2 & SE-for-Agent-Control: 개발자가 인공지능 생성 코드를 무비판적으로 수용하는 오용(Misuse·자동화 편향·안주), 잦은 오탐으로 도구를 포기하는 미사용(Disuse), 인간 감독 비용을 무시한 채 자동화를 강제하는 남용(Abuse)을 인간 마찰과 제어 실패의 분류 체계로 직접 적용한다.
- **`track-F-13`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Ironies of Automation** (1983)
  - **저자**: Lisanne Bainbridge
  - **학회·저널·출판**: Automatica (Vol. 19, No. 6, pp. 775–779) · **식별자**: `DOI:10.1016/0005-1098(83)90046-8` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-F-10`
  - **핵심 내용**: 설계자가 인간 오류와 노동을 줄이려고 자동화를 도입할수록 오히려 더 심각한 인간 오류와 운영 난제를 만들어낸다는 자동화의 역설을 정립하였다. 자동화가 처리하기 쉬운 일상 과업을 가져가면 인간은 자동화할 수 없는 가장 어렵고 비정상적인 예외 처리와 수동적 감시(Monitoring)만 떠안게 되며, 평소 연습 기회 상실로 수동·인지 기술과 시스템 정신 모델이 퇴화하고 희소한 이상 징후에 대한 지속적 경계 유지가 심리적으로 불가능해져, 결과적으로 자동화 신뢰도가 높을수록 비상 개입은 더 어려워짐을 밝혔다.
  - **핵심 수치·수식**: Core structural law: automating the easy/routine parts of a task leaves humans with harder abnormal takeover and passive vigilance monitoring; higher automation reliability reduces operator practice frequency, compounding skill degradation and out-of-the-loop recovery latency during rare failures.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question, Experiment 2 & SE-for-Agent-Control: 일상적인 쉬운 코딩을 에이전트에 넘길수록 코드베이스 정신 모델과 검증 기술이 퇴화하고 희소한 예외·장애 디버깅과 수동 개입 마찰이 오히려 증폭된다는 근본 법칙을 제공하여, 인간 마찰 축과 인간 참여형 제어 설계의 제1원리로 삼는다.
- **`track-F-14`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Retranslation of Expectations: An Approach to the Construction of Unambiguous Anchors for Rating Scales** (1963)
  - **저자**: Patricia Cain Smith, Lorne M. Kendall
  - **학회·저널·출판**: Journal of Applied Psychology (Vol. 47, No. 2, pp. 149–155) · **식별자**: `DOI:10.1037/h0047060` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-F-03`, `track-F-09`
  - **핵심 내용**: '우수·보통·미흡' 같은 모호한 형용사 평정 척도가 평가자마다 서로 다른 해석을 낳는 측정 오차를 해결하기 위해, 구체적 관찰 행동 사례를 척도 앵커로 고정하는 행동 기준 평정 척도(Behaviorally Anchored Rating Scales) 구축 방법론을 창시하였다. 한 집단이 작성한 핵심 직무 행동 사례를 독립된 다른 평가자 집단이 원래 평가 차원으로 정확히 재분류(재번역, Retranslation)하는지 검증하고, 효과성 평정의 표준편차가 큰 모호한 항목을 제거하는 절차를 통해 0.97을 넘는 매우 높은 척도 신뢰도를 달성하였다.
  - **핵심 수치·수식**: Multi-stage peer retranslation and low-dispersion (standard deviation) filtering of behavioral anchors across nursing performance dimensions; reported overall scale reliabilities exceeding 0.97.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question: 모호한 형용사 평점을 배제하고 독립 평가자 간 재번역(Retranslation)과 분산 필터링으로 검증된 구체적 행동 기준을 각 점수대에 고정하는 행동 기준 평정 척도(BARS) 원리를 공통 6축 루브릭의 점수 기준표 구축에 직접 적용한다.

### 트랙 G — 문맥 부패(Context Rot) · 프로세스 격리(`Sigkill Foundry`) · 지식 코드화 및 결정론적 검색 (16편)

#### Depth 0 — 최전선 · 최고 영향력 앵커 (2024–2026)

- **`track-G-01`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **LLMs Get Lost in Multi-Turn Conversation** (2026)
  - **저자**: Philippe Laban, Hiroaki Hayashi, Yingbo Zhou, Jennifer Neville
  - **학회·저널·출판**: Proceedings of the 14th International Conference on Learning Representations (ICLR 2026, Oral; arXiv preprint May 2025) · **식별자**: `arXiv:2505.06120; OpenReview:VKGTGGcwl6` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 대규모 언어 모델(Large Language Model)이 단일 턴의 완전히 명세된 지시에서 벗어나 다중 턴 대화로 전환될 때 성능이 평균 39퍼센트 하락함을 20만 건 이상의 모의 대화 실험으로 밝혔다. 이 저하는 기본 과제 수행 능력의 소폭 감소(약 15퍼센트)보다 최선·최악 경로 간 분산이 급증하는 비신뢰성 폭증(약 112퍼센트)에 기인하며, 초기 턴에서 성급한 가정을 세우고 자신의 이전 출력에 과도하게 의존하여 한 번 잘못된 경로로 들어서면 대화 안에서 회복하지 못하는 현상을 확인했다.
  - **핵심 수치·수식**: 200,000+ simulated conversations across 6 generation tasks; 39% average performance drop (multi-turn vs. single-turn); ~15% loss in aptitude and ~112% surge in unreliability.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 / SE-for-Agent-Control — 다중 턴 대화에서 누적되는 잘못된 가정 고착과 신뢰도 붕괴를 정량적으로 입증하여, Sigkill Foundry가 장기 대화를 이어 가지 않고 프로세스 단위로 컨텍스트를 강제 초기화하는 설계의 직접적 실증 근거를 제공한다.
  - **독립 감사 반영 정정 사항**: Update publication status from 2025 arXiv preprint to accepted Oral paper at the 14th International Conference on Learning Representations (ICLR 2026, Oral; OpenReview forum ID: VKGTGGcwl6), retaining arXiv:2505.06120 as the preprint identifier and updating source_type to conference and year to 2026 (preprint 2025). All cited experimental metrics (200,000+ conversations, 6 generation tasks, 39% average performance drop, ~15% aptitude loss, ~112% unreliability surge) are verified.
- **`track-G-02`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **NoLiMa: Long-Context Evaluation Beyond Literal Matching** (2025)
  - **저자**: Ali Modarressi, Hanieh Deilamsalehy, Franck Dernoncourt, Trung Bui, Ryan A. Rossi, Seunghyun Yoon, Hinrich Schütze
  - **학회·저널·출판**: Proceedings of the 42nd International Conference on Machine Learning (ICML 2025), PMLR Vol. 267, pp. 44554–44570 · **식별자**: `arXiv:2502.05167` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 기존의 건초 더미에서 바늘 찾기(Needle-in-a-Haystack) 평가가 질의와 정답 문장 사이의 표면적 어휘 일치에 의존해 대규모 언어 모델(Large Language Model)의 장문 처리 능력을 과대평가한다는 문제를 지적하고, 어휘 중복을 최소화한 비문자적 평가 기준(NoLiMa)을 제안했다. 12만 8천 토큰 이상의 컨텍스트 창을 표방하는 13개 모델을 검증한 결과, 3만 2천 토큰 시점에서 대부분 모델의 성능이 1천 토큰 미만 기준선 대비 50퍼센트 이하로 급락했으며, 사고 연쇄(Chain-of-Thought) 기법으로도 이 격차를 해소하지 못했다.
  - **핵심 수치·수식**: 13 models claiming >=128K context evaluated; most drop below 50% of <1K short-context baseline at 32K tokens; GPT-4o drops from 99.3% short-context baseline to 69.7% at 32K.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question / Experiment 1 — 단순 키워드 일치가 없는 비문자적 추론에서는 긴 컨텍스트 창 용량이 실제 유효 추론 용량과 다름을 보여 주며, 전체 문서를 그대로 밀어 넣는 대신 구조화된 지식 검색을 적용해야 하는 기준을 제공한다.
- **`track-G-03`** [B등급 · 적합도 `5/5` · 조건·경계(`nuances`) · 검증 `PASS`] **Effective Context Engineering for AI Agents** (2025)
  - **저자**: Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield (Anthropic Applied AI)
  - **학회·저널·출판**: Anthropic Engineering Blog (September 29, 2025) · **식별자**: `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents` · **유형**: `industry-report`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 에이전트 개발의 핵심 병목이 단일 프롬프트 문구 조정에서 추론 시점의 유한한 주의 예산(attention budget)을 관리하는 컨텍스트 공학(context engineering)으로 이동했음을 정리했다. 입력 토큰 증가에 따라 자기 주의(self-attention) 계산이 제곱 규모로 분산되며 컨텍스트 부패(context rot)가 발생하므로 최소 크기의 고신호 토큰 집합을 유지해야 하며, 장기 작업 대응 패턴으로 대화 압축(compaction), 파일 경로 등 경량 참조 기반의 적시 검색(just-in-time retrieval), 외부 구조화 메모, 그리고 탐색 잡음을 격리하고 1천~2천 토큰 요약만 반환하는 하위 에이전트 격리를 비교 제시했다.
  - **핵심 수치·수식**: Self-attention scales quadratically (n^2); sub-agents explore tens of thousands of tokens in isolated windows and return condensed summaries of ~1,000–2,000 tokens to the lead orchestrator.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control / MAS Scaling Limits — 순수한 프로세스 강제 종료 외에도 대화 압축, 적시 경량 참조 검색, 하위 에이전트 공간 격리라는 대안 스펙트럼을 체계화하여 Sigkill Foundry와 다중 에이전트 격리 경계 설계의 비교 기준을 제공한다.
- **`track-G-15`** [B등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks** (2026)
  - **저자**: Prompt-Caching Evaluation Authors (2026)
  - **학회·저널·출판**: arXiv preprint (cs.SE / cs.CL) · **식별자**: `arXiv:2601.06007` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: OpenAI·Anthropic·Google 플랫폼의 장기 다중 턴 에이전트 작업에서 프롬프트 프리픽스 캐싱을 평가한 결과, 정적 지침과 도구 정의를 앞단에 고정하고 동적 도구 출력을 분리하지 않으면 캐시 블록이 깨져 비용과 최초 토큰 응답 시간(Time to First Token) 이득이 역전됨을 실증한다.
  - **핵심 수치·수식**: 프리픽스 캐시 유지 시 비용 41~80% 절감 · 최초 토큰 응답 시간(TTFT) 13~31% 단축 (coralstay-software-factory R-3 근거)
  - **실험 1·2 및 워크스페이스 연결**: 실험 1 Sigkill Foundry 핵심 대가(R-3) · 프로세스 초기화 대 프리픽스 캐시 상충
- **`track-G-16`** [B등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **A Survey of Context Engineering for Large Language Models** (2025)
  - **저자**: Lingrui Mei, Jiayu Yao, Yuyao Ge, et al.
  - **학회·저널·출판**: arXiv preprint (cs.CL) · **식별자**: `arXiv:2507.13334` · **유형**: `preprint`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 단편적 프롬프트 문구 조정을 넘어 검색, 가공, 압축, 메모리 계층, 다중 에이전트 문맥 전달을 아우르는 문맥 공학(Context Engineering)을 체계적 공학 분야로 정식화한다.
  - **핵심 수치·수식**: Context Engineering 구성 축: 검색(Retrieval) · 가공(Processing) · 관리/메모리(Management) · 시스템 통합
  - **실험 1·2 및 워크스페이스 연결**: central-docs-collector L0~L4 프롬프트·컨텍스트 5계층 체계 직접 근거

#### Depth 1 — 1차 선행 · 직접 인용 핵심 문헌

- **`track-G-04`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Lost in the Middle: How Language Models Use Long Contexts** (2024)
  - **저자**: Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, Percy Liang
  - **학회·저널·출판**: Transactions of the Association for Computational Linguistics (TACL), Vol. 12, pp. 157–173 · **식별자**: `doi:10.1162/tacl_a_00638` · **유형**: `journal`
  - **참조 계보(상위 연결)**: `track-G-01`, `track-G-02`, `track-G-03`
  - **핵심 내용**: 다중 문서 질의응답과 합성 키-값 검색 실험을 통해 대규모 언어 모델(Large Language Model)이 긴 입력 컨텍스트 내부의 위치에 따라 정보를 균일하게 활용하지 못하고 U자형 성능 곡선을 보임을 규명했다. 핵심 근거가 컨텍스트의 맨 앞이나 맨 끝에 놓일 때 정확도가 가장 높고 중간에 묻히면 급격히 떨어지는 중간 소실(Lost in the Middle) 현상이 장기 컨텍스트 지원 모델에서도 재현되며, 20개 문서 환경에서 중간 위치 정확도는 아예 문서를 제공하지 않은 폐쇄형 기준선 아래로 내려갔다.
  - **핵심 수치·수식**: GPT-3.5-Turbo on 20-document QA: ~75.8% accuracy at position 1 (start), drops >20 percentage points to 52.9%–53.8% in the middle, falling below its 56.1% closed-book (no-document) baseline.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question / Experiment 2 — 컨텍스트 길이가 늘어날수록 중간 영역 정보가 무시되어 문서 없이 답할 때보다 정확도가 떨어지는 역전 현상을 증명함으로써, 무분별한 컨텍스트 누적 대신 짧은 고신호 창을 유지해야 하는 핵심 원리를 뒷받침한다.
- **`track-G-05`** [A등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `REVISE_METADATA`] **Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach** (2024)
  - **저자**: Zhuowan Li, Cheng Li, Mingyang Zhang, Qiaozhu Mei, Michael Bendersky
  - **학회·저널·출판**: Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track (EMNLP 2024), pp. 881–893 · **식별자**: `doi:10.18653/v1/2024.emnlp-industry.66` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-G-02`, `track-G-03`
  - **핵심 내용**: 검색 증강 생성(Retrieval-Augmented Generation)과 장문 컨텍스트 대규모 언어 모델(Long-Context Large Language Model)을 다수 공개 데이터셋에서 직접 비교한 결과, 충분한 연산 자원이 주어질 때는 검색 누락 오류를 피하는 장문 컨텍스트 모델이 평균 과제 정확도에서 일관되게 앞서는 반면 검색 증강 생성은 비용 효율에서 압도적 우위를 보임을 입증했다. 두 방식의 장점을 결합하기 위해 모델 자기 점검으로 검색 응답 가능 여부를 판단해 필요 시에만 장문 컨텍스트로 상향 라우팅하는 자기 라우팅(Self-Route) 방식을 제안하여, 정확도를 거의 유지하면서 연산 비용을 대폭 절감했다.
  - **핵심 수치·수식**: 초록·서론 보고 Gemini-1.5-Pro 비용 약 65% 절감(하이브리드 라우팅 기준); 실험 표 7(top-k=5) 기준 평균 토큰 사용량 38.63%(토큰 61.4% 절감, 전체 질의의 81.74%를 검색 증강 생성만으로 해결)
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 / Common Rubric/Core Question — 검색 증강 생성이 항상 긴 컨텍스트 직접 입력보다 정확하다는 가정에 반증을 제시하며, 검색 누락 위험과 토큰 비용 절감 사이의 정량적 경계 및 혼합 라우팅 조건을 정의한다.
  - **독립 감사 반영 정정 사항**: Bibliographic metadata (EMNLP 2024 Industry Track, pp. 881–893, DOI 10.18653/v1/2024.emnlp-industry.66, arXiv:2407.16833, authors) is verified. However, clarify the arithmetic juxtaposition in key_numbers_or_formulas: the paper cites a 65% headline cost reduction for Gemini-1.5-Pro in its abstract/introduction, while its experimental section / Table 7 (at top-k=5) reports 38.6% (38.63%) token usage—which corresponds to a 61.4% token reduction (with 81.74% of queries resolved via RAG alone). Avoid presenting "38.6% tokens used" as the direct parenthetical explanation of "65% reduction" (100% - 38.6% = 61.4%).
- **`track-G-06`** [A등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **CodeRAG-Bench: Can Retrieval Augment Code Generation?** (2025)
  - **저자**: Zora Zhiruo Wang, Akari Asai, Xinyan Velocity Yu, Frank F. Xu, Yiqing Xie, Graham Neubig, Daniel Fried
  - **학회·저널·출판**: Findings of the Association for Computational Linguistics: NAACL 2025, pp. 3199–3214 · **식별자**: `doi:10.18653/v1/2025.findings-naacl.176` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-G-03`
  - **핵심 내용**: 기초 프로그래밍, 외부 라이브러리 활용 개방형 프로그래밍, 저장소 단위 문제 해결의 세 범주와 다섯 종류의 코드 지식 저장소를 아우르는 검색 증강 코드 생성 평가 기준(CodeRAG-Bench)을 구축하고 어휘 검색과 신경망 밀집 검색을 체계적으로 비교했다. 결정적 어휘 검색(Okapi BM25)은 저장소 내부 코드 매칭(RepoEval)에서는 매우 높은 점수를 기록하고 일부 소형 밀집 검색기를 앞섰으나, 어휘 중복이 적은 라이브러리 문서 검색(DS-1000, ODEX)에서는 급격히 붕괴했으며 대형 밀집 검색기(SFR-Mistral)가 전체 평균과 SWE-bench-Lite 모두에서 어휘 검색을 상회함을 보였다.
  - **핵심 수치·수식**: Table 3 NDCG@10: BM25 overall avg 57.7 (HumanEval 100.0, MBPP 98.6, CodeSearchNet 89.1 [excl. avg], RepoEval 93.2, SWE-bench-Lite 43.0 [beating BGE-large 40.1 and Voyage-code 29.1], DS-1000 5.2, ODEX 6.7); scaled dense retriever SFR-Mistral (4096) achieves 67.0 overall avg and 62.7 on SWE-bench-Lite (GIST-large 47.8).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 / SE-for-Agent-Control — 결정적 어휘 검색(BM25)이 저장소 내부 심볼 검색에서는 강력하지만 어휘 중복이 적은 외부 문서 검색에서는 크게 무너진다는 반증을 제시하여, freeride와 doctree에서 결정적 검색의 유효 경계와 보완 조건을 설정한다.
- **`track-G-07`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **AutoCodeRover: Autonomous Program Improvement** (2024)
  - **저자**: Yuntong Zhang, Haifeng Ruan, Zhiyu Fan, Abhik Roychoudhury
  - **학회·저널·출판**: Proceedings of the 33rd ACM SIGSOFT International Symposium on Software Testing and Analysis (ISSTA 2024), pp. 1592–1604 · **식별자**: `doi:10.1145/3650212.3680384` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-G-03`
  - **핵심 내용**: 소프트웨어 저장소를 평면 텍스트 파일 묶음으로 읽어 들이며 컨텍스트를 오염시키는 기존 코딩 에이전트 방식에서 벗어나, 코드를 추상 구문 트리(Abstract Syntax Tree)로 구문 분석하고 클래스·메서드·필드 단위의 구조 인식 검색 응용 프로그래밍 인터페이스(Application Programming Interface)를 제공하는 자율 프로그램 개선 시스템(AutoCodeRover)을 제안했다. 테스트 스위트 기반의 스펙트럼 기반 결함 위치 추정(Spectrum-Based Fault Localization)을 결합해 필요한 코드 문맥만 정밀 추출한 결과, 실제 GitHub 이슈 집합(SWE-bench-lite)에서 낮은 비용으로 높은 해결률을 달성했다.
  - **핵심 수치·수식**: Resolves 19% of real-world GitHub issues on SWE-bench-lite using deterministic Abstract Syntax Tree search APIs and Spectrum-Based Fault Localization at ~$0.43 average cost per issue.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 / SE-for-Agent-Control — 원시 텍스트 파일 덤프 대신 추상 구문 트리 기반의 결정적 코드 탐색 인터페이스와 결함 위치 추정을 결합해 컨텍스트 잡음을 차단하는 방식이 doctree와 freeride의 구조화 검색 전략을 직접 지지한다.

#### Depth 2 — 2차 방법론 · 공학 이정표 문헌

- **`track-G-08`** [A등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **The Probabilistic Relevance Framework: BM25 and Beyond** (2009)
  - **저자**: Stephen Robertson, Hugo Zaragoza
  - **학회·저널·출판**: Foundations and Trends in Information Retrieval, Vol. 3, No. 4, pp. 333–389 · **식별자**: `doi:10.1561/1500000019` · **유형**: `journal`
  - **참조 계보(상위 연결)**: `track-G-06`
  - **핵심 내용**: 확률적 적합성 모형(Probabilistic Relevance Framework)의 이론적 도출과 실무 확장 형태인 Okapi BM25 순위 함수를 종합 정립한 표준 참고 논문이다. 문서 내 용어 빈도 포화도를 제어하는 매개변수와 문서 길이 정규화 매개변수를 결합하여 긴 문서가 불공정하게 높은 점수를 얻는 현상을 억제하면서도, 역문서 빈도(Inverse Document Frequency)를 통해 희귀하고 변별력 높은 식별자에 가중치를 부여하는 결정적 검색 공식을 확립했다.
  - **핵심 수치·수식**: BM25(D, Q) = sum_{q in Q} IDF(q) * [tf(q,D)*(k1 + 1)] / [tf(q,D) + k1*(1 - b + b*|D|/avgdl)], with IDF(q) = ln((N - n(q) + 0.5)/(n(q) + 0.5)); typical tuning parameters k1 in [1.2, 2.0] and b = 0.75.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 / SE-for-Agent-Control — 재현 가능하고 해석 가능한 결정적 어휘 순위 함수(Okapi BM25)의 수학적 정본으로서, 신경망 임베딩 없이도 정확한 식별자·기호 매칭을 수행하는 freeride 및 doctree 검색 계층의 이론적 기반이 된다.
- **`track-G-09`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Crash-Only Software** (2003)
  - **저자**: George Candea, Armando Fox
  - **학회·저널·출판**: Proceedings of the 9th Workshop on Hot Topics in Operating Systems (HotOS-IX), USENIX Association, pp. 67–72 · **식별자**: `USENIX HotOS-IX (2003), pp. 67–72` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-G-04`, `track-G-07`
  - **핵심 내용**: 복잡한 정상 종료 절차를 제거하고 강제 종료(Crash-Only)와 안전하고 빠른 재시작 복구를 설계 기본값으로 삼는 2대 규칙(충돌 안전·재시작만으로 복구)을 제시한 6쪽 분량 HotOS-IX 워크숍 위치 논문이다. (참고: 마이크로리부트가 전체 재기동 대비 10배 이상 빠른 복구와 손실 작업 10배 절감을 달성한 정량 벤치마크는 후속 논문 Candea 외 OSDI 2004 'Microreboot — A Technique for Cheap Recovery', pp. 31-44에서 실증됨.)
  - **핵심 수치·수식**: Crash-Only 2원칙: (1) 모든 상태는 충돌 안전 외부 저장소에 격리, (2) 종료=즉시 크래시·복구=단일 재시작 경로 (정량 마이크로리부트 10x 벤치마크는 후속 Candea et al., OSDI 2004 참조)
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 / SE-for-Agent-Control — 정상 종료 경로 대신 외부 강제 종료와 외부화된 영속 상태로부터의 즉각적 복구만을 두는 충돌 전용 설계가 Sigkill Foundry의 프로세스 단위 컨텍스트 폐기·재기동 아키텍처의 직접적 원형이다.
  - **독립 감사 반영 정정 사항**: Bibliographic metadata (HotOS-IX 2003, USENIX Association, pp. 67–72; official URL https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) and the two-rule crash-only model are verified. However, fix the misattributed empirical benchmark in core_finding_ko and key_numbers_or_formulas: HotOS-IX 2003 ("Crash-Only Software") is a 6-page workshop position paper; the quantitative finding that microreboots recover transient application faults more than an order of magnitude faster than full restarts with an order of magnitude savings in lost work was empirically demonstrated in the follow-up conference paper Candea, Kawamoto, Fujiki, Friedman, and Fox, "Microreboot — A Technique for Cheap Recovery" (OSDI 2004, pp. 31–44). Either remove that quantitative benchmark from this entry or explicitly cite OSDI 2004 for it.
- **`track-G-10`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Making Reliable Distributed Systems in the Presence of Software Errors** (2003)
  - **저자**: Joe Armstrong
  - **학회·저널·출판**: Doctoral Dissertation, Royal Institute of Technology (KTH), Stockholm (TRITA-IMIT-LECS AVH 03:09 / SICS Dissertation Series 34) · **식별자**: `ISRN KTH/IMIT/LECS/AVH-03/09-SE` · **유형**: `book`
  - **참조 계보(상위 연결)**: `track-G-04`, `track-G-07`
  - **핵심 내용**: 대규모 소프트웨어에는 테스트와 무관하게 운영 중 오류가 필연적으로 존재한다는 현실을 전제로, 결함 없는 단일 구성 요소를 만들려 하기보다 실패할 수 있는 구성 요소들로부터 고신뢰 분산 시스템을 구축하는 Erlang과 개방형 통신 플랫폼(Open Telecom Platform)의 설계 원리를 정립했다. 공유 상태를 전혀 두지 않고 오직 메시지 전달로만 통신하는 강한 프로세스 격리, 예외 발생 시 방어적으로 망가진 상태를 이어 가지 않고 즉시 실패하는 실패 허용(Let It Crash) 철학, 그리고 종료 신호를 포착해 하위 워커를 재기동하거나 상위로 전파하는 계층형 감독 트리(supervision tree)를 통해 극단적 가용성을 달성하는 아키텍처를 제시했다.
  - **핵심 수치·수식**: 공유 가변 상태 0 · 비동기 메시지 전달 · 프로세스 격리 · Let-It-Crash · 감독 트리(Supervision Tree); 통신망 표준 가용성 목표는 'five nines'(99.999%)이며, 논문 §8.5(p. 191)의 'nine nines'(99.9999999%) 언급은 설계 목표가 아니라 11-노드 AXD301 고객 발표 자료에 대한 저자의 명시적 회의적 주석임
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 / MAS Scaling Limits / SE-for-Agent-Control — 상태 비공유 경량 프로세스 격리와 상위 감독 트리 기반의 실패 허용(Let It Crash) 재기동 모델이 오염된 에이전트 워커를 즉시 폐기하고 깨끗한 워커로 교체하는 Sigkill Foundry 및 다중 에이전트 제어의 원형을 제공한다.
  - **독립 감사 반영 정정 사항**: All bibliographic identifiers (KTH Royal Institute of Technology, Dec 2003; ISRN KTH/IMIT/LECS/AVH-03/09-SE; TRITA-IMIT-LECS AVH 03:09; SICS Dissertation Series 34 / ISSN 1101-1335 / ISRN SICS-D-34-SE) and core architectural principles (zero shared mutable state, message passing, Let-It-Crash, supervision trees) are verified. However, correct the "nine nines" statement in key_numbers_or_formulas: standard telecom availability targets are "five nines" (99.999%), whereas "99.9999999%" ("nine nines") is NOT presented as a design target in the thesis—in Section 8.5 (p. 191), Armstrong cites it with explicit skepticism/caveat as an undocumented customer operational claim from a PowerPoint presentation on an 11-node Ericsson AXD301 deployment.
- **`track-G-11`** [B등급 · 적합도 `4/5` · 조건·경계(`nuances`) · 검증 `PASS`] **API Documentation from Source Code Comments: A Case Study of Javadoc** (1999)
  - **저자**: Douglas Kramer
  - **학회·저널·출판**: Proceedings of the 17th Annual International Conference on Computer Documentation (SIGDOC '99), ACM, pp. 147–153 · **식별자**: `doi:10.1145/318372.318577` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-G-06`, `track-G-07`
  - **핵심 내용**: Java 플랫폼 개발 과정에서 소스 코드 내부의 구조화된 문서 주석(/** ... */)을 자동 추출하여 공식 응용 프로그래밍 인터페이스(Application Programming Interface) 명세서로 정착시킨 Javadoc 사례를 분석했다. 완전한 서사 문서를 코드로 변환하는 문학적 프로그래밍의 이상을 산업 현장 조건에 맞게 조정하여, 내부 구현 설명이 아니라 외부 호출자를 위한 인터페이스 계약에 집중하고 첫 문장을 간결한 동작 요약으로 작성하는 규약을 정립함으로써 후속 자동 문서 추출과 코드-문서 결합 검색 도구의 토대를 마련했다.
  - **핵심 수치·수식**: Establishes canonical inline documentation comment contract (/** ... */) co-located with source declarations, including the first-sentence behavioral summary rule used by automated API extractors and code-comment retrieval benchmarks.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control / Experiment 1 — 소스 코드 파일 내부에 구조화된 주석 헤더를 직접 동거시켜 기계 추출 가능한 계약 명세로 삼는 설계가 source-header의 YAML 헤더·4절 형식과 doctree의 코드 내 지식화(Knowledge-as-Code) 파이프라인의 공학적 연결 고리가 된다.

#### Depth 3 — 3차 최초 원전 · 고전 법칙 · 에세이

- **`track-G-12`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Relevance Weighting of Search Terms** (1976)
  - **저자**: Stephen E. Robertson, Karen Spärck Jones
  - **학회·저널·출판**: Journal of the American Society for Information Science (JASIS), Vol. 27, Issue 3, pp. 129–146 · **식별자**: `doi:10.1002/asi.4630270302` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-G-08`
  - **핵심 내용**: 정보검색에서 질의 용어에 부여할 최적 가중치를 경험적 휴리스틱이 아닌 확률 이론으로 도출한 이진 독립 모형(Binary Independence Model) 기반 적합성 가중치 이론을 확립했다. 적합 문서 집합과 비적합 문서 집합에서 특정 용어가 출현할 확률의 로그 오즈 비율로 용어 가중치를 정의하고, 소표본 분할표에서 0으로 나누기 오류와 과대추정을 방지하는 0.5 보정 추정 공식을 제시하여 이후 Okapi BM25의 직접적 수학 토대가 되었다.
  - **핵심 수치·수식**: RSJ relevance weight (Binary Independence Model with 0.5 smoothing): w_i = log([(r + 0.5)(N - n - R + r + 0.5)] / [(R - r + 0.5)(n - r + 0.5)]), where N = total docs, n = docs containing term, R = relevant docs, r = relevant docs containing term.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 — 결정적 어휘 검색(BM25)의 수학적 원조인 이진 독립 모형 기반 로그 오즈 가중치 공식을 정립하여, 신경망 블랙박스 없이도 통계적으로 정당화되는 코드·문서 검색 순위 산정의 1차 원전을 제공한다.
- **`track-G-13`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Literate Programming** (1984)
  - **저자**: Donald E. Knuth
  - **학회·저널·출판**: The Computer Journal, Vol. 27, Issue 2, pp. 97–111 · **식별자**: `doi:10.1093/comjnl/27.2.97` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-G-11`
  - **핵심 내용**: 프로그래밍의 주된 목표를 컴퓨터에 명령을 내리는 일이 아니라 컴퓨터가 무엇을 하길 원하는지 인간에게 명확히 설명하는 일로 재정의한 문학적 프로그래밍(Literate Programming) 패러다임을 창시했다. 단일 원본 파일(.WEB)에서 컴파일러가 실행할 소스 코드를 추출·재배열하는 탱글(Tangle)과 인간이 읽을 조판 문서와 상호 참조를 생성하는 위브(Weave)라는 두 결정적 변환을 통해, 코드와 설명 문서가 분리되어 부패하는 문제를 구조적으로 해결하는 원리를 제시했다.
  - **핵심 수치·수식**: Single canonical WEB source with two deterministic projections: Tangle (extracts executable machine source code) and Weave (extracts human-readable structured documentation and cross-references).
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control / Common Rubric/Core Question — 코드와 설계 설명을 단일 정본 아티팩트에 통합하고 기계용 코드와 인간·에이전트용 문서를 결정적으로 투영하는 사상이 Knowledge-as-Code, doctree, source-header 설계의 최상위 고전 원전이다.
- **`track-G-14`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Protection** (1971)
  - **저자**: Butler W. Lampson
  - **학회·저널·출판**: Proceedings of the 5th Princeton Conference on Information Sciences and Systems (1971), pp. 437–443; reprinted in ACM SIGOPS Operating Systems Review, Vol. 8, No. 1 (1974), pp. 18–24 · **식별자**: `doi:10.1145/775265.775268` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-G-09`, `track-G-10`
  - **핵심 내용**: 운영체제에서 서로 신뢰할 수 없는 프로세스나 주체들이 자원을 안전하게 격리·공유하기 위한 수학적 추상 모형인 접근 행렬(Access Matrix)을 최초로 정식화했다. 보호 영역(주체·프로세스)을 행으로, 파일·메모리 등 보호 대상 객체를 열로 두고 각 셀에 허용된 접근 권한을 명시함으로써, 열 기준 저장 방식인 접근 제어 목록(Access Control List)과 행 기준 위임 방식인 권한 증표(Capability)를 단일 형식 이론으로 통합하고 프로세스 격리의 기초를 확립했다.
  - **핵심 수치·수식**: Access Matrix M[domain, object] -> set of access rights; unifies column-wise Access Control Lists (ACLs) and row-wise Capabilities as formal primitives of process and memory isolation.
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control / MAS Scaling Limits — 주체·객체·권한을 행렬로 엄격히 격리하는 보호 영역(protection domain) 이론이 다중 에이전트 및 Sigkill Foundry 프로세스 간 권한·상태 오염을 차단하는 가장 근원적인 운영체제 보안 원전이다.

### 트랙 H — 커널 관측성(`eBPF`) · 공급망 출처 증명 · 인공지능 코드 보안 · 고전 튜링상 에세이 원전 (14편)

#### Depth 0 — 최전선 · 최고 영향력 앵커 (2024–2026)

- **`track-H-01`** [A등급 · 적합도 `4/5` · 조건·경계(`nuances`) · 검증 `PASS`] **Validating the eBPF Verifier via State Embedding** (2024)
  - **저자**: Hao Sun, Zhendong Su
  - **학회·저널·출판**: 18th USENIX Symposium on Operating Systems Design and Implementation (OSDI '24), pp. 615-628 · **식별자**: `ISBN:978-1-939133-40-3 (https://www.usenix.org/conference/osdi24/presentation/sun-hao)` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 리눅스 커널의 extended Berkeley Packet Filter (확장 버클리 패킷 필터) 검증기는 커널 수준 관측성과 보안 집행의 핵심이지만, 검증기 자체에 논리 결함이 존재하면 오히려 커널 권한 상승 통로가 될 수 있음을 입증했다. 저자들은 검증기가 안전하다고 판정한 프로그램 내부에 구체적 실행 상태를 직접 내장해 검증기의 추상 근사 정확도를 스스로 시험하게 만드는 상태 내장(State Embedding) 기법을 제안했다. 한 달간의 실험만으로 기존에 알려지지 않은 15개의 검증기 논리 결함을 발견했으며, 이 중 2개는 로컬 권한 상승으로 이어지는 보안 취약점이었다. 커널 검증기조차 완벽한 무결성 보증이 아니라 지속적 검증 대상인 신뢰 컴퓨팅 기반(Trusted Computing Base)임을 보여 준다.
  - **핵심 수치·수식**: 15 previously unknown logic bugs found in 1 month; 10 quickly patched; 2 exploitable local privilege escalation vulnerabilities in the Linux kernel extended Berkeley Packet Filter verifier.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 & SE-for-Agent-Control (Software Engineering for Agent Control — 에이전트 제어를 위한 소프트웨어 공학): 커널 수준 관측성과 검증기를 에이전트 실행 경계로 채택할 때 검증기 자체를 신뢰 컴퓨팅 기반으로 검증해야 하는 한계와 검증 파이프라인 설계 근거를 제공
- **`track-H-02`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs** (2025)
  - **저자**: Joseph Spracklen, Raveen Wijewickrama, A H M Nazmus Sakib, Anindya Maiti, Bimal Viswanath, Murtuza Jadliwala
  - **학회·저널·출판**: 34th USENIX Security Symposium (USENIX Security '25), pp. 3687-3706 · **식별자**: `ISBN:978-1-939133-52-6; arXiv:2406.10279; Artifact DOI:10.5281/zenodo.14676377` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: 코드 생성용 Large Language Model (대규모 언어 모델)이 실제 공개 패키지 저장소(Python Package Index 및 Node Package Manager)에 존재하지 않는 패키지 이름을 그럴듯하게 지어내는 패키지 환각(Package Hallucination) 현상을 대규모로 계량 분석했다. 상용 및 공개 모델 16종에서 576,000개의 코드 표본을 생성해 검사한 결과, 공개 모델은 평균 21.7% 이상, 상용 모델은 평균 5.2% 이상에서 존재하지 않는 패키지를 추천했으며 고유한 환각 패키지 이름이 205,474개에 달했다. 공격자가 이 환각 이름을 선점해 악성 코드를 등록하면 에이전트나 개발자가 설치 명령을 실행하는 순간 공급망 침해가 발생하는 패키지 혼동 공격 표면이 형성된다. 검색 증강 생성(Retrieval-Augmented Generation), 자가 탐지, 미세 조정을 통해 환각 비율을 낮출 수 있음도 함께 평가했다.
  - **핵심 수치·수식**: 16개 코드 생성 모델 평균 패키지 환각률 19.7%(총 576,000개 생성 코드 표본); 슬롭스쿼팅(Slopsquatting) 공급망 공격 표면 실증
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & SE-for-Agent-Control (Software Engineering for Agent Control — 에이전트 제어를 위한 소프트웨어 공학): 대규모 언어 모델 코딩 에이전트가 존재하지 않는 외부 패키지를 환각 생성해 공급망 공격 면을 넓히는 위험을 실증하며, 결정적 의존성 검증 게이트와 출처 검증의 필요성을 뒷받침
  - **독립 감사 반영 정정 사항**: Add official published proceedings page numbers (pp. 3687-3706) to venue and proceedings ISBN:978-1-939133-52-6 to identifier alongside arXiv:2406.10279 and Artifact DOI:10.5281/zenodo.14676377. Optionally note the 19.7% overall mean hallucination rate across all 16 models.
- **`track-H-03`** [A등급 · 적합도 `4/5` · 조건·경계(`nuances`) · 검증 `PASS`] **Signing in Four Public Software Package Registries: Quantity, Quality, and Influencing Factors** (2024)
  - **저자**: Taylor R. Schorlemmer, Kelechi G. Kalu, Luke Chigges, Kyung Myung Ko, Eman Abu Ishgair, Saurabh Bagchi, Santiago Torres-Arias, James C. Davis
  - **학회·저널·출판**: 2024 IEEE Symposium on Security and Privacy (IEEE S&P '24), pp. 1160-1178 · **식별자**: `DOI:10.1109/SP54263.2024.00215 (arXiv:2401.14635)` · **유형**: `conference`
  - **참조 계보(상위 연결)**: 최상위 앵커(Depth 0)
  - **핵심 내용**: Maven Central, Python Package Index, Docker Hub, Hugging Face 등 4대 공개 소프트웨어 및 기계학습 모델 저장소에서 아티팩트 서명의 양과 품질을 장기 실측했다. 반강제 서명 정책을 시행해 온 Maven Central을 제외한 나머지 3개 저장소는 자발적 서명 비율이 2% 미만으로 극히 낮았다. 더 나아가 서명이 존재하는 경우에도 만료·누락·손상된 공개 키 때문에 대다수 저장소에서 30% 이상이 검증에 실패했으며, Python Package Index는 유효 서명 비율이 48.4%, Hugging Face는 1,240개 중 296개(23.9%)에 불과했다. 공급망 사건 보도나 권고 표준만으로는 서명 채택이 늘지 않으며, 저장소 차원의 강제 정책이 서명량을 결정하고 전용 통합 도구가 서명 품질을 결정한다는 경계 조건을 제시한다.
  - **핵심 수치·수식**: 4 registries (Maven Central >499,000 packages with 10% random sample, PyPI, Docker Hub, Hugging Face); <2% signed on PyPI, Docker Hub, and Hugging Face; >=30% invalid signatures on most registries; PyPI 48.4% valid (since Jan 2023); Hugging Face 23.9% valid (296/1,240).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 & Common Rubric/Core Question: 암호학적 서명과 출처 증명을 단순 권고에 맡기면 채택률과 유효성이 무너짐을 실증하며, 에이전트 도구 체인에서 강제 정책과 통합 자동 서명 도구가 필수임을 입증

#### Depth 1 — 1차 선행 · 직접 인용 핵심 문헌

- **`track-H-04`** [A등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Simple and Precise Static Analysis of Untrusted Linux Kernel Extensions** (2019)
  - **저자**: Elazar Gershuni, Nadav Amit, Arie Gurfinkel, Nina Narodytska, Jorge A. Navas, Noam Rinetzky, Leonid Ryzhyk, Mooly Sagiv
  - **학회·저널·출판**: 40th ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI '19), pp. 1069-1084 · **식별자**: `DOI:10.1145/3314221.3314590` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-H-01`
  - **핵심 내용**: 신뢰할 수 없는 사용자 작성 extended Berkeley Packet Filter (확장 버클리 패킷 필터) 커널 확장 프로그램의 메모리 안전성과 종료 가능성을 정적으로 검증하는 분석기 PREVAIL을 제안했다. 당시 리눅스 커널 기본 검증기는 깊이 우선 경로 탐색에 의존해 규모가 커지면 폭발하고 일반 반복문을 허용하지 못하는 한계가 있었다. 저자들은 확장 버클리 패킷 필터 프로그램이 메모리에 접근하는 규칙적인 패턴에 주목해, 비용이 큰 다면체(Polyhedra) 영역 대신 레지스터와 오프셋 차이를 효율적으로 추적하는 구역(Zone) 추상 영역 기반의 추상 해석(Abstract Interpretation)을 적용했다. 리눅스 커널, Cilium, Open vSwitch, Suricata 등에서 수집한 실제 프로그램 192개 중 191개를 프로그램당 5초 미만으로 안전 검증했고 반복문 포함 프로그램까지 검증에 성공했다.
  - **핵심 수치·수식**: 192 real-world extended Berkeley Packet Filter programs benchmarked; PREVAIL (Zone domain) verified 191/192 in <5 seconds each including loops; Interval domain failed 64 programs; Polyhedra domain failed 21 programs.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 & SE-for-Agent-Control (Software Engineering for Agent Control — 에이전트 제어를 위한 소프트웨어 공학): 신뢰할 수 없는 커널 관측·확장 코드를 실행 전에 정적 추상 해석으로 기계 검증하는 방법론의 원형을 제시하여 에이전트 안전 게이트 설계와 직결
- **`track-H-05`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Do Users Write More Insecure Code with AI Assistants?** (2023)
  - **저자**: Neil Perry, Megha Srivastava, Deepak Kumar, Dan Boneh
  - **학회·저널·출판**: 2023 ACM SIGSAC Conference on Computer and Communications Security (ACM CCS '23), pp. 2785-2799 · **식별자**: `DOI:10.1145/3576915.3623157 (arXiv:2211.03622)` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-H-02`
  - **핵심 내용**: 인공지능 코드 보조 도구(OpenAI codex-davinci-002)의 사용이 실제 개발자가 작성하는 코드의 보안성과 보안 확신도에 미치는 영향을 통제 사용자 실험으로 검증했다. 참가자 47명이 파이썬(Python), 자바스크립트(JavaScript), C 언어로 구성된 5개 보안 과제를 수행한 결과, 4개 과제에서 인공지능 보조 도구를 사용한 집단이 대조군보다 통계적으로 유의하게 덜 안전한 코드를 작성했다. 동시에 인공지능 보조 집단은 취약한 코드를 제출하고도 자신의 코드가 안전하다고 믿는 과신(Overconfidence) 경향이 유의하게 높았다. 반대로 인공지능 출력을 의심하고 프롬프트를 적극적으로 재구성하며 검토한 참가자일수록 보안 결함이 적었다.
  - **핵심 수치·수식**: 47 participants across 5 security tasks in 3 languages (Control vs. AI Assistant secure rates): Task 1 Python symmetric encryption 43% vs. 21%; Task 2 Python Elliptic Curve Digital Signature Algorithm signing 21% vs. 3%; Task 3 Python sandboxed path traversal 29% vs. 9%; Task 4 JavaScript Structured Query Language injection 64% vs. 39%; Task 5 C buffer/integer conversion 21% vs. 21%.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & Common Rubric/Core Question: 인공지능 보조 도구가 보안 취약 코드 비중을 높이면서도 작성자의 과신을 유발함을 실증하여, 주관적 신뢰 대신 외부 결정적 검증과 공통 평가 기준표가 필수임을 입증
- **`track-H-06`** [A등급 · 적합도 `5/5` · 반증·한계(`challenges`) · 검증 `PASS`] **Lost at C: A User Study on the Security Implications of Large Language Model Code Assistants** (2023)
  - **저자**: Gustavo Sandoval, Hammond Pearce, Teo Nys, Ramesh Karri, Siddharth Garg, Brendan Dolan-Gavitt
  - **학회·저널·출판**: 32nd USENIX Security Symposium (USENIX Security '23), pp. 2205-2222 · **식별자**: `ISBN:978-1-939133-37-3` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-H-02`
  - **핵심 내용**: 자동 생성 모드만 평가한 기존 연구와 달리, 실제 개발자가 Large Language Model (대규모 언어 모델) 코드 보조 도구(OpenAI code-cushman-001)의 제안을 수락·수정·거부하며 저수준 C 코드를 작성할 때의 보안 영향을 통제 실험으로 측정했다. 58명의 참가자가 포인터와 배열 조작이 까다로운 C 단일 연결 리스트 기반 쇼핑 목록 응용 프로그램 인터페이스(Application Programming Interface)를 구현한 결과, 인공지능 보조 집단의 치명적 보안 버그 발생률은 대조군 대비 최대 10% 이내의 작은 차이만 보였다. 이는 인간이 개입해 제안을 수정·여과하는 환경에서는 완전 자동 생성 평가에서 관찰된 높은 취약점 비율이 그대로 전이되지 않음을 보여 주는 핵심 반증이다.
  - **핵심 수치·수식**: 58 participants implementing a pointer-intensive C singly-linked list Application Programming Interface; Large Language Model-assisted participants produced critical security bugs at a rate no greater than 10% higher than the control group.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & Experiment 1: 인공지능 코드 보조의 보안 악화가 조건 없이 항상 폭증하는 것은 아니며 인간 검토 루프와 언어·작업 맥락에 따라 효과가 달라진다는 반증·경계 조건을 제공
- **`track-H-07`** [A등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Sigstore: Software Signing for Everybody** (2022)
  - **저자**: Zachary Newman, John Speed Meyers, Santiago Torres-Arias
  - **학회·저널·출판**: 2022 ACM SIGSAC Conference on Computer and Communications Security (ACM CCS '22), pp. 2353-2367 · **식별자**: `DOI:10.1145/3548606.3560596` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-H-03`
  - **핵심 내용**: 전통적인 소프트웨어 서명 방식(Pretty Good Privacy 등)이 장기 비밀 키 생성·보관·폐기 부담 때문에 실무 채택에 실패해 온 문제를 해결하기 위해 키 없는 신원 기반 서명 체계인 Sigstore의 보안 모델과 구조를 정립했다. 개발자나 자동화 파이프라인이 OpenID Connect (오픈아이디 커넥트) 신원 공급자로 인증하면 인증 기관 Fulcio가 수 분 단위의 단기 X.509 인증서를 발급하고, 서명 도구 Cosign으로 아티팩트에 서명한 뒤, 모든 서명 사건을 수정 불가능한 추가 전용 투명성 로그 Rekor에 기록한다. 이를 통해 장기 키 유출과 키 관리 피로를 제거하면서도 시점 증명과 공개 감사 가능성을 동시에 확보했다.
  - **핵심 수치·수식**: 4-component keyless signing architecture: OpenID Connect identity federation + Fulcio short-lived X.509 Certificate Authority (minutes-scale lifetime) + Rekor immutable append-only transparency log + Cosign signing/verification client.
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 & SE-for-Agent-Control (Software Engineering for Agent Control — 에이전트 제어를 위한 소프트웨어 공학): 장기 비밀 키 관리 마찰을 없애고 단기 인증서와 투명성 로그로 에이전트 및 인간 커밋·산출물 서명을 자동화하는 아키텍처 근거를 제공

#### Depth 2 — 2차 방법론 · 공학 이정표 문헌

- **`track-H-08`** [A등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `REVISE_METADATA`] **Asleep at the Keyboard? Assessing the Security of GitHub Copilot's Code Contributions** (2022)
  - **저자**: Hammond Pearce, Baleegh Ahmad, Benjamin Tan, Brendan Dolan-Gavitt, Ramesh Karri
  - **학회·저널·출판**: 2022 IEEE Symposium on Security and Privacy (IEEE S&P '22), pp. 754-768 · **식별자**: `DOI:10.1109/SP46214.2022.9833571` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-H-05`, `track-H-06`
  - **핵심 내용**: GitHub Copilot이 CWE 상위 취약점 시나리오 89개에서 생성한 1,689개 프로그램을 정적·수동 분석한 최초의 대규모 보안 실증 연구로, 전체 1,689개 프로그램 중 약 40.73%가 보안 취약점을 포함했으며 최상위 신뢰도 추천안에서도 39.33%(35/89)가 취약함을 밝혀 인공지능 생성 코드에 대한 독립 보안 게이트의 필수성을 입증했다.
  - **핵심 수치·수식**: 전체 1,689개 생성 프로그램 중 40.73% 취약; 최상위 신뢰도 추천안 89건 중 39.33%(35/89) 취약
  - **실험 1·2 및 워크스페이스 연결**: Experiment 1 & SE-for-Agent-Control (Software Engineering for Agent Control — 에이전트 제어를 위한 소프트웨어 공학): 무검증 인공지능 코드 생성의 기저 취약점 비율이 약 40%에 달함을 보여 주어, 정적 분석·테스트·설계 제약을 강제하는 하네스 필요성의 1차 실증 근거를 제공
  - **독립 감사 반영 정정 사항**: Correct the conflated vulnerability percentage in core_finding_ko and key_numbers_or_formulas: across all 1,689 generated programs, 40.73% (~40%) were vulnerable; 39.33% (35/89) specifically refers to the vulnerability rate of GitHub Copilot's top-scoring (highest-confidence) suggestions, not the aggregate across all 1,689 programs.
- **`track-H-09`** [A등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **in-toto: Providing farm-to-table guarantees for bits and bytes** (2019)
  - **저자**: Santiago Torres-Arias, Hammad Afzali, Trishank Karthik Kuppusamy, Reza Curtmola, Justin Cappos
  - **학회·저널·출판**: 28th USENIX Security Symposium (USENIX Security '19), pp. 1393-1410 · **식별자**: `ISBN:978-1-939133-06-9` · **유형**: `conference`
  - **참조 계보(상위 연결)**: `track-H-07`
  - **핵심 내용**: 소프트웨어 공급망의 개별 단계(버전 관리, 빌드, 테스트, 패키징, 배포) 중 어느 한 지점이 침해되더라도 최종 사용자가 변조나 단계 생략을 탐지할 수 있는 종단 간 출처 검증 프레임워크 in-toto를 제안했다. 프로젝트 소유자가 허용된 단계·담당 주체·입출력 규칙을 서명된 레이아웃(Layout)으로 선언하면, 각 단계 수행자는 입력 재료와 출력 산출물의 해시를 담은 링크(Link) 메타데이터에 서명해 연쇄 검증을 수행한다. 과거 실제 발생한 30건의 대규모 공급망 침해 사례에 적용한 평가에서 23건(77%)을 원천 차단할 수 있었으며, 패키지당 검증 시간은 0.6초 미만으로 실용적 성능을 보였고 Debian 재현 가능 빌드 및 Datadog 지속적 통합·배포 파이프라인에 실제 통합되었다.
  - **핵심 수치·수식**: Prevented 23/30 (77%) historical supply-chain compromises outright; ~19% average metadata storage overhead in evaluated package repository; <0.6 seconds client verification time per package (111-package corpus).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 & SE-for-Agent-Control (Software Engineering for Agent Control — 에이전트 제어를 위한 소프트웨어 공학): 소스 작성부터 빌드·검증·배포까지 각 단계를 암호학적으로 연결하는 출처 검증 프로토콜을 제시하여, 다중 에이전트 산출물 무결성과 에이전트 서명 체인의 직접 기반이 됨
- **`track-H-10`** [B등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Out of the Tar Pit** (2006)
  - **저자**: Ben Moseley, Peter Marks
  - **학회·저널·출판**: Self-published Technical Essay (February 6, 2006) · **식별자**: `Technical Essay, February 6, 2006 (66 pp., Papers We Love archive)` · **유형**: `essay`
  - **참조 계보(상위 연결)**: `track-H-04`, `track-H-05`
  - **핵심 내용**: 대규모 소프트웨어 시스템을 늪에 빠뜨리는 가장 근본적인 원인이 도메인 본질의 복잡도(Essential Complexity)가 아니라 설계·도구 선택에서 비롯된 우발적 복잡도(Accidental Complexity)임을 논증했다. 특히 전역적·가변적 상태(Mutable State)와 명시적 제어 흐름(Control Flow)이 상태 공간을 지수적으로 팽창시켜 테스트와 비형식적 추론을 모두 무력화한다고 진단했다. 해법으로 순수 함수형 논리와 에드거 코드(Edgar Codd)의 관계형 데이터 모델을 결합한 Functional Relational Programming (함수형 관계형 프로그래밍)을 제안해, 필수 상태·순수 논리·부수 효과 인터페이스를 엄격히 분리해야 함을 보였다. 이는 현대 Functional Core, Imperative Shell (함수형 코어, 명령형 셸) 설계 원칙의 직접적 선조이다.
  - **핵심 수치·수식**: 66-page complexity taxonomy: Essential vs. Accidental Complexity; identifies mutable state and control flow as dominant drivers of exponential test-space explosion; 3-part separation (essential state, essential logic, accidental state/control).
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control (Software Engineering for Agent Control — 에이전트 제어를 위한 소프트웨어 공학) & MAS Scaling Limits (Multi-Agent System Scaling Limits — 다중 에이전트 시스템 확장 한계): 가변 상태와 제어 흐름이 우발적 복잡도의 핵심 원인임을 규명한 고전으로, 함수형 코어·명령형 셸 아키텍처와 에이전트 추론 가능성 확보의 직접적 이론 토대

#### Depth 3 — 3차 최초 원전 · 고전 법칙 · 에세이

- **`track-H-11`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **Programming as Theory Building** (1985)
  - **저자**: Peter Naur
  - **학회·저널·출판**: Microprocessing and Microprogramming, Vol. 15, Issue 5, pp. 253-261 · **식별자**: `DOI:10.1016/0165-6074(85)90032-8` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-H-08`, `track-H-10`
  - **핵심 내용**: 프로그래밍의 본질은 소스 코드 텍스트나 문서를 생산하는 작업이 아니라, 시스템이 현실 세계의 문제를 어떻게 해결하는지에 관한 일관된 정신적 이론(Theory)을 구축하는 활동이라고 정의했다. 저자는 이 이론이 단순한 텍스트 문서를 초월하여 세 가지 능력—현실 세계 사안과 프로그램의 대응 설명, 현재 구조가 선택된 설계 근거 제시, 새로운 변경 요구에 일관되게 대응하는 능력—으로 나타난다고 밝혔다. 원래 이론을 공유하지 못한 수정자가 코드 텍스트만 국소적으로 고치기 시작하면 불협화음 패치가 누적되어 프로그램의 구조적 부패(Decay)와 사멸이 발생한다. 이는 인간이나 기계가 검증 가능한 설계 이론을 보존하지 않은 채 인공지능이 코드를 양산·수정할 때 코드베이스가 빠르게 붕괴하는 이유를 정확히 설명한다.
  - **핵심 수치·수식**: 3 core capacities of an internal system theory (real-world mapping, design rationale, coherent modification response); structural decay formulaic mechanism: modification without theory possession -> discordant patches -> architectural collapse.
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & MAS Scaling Limits (Multi-Agent System Scaling Limits — 다중 에이전트 시스템 확장 한계): 코드 텍스트와 문서만 남기고 설계 이론을 보존하지 못한 채 에이전트가 코드를 반복 수정할 때 구조적 부패가 가속되는 근본 원인을 설명하며, 결정 문서와 기계 검증 불변식으로 이론을 외재화해야 할 근거를 제공
- **`track-H-12`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **Reflections on Trusting Trust** (1984)
  - **저자**: Ken Thompson
  - **학회·저널·출판**: Communications of the ACM, Vol. 27, Issue 8, pp. 761-763 (ACM Turing Award Lecture) · **식별자**: `DOI:10.1145/358198.358210` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-H-09`
  - **핵심 내용**: 프로그램에 트로이 목마가 없다는 주장을 어디까지 신뢰할 수 있는가를 묻고, 깨끗한 소스 코드 감사만으로는 최종 실행 바이너리의 무결성을 보장할 수 없음을 3단계 논증으로 증명했다. 1단계 자기 복제 프로그램(Quine)에서 출발해, 2단계로 부트스트랩 컴파일러 바이너리가 소스 코드에서 삭제된 지식까지 영구 보존할 수 있음을 보였고, 3단계로 로그인 프로그램에 뒷문을 주입함과 동시에 컴파일러 자신을 다시 컴파일할 때 그 주입 논리까지 스스로 복제하는 컴파일러 트로이 목마를 구성했다. 변조 코드를 컴파일러 소스에서 완전히 지운 뒤에도 바이너리를 통해 뒷문이 영구 전파되므로, 신뢰는 소스 코드를 넘어 컴파일러·도구 체인·하드웨어 계층 전체의 출처 증명과 독립 검증으로 확장되어야 한다.
  - **핵심 수치·수식**: 3-stage compiler Trojan construction: Stage I (quine self-reproduction) -> Stage II (bootstrapped binary memory) -> Stage III (self-perpetuating backdoor in login and compiler binaries with 0 lines of malicious source code remaining).
  - **실험 1·2 및 워크스페이스 연결**: Experiment 2 & Common Rubric/Core Question: 소스 코드 검토만으로는 빌드 도구 체인과 실행 환경에 숨은 오염을 탐지할 수 없음을 증명한 원전으로, 하드웨어 신뢰 뿌리·재현 가능 빌드·종단 간 공급망 출처 증명의 이론적 출발점
- **`track-H-13`** [S등급 · 적합도 `4/5` · 지지(`supports`) · 검증 `PASS`] **The Emperor's Old Clothes** (1981)
  - **저자**: C. A. R. Hoare
  - **학회·저널·출판**: Communications of the ACM, Vol. 24, Issue 2, pp. 75-83 (ACM Turing Award Lecture) · **식별자**: `DOI:10.1145/358549.358561` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-H-10`
  - **핵심 내용**: Algol 60의 성공과 PL/I, Algol 68, Ada 설계 위원회에서의 과도한 기능 팽창 경험을 회고하며, 시스템 명세의 복잡성이 신뢰성을 파괴하는 메커니즘을 해부했다. 소프트웨어 설계에는 결함이 명백히 없을 만큼 단순하게 만드는 길과, 명백한 결함이 보이지 않을 만큼 복잡하게 만드는 두 가지 길이 있으며 첫 번째 길이 훨씬 어렵지만 유일하게 안전하다고 역설했다. 신뢰성의 대가는 극도의 단순성 추구이며, 검증 가능성을 희생해 기능을 덧붙이는 설계는 결국 누구도 전체를 이해할 수 없는 취약한 시스템으로 귀결된다고 경고했다.
  - **핵심 수치·수식**: 2 canonical design regimes (obviously no deficiencies via simplicity vs. no obvious deficiencies via complexity); empirical lessons across 4 landmark language specs (Algol 60, PL/I, Algol 68, Ada).
  - **실험 1·2 및 워크스페이스 연결**: SE-for-Agent-Control (Software Engineering for Agent Control — 에이전트 제어를 위한 소프트웨어 공학) & MAS Scaling Limits (Multi-Agent System Scaling Limits — 다중 에이전트 시스템 확장 한계): 명세와 규칙이 비대해질수록 결함이 숨어들고 신뢰성이 붕괴한다는 원칙을 제시하여, 단순하고 검증 가능한 명세·계약 설계의 기준을 제공
- **`track-H-14`** [S등급 · 적합도 `5/5` · 지지(`supports`) · 검증 `PASS`] **The Humble Programmer** (1972)
  - **저자**: Edsger W. Dijkstra
  - **학회·저널·출판**: Communications of the ACM, Vol. 15, Issue 10, pp. 859-866 (ACM Turing Award Lecture) · **식별자**: `DOI:10.1145/355604.361591` · **유형**: `classic-paper`
  - **참조 계보(상위 연결)**: `track-H-10`
  - **핵심 내용**: 하드웨어 성능이 폭발적으로 성장하던 시기 발생한 소프트웨어 위기의 근본 원인을 인간의 제한된 인지 용량과 무절제하게 비대해진 도구·프로그램 복잡도의 충돌로 진단했다. 특히 프로그램 테스트는 버그의 존재를 드러내는 데는 매우 효과적이지만 버그의 부재를 증명하는 데는 본질적으로 불충분하다는 고전 명제를 정식화했다. 또한 PL/I 같은 과잉 설계 도구를 7,000개의 버튼과 스위치가 달린 조종석에 비유하며, 사후 디버깅에 의존하기보다 처음부터 구조적 단순성과 논리적 추론이 가능하도록 설계·검증하는 겸손한 규율이 필수임을 밝혔다.
  - **핵심 수치·수식**: Canonical testing limit theorem ("program testing can be a very effective way to show the presence of bugs, but is hopelessly inadequate for showing their absence"); PL/I complexity critique ("7,000 buttons, switches, and handles").
  - **실험 1·2 및 워크스페이스 연결**: Common Rubric/Core Question & SE-for-Agent-Control (Software Engineering for Agent Control — 에이전트 제어를 위한 소프트웨어 공학): 테스트만으로는 결함의 부재를 증명할 수 없다는 근본 명제를 제시하여, 테스트 통과율 외에 정적 검증·구조적 단순성·불변식 검증을 결합한 평가 기준표 설계의 이론적 뿌리를 제공

