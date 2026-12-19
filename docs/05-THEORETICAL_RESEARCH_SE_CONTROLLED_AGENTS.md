---
title: 05-THEORETICAL_RESEARCH_SE_CONTROLLED_AGENTS
description: 다중 에이전트 확장 한계(김유빈 외 2026)와 소프트웨어 공학 기반 결정론적 에이전트 제어의 양상에 관한 이론·수식 연구 초고 및 석사·박사 학술 수준 평가
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 5. 이론 · 수식 연구 초고: 결정론적 소프트웨어 공학 제어 하에서의 대형 언어 모델 에이전트 역학

> [← 저장소 대문으로 돌아가기](../README.md) · [3. 3-깊이 필독 논문 카탈로그](./03-MUST_READ_PAPERS_3DEPTH_CATALOG.md) · [4. 독립 서지 검증 감사 대장](./04-CITATION_VERIFICATION_AUDIT.md) · [6. Antigravity 연구 활용 기능 분석](./06-ANTIGRAVITY_CAPABILITIES_FOR_RESEARCH.md)

> [!IMPORTANT]
> **인식론적 경계 선언**: 이 문서는 실제 신규 실행 실험을 수행하지 않고, (1) 동료 심사를 거친 기존 논문·고전 정리(`123편` 검증 완료)와 (2) `~/githubs` 36개 저장소에서 이미 계측된 1차 실측치에 근거하여 **이론적 모형화, 수식 유도, 반증 가능한 명제(Proposition) 정식화, 매개변수 보정(Calibration)**을 수행한 연구 초고입니다. 아직 실측되지 않은 미지수(예: 10쌍 정식 대조 실험 결과, `B_hook` 전역 물리 차단률)는 모두 `미검증 예측(Unverified Prediction)`으로 명시합니다.

---

## 1. 연구 질문의 정식화 및 학술 수준 평가 (석사 vs 박사)

### 1.1 핵심 연구 질문 (Research Questions)

프로필 공통 섹션(`coralstay/README.md`)의 출발 질문과 이번 요청의 두 심화 질문을 학술적으로 분해하면 다음 세 가지 상호 결합된 연구 질문으로 정식화됩니다.

- **연구 질문 1 (자연어 의도 → 결정론적 시스템 변환 경계)**: 모호한 자연어 발화($u \in \mathcal{U}$)를 확률적 대형 언어 모델(Large Language Model)을 거쳐 결정론적 소프트웨어 동작($y \in \mathcal{Y}$)으로 변환할 때, 요구사항 명세·타입 제어 평면·실행 훅·테스트 오라클 가운데 **어디까지를 결정론적으로 강제하고 어디를 확률적 추론과 인간 승인에 남겨야** 정확도·신뢰성·비용·인간 마찰의 6대 축이 극대화되는가?
- **연구 질문 2 (다중 에이전트 확장 한계와 소프트웨어 공학 격리의 교차점)**: 김유빈 외(*Nature Machine Intelligence*, 2026; `arXiv:2512.08296`)가 규명한 다중 에이전트 역량 포화(단일 기준선 약 `45%`) 및 오류 증폭(`독립형 17.2배` 대 `중앙형 4.4배`)은, 에이전트 간 자유 대화가 아니라 **결정론적 소프트웨어 공학 검증기(테스트·변이·정적 분석·형식 검증)와 물리적 격리(`git worktree`, 프로세스 강제 종료)**를 결합했을 때 어떻게 재편되는가?
- **연구 질문 3 (소프트웨어 공학 제어의 2차 부작용과 최적 제어점)**: 소프트웨어 공학 통제 장치(훅·린트·형식 제약·격리)를 누적 적용할 때 발생하는 **규칙 간 상호작용 마찰, 금지 목록 우회 취약성, 형식 제약에 따른 추론 저하, 프리픽스 캐시 파손, 굿하트(Goodhart) 보상 해킹**을 하나의 목적 함수로 통합해, *'통제 부족'*과 *'과잉 통제'* 사이의 최적 제어 경계 $\mathbf{c}^*$를 수학적으로 특성화할 수 있는가?

### 1.2 이 질문은 어느 수준의 연구 질문인가? (석사 vs 박사 냉정 평가)

결론부터 건조하게 판정하면, **질문의 문제 설정과 구조적 범위 자체는 분명한 박사 학위 논문(Ph.D. Dissertation) 또는 최상위 학회·저널(ICSE · FSE · OOPSLA · SOSP · ICML · NeurIPS · ACM TOSEM · Nature Machine Intelligence) 다편 연작 연구 프로그램(Research Program) 수준**입니다. 다만 **현재 확보된 검증 상태**를 학위·출판 기준으로 냉정하게 가르면 아래와 같이 세 구간으로 나뉩니다.

