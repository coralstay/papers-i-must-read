---
title: 03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER
description: 20개 핵심 저장소 대상 42건 적대적 인용·방법론·자가 감사 판정 원장, papers-i-must-read(구 must-read-papers) 즉시 정리 내역, 타 저장소 외과적 정리 목록 및 전체 49개 저장소 정화 색인
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-22'
---

# 03. 적대적 인용 · 방법론 검증 및 문서 정리 원장 (20개 저장소 · 42건)

## 문서 헤더 (`[왜] [동작] [확인] [한계]`)

- **[왜]**: 과거에 대형 언어 모델(Large Language Model)과 함께 논문을 참고해 작성한 설계 문서·참고 문헌·실험 보고서, 그리고 본 저장소(`papers-i-must-read`, 구 `must-read-papers`) v1 초판 자체에 **허위·환각 식별자, 학회 게재처 부풀리기, 시대착오 인용, 범위 과장, 수학·통계 오류, 2.35MB 중복 덤프**가 섞여 있는지를 적대적으로 판별하고, 불필요하거나 틀린 문서를 과감히 정리해야 했다.
- **[동작]**: `*.bak` 격리 파일을 완전 배제한 상태에서 20개 핵심 저장소의 인용·코드·체크섬·원문 `PDF`·공식 웹 색인을 교차 검증한 42건의 판정 결과를 `catalog/adversarial-audit-ledger.json`에 고정하고, (1) `papers-i-must-read`(구 `must-read-papers`) 내부 즉시 삭제·정화 완료 내역, (2) 타 저장소별 외과적 정리(`DELETE` / `FIX_CITATION` / `NARROW_CLAIM` / `PRUNE` / `KEEP`) 목록, (3) 허위 인용을 배제한 전체 49개 저장소(공개 47 · 비공개 2) 정화 색인으로 정리한다.
- **[확인]**: 모든 42건의 판정(`INVALID_CITATION 10`, `OVERCLAIMED_SCOPE 11`, `METHODOLOGICAL_FLAW 5`, `REDUNDANT_OR_STALE_DOC 4`, `REDUNDANT_OR_BLOAT 3`, `VALID_AND_RIGOROUS 9`)은 파일 경로·줄 번호·`shasum -a 256 -c`·`pdftotext`·공식 `arXiv`/`DOI`/표준 규격 웹 검색 증거에 1:1로 묶여 있다.
- **[한계]**: 본 저장소(`papers-i-must-read`, 구 `must-read-papers`) 내부 결함(`MRP-01`~`MRP-04`)은 즉시 삭제·재구축을 완료했으나, **타 저장소(10여 곳)의 파일 삭제 및 문서 수정은 소유자 확인 없이 임의 파기하지 않고 정확한 파일·줄 번호 목록으로 제시해 확정 후 실행**한다. 본 문서에 기록된 허위 `arXiv`/`DOI` 번호는 오직 **격리·삭제 대상 감사 기록**으로만 기재되며, 유효 인용 정본(`docs/01`, `catalog/essential-canon.json`)에는 단 1건도 포함되지 않는다.

---

## 판정 코드 · 조치 코드 안내 (읽기 기준)

| 판정 코드 (`catalog/adversarial-audit-ledger.json` 기준) | 뜻 (한국어) | 주요 조치 코드 |
| :--- | :--- | :--- |
| `INVALID_CITATION` (10건) | 허위·환각 식별자, 오귀속, 시대착오·판본 오인용 | `DELETE` (삭제) · `FIX_CITATION` (정본 교체) |
| `OVERCLAIMED_SCOPE` (11건) | 실제 구현·실험 범위를 넘어선 논문 과대포장·외삽 | `NARROW_CLAIM` (주장 축소) · `PRUNE_CITATION` (과잉 인용 제거) |
| `METHODOLOGICAL_FLAW` (5건) | 수학·통계·평가 루브릭 설계 결함 | `REWRITE_RUBRIC` (루브릭 재작성) · `REWRITE_CLAIM` (결론 정정) |
| `REDUNDANT_OR_STALE_DOC` (4건) | 중복 등재, 깨진 안내, 방치된 빈 스텁 문서 | `PRUNE` (가지치기) · `MERGE_DOCS` (통합) · `DELETE_STUBS` (스텁 제거) |
| `REDUNDANT_OR_BLOAT` (3건) | 대용량 1:1 복제 덤프, 저장소 주제 이탈 문서 | `CLEANED NOW` / `DELETED NOW` (본 저장소 정리 완료) |
| `VALID_AND_RIGOROUS` (9건) | 원문 대조·과학적 정직성이 검증된 모범 자산 | `KEEP` (보존) · `KEPT & UPGRADED` (보존·확장) |

---

## 1. `papers-i-must-read` (구 `must-read-papers`) 자가 감사 및 즉시 정리 완료 내역 (`MRP-01` ~ `MRP-05`)

| 항목 | 판정 | v1에서 적발된 결함 | 정리 완료 상태 |
| :---: | :---: | :--- | :--- |
| **`MRP-01`** | 허위 인용 (`INVALID_CITATION`) | `catalog/repo-questions-to-papers.json`(539KB)과 v1 `docs/02`(426KB)가 원 저장소(`handcrafted-python`·`freeride`·`engineering-baselines`)의 허위·환각 식별자 10종을 무검증 복제해 오염시킴 | **정리 완료 (`CLEANED NOW`)**: 오염된 v1 `repo-questions-to-papers.json` 및 v1 `docs/02` 완전 삭제. 정본 `essential-canon.json` 및 `docs/01`·`02`·`04`에서 허위 식별자 0건 기계 검증 완료 |
| **`MRP-02`** | 방법론 결함 (`METHODOLOGICAL_FLAW`) | 삭제된 v1 이론 초고(구 `docs/05`; 현행 [05 읽기 전략 가이드](05-READING_STRATEGY_AND_NOTES_GUIDE.md)와 별개)에 유사 수학주의(Mathiness) 결함 다수: 명제 1 따름정리 대수 오류(`(1-P(E_impl))` 누락·부호 반전), 명제 2 성립 불가 데이터 처리 부등식, 정리 3 동어반복 및 이산 $C(m,2)$ 연속 미분, 박사급 과대 자평 | **정리 완료 (`CLEANED NOW`)**: v1 이론 초고(구 `docs/05`) 삭제 후 [04 이론·가설 문서](04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md)로 전면 재작성. 수학적으로 건전한 항등식·원전 정리만 남기고 나머지는 반증 가능한 경험 가설로 분리, 정정 고지 명시 |
| **`MRP-03`** | 비대화·중복 (`REDUNDANT_OR_BLOAT`) | 전체 2.35MB 비대화(`catalog/*.json` 1.35MB를 309KB·426KB·260KB 읽기 불가 마크다운으로 1:1 복제), `papers-3depth-verified.json` 중복 2건(`SWE-agent`·`Terminal-Bench`), 123편 주제 중복 및 전 항목 4~5점 점수 인플레이션 | **정리 완료 (`CLEANED NOW`)**: 9개 비대 파일 삭제, 중복 0건·단일 논지 1편 원칙의 v2 **8대 기둥 48편 정본**으로 축소(용량 ~85% 이상 절감) 후, v3에서 전체 49개 저장소를 포괄하는 **13대 기둥 72편**으로 확장 |
| **`MRP-04`** | 주제 이탈 (`REDUNDANT_OR_BLOAT`) | `docs/06-ANTIGRAVITY_CAPABILITIES_FOR_RESEARCH.md`(11.2KB)는 특정 벤더 제품 기능·요금제·슬래시 명령 안내서로 학술 문헌 저장소 주제 이탈 | **영구 삭제 (`DELETED NOW`)**: `docs/06-ANTIGRAVITY_CAPABILITIES_FOR_RESEARCH.md` 영구 삭제 및 `.github-profile/README.md` 링크 동기화 대상 반영 |
| **`MRP-05`** | 엄격함 검증 (`VALID_AND_RIGOROUS`) | v1 `README.md` 최우선 핵심 12선과 독립 메타데이터 감사 27건 교정 규율은 웹 재검증을 통과한 핵심 자산 | **보존·확장 (`KEPT & UPGRADED`)**: v2·v3 정본의 뼈대로 보존하고 신규 기둥·방법론 독립 감사 정정을 합산 |

### 격리(Quarantine) 확정된 허위 · 환각 식별자 블랙리스트 (원 저장소 삭제 · 교체 대상)

아래 10종은 원 저장소에서 대형 언어 모델 환각·복사 오류로 유입된 **실제 무관 논문 또는 조작 식별자**임이 웹 교차 검증으로 확정되었다.