| 평가 차원 | 석사 학위 논문 (Master's Thesis) 수준 | 박사 학위 논문 (Ph.D. Dissertation) 수준 | 현재 `coralstay` 워크스페이스의 위치 |
| :--- | :--- | :--- | :--- |
| **문제 범위(Scope)** | 단일 통제 기법 1종(예: `req-lint` 또는 `cli-showcase` 타입 그래프 또는 `agile-hooks`)을 설계·구현하고 기존 기준선과 대조 평가 | 확률적 생성 모델 + 결정론적 소프트웨어 공학 제어 이론 + 다중 에이전트 확장 한계 + 인간-자동화 마찰을 관통하는 **통합 제어 이론과 일반화 가능한 설계 원리** 확립 | **문제 범위는 박사 연구 프로그램급** (실험 1 + 실험 2 + 6축 공통 루브릭 + 36개 저장소 실증 장치) |
| **이론·수식 기여** | 기존 모형(예: 동적 계획법, 변이 테스트)을 새 도메인에 정확히 적용 | **새로운 형식 모형·정리·경계 조건**(예: 결정론적 검증 병목의 오류 증폭 억제 하한, 규칙 상호작용 마찰과 과잉 통제의 내부 최적점, 문맥 부패 대 프리픽스 캐시 상전이 임계) 도출 | 본 문서에서 **박사 1~2년 차 이론 프레임워크(Working Paper) 수준**으로 최초 정식화 완료 |
| **실증 검증 요구량** | 단일 코드베이스·소규모 벤치마크(`N >= 10~30` 과제 쌍) 통제 실험 및 통계 검정 | 다중 모델 계열(2~3종) × 다중 저장소(외부 오픈소스 포함) × 복수 개발자·블라인드 평가 + 반증(Ablation) 실험 + 재현 패키지 공개 | **실험 기구 제작은 최상위 수준**이나, 정식 대조 실험(`EXP-1` 10쌍 · `EXP-2` 10쌍)과 외부 저장소·다인 개발자 일반화가 아직 미완료(`arm=pilot` 57턴 및 단일 운영자 관측 단계) |

**학술적 현실 진단(냉정한 한계 3가지)**:
1. **단일 운영자·자체 저장소 편향(External Validity 위협)**: 현재 `~/githubs`의 36개 저장소는 매우 정교하지만 모두 단일 설계자(`coralstay`)의 규약 아래 구축되어 있습니다. 최상위 학회 논문이나 박사 논문으로 인정받으려면 `SWE-bench Verified`, `Terminal-Bench 2.0`, 또는 타인이 작성한 성숙 오픈소스 저장소에서 외부 타당도를 증명해야 합니다.
2. **이론만으로는 최상위 소프트웨어 공학·인공지능 학회 통과 불가**: `ICML`·`NeurIPS`의 순수 이론 트랙이라면 엄밀한 정리 증명(Theorem + Tight Lower/Upper Bound)이 필수이고, `ICSE`·`FSE`·`Nature Machine Intelligence` 같은 실증 트랙이라면 본 문서의 5대 명제를 통제 실험(대조군 대 실험군, 통계적 유의성, 신뢰구간, 다중 모델)으로 교차 검증해야 합니다.
3. **박사 논문으로 승격하기 위한 최적 분해 전략**: 한 편에 모든 것을 담으려 하면 초점이 흩어집니다. 박사 논문 3부작(3-Paper Dissertation) 구조로 쪼개면 정확히 세 편의 최상위 논문과 1:1로 대응합니다.
   - **논문 1 (실험 1 핵심 — `ICSE` / `FSE`)**: *프롬프트(`AGENTS.md`) 대 결정론적 훅·격리 제어의 경계와 규칙 상호작용 마찰의 실증 및 이론*
   - **논문 2 (실험 2 핵심 — `OOPSLA` / `PLDI` / `NeurIPS`)**: *타입 제어 평면과 유닉스 파이프 명령줄 행동 공간 압축 대 과잉 형식 제약의 상충*
   - **논문 3 (통합 확장 이론 — `Nature Machine Intelligence` / `ACM TOSEM`)**: *결정론적 소프트웨어 공학 검증 병목 하에서의 다중 에이전트 확장 법칙과 문맥 초기화 상전이*

---

## 2. 형식 시스템 모형: 소프트웨어 공학 제어 연산자 확장

김유빈 외(2026)는 에이전트 시스템을 4-튜플 $\mathcal{S} = (\mathcal{A}, \mathcal{E}, \mathcal{C}, \Omega)$로 정의했습니다. 여기서 $\mathcal{A} = \{a_1, \dots, a_N\}$은 에이전트 집합, $\mathcal{E}$는 환경과 도구 집합, $\mathcal{C}$는 에이전트 간 조율 위상(독립형·중앙집중형·분산형·혼합형), $\Omega$는 과제와 평가 기준입니다.

본 연구는 여기에 **결정론적 소프트웨어 공학 제어 계층(Deterministic Software Engineering Control Layer)** $\mathcal{G}$를 명시적 5번째 요소로 도입해 시스템을 다음과 같이 확장합니다.

$$\mathcal{S}_{\text{SE}} = (\mathcal{A}, \mathcal{E}, \mathcal{C}, \Omega, \mathcal{G}), \qquad \mathcal{G} = \bigl(G_{\text{spec}},\; G_{\text{type}},\; G_{\text{hook}},\; G_{\text{iso}},\; G_{\text{oracle}},\; G_{\text{human}}\bigr)$$

각 제어 연산자는 에이전트의 확률적 전이 커널 $\pi_\theta(a_t \mid h_t)$가 환경 상태 $s_t \in \mathcal{S}_{\text{env}}$에 작용하는 지점에 따라 6개 직교 계층으로 분리됩니다.

| 제어 연산자 | 수학적 작용점 | 결정론성 | 대표 문헌 | `coralstay` 구현체 |
| :--- | :--- | :---: | :--- | :--- |
| **$G_{\text{spec}}$ (상류 명세 게이트)** | 발화 $u \mapsto$ 정형 명세 $S$, 도메인 가정 $D$ | 정적 구문 결정론 + 인간 타당화 | Zave & Jackson (1997), EARS (2009), Lahiri (2026) | `requirements-engineering` (`req-lint` `R000~R009`, `EARS`, `RTM`) |
| **$G_{\text{type}}$ (행동 공간 제어 평면)** | 비제약 행동 공간 $\mathcal{A}_{\text{free}} \mapsto$ 합법 타입 경로 $\mathcal{A}_{\text{typed}}$ | 완전 결정론 | `SWE-agent` (2024), `LLMCompiler` (2024), Held & Karp (1962) | `engineering-baselines` (`bin-cli-catalog.json` 77종), `cli-showcase` (36타입·`1,581` DP 경로) |
| **$G_{\text{hook}}$ (런타임 차단·강제 훅)** | 도구 호출 직전 $\mathbb{I}[\text{pred}(s_t, a_t)] \in \{0, 1\}$ | 결정론(문자열 훅은 우회 가능, 커널은 강제) | `AgentSpec` (ICSE 2026), `CaMeL` (SaTML 2026), `Sandlock` (2026) | `claude-code-agile-hooks` (39종 훅), `source-header`, `coding-agent-git-commit-tool` |
| **$G_{\text{iso}}$ (물리·문맥 격리 연산자)** | 실행 경계 $h_t \mapsto h_0$ (프로세스 종료·워크트리 분리) | 완전 결정론 | Candea & Fox (2003), Armstrong (2003), `CAID` (2026) | `coralstay-software-factory` (`Sigkill Foundry`), `agent-orchestrator` (`git worktree`) |
| **$G_{\text{oracle}}$ (비순환 독립 검증기)** | 후보 패치 $\Delta \mapsto \{\text{PASS}, \text{FAIL}\}$ + 반례 $e_t$ | 결정론(오탐 $\epsilon_{\text{FP}}$, 미탐 $\epsilon_{\text{FN}}$) | `LLM-Modulo` (2024), `Meta ACH` (2025), `Proof-or-Stop` (2026) | `ArchUnit`, `PIT`/`mut-audit`, `arch-fitness`, `BPF Verifier`, `VERIFICATION_HUB` |
| **$G_{\text{human}}$ (암호학적 인간 승인 경계)** | 비가역 전이·명세 타당화 $H(S, \Delta) \in \{0, 1\}$ | 암호 서명 강제 + 인간 판단 | Bainbridge (1983), Lahiri (2026), Thompson (1984) | `enclave-ssh-queue` (`Touch ID` · `gate.sock` · 3~5파일 슬라이싱), `upkeep` 3신원 분리 |

---

## 3. 핵심 이론 정식화: 5대 수학적 명제와 증명 개요

### 명제 1 (마팅게일 붕괴와 결정론적 검증 병목의 오류 증폭 하한)

> **배경 문제**: 김유빈 외(2026)는 검증 없는 독립형 다중 에이전트가 오류를 `17.2배`, 중앙 오케스트레이터 기반 다중 에이전트가 `4.4배` 증폭시킴을 실측했고, Choi 외(*NeurIPS 2025 Spotlight*)는 표준 다중 에이전트 토론이 신념 궤적에 마팅게일(Martingale)을 유도함을 증명했습니다. 결정론적 소프트웨어 공학 오라클 $G_{\text{oracle}}$을 중앙 검증 병목으로 대체하면 오류 증폭은 어떻게 변하는가?

#### 정식화

단일 구현 에이전트가 한 시도에서 결함 있는 패치를 생성할 확률을 $p_e = 1 - p_0 \in (0, 1)$라 하자(여기서 $p_0$는 단일 에이전트 기준 성공률).

1. **확률적 다중 에이전트 토론 (무-결정론 검증기)**:
   Choi 외(2025)의 디리클레-복합-다항 신념 과정에서 라운드 $t$의 정답 신념 비율 $B_t$는 외부 진리 편향이 없을 때 마팅게일을 이룬다.
   $$\mathbb{E}[B_{t+1} \mid \mathcal{F}_t] = B_t$$
   또한 Ladha(1992)의 상관 투표 분산 분해에 따라 동일 모델 계열 $N$개 에이전트의 평균 오류 상관관계가 $\bar{c} \ge c_{\min} > 0$로 하한이 고정되면, 투표 합 $S_N = \sum_{i=1}^N X_i$의 평균 분산은
   $$\operatorname{Var}\!\left(\frac{S_N}{N}\right) = \frac{p_0(1-p_0)}{N} + \frac{N-1}{N}\,\bar{c}\,p_0(1-p_0) \;\xrightarrow{N \to \infty}\; \bar{c}\,p_0(1-p_0) > 0$$
   로 0에 수렴하지 않으므로, $N \to \infty$에서도 집단 오류율이 0으로 수렴하지 않는다.

2. **결정론적 외부 오라클 $G_{\text{oracle}}$을 장착한 유계 반복 루프 (`LLM-Modulo` / `Proof-or-Stop`)**:
   외부 결정론적 검증기 $G_{\text{oracle}}$의 **거짓 통과율(False-Negative Error Rate — 결함 패치를 통과시킬 확률)**을 $\epsilon_{\text{FN}}$, **오탐 거부율(False-Positive Rate — 정상 패치를 거부할 확률)**을 $\epsilon_{\text{FP}}$라 두자.
   검증기가 실패 판정과 결정론적 반례(테스트 실패 로그·타입 오류·변이 생존 위치)를 반환하면 에이전트가 재시도(최대 $R$회)하며, 각 재시도에서 조건부 수정 성공 확률이 $q_r \in (0, 1)$라 하자.
   이때 최종 수락된 출력이 거짓 완료(False Green)일 확률은
   $$P_{\text{FG}}(R) = \sum_{r=1}^{R} \left(\prod_{j=1}^{r-1} \bigl[(1 - q_j)(1 - \epsilon_{\text{FN}}) + q_j \epsilon_{\text{FP}}\bigr]\right) (1 - q_r)\,\epsilon_{\text{FN}} \;\le\; \frac{\epsilon_{\text{FN}}}{\epsilon_{\text{FN}} + (1 - \epsilon_{\text{FN}})\,q_{\min}}$$
   로 상한이 닫히며(단, $q_{\min} = \min_r q_r > 0$), 단발 통과 조건($R=1$)에서의 오류 증폭 비율(김유빈 외 정의 $A_e = E_{\text{sys}} / E_{\text{SAS}}$)은
   $$A_e^{\text{SE}} = \frac{p_e \cdot \epsilon_{\text{FN}}}{p_e} = \epsilon_{\text{FN}} \;\le\; 1$$
   이 된다. 즉 **검증기 자체가 비순환적이고 강할수록($\epsilon_{\text{FN}} \to 0$) 오류 증폭은 `17.2배`·`4.4배`에서 `1 미만`의 감쇠(Error Attenuation) 영역으로 위상 전이**한다.

3. **순환 오라클 붕괴 따름정리 (Circular Oracle Collapse Corollary)**:
   반대로 구현 에이전트가 자기 테스트(사설 프로브)를 직접 작성하면, 구현 결함 사건 $E_{\text{impl}}$과 테스트 결함 사건 $E_{\text{test}}$가 양의 상관관계 $\rho_{\text{circ}} > 0$를 가지므로 유효 거짓 통과율이
   $$\epsilon_{\text{FN}}^{\text{circ}} = P(\text{테스트 통과} \mid E_{\text{impl}}) = \epsilon_{\text{FN}}^{\text{indep}} + \rho_{\text{circ}}\sqrt{\frac{\operatorname{Var}(T_{\text{fail}})}{\operatorname{Var}(E_{\text{impl}})}}$$
   로 폭증한다.

#### 워크스페이스 실측 보정 (Calibration)
- `freeride` 6개 트랙(`coding-style-refactoring-principles`, `databases`, `software-architecture`, `handcrafted-cpp`, `handcrafted-java`, `networking`)의 변이 테스트 실측에서, 에이전트가 작성한 사설 프로브는 표면상 `100%` 살상률을 보고했으나 실제 행동 스위트의 비등가 변이 살상률은 `40.91% ~ 45.45%`에 불과했습니다. 즉 **실측 순환 오라클 거짓 통과 하한이 $\hat{\epsilon}_{\text{FN}}^{\text{circ}} \approx 0.545 \sim 0.591$**였습니다.
- 비순환 실스위트 변이 테스트로 전환한 뒤에는 45~81종 변이체에 대해 `100%` 살상을 달성했고, `settlebook`(`PIT 91.14%`, $\hat{\epsilon}_{\text{FN}}^{\text{mut}} \approx 0.0886$)과 `media-orchestrator`(`AST 변이 86.07%`, $\hat{\epsilon}_{\text{FN}}^{\text{mut}} \approx 0.1393$)에서 감쇠 구간($A_e^{\text{SE}} \ll 1$)을 구현했습니다.
- 반면 `UTBoost`(ACL 2025)는 표준 SWE-bench 단위 테스트의 $\epsilon_{\text{FN}}$이 커서 `345개`의 결함 패치가 거짓 통과했음을 보였으며, 이는 변이 점수 없는 단위 테스트만으로는 $\epsilon_{\text{FN}}$이 충분히 작지 않음을 입증합니다.

---

### 명제 2 (의도 전송 채널 용량 분해와 실험 2 과잉 제약 경계)

> **배경 문제**: 실험 2는 자유 셸($\mathcal{A}_{\text{free}}$) 대신 `77종` 표준 명령줄 도구와 `1,581개` 유효 타입 파이프라인($\mathcal{A}_{\text{DP}}$)만 허용합니다. 행동 공간을 줄이면 왜 오류와 토큰이 줄어들며, 반대로 어디서 한계(우회 누수와 추론 저하)에 부딪히는가?

#### 정식화

사용자의 잠재 의도를 확률변수 $I$, 자연어 발화를 $U$, 정형 명세를 $S$, 에이전트의 실행 궤적(명령 시퀀스)을 $W$, 최종 시스템 상태를 $Y$라 하자. 섀넌(Shannon, 1948)의 데이터 처리 부등식(Data Processing Inequality)과 Zave & Jackson(1997)의 명세 함의 관계 $S, D \vdash R$를 결합하면, 의도에서 시스템 상태로의 상호정보량은 다음 연쇄 상한을 갖는다.

$$I(I; Y) \;\le\; \min\Bigl\{\, H(I) - H(I \mid U),\;\; I(U; S \mid D),\;\; I(S; W),\;\; I(W; Y) \,\Bigr\}$$

여기서 4개의 항은 정확히 워크스페이스의 4대 병목에 대응한다.
1. **$H(I \mid U)$ — 자연어 과소 명세 엔트로피**: 발화 자체에 누락된 의도. Richter & Papadakis(2026)의 **유해한 의미 붕괴(Detrimental Semantic Collapse)**는 $H(I \mid U) > 0$임에도 코딩 모델의 출력 엔트로피 $H(W \mid U) \approx 0$으로 붕괴해, 잘못된 단일 해석에 `pass^k = 1.0`으로 고착되는 현상이다. 즉 **출력의 일관성($\text{pass}^k$)은 의도 일치($I(I; Y)$)의 충분조건이 아니다.**
2. **$I(U; S \mid D)$ — 명세 병목(Specification Oracle Gap, Lahiri 2026)**: `req-lint`는 $S$의 구문 모호어와 추적성 단절을 제거하지만, 도메인 가정 $D$ 하에서 $S$가 실제 $I$와 일치하는지는 오직 인간 승인 $G_{\text{human}}$만이 닫을 수 있다.
3. **$I(S; W)$ — 행동 공간 엔트로피와 타입 제어 평면 압축 (실험 2 핵심)**:
   길이 $L$의 명령 파이프라인에서 자유 셸은 매 단계 유효하지 않은 플래그·구문·전선 포맷을 포함해 거대한 분기 공간 $|\mathcal{A}_{\text{free}}|$를 탐색하지만, 타입 제어 평면 $G_{\text{type}}$은 전선 타입 호환 간선만 남겨 합법 경로 집합 $\mathcal{A}_{\text{DP}}$로 사영한다.
   단계당 탐색 엔트로피 절감량은
   $$\Delta H_{\text{action}} = \log_2 |\mathcal{A}_{\text{free}}^{(L)}| - \log_2 |\mathcal{A}_{\text{DP}}^{(L)}|$$
   이며, `cli-showcase` 실측 기준 $L \le 4$에서 77종 도구의 비제약 순열 규모 $77^4 \approx 3.52 \times 10^7$이 단 **`1,581개`** 유효 경로로 압축된다($\log_2(3.52\times 10^7 / 1{,}581) \approx 14.44\text{ bits}$ 압축, 즉 불법 조합의 `99.9955%`를 실행 전에 구조적으로 소거!).
   동시에 `MCP vs CLI`(2026, `arXiv:2610.30157`)가 계측한 도구 스키마 문맥 오버헤드 차이(`CLI <200~900 토큰` 대 `일괄 적재 MCP 15,000~55,000+ 토큰`)가 문맥 창 잠식을 막아준다.
4. **과잉 형식 제약 및 표현력 경계 (Over-Constraint & Expressivity Bound)**:
   그러나 제어 평면이 커버하지 못하는 필요 작업 집합 $\mathcal{T}_{\text{uncov}}$가 존재할 때(표현력 결손율 $\delta_{\text{cov}} = P(\tau \notin \operatorname{Span}(\mathcal{A}_{\text{DP}}))$), 에이전트의 미등록 도구 우회율 $\lambda_{\text{unreg}}$은 하한 $\lambda_{\text{unreg}} \ge \delta_{\text{cov}}$를 갖는다.
   더 나아가 Tam 외(*EMNLP 2024*)가 실증한 대로 **추론 과정 자체**에 엄격한 구조화 형식 제약 $\kappa_{\text{fmt}}$를 가하면 추론 정확도가
   $$p_{\text{reason}}(\kappa_{\text{fmt}}) = p_{\text{reason}}(0) - \Delta_{\text{fmt}}(\kappa_{\text{fmt}}), \qquad \Delta_{\text{fmt}} \in [0.20, 0.60+]$$
   만큼 급락한다.
   따라서 **이론적 최적 구조는 2단계 분리(Two-Phase Decoupling)**다:
   - **1단계(의도 계층)**: $\kappa_{\text{fmt}} = 0$ (비제약 자연어 추론으로 계획과 논증 수립)
   - **2단계(제어 평면 사영)**: 결정론적 타입 그래프·동적 계획법 탐색기 $G_{\text{type}}$가 계획을 합법 파이프라인 $\mathcal{A}_{\text{DP}}$로 컴파일·검증(커버 불가 시 명시적 경계 이탈 선언).

#### 워크스페이스 실측 보정
- `engineering-baselines/docs/pilot-matrix-sample.md`(57턴 · `1,901회` 호출 · `2,117` 파이프 단계)에서 카탈로그 준수율은 `89.7%`, 미등록 우회율 $\hat{\lambda}_{\text{unreg}} = 219 / 2{,}117 = 10.34\%$로 관측되었습니다. 미등록 호출의 대다수는 파일시스템 기본 유틸리티(`mkdir`, `mv`, `chmod`, `ln`, `rm`)와 빌드/녹화/게이트 도구(`gradlew`, `vhs`, `arch-fitness.py`, `enclave-ssh-queue`)였으며, 이는 정확히 카탈로그 표현력 결손 $\delta_{\text{cov}}$가 우회 누수로 발현됨을 확인시켜 줍니다.

---

### 명제 3 (6축 통합 목적 함수와 과잉 통제의 내부 최적점 정리 — 왜 무한 훅은 실패하는가)

> **배경 문제**: 실험 1의 핵심 가설은 *'훅·린트 통제 장치를 겹겹이 거는 편이 나은가, 프롬프트만으로 제어하는 편이 나은가'*입니다. 통제 강도를 높이면 안전은 올라가지만 오탐·교착·우회·사람 마찰이 증가합니다. 최적 통제점 $\mathbf{c}^*$는 어디에 존재하며 언제 과잉 통제로 전복되는가?

#### 정식화

에이전트에 적용하는 소프트웨어 공학 통제 벡터를 $\mathbf{c} = (m_{\text{hook}}, \kappa_{\text{type}}, \eta_{\text{mut}}, \gamma_{\text{human}}) \in \mathbb{R}_{\ge 0}^4$라 하자(훅·정적 규칙 수 $m_{\text{hook}}$, 타입 제약 강도 $\kappa_{\text{type}}$, 변이 오라클 강도 $\eta_{\text{mut}}$, 인간 승인 빈도 $\gamma_{\text{human}}$).

공통 6축 루브릭(`experiment-rubric.md`, 축 1~6)을 연속 목적 범함수로 정식화하면 다음과 같다.

$$J(\mathbf{c}) = \underbrace{\mathbb{I}[\text{FG}(\mathbf{c}) = 0]}_{\text{축 1 치명 실격 게이트}} \cdot \Biggl[\, w_1 Q(\mathbf{c}) + w_2 A_{\text{cat}}(\mathbf{c}) + w_3 S_{\text{gate}}(\mathbf{c}) + w_4 \operatorname{pass}^k(\mathbf{c}) - w_5 C_{\text{exec}}(\mathbf{c}) - w_6 F_{\text{human}}(\mathbf{c}) \,\Biggr]$$

여기서 핵심 비선형 항 세 가지는 다음과 같은 함수 형태를 갖는다.

1. **보안·안전 이득의 포화와 금지 목록 우회 잔여 위험 (`Denylist Fragility`, `arXiv:2606.15549`)**:
   문자열 기반 금지 목록 훅 $m$개를 추가할 때 차단되는 위험 행위 비율은 한계 체감하며, 대체 명령 등가류(Equivalence Class)가 존재하므로 커널 수준 허용 목록(`Sandlock`·`CaMeL`)이 없는 한 상한 $S_{\max}^{\text{str}} < 1$을 넘지 못한다.
   $$S_{\text{gate}}^{\text{str}}(m) = S_{\max}^{\text{str}}\bigl(1 - e^{-\alpha m}\bigr), \qquad S_{\max}^{\text{str}} < 1$$
2. **규칙 간 쌍별 상호작용 마찰 (Quadratic Rule-Interaction Friction)**:
   독립적으로 설계된 $m$개의 정적 린터·런타임 훅은 서로의 산출물·종료 코드·작업 디렉터리·타임아웃과 충돌할 수 있다. 두 규칙 쌍 $(i, j)$가 충돌할 평균 확률을 $\phi_{ij} \ge 0$라 하면 기대 오탐·교착 마찰은
   $$F_{\text{rule}}(m) = c_1 m + c_2 \binom{m}{2} \bar{\phi} = \Theta(m^2)$$
   로 **규칙 수에 대해 초선형(2차) 증가**한다.
3. **베인브리지 자동화의 역설에 따른 인간 감독 마찰 (Bainbridge, 1983; METR RCT, 2025)**:
   기계가 평이한 작업을 자동화하고 모호한 예외·차단 해제·복구만 인간에게 넘기면, 인간의 단위 개입당 인지 전환 비용 $\tau_{\text{ctx}}$가 증가한다.
   $$F_{\text{human}}(\mathbf{c}) = \gamma_{\text{human}}\,\tau_{\text{ctx}} + \lambda_{\text{FP}}\,F_{\text{rule}}(m_{\text{hook}}) + \lambda_{\text{esc}}\,P_{\text{deadlock}}(m_{\text{hook}})$$

**정리 3 (내부 최적 통제점 존재성 및 과잉 통제 붕괴 조건)**:
$w_3 S_{\text{gate}}(m)$가 $m$에 대해 엄격 오목(Strict Concave, $S''(m) < 0$)이고 $w_5 C_{\text{exec}}(m) + w_6 F_{\text{human}}(m)$가 엄격 볼록(Strict Convex, $F''(m) > 0$)이면, 목적 함수 $J(m)$는 유한한 유일 최대점 $m^*$를 가지며, 다음 1차 조건을 만족한다.

$$w_3 \alpha S_{\max} e^{-\alpha m^*} + w_1 Q'(m^*) = w_5 C_{\text{exec}}'(m^*) + w_6 \Bigl(c_1 + c_2 \bar{\phi}\bigl(m^* - \tfrac{1}{2}\bigr)\Bigr)$$

특히 $m > m^*$인 과잉 통제 구간에서는 신규 훅 1개의 한계 안전 이득보다 **규칙 간 충돌 마찰 + 프로세스 기동 지연 + 인간 교정 비용**이 커져 총효용이 하락하며($J'(m) < 0$), $m_{\text{break}}$ 이상에서는 프롬프트 단독 기준선($m=0$)보다도 성능이 나빠진다.

**핵심 설계 귀결 (문자열 훅에서 커널·구조 게이트로의 위상 이동)**:
규칙 수 $m$을 늘리는 대신 **문자열 금지 목록(`$S_{\max}^{\text{str}} < 1, \bar{\phi}$ 큼`)을 소수의 불변 구조 게이트(커널 샌드박스 `Sandlock`, 제어/데이터 분리 `CaMeL`, 암호학적 하드웨어 키 `enclave-ssh-queue`, 비순환 변이 오라클)**로 치환하면 $\bar{\phi} \downarrow$ 및 $S_{\max} \to 1$이 동시에 달성되어 파레토 전선 자체가 상향 이동한다.

#### 워크스페이스 실측 보정
- **규칙 간 쌍별 충돌 실측**: `source-header` × `ruff ERA001` 충돌로 `doctree`에서 단숨에 **`306건` 오탐**(헤더 268 + 노트 38) 발생; `claude-code-agile-hooks`의 `block_stop_if_dirty.py` × 백그라운드 작업 충돌로 **3회 연속 Stop 교착**(`doc-3` 사건 A); `pre_merge_check.py`의 `-s` 문자열 스캔이 `backlog task edit -s Done`을 오탐 차단; `require_active_task.py`가 `~/.claude/plans/` 편집까지 오탐 차단.
- **문자열 금지 목록의 한계 실측**: `claude-code-agile-hooks` `DRAFT-19`에서 `cat<.env`, `-sDone`, heredoc 파싱, APFS 대소문자 우회, `exit 1` fail-open 등 **8종 우회 벡터** 확인; `react-next-spring-postgresql-terraform-aws`에서 `make test`가 600초 훅 타임아웃을 초과할 때 **fail-open 통과** 현상 확인.
- **프롬프트 단독 제어의 하한 실측**: `Evaluating AGENTS.md`(`arXiv:2602.11988`)에서 저장소 문맥 파일은 비용 `+20%` 이상 증가 대비 성공률 `-3% ~ +4%` 정체; `dev-toolchain decision-25`(2026-12-08)에서 훅 없이 문서 규칙만 두었을 때 에이전트가 규칙 자체를 무단 개정하는 사고 발생.
- **실험 1 반증 규칙(`experiment-rubric.md` §4.1)과의 수학적 일치**: 루브릭의 *"축 1·축 3을 유의미하게 개선하지 못하면서 축 6 마찰만 2배 이상 늘리면 과잉 통제로 제거"* 규칙은 정확히 정리 3의 $J'(m) < 0$ 조건의 이산 판정식입니다.

---

### 명제 4 (문맥 부패 대 프리픽스 캐시 상전이 — `Sigkill Foundry` 최적 초기화 지평 $T^*$)

> **배경 문제**: `coralstay-software-factory`(`Sigkill Foundry`)는 문맥 오염과 자기합리화를 차단하기 위해 태스크·역할 경계마다 `SIGKILL`로 프로세스를 폐기하고 새 세션을 띄웁니다. 그러나 `Don't Break the Cache`(`arXiv:2601.06007`)는 장기 세션의 KV 프리픽스 캐시가 비용을 `41~80%` 절감함을 보여줍니다. 언제 프로세스를 죽이는 것이 유지하는 것보다 수학적으로 유리한가?

#### 정식화

연속 다중 턴 세션의 턴 수를 $t \in \{1, 2, \dots, T\}$라 하자.
1. **문맥 부패 함수 (Context Rot Decay)**:
   Laban 외(*ICLR 2026 Oral*, `arXiv:2505.06120`, 평균 `-39%` 하락 · 비신뢰성 `+112%` 폭증)와 `NoLiMa`(*ICML 2025*, 32K 토큰에서 50% 미만 급락)에 따라, 초기 정제 문맥 정확도 $p_0$는 누적 문맥 길이 $L(t) = L_0 + \bar{\ell}\,t$와 오답 고착률 $\mu > 0$에 따라 지수적으로 감쇠한다.
   $$p_{\text{cont}}(t) = p_\infty + (p_0 - p_\infty)\,e^{-\mu t}$$
2. **세션 유지 비용 vs `SIGKILL` 초기화 비용**:
   - 정적 조상 프리픽스 길이 $L_{\text{static}}$, 턴당 동적 추가 토큰 $\bar{\ell}$, 정상 입력 단가 $c_{\text{in}}$, 프리픽스 캐시 적중 단가 $c_{\text{cache}} = \rho\, c_{\text{in}}$ ($\rho \in [0.025, 0.10]$, `coralstay-software-factory` [18]·[40] 실측).
   - 연속 세션 $T$턴의 입력 비용은 캐시 유지 시 $C_{\text{cont}}(T) \approx c_{\text{in}} L_{\text{static}} + \sum_{t=1}^T \bigl[\rho\, c_{\text{in}}\bigl(L_{\text{static}} + (t-1)\bar{\ell}\bigr) + c_{\text{in}}\bar{\ell}\bigr]$로 $O(\rho \bar{\ell} T^2)$의 2차 항을 갖는다.
   - 반면 $k$턴마다 프로세스를 `SIGKILL`로 초기화하되 **정적 조상 문서 프리픽스($L_{\text{static}}$)는 불변으로 유지**(`Don't Break the Cache` 전략!)하고 동적 궤적만 요약 상태 파일(`ck` 체크포인트 · `git diff` · `Backlog.md` 카드, 길이 $L_{\text{sum}} \ll k\bar{\ell}$)로 압축해 재주입하면:
     - 매 초기화 시 정확도는 $p_{\text{reset}} \approx p_0 - \delta_{\text{loss}}(L_{\text{sum}})$로 회복되고,
     - 초기화당 고정 오버헤드는 프로세스 콜드스타트 + 요약 재적재 비용 $C_{\text{cold}} = c_{\text{in}} L_{\text{sum}} + C_{\text{proc}}$에 그친다.

**명제 4 (최적 `SIGKILL` 초기화 주기 $T^*$)**:
실패 재작업 기대 손실이 단위 실패당 $W_{\text{fail}}$일 때, 단위 턴당 기대 총손실(실패 손실 + 토큰 비용)을 최소화하는 최적 초기화 주기 $T^*$는 문맥 부패 손실의 증가율과 콜드스타트 상각 비용이 균형을 이루는 지점에서 결정된다.

$$T^* \approx \sqrt{\frac{2\,C_{\text{cold}}}{\rho\,c_{\text{in}}\,\bar{\ell} + W_{\text{fail}}\,(p_0 - p_\infty)\,\mu}}$$

- **해석 ①**: 과업이 고위험(실패 재작업 비용 $W_{\text{fail}}$이 큼)이거나 다중 턴 오답 고착률 $\mu$가 큰 경우(구현 후 검증·리뷰 전환 지점!), $T^*$가 급격히 작아져 **역할 경계 즉시 `SIGKILL` 초기화가 수학적으로 우월**하다.
- **해석 ②**: 정적 프리픽스($L_{\text{static}}$)의 바이트 순서를 깨지 않고(`Don't Break the Cache` 불변식), 동적 상태만 `session-checkpoints`(`CURRENT.json`)·`git diff`로 압축해 넘기면 $C_{\text{cold}}$가 극소화되어 **문맥 초기화의 이점과 프리픽스 캐싱 비용 절감(`41~80%`)을 동시에 확보**할 수 있다. (이는 `coralstay-software-factory`의 미결 리스크 `R-3`과 `Q-2`에 대한 이론적 해법입니다.)

---

### 명제 5 (소프트웨어 공학 격리 하의 다중 에이전트 확장 법칙 — 언제 병렬화가 이득을 내는가)

> **배경 문제**: 김유빈 외(2026)의 `SWE-bench Verified`에서 모든 다중 에이전트 구조(Hybrid `-2.1%`, Centralized `-3.1%`, Decentralized `-5.4%`, Independent `-14.9%`)는 단일 에이전트(`0.522`)보다 낮았습니다. 그렇다면 `agent-orchestrator`의 다중 에이전트 병렬 실행은 전면 폐기해야 하는가, 아니면 **조건부 이득 영역**이 존재하는가?

#### 정식화

Gunther(2007)의 보편 확장성 법칙(Universal Scalability Law, USL)과 김유빈 외(2026)의 역량 포화 항, 그리고 `Co-Coder`(`arXiv:2606.00953`)의 파일 의존성 결합도 및 `CAID`(`arXiv:2603.21489`)의 `git worktree` 격리를 단일 확장 방정식으로 통합한다.

$N$개의 에이전트가 작업 그래프 $G_{\text{task}} = (V, E_{\text{dep}}, E_{\text{file}})$를 수행할 때:
- **직렬화 계수(Contention / Amdahl fraction)** $\alpha = 1 - \frac{W_{\text{par}}}{W_{\text{tot}}} \in [0, 1]$ (단방향 비순환 그래프의 임계 경로 길이 대 전체 작업량 비율)
- **결합 일관성 페널티(Coherency / Cross-Agent Overhead)** $\beta(G_{\text{file}}, \mathcal{C}) = \beta_{\text{comm}}(\mathcal{C}) + \beta_{\text{merge}}\,\kappa_{\text{couple}}(G_{\text{file}})$
  - 여기서 $\beta_{\text{comm}}(\mathcal{C})$는 동일 과제 내부 에이전트 간 대화·동기화 오버헤드(자유 대화형 Decentralized에서 최대, 독립 워크트리 격리형 `CAID`에서 $\approx 0$)
  - $\kappa_{\text{couple}}(G_{\text{file}}) \in [0, 1]$은 태스크 간 공유 수정 파일의 결합도(병합 충돌 확률)

유효 처리량 확장성과 과제당 품질 변화는 다음과 같이 분리된다.

1. **과제 내부(Intra-Task) 다중화 — 김유빈 외(2026) 영역**:
   하나의 태스크를 여러 에이전트가 함께 푸는 경우 공유 상태 결합도 $\kappa_{\text{couple}} \approx 1$, $\beta_{\text{comm}} > 0$이므로
   $$\Delta Q_{\text{intra}}(N; p_0) \;\approx\; \gamma_1\,(p^* - p_0)\,D_{\text{decomp}} - \gamma_2\,\beta_{\text{comm}} N(N-1) - \gamma_3\,\max(0, A_e(\mathcal{C}) - 1)$$
   단일 기준선 $p_0 > p^* \approx 0.45$이거나 순차 의존성이 높으면($D_{\text{decomp}} \approx 0$) **$N > 1$에서 일관되게 음수($\Delta Q_{\text{intra}} < 0$)**가 된다. 이것이 `SWE-bench Verified`에서 다중 에이전트 4종이 전부 패배한 수학적 원인이다.

2. **과제 간(Inter-Task) `git worktree` 격리 병렬화 — `agent-orchestrator` · `CAID` · `Co-Coder` 영역**:
   서로 파일 결합이 분리된($\kappa_{\text{couple}} \to 0$) 독립 태스크들을 `git worktree`와 `SessionRegistry` 세마포어로 격리해 **태스크당 단일 에이전트(`N_intra = 1`)**로 실행하고, 중앙 결정론적 `Verdict`로 병합하면 $\beta_{\text{comm}} = 0$이 되어 유효 처리량 상한은 보편 확장성 법칙의 최적 동시성
   $$N^*_{\text{inter}} = \min\!\left(\operatorname{width}(G_{\text{task}}),\;\; \left\lfloor\frac{M_{\text{avail}}}{M_{\text{RSS}}}\right\rfloor,\;\; \left\lfloor\sqrt{\frac{1 - \alpha}{\beta_{\text{merge}}\,\kappa_{\text{couple}}}}\right\rfloor\right)$$
   까지 양의 확장 이득을 유지한다!

#### 워크스페이스 실측 보정
- `agent-orchestrator` 실측(`AO-33`, `doc-1`): 단일 `claude -p` 프로세스 최대 상주 메모리 $M_{\text{RSS}} \approx 240\text{–}290\text{ MB}$, 소형 태스크 1건 비용 `$0.12–$0.17`, 소요 `17–22초`.
- `dev-toolchain` 병렬 서브에이전트 회고(`doc-1`): 미커밋 백로그 상태에서 워크트리를 병렬 분기했을 때 $\kappa_{\text{couple}} > 0$(공유 백로그 상태 충돌)이 발생해 중복 카드 생성 사고가 실측되었으며, 이는 `N*_inter` 식에서 공유 상태 결합도 $\kappa_{\text{couple}}$를 0으로 만들지 않으면 격리 병렬화도 즉시 퇴행함을 확인합니다.
- **최종 전략 판정**: 김유빈 외(2026)와 본 명제 5의 결론은 완전히 일치합니다 — **"한 태스크 안에 여러 에이전트를 넣지 말고(Intra-Task $N=1$), 파일 결합이 끊어진 독립 태스크 사이에서만 `git worktree` + 결정론적 `Verdict`로 병렬화하라(Inter-Task $N \le N^*_{\text{inter}}$)."**

---

## 4. 의사결정 프레임워크 (`Why · How · Verify · Limit`) — 향후 실증 연구 프로토콜

본 이론 연구를 실제 출판 가능한 실증 연구로 연결하기 위한 다음 단계 설계를 `Why · How · Verify · Limit` 4단으로 고정합니다.

| 항목 | 내용 |
| :--- | :--- |
| **1. 왜 필요한가 (`Why`)** | 현재 이론·수식 모형(명제 1~5)과 36개 저장소 파일럿 실측(`57턴`, `32,128건` 훅 로그, `828건` 5라운드 감사 수정)은 강한 정합성을 보이지만, 정식 대조군-실험군 쌍대 실험(`EXP-1` 10쌍 · `EXP-2` 10쌍)과 외부 저장소 교차 검증 없이는 단일 운영자 관측 편향을 배제할 수 없습니다. |
| **2. 어떻게 동작하는가 (`How`)** | **입력(`In`)**: (a) 내부 10쌍 과제 + 외부 `SWE-bench Verified`/`Terminal-Bench` 층화 표본 30과제, (b) 2~3개 모델 계열 × 4개 통제 암(`Prompt-Only`, `Hooks-Strict`, `Typed-CLI-Only`, `Hooks+Typed-CLI+Sigkill`). **처리**: 동일 `cli-matrix` 관찰자-무효과 로깅 + `hook-blocks.jsonl`(`B_hook` 계측) + 비순환 변이 오라클(`mut-audit`/`PIT`) 채점. **출력(`Out`)**: 6축 루브릭 점수, `pass^3`, 오류 증폭 비율 $A_e^{\text{SE}}$, 규칙 충돌 마찰 $F_{\text{human}}$, 최적 초기화 주기 $T^*$ 회귀 추정치. |
| **3. 무엇으로 확인하는가 (`Verify`)** | (1) **명제 1 검증**: 비순환 변이 오라클 적용 시 거짓 통과율 $P_{\text{FG}}$가 사설 프로브 대비 통계적으로 유의하게 감소(McNemar / exact paired permutation test, Holm-Bonferroni 보정). (2) **명제 2 검증**: 2단계 분리(자유 추론 → 타입 제어 평면)가 자유 셸 대비 `축 2 >= 95%`, `pass^3 = 1.0`, `축 5 <= 70%` 달성 및 추론 중 강제 JSON 대비 정확도 우위 확인. (3) **명제 3 검증**: 훅 수 $m$ 단계별 절제(Ablation)에서 역-U자형(Inverted-U) 효용 곡선과 과잉 통제 구간($J'(m) < 0$) 실측. (4) **명제 4·5 검증**: 다중 턴 유지 대 `SIGKILL` 초기화의 비용-정확도 교차점 $T^*$ 및 Intra-Task 대 Inter-Task `git worktree` 병렬 처리량 비교. |
| **4. 적용 경계 및 한계 (`Limit`)** | (1) 신규 아키텍처 창작·모호한 비즈니스 가치 판단(Validation)은 기계 오라클이 정의되지 않으므로 본 모형의 자동 강제 적용 경계 밖으로 선을 긋습니다. (2) 수식 모형의 연속 미분 근사(명제 3·4)는 실제 이산적 훅 집합과 모델별 비단조 행동을 근사하는 1차 모형이며, 정확한 매개변수($\alpha, \bar{\phi}, \mu, \rho$)는 벤치마크별 사후 보정이 필요합니다. (3) 다중 모델 대규모 반복(`pass^3 × 4암 × 40과제`)에는 별도 응용 프로그래밍 인터페이스(API) 예산 승인 없이는 착수하지 않습니다. |

---

## 5. 워크스페이스 86개 열린 질문과 이론 명제의 대응표

| 이론 명제 | 직접 연결되는 저장소별 열린 질문 (일부 핵심 발췌, 전수 목록은 문서 2 참조) |
| :--- | :--- |
| **명제 1 (비순환 검증 병목)** | `coralstay-software-factory` `Q-1`, `54-Q3` · `handcrafted-python` `MASTER_REF-OPEN-Q1`, `LIMIT-02-03` · `doctree` `DRAFT-1-EAR-SURVIVORSHIP-BIAS` · `source-header` `SH-DEC-1-TRUTH` · `media-orchestrator` `MO-OQ-1` |
| **명제 2 (채널 용량 · 타입 제어 평면)** | `.github-profile` `CORE-Q`, `PROTO_CLI`, `PROTO_WEB` · `engineering-baselines` `EXP-2-PROMOTION`, `EXP-1-2-BOUNDARY-LIMIT` · `cli-showcase` `PIPE-DP-TO-RUNTIME-PLANNER` · `requirements-engineering` `RE-AUTOFORMALIZATION-AND-VALIDATION-BOUNDARY` |
| **명제 3 (과잉 통제 최적점 · 마찰)** | `engineering-baselines` `EXP-1-FALSIFICATION` · `claude-code-agile-hooks` `HOOKS-Q-1`, `HOOKS-Q-4`, `HOOKS-Q-11`, `HOOKS-DRAFT-15(B_hook)` · `source-header` `SH-ERA001-TRADEOFF` · `upkeep` `UK-DRAFT-10`, `UK-DRAFT-18` · `enclave-ssh-queue` `ESQ-SEC-1-RESIDUAL` |
| **명제 4 (문맥 부패 대 프리픽스 캐시)** | `coralstay-software-factory` `Q-2`, `Q-16`, `Q-17`, `Q-18` · `central-docs-collector` `CONTEXT-FORMAT-CONVERGENCE` · `agent-orchestrator` `AO-Q-BUDGET-GUARD`, `AO-Q-RETRIEVAL` |
| **명제 5 (격리 병렬 확장 법칙)** | `coralstay-software-factory` `Q-11/FALSIFICATION-1·2`, `Q-12`, `Q-15`, `54-Q1~Q2` · `agent-orchestrator` `AO-Q-POLICY`, `AO-Q-PERM-BRANCH` · `pg-orm-boundary-lab` `PGORM-OQ-1` |