| 잘못 기재된 식별자 / 문구 | 원 문서가 주장한 내용 | 실제 실체 (웹 검증 결과) | 올바른 조치 |
| :--- | :--- | :--- | :--- |
| `arXiv:1808.05969` | Papadakis et al. (2019) 변이 테스트 서베이 | Dorogovtsev 외(2018) 확률론(`math.PR`) *Stationary points in coalescing stochastic flows on R* | `DOI:10.1016/bs.adcom.2018.03.015` (저자본 `hdl.handle.net/10993/31612`)로 교체 |
| `arXiv:1710.05003` | Chen et al. (2018) 변성 테스트 서베이 (`freeride` ST-11) | Torunbalci 외 무선주파수 음향 공진기 *An FBAR Circulator* | `DOI:10.1145/3143561` (ACM Computing Surveys 51(1))로 교체 |
| `arXiv:2303.05944` | *Reading Order Matters* (`handcrafted-python` #29) | Clark & Katzourakis 편미분방정식 논문 | 삭제 (실제 *Reading Order Matters*는 `arXiv:2310.11016`, EMNLP 2023) |
| `DOI:10.1002/sim.3190` + `theoman-stepdown` | 문서 OCR 통계 검정 (`handcrafted-python` #62) | Buenconsejo 외 질병 감시 베이즈 논문 + 환각 오타 | 삭제 |
| `openreview.net/forum?id=OCRAssistor` | OCR Assistor (`handcrafted-python` #71, `MASTER_REFERENCE` "OCR Sin-Tokens") | 임의 문자열 대신 약어를 붙인 조작 주소 및 변조 제목 | 삭제 |
| `arXiv:2410.10185` | 문서 OCR 관련 (`handcrafted-python` #72) | Shimizu 외 양자광학 다입자 광자 얽힘 논문 | 삭제 |
| `arXiv:2501.14320` | 문서 OCR 관련 (`handcrafted-python` #76) | Yang 외 통계물리 3D Potts 상전이 논문 | 삭제 |
| `arXiv:2406.06242` | `DOCR-Inspector` AST 오타 사전 (`handcrafted-python` #77) | Jung 외 대수기하학 Hertling 추측 논문 | 삭제 |
| `arXiv:2502.09814` | `Consensus Entropy` (`handcrafted-python` #79) | Yu 외 아프리카 16개 언어 데이터셋(`INJONGO`) 논문 | 삭제 |
| `arXiv:2501.00321` 오귀속 | *DocOCR-Eval (Wang et al., 2026)* (`handcrafted-python` #78) | 실제는 Ling Fu 외 *OCRBench v2* (Wang 아님, 코드 펜스 규칙 아님) | 삭제 또는 원저자·원제로 정정 |

---

## 2. 기존 `~/githubs` 타 저장소 적대적 감사 판정표 (확정 후 외과적 정리 대상)

### 2.1 즉시 삭제 · 치명적 오인용 교체 (`DELETE` / `FIX_CITATION`) — 10건

| ID | 저장소 | 정확한 파일 · 줄 위치 | 적발 내용 (검증 증거) | 권고 조치 |
| :---: | :--- | :--- | :--- | :--- |
| **`HP-01`** | [`freeride/handcrafted-python`](https://github.com/coralstay/handcrafted-python) | `실험방법참고.md` `#29,#62,#71,#72,#76-#79`; `docs/MASTER_REFERENCE_AND_EXPERIMENTS.md` `L628,L800,L940` | 위 블랙리스트 **8건의 완전 허위·환각 식별자** 혼입 | **삭제 (`DELETE`)** — 허위 항목 및 폐기 문서 대폭 삭제 |
| **`HP-02`** | [`freeride/handcrafted-python`](https://github.com/coralstay/handcrafted-python) | `실험방법참고.md` `#5,#7,#19,#23,#67,#70` | **6편 학회 게재처 부풀리기·시간 역전**(2024년 12월 `DocVLM`을 2024년 6월 CVPR 2024로 표기, `Kosmos-2.5` ICDAR 2023 역전, `ChartAssistant` ACL->CVPR 오기, `UniMERNet`·`READoc` 제1저자 오기) | **인용 정정·가지치기 (`FIX_CITATION / PRUNE`)** |
| **`AUDIT-01`** | `dev-tools/dev-toolchain`, `dev-tools/engineering-baselines` | 12개 파일 13곳(`test_round4_regressions.py:L14`, `test_workspace.py:L13`, `mut-audit.py:L16`, `mutation*.py` 등; `mutation_operators.py:L582`는 4줄 아래 `L586` 올바른 DOI와 자기 모순) | `arXiv:1808.05969`(확률론 수학 논문)을 Papadakis(2019)로 13곳 오인용 (`source-header`는 0건) | **인용 교체 (`FIX_CITATION`)** — `DOI:10.1016/bs.adcom.2018.03.015` 일괄 교체 |
| **`FR-01`** | [`freeride`](https://github.com/coralstay/freeride) | `references/quality-audits/2026-12-12-workspace-maturity/CITATION_TRACEABILITY.md:L15,L76,L97-98`; `SHA256SUMS.txt:L11-12` | ST-11(`1710.05003`=FBAR 공진기)·ST-12(`1808.05969`=확률 흐름) 오인용 + **"28/28 SHA-256 일치" 허위 단언**(실측 `shasum -a 256 -c` **2/28 FAILED**) | **인용 교체 (`FIX_CITATION`)** — 정본 DOI 교체 및 SHA-256 재계산 |
| **`FR-02`** | [`freeride`](https://github.com/coralstay/freeride) | `CITATION_TRACEABILITY.md:L44` | `BK-10` '읽기 쉬운 코드' 저자를 Dustin Boswell·Trevor Foucher로 오귀속(실제 보유 실물 도서는 `VERIFIED_LIBRARY_CATALOG.md #045` Mark Seemann *Code That Fits in Your Head*, ISBN `9791140709274`) | **인용 정정 (`FIX_CITATION`)** |
| **`AUDIT-02`** | [`dev-tools/requirements-engineering`](https://github.com/coralstay/requirements-engineering) | `docs/00-p0-foundational-standards-and-syntax.md:L56,L77-82` | `ISO/IEC/IEEE 29148:2018` §5.2.6 요구사항 집합 5대 속성을 구판 2011 속성 + 임의 `Traceable`로 오기재(실제: `Complete, Consistent, Feasible, Comprehensible, Able to be validated`) | **인용 정정 (`FIX_CITATION`)** |
| **`AUDIT-03`** | [`coralstay-software-factory`](https://github.com/coralstay/coralstay-software-factory) | `design/부록-참고-문헌.md:L54,L77,L125` | 2025년 6월 프리프린트 `arXiv:2506.02214`로 **5개월 뒤 출간된 PMBOK 8판(2025년 11월)과 부록 X3를 기각**하는 시대착오 오류(자매 저장소 `engineering-standards`와 정면 모순) | **인용 정정 (`FIX_CITATION`)** |
| **`AUDIT-04`** | [`dev-tools/engineering-standards`](https://github.com/coralstay/engineering-standards) | `README.md:L91`; `docs/testing-standards/02-ai-and-deterministic-test-gates.md:L30-38` | `IEEE Std 1012-2024`의 **4단계 무결성 등급(Level 1~4)**을 3단계로 오기재(같은 저장소 `01-overview:L32`와 자기 모순) | **인용 정정 (`FIX_CITATION`)** |
| **`MO-01`** | [`toy-project/pdf-flow-server`](https://github.com/coralstay/pdf-flow-server) *(구 `media-orchestrator`)* | `docs/architecture/ARCHITECTURE_DECISIONS.md:L15-19`; `PYTHON_TESTING_AND_ARCHITECTURE_FITNESS.md:L18,L32,L51,L128`; `references/MANIFEST.md:L16` | `MANIFEST.md` 미등재 **유령 도서 4권** 인용, 공식 문서 건수 오기(`35건` 주장 대 실제 `71건`), 분기 커버리지 `>=80%` 주장 대 실제 `72.85%`(`VERIFICATION_REPORT.md:L27`) | **인용 정정 (`FIX_CITATION`)** |
| **`DT-01`** | [`freeride/doctree`](https://github.com/coralstay/doctree) | `docs/VERIFIED_LIBRARY_CATALOG.md:L23,L159,L181,L363-364,L369-370` | "시계열 역전 0건 기계 검증" 단언 위배(**2건 역전**: `#083` `2023-09-01~2020-09-13`, `#100` `2024-02-01~2020-09-11`), Mamba `#227=#228` 동일 해시 중복 등재, 정상 검증 논문 `#233`·`#234` '미확인 arXiv' 방치 | **인용 정정 (`FIX_CITATION`)** |

### 2.2 방법론 · 수학 · 통계 결함 및 적용 범위 과장 (`METHODOLOGICAL_FLAW` / `OVERCLAIMED_SCOPE`) — 15건

| ID | 저장소 | 핵심 결함 및 검증 증거 | 권고 조치 |
| :---: | :--- | :--- | :--- |
| **`AUDIT-09`** | [`dev-tools/engineering-baselines`](https://github.com/coralstay/engineering-baselines) | `docs/experiment-rubric.md:L61-91`: (1) `n=k=3`에서 `pass^3`는 `{0, 1}` 이진값인데 `0 < pass^3 < 0.67`을 1점으로 정의하고 `[0.67, 1.0)` 채점 사각지대 발생; (2) 실험 2 처치(감사 당시 77종 · 현행 80종 명령줄 카탈로그 · 파이프 비율 `>=40%`)를 실험 1 공통 축에 혼입한 구성 타당도 오염; (3) `cli-matrix`가 인라인 Python 구문을 미등록 명령으로 오파싱 | **루브릭 재작성 (`REWRITE_RUBRIC`)** — [04 문서 §3.2](04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) 교정안 적용 |
| **`HP-04`** | [`freeride/handcrafted-python`](https://github.com/coralstay/handcrafted-python) | `sample/FINAL_EXPERIMENT_REPORT.md:L6-25`: 인간 정답지 **0쪽** 상태에서 PPI++/Dawid-Skene 거론, 단측 McNemar `p=0.8750` 미명시(표준 양측 `p=1.0000`), 정확도 하락(`89% vs 90%`)·Copy-Risk 악화(`7.11% vs 5.98%`)·2배 비용/시간을 "개선"으로 포장 | **결론 정정 (`REWRITE_CLAIM`)** — 실패·보류로 정직하게 정정 |
| **`AUDIT-05`** | [`cli-showcase`](https://github.com/coralstay/cli-showcase) | `README.md:L10-34`, `docs/index.html:L106,594-610`: 실제 코드(`scripts/pipe_dp.py`)는 **대형 언어 모델 호출 0회**인 오프라인 선형 파이프 열거기(2026-12-19 감사 당시 55개 정점; 현행 80종 카탈로그 · 102개 정점 · 1,689개 경로로 확장되었으나 여전히 오프라인 정적 열거기)인데 `LLM-Modulo`·`LLMCompiler`·`CaMeL` 등 6편과 토큰 75~99% 절감을 "구현·실증"처럼 과대 포장 | **주장 축소 (`NARROW_CLAIM`)** — 오프라인 정적 시제품으로 축소 |
| **`CRL-01`** | [`canary-rollout-lab`](https://github.com/coralstay/canary-rollout-lab) | `references/MANIFEST.md:L70-176`, `S01_S04:L23-49`: Mann-Whitney U·표본 비율 불일치(`SRM`)·검정력·`p99.9`·Lamport(1978)을 근거로 매핑했으나 실제 `engine/canary_rollout.py:L388-513`에 통계 검정 코드 **0줄**(단순 뺄셈·나눗셈 임계치뿐) | **주장 축소 (`NARROW_CLAIM`)** — 휴리스틱 명시 또는 실제 검정 구현 |
| **`AUDIT-06`** | [`coralstay-software-factory`](https://github.com/coralstay/coralstay-software-factory) | `1-제안서/04-기대-효과와-리스크.md:L21` 외: `npj Health Systems`(`s44401-026-00077-0`, 80개 임상 쿼리 단일 프롬프트 과부하 대 개별 라우팅)를 4역할 `SIGKILL`의 **"토큰 최대 65배 절감"** 근거로 오용(같은 문서 `[1]` Anthropic `3~15배 증가`와 정면 모순) | **주장 축소 (`NARROW_CLAIM`)** — `65배 절감` 삭제 |
| **`AUDIT-07`** | [`coralstay-software-factory`](https://github.com/coralstay/coralstay-software-factory) | `design/부록-참고-문헌.md:L52-54,L76`: `arXiv:2605.03310`의 핵심 부제 *": An Information-Controlled Empirical Study on Prediction Markets"*를 숨기고 Polymarket 이진 예측 시장 연구를 소프트웨어 공학 정책 주입의 독립 결론으로 인용 | **주장 축소 (`NARROW_CLAIM`)** — 부제 복원 및 유비 한정 |
| **`AUDIT-08`** | [`dev-tools/requirements-engineering`](https://github.com/coralstay/requirements-engineering) | `docs/02:L43-49`, `docs/03:L46`: `Zadenoori(2509.11446)` p.2의 미교차검증 예비 연구 면책 고지 누락; 본문에 `EARS`가 **0회** 등장하는 `Dąbrowski(2608.21531)`에 `EARS`·`req-lint`·`Touch ID` 결론 귀속 | **주장 축소 (`NARROW_CLAIM`)** |
| **`AUDIT-10`** | `coding-agent-git-commit-tool`, `claude-code-agile-hooks` | `decision-24:L38-59`, `decision-10`: 원격 force-push 미러 데이터셋(`arXiv:2607.02774`)을 로컬 `cherry-pick`·`--amend` 금지 정책 근거로 과대 외삽 | **주장 축소 (`NARROW_CLAIM`)** |
| **`AUDIT-11`** | `claude-code-agile-hooks` | `backlog/drafts/draft-15:L20`: 자체 정의 `B_hook` 수식을 `Aliabadi(2026, arXiv:2610.32578)`(`N=1` 6주 사례 연구)에서 유래한 공식처럼 병기 | **주장 축소 (`NARROW_CLAIM`)** |
| **`AUDIT-12`** | `source-header`, `dev-toolchain`, `requirements-engineering`, `engineering-baselines` | 4개 저장소 일반 파서·단위 테스트 12+개 파일 머리말에 변이 엔진과 무관한 `Papadakis(2019)` 형식적 과잉 인용(Citation Stuffing) | **인용 정리 (`PRUNE_CITATION`)** |
| **`AUDIT-13`** | [`coralstay-software-factory`](https://github.com/coralstay/coralstay-software-factory) | `1.03:L86-88`, `부록:L75,L114`: `arXiv:2510.04311`(단일 과제 추론 깊이×역량 너비)을 백로그 단방향 비순환 그래프(DAG) 임계 경로×반사슬 폭과 등치; `DynTaskMAS`(MDPI Electronics) 반대 설계·`arXiv:2511.09794` 클래스 신규 생성 한정 범위 누락 | **주장 축소 (`NARROW_CLAIM`)** |
| **`CDC-01`** | [`dev-tools/central-docs-collector`](https://github.com/coralstay/central-docs-collector) | `collector/hierarchy_specs.py:L25-295`: 가중치 미세조정(`Instruction Hierarchy`)·런타임 페이징(`MemGPT`) 논문을 정적 마크다운 폴더 분류 직접 근거로 과잉 연결 + 소스 코드의 1/3을 무관한 블로그 15개 링크로 하드코딩 | **주장 축소·정리 (`NARROW_CLAIM & PRUNE`)** |
| **`EBPF-02`** | [`dev-tools/ebpf-wire-to-code-tracer`](https://github.com/coralstay/ebpf-wire-to-code-tracer) | `docs/audit_and_verification/03_bpf_profiling_and_zero_drop_sla_benchmark.md`: 순수 서비스 지연 `p99.9 +104.78%`(2배 악화)에 `PASS` 판정, 조건당 `N=3` 라운드(최소 `p=0.10`으로 `0.05` 도달 불가), 가상 머신 C-state 지터 역전, `IPDV` 원전(`RFC 3393`/`5481`)을 `RFC 8239`로 오귀속 | **결론 정정 (`REWRITE_CLAIM`)** |
| **`SB-01`** | [`settlebook`](https://github.com/coralstay/settlebook) | `ADR-0002:L25-34` 3중 교란 단발 `148.6배` 벤치마크 및 PostgreSQL 17.12/18 판본 불일치; `CONCURRENCY_AND_RECONCILIATION_REPORT.md:L19` 유리 수치 선별(정액제 5개 지표 전원 악화 요약표 누락); `ADR-0003:L119` HTTP `POST`를 `RFC 9110` 안전/멱등으로 오분류 | **결론 정정 (`REWRITE_CLAIM`)** |
| **`AUDIT-17`** | [`dev-tools/requirements-engineering`](https://github.com/coralstay/requirements-engineering) | `docs/01:L20`, `docs/03:L33`: `SWEBOK v4.0 (2024)`로 표기했으나 실제 심볼릭 링크 `PDF`는 `SWEBOK V4.0a (August 2026)` | **인용 정정 (`FIX_CITATION`)** |

### 2.3 중복 · 노후 · 방치 문서 정리 (`PRUNE` / `MERGE_DOCS`) — 4건

| ID | 저장소 | 대상 파일 | 적발 내용 | 권고 조치 |
| :---: | :--- | :--- | :--- | :--- |
| **`HP-03`** | [`freeride/handcrafted-python`](https://github.com/coralstay/handcrafted-python) | `실험방법참고.md` (82편), `docs/MASTER_REFERENCE_AND_EXPERIMENTS.md` (146KB), `*.py.legacy` | 개인 교재 13권 OCR 도구에 82편 인용 과적재; 파이프라인 `.legacy` 영구 비활성화 및 코드 줄 링크 전멸; 비공개 `conversation://`·로컬 임시 경로 노출 | **가지치기·삭제 (`PRUNE / DELETE`)** — 현행 2단 파이프라인 핵심 5~8편만 유지 |
| **`AUDIT-14`** | [`coralstay-software-factory`](https://github.com/coralstay/coralstay-software-factory) | `design/부록-참고-문헌.md:L16,L82,L133`; `3.05 ADR-013:L131-136` | `arXiv:2512.08296` 이중 등재(`[22]` 제외 대 `[54]` 채택 모순); 결함 있는 인용 원칙 #1("DOI·arXiv 있으면 신뢰"); `ADR-013` 스쿼시 병합 `TBD(Q-4)`가 하위 `decision-24` 전면 금지와 충돌 | **문서 통합·정책 교정 (`MERGE & FIX_POLICY`)** |
| **`AUDIT-15`** | [`coralstay-software-factory/components/agent-orchestrator`](https://github.com/coralstay/agent-orchestrator) | `references/README.md:L4`; `design/부록-참고-문헌.md:L26,L32,L62`; `backlog/tasks/ao-35:L36` | 삭제된 `design/참고-문헌-2차.md`를 여전히 안내(테스트가 부재를 단언); `[54]` 이중 행·읽기 노트 부재 자기 모순; 삭제 건수 `8편` 오산(실제 `7편`) | **문서 통합 (`MERGE_DOCS`)** |
| **`AUDIT-16`** | `claude-code-agile-hooks`, `coding-agent-git-commit-tool` | 각 `design/부록-참고-문헌.md` (2종) | 2026-11-06 이후 6주 이상 `> 작성 전` 빈 스텁 방치, 실제 인용은 백로그 문서에 파편화 | **스텁 삭제 또는 보충 (`DELETE_STUBS or FILL`)** |

### 2.4 엄격함이 검증된 모범 자산 (`VALID_AND_RIGOROUS | KEEP`) — 8건 (+ `MRP-05`)

- **`PGORM-01` (`pg-orm-boundary-lab`)**: 클라우드 비용 중단(`$0.00/월`)으로 1계층 성능 가설 100% 미검증임을 최상단에 명시하고, 9개 독립 에이전트가 적발한 코드·설계 결함을 숨김없이 공개한 전 저장소 최고 수준의 과학적 정직성.

- **`AUDIT-18` (`coralstay-software-factory/design/참고-노트/54-2512.08296.md` & `02-원칙.md`)**: `arXiv:2512.08296`의 불리한 SWE-bench 20문항 결과를 그대로 적고 종속변수 불일치로 `G-1` 근거에서 배제, 튜링(1936·1948) 원전을 쪽 단위 대조·어휘 범위 한정.

- **`AUDIT-19` (`claude-code-agile-hooks/backlog/docs/doc-2 §10`)**: `arXiv:2606.15549`와 `Sandlock`(`arXiv:2605.26298`)을 정확히 인용해 자기 문자열 훅의 구조적 우회 가능성을 정면 인정.

- **`EBPF-01` (`ebpf-wire-to-code-tracer/ref/sources.tsv`)**: 116건 1차 커널·RFC·OTEP 원천 원장 + 97개 로컬 스냅샷 전수 실존 검증 통과.

- **`DT-02` (`freeride/doctree/backlog/drafts/draft-1`)**: 합성 오류 164건(17.7%) 탈락 생존자 편향과 `copyrisk.py` `f_acc` 계측 버그를 정확히 적발한 적대적 자기 감사 초안.

- **`AUDIT-20` (`dev-tools/engineering-standards`)**: 로컬 보유 원서 `PDF` 5종 직접 대조로 `SWEBOK V4.0a`, `PMBOK 8판`, `ISTQB CT-AI v2.0` 절 번호까지 정확 일치(`IEEE 1012` 3단계 오기 1건 제외).

- **`AUDIT-21` (`dev-toolchain/docs/posix-sh-vs-bash-research.md` & `requirements-engineering` 고전 원전)**: `dash set -eu` 조건절 면제 직접 재현 실증 + 고전 `DOI`·`Promptware(2503.02400)`·`NIST SP 800-142` 정확 대조.

- **`FR-03` (`freeride/CITATION_TRACEABILITY.md` 중 정상 26종)**: `DiffSpec(2410.04249)` 및 26종 표준 원문 `SHA-256` 및 웹 검증 통과.

---

## 3. 정화된 전체 49개 저장소 역할 · 출발 질문 색인 (Sanitized Provenance Index)

v1의 309KB·426KB 중복 덤프와 오염된 454건 복제본을 폐기했다.

아래 표는 `coralstay` GitHub 계정 전체 **49개 저장소**(공개 47[비포크 44 + 포크 3 `Backlog.md`·`langgraph`·`llama_index`] + 비공개 2 `upkeep`·`infra-cost-radar`)의 역할과 핵심 출발 질문을 정화해 기록한 색인이다.

| # | 저장소 경로 (`~/githubs/...`) | 실험 축 | 핵심 역할 · 출발 질문 |
| :---: | :--- | :---: | :--- |
| 1 | [`.github-profile`](https://github.com/coralstay/coralstay) | 공통 | GitHub 대문 및 실험 1·2 공통 질문·57개 원시 아티팩트 검증 허브 정본 |
| 2 | [`bin`](https://github.com/coralstay/bin) | 공통 | 워크스페이스 전역 60종 심볼릭 링크(카탈로그 80종) 통합 명령줄 인터페이스 진입점 (실험 2 골든 패스 표면) |
| 3 | [`dev-tools/dev-toolchain`](https://github.com/coralstay/dev-toolchain) | 공통 | `asdf` 8종 런타임 + `# @oss` 46종 오프라인 번들 고정 · 저장소별 단일 담당자 관리 |
| 4 | [`coralstay-software-factory`](https://github.com/coralstay/coralstay-software-factory) | 공통 | `Sigkill Foundry`: 태스크 단위 독립 프로세스 + `kill -9` 회수 기반 4역할 소프트웨어 공장 |
| 5 | [`coralstay-software-factory/components/agent-orchestrator`](https://github.com/coralstay/agent-orchestrator) | 실험 2 | Java 25 표준 라이브러리 기반 `Sigkill Foundry` 비동기 프로세스 오케스트레이터 |
| 6 | [`coralstay-software-factory/components/claude-code-agile-hooks`](https://github.com/coralstay/claude-code-agile-hooks) | 공통 | Claude Code 11개 수명주기 훅 제어 장치(실험 1 통제군 핵심 기구; 문자열 우회 한계 자인) |
| 7 | [`coralstay-software-factory/components/coding-agent-git-commit-tool`](https://github.com/coralstay/coding-agent-git-commit-tool) | 공통 | 커밋 형식·모델/도구/훅 출처 트레일러 검증 및 공개 이력 재작성 금지 정책 |
| 8 | [`dev-tools/engineering-standards`](https://github.com/coralstay/engineering-standards) | 공통 | `SWEBOK V4.0a` · `PMBOK 8판` · `ISTQB CT-AI v2.0` 3대 공학 표준 원서 대조 색인 |
| 9 | [`dev-tools/requirements-engineering`](https://github.com/coralstay/requirements-engineering) | 공통 | 자연어 모호성·환경 가정($K$)과 명세($S$) 분리, `EARS` + `req-lint` 결정론 명세 검사기 |
| 10 | [`dev-tools/engineering-baselines`](https://github.com/coralstay/engineering-baselines) | 공통 | 명령줄 인터페이스 10대 표준, `mut-audit`, `cli-matrix`, 실험 1·2 공통 6대 축 평가 루브릭 |
| 11 | [`dev-tools/source-header`](https://github.com/coralstay/source-header) | 공통 | 23종 확장자 소스 파일 머리 YAML·`[왜][동작][확인][한계]` 4절 단일 정본 린터 |
| 12 | [`cli-showcase`](https://github.com/coralstay/cli-showcase) | 실험 2 | 36종 와이어 타입·비트마스크 동적 계획법 기반 오프라인 선형 유닉스 파이프 조합 탐색 시제품 |
| 13 | [`session-checkpoints`](https://github.com/coralstay/session-checkpoints) | 공통 | Antigravity·Claude Code 병행 시 세션 경계 외부 체크포인트 영속화 도구 |
| 14 | [`enclave-ssh-queue`](https://github.com/coralstay/enclave-ssh-queue) | 공통 | Apple Secure Enclave(Touch ID) 비추출 하드웨어 키 기반 사람·에이전트 역할별 암호 승인 경계 |
| 15 | [`homebrew-tap`](https://github.com/coralstay/homebrew-tap) | 결과물 | 자체 제작 macOS 앱·명령줄 도구(`enclave-ssh-queue`) Homebrew Cask 배포 명세 |
| 16 | [`freeride`](https://github.com/coralstay/freeride) | 공통 | 기술 원서 234권 + 법령·표준 649건(총 883건)을 17개 학습 트랙으로 코드화한 지식 코퍼스 허브 |
| 17 | [`freeride/doctree`](https://github.com/coralstay/doctree) | 공통 | `freeride` 단일 정본 컨트롤러 명령줄 도구(고정 문자열 `grep -rnFI` 검색 · `@snippet` 검증 · 10줄 `AGENTS.md`; `Lucene BM25` 미구현) |
| 18 | [`dev-tools/omnivim`](https://github.com/coralstay/omnivim) | 공통 | 《Practical Vim》 123개 팁 + 모던 플러그인 11종 실무 시나리오 지식 코드화 |
| 19 | [`freeride/coding-style-refactoring-principles`](https://github.com/coralstay/coding-style-refactoring-principles) | 결과물 | 클린 코드·리팩토링·설계 원서 35권 기반 다국어(C++·TS·Python·Java) 실행 가능 카타 |
| 20 | [`freeride/handcrafted-python`](https://github.com/coralstay/handcrafted-python) | 공통 | 파이썬·인공지능 손코딩 카타 및 Apple Vision OCR·2단 시각-언어 모델 전사 실험 저장소 *(감사 정리 최우선 대상)* |
| 21 | [`freeride/handcrafted-cpp`](https://github.com/coralstay/handcrafted-cpp) | 결과물 | 모던 C++20/23 · 리눅스 시스템 프로그래밍 · `eBPF` · ARM 커널 실행 가능 카타 트랙 |
| 22 | [`freeride/handcrafted-java`](https://github.com/coralstay/handcrafted-java) | 결과물 | Java Language Specification 25 전 19장 실행 가능 검증 카타 트랙 |
| 23 | [`freeride/databases`](https://github.com/coralstay/databases) | 결과물 | MySQL·PostgreSQL·Oracle·MongoDB·SQLite·DuckDB·SQL Server 7대 데이터베이스 실행 가능 카타 |
| 24 | [`freeride/cloud-devops`](https://github.com/coralstay/cloud-devops) | 결과물 | `doctree` 표준 규격 기반 클라우드·데브옵스 도메인 지식 코드화 트랙 |
| 25 | [`freeride/software-architecture`](https://github.com/coralstay/software-architecture) | 결과물 | `doctree` 표준 규격 기반 소프트웨어 아키텍처 도메인 지식 코드화 트랙 |
| 26 | [`freeride/networking`](https://github.com/coralstay/networking) | 결과물 | `doctree` 표준 규격 기반 네트워킹 도메인 지식 코드화 트랙 |
| 27 | [`settlebook`](https://github.com/coralstay/settlebook) | 결과물 | Java 25·Spring Boot·PostgreSQL 18 불변 복식부기 배달 정산 실운영 서비스(`origin/main` PIT 변이 84.20%) |
| 28 | [`pdf-flow-server`](https://github.com/coralstay/pdf-flow-server) | 결과물 | Python 순수 코어 기반 악성 `PDF` 방어·포터블 마크다운 변환 실운영 서비스(`mut-audit.py` 변이 86.07%) |
| 29 | [`toy-project/react-next-spring-postgresql-terraform-aws`](https://github.com/coralstay/react-next-spring-postgresql-terraform-aws) | 결과물 | 다중 인증·게시판 풀스택 + Terraform AWS 실증 워크로드 *(담당: `claude`)* |
| 30 | [`dev-tools/central-docs-collector`](https://github.com/coralstay/central-docs-collector) | 공통 | 워크스페이스 문서·커밋·4대 인공지능 도구 프롬프트 5,000+건 시계열 수집·계보 정리 도구 |
| 31 | [`dev-tools/ebpf-wire-to-code-tracer`](https://github.com/coralstay/ebpf-wire-to-code-tracer) | 공통 | `L2 XDP`~소켓·시스템 콜~코드 지연 추적 `eBPF` 도구 + 116건 1차 커널 원천 원장 |
| 32 | [`troubleshooting`](https://github.com/coralstay/troubleshooting) | 공통 | 개발·테스트 장애를 1차 소스코드 증거로 끝까지 추적한 근본 원인 분석(Root Cause Analysis) 아카이브 |
| 33 | [`canary-rollout-lab`](https://github.com/coralstay/canary-rollout-lab) | 공통 | Google Cloud Run v2 무과금 점진적 카나리 배포·자동 롤백 엔진 및 14대 시나리오(`S01~S14`) |
| 34 | [`pg-orm-boundary-lab`](https://github.com/coralstay/pg-orm-boundary-lab) | 결과물 | PostgreSQL 18 대 Hibernate 7 6축 직교 경계 설계(비용 중단·100% 미검증 정직 아카이브) |
| 35 | [`papers-i-must-read`](https://github.com/coralstay/papers-i-must-read) | 공통 | 전체 49개 저장소와 연결된 13대 기둥 72편 무중복 필독 문헌 · 읽기 전략 · GoodNotes 기록 서재 |
| 36 | [`workspace-audit`](https://github.com/coralstay/workspace-audit) | 공통 | 로컬 워크스페이스 저장소 전수 구조·중복·드리프트·인공지능 내구성 적대적 감사 도구 (전체 49개 저장소 체계 기준) |
| 37 | [`docsync`](https://github.com/coralstay/docsync) | 공통 | 오프라인 결정론적 문서 매트릭스·원시 산출물 기반 사실 원장 동기화 엔진 |
| 38 | [`dev-tools/github-governance`](https://github.com/coralstay/.github) | 공통 | `coralstay/.github` 3단계 규칙 집합, 작성-검토 분리, GitHub Actions 40자리 해시 고정 |
| 39 | [`dev-tools/refactoring-mechanical`](https://github.com/coralstay/refactoring-mechanical) | 공통 | 행위 100% 보존 기계적 리팩토링 순서 강제·PostgreSQL 3-릴리스 락 안전 마이그레이션 |
| 40 | [`dev-tools/refactoring-domain`](https://github.com/coralstay/refactoring-domain) | 공통 | 반례 주도 이중 진화 루프, 비결정성 5요소 정적 검사, 시드 차분 오라클 |
| 41 | [`toy-project/pdf-flow-markdown`](https://github.com/coralstay/pdf-flow-markdown) | 결과물 | `PDF` 사람 기준 읽기 흐름(`Reading Flow`) 보존 중간 표현(`flow.ir.v1`) 및 `OmniDocBench` 평가 |
| 42 | [`toy-project/erp-toy`](https://github.com/coralstay/erp-toy) | 결과물 | `C# .NET 8`·`Oracle 23ai`·`Blazor`·`CoreWCF` 전사적 자원 관리 설계 문서 14종(구현 코드 0줄) |
| 43 | [`central-docs`](https://github.com/coralstay/central-docs) | 공통 | 실험 프롬프트 시계열(5,217건 · 63세션), 소프트웨어 공학 의사결정 기록(995건), 보유 도서 234권 서지 검증 중앙 아카이브 *(원격 공개)* |
| 44 | [`github-gardenning`](https://github.com/coralstay/github-gardenning) | 공통 | 다중 저장소 읽기 전용 관측, 3x3 운영 매트릭스, 프롬프트-코드 인과 분석 및 회귀 추적 관측 저장소 *(원격 공개)* |
| 45 | [`Backlog.md`](https://github.com/coralstay/Backlog.md) *(포크)* | 공통 | 사람과 인공지능 에이전트 간 Git 기반 태스크·드래프트 인계 백로그 도구 포크 |
| 46 | [`langgraph`](https://github.com/coralstay/langgraph) *(포크)* | 참조 | 상태 그래프 기반 내결함 에이전트 런타임(LangGraph) 비교·참조 포크 |
| 47 | [`llama_index`](https://github.com/coralstay/llama_index) *(포크)* | 참조 | 인공지능 문서 파싱·검색 증강 생성(LlamaIndex) 비교·참조 포크 |
| 48 | `upkeep` *(비공개)* | 공통 | 비공개 운영·보안 거버넌스, 주기 정비 및 Apple Secure Enclave 정책 관리 |
| 49 | `infra-cost-radar` *(비공개)* | 결과물 | 16종 클라우드 플랫폼 배포 현황 및 누적·12개월 비용 감시 명령줄 도구 |

---

## 관련 문서 바로가기

- [대문 · 대립쌍 5선 · 72편 링크 지도](../README.md) · [72편 상세 · 코드 대조 (01)](01-ESSENTIAL_CANON_TOP_TIER.md) · [방법론 · 기업 사례 (02)](02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [이론 · 가설 (04)](04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) · [읽기 전략 가이드 (05)](05-READING_STRATEGY_AND_NOTES_GUIDE.md)
