---
title: papers-i-must-read
description: 직관 반증 훈련과 연결된 45분 논문 읽기 전략, GoodNotes 5블록 템플릿, 4개 층위 공학 지도, 그리고 coralstay 52개 저장소와 연결된 13대 기둥 72편·전체 인용 254편 정본 아카이브
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2027-01-01'
---

# papers-i-must-read

- **소개**: `coralstay` 계정 전체 **52개 저장소**(공개 48 · 비공개 4)의 공학 질문을 검증하는 문헌 아카이브이자, 인간 독자와 인공지능 에이전트를 위한 압축 지도(`Map, Not a Manual`)의 단일 정본(Single Source of Truth)이다. 핵심 정본 `72`편(13대 기둥)을 포함한 전체 인용 **`254`편(공개 `PDF` `222`편 + 공식 `DOI` 카드 `32`편)**과 중복 제거 외부 `DOI` 원장 **`81`건(총 `335`건)**으로 구성한다.
- **실측 · 특징**: **13대 기둥 72편**(동료 심사 56 · 프리프린트 16 · 공개 `PDF` 직통 56 · 공식 `DOI` 랜딩 16), 72편 전수 `origin/main` 코드 대조(187개 링크), 전체 인용 `254`편 정본 `JSON` + 외부 `DOI` `81`건 원장 `JSON`, 자작 GoodNotes 벡터 `PDF` 템플릿 3종.
- **핵심 정본 · 읽기 순서**: [대립쌍 5선 · 72편 바로가기](#3-빠른-시작) · [읽기 전략 · 4층위 연결 (05)](docs/05-READING_STRATEGY_AND_NOTES_GUIDE.md) · [교안 AI 투입 양측 근거 (08)](docs/08-CURATED_KNOWLEDGE_FOR_AI_EVIDENCE.md) · [GoodNotes 기록 서재 (journal/)](journal/INDEX.md)
- **체계 · 문서 지도**: [72편 상세 · 코드 대조 (01)](docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [방법론 · 기업 사례 (02)](docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [이론 · 가설 (04)](docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) · [이해·검증 근거 63건 (06)](docs/06-AI_NATIVE_SOFTWARE_ENGINEERING_EVIDENCE.md) · [연구 지도 (07)](docs/07-RESEARCH_DOMAINS_AND_SUBJECT_MAP.md) · [전체 문서 (docs/)](docs/)
- **감사 · 출처**: [적대적 감사 원장 (03)](docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) · [72편 정본 JSON](catalog/essential-canon.json) · [254편 전체 정본 JSON](catalog/ipad-full-catalog.json) · [감사 원장 JSON](catalog/adversarial-audit-ledger.json)

---

## 1. 핵심 구조

### 목적별 출발점 (인간 독자 · 인공지능 에이전트 공통 지도)

- **오늘 45분 안에 대립쌍 1쌍 바로 읽기**: 아래 [대립쌍 5선](#바로-꺼내-읽는-대립쌍-5선) 중 하나를 골라 [읽기 전략 가이드 (05)](docs/05-READING_STRATEGY_AND_NOTES_GUIDE.md) 순서로 읽는다.
- **4개 공학 층위 연결 확인**: 이 저장소(1층위 논문 원전)는 `~/learning`(2층위 프로그래밍·반례 판별), `runtime-journey`(3층위 단일 프로세스 런타임), `settlebook`·`kray`(4층위 배포 서비스)와 한 축으로 연결된다.
- **인공지능 에이전트 저잡음 조회 (`Map, Not a Manual`)**: 장문 문서를 통째로 넣지 않고 [72편 정본 JSON](catalog/essential-canon.json)과 [254편 전체 정본 JSON](catalog/ipad-full-catalog.json)에서 필요한 식별자·코드 포인터만 선별 조회한다([양측 근거 원장 08](docs/08-CURATED_KNOWLEDGE_FOR_AI_EVIDENCE.md)).

### 직관 반증 훈련 — 45분 발견 중심 논문 읽기

밑줄 요약 대신 **예측 오차(과교정 효과) · 대립쌍 경계 분리 · 1인칭 인출 · 30분 반증 프로브**로 읽는다. 반증 습관이 이미 몸에 배어 있다면 해설·결론을 보며 각 단계의 전제와 반례를 캐묻는 방식도 유효하다([상세 전략 05](docs/05-READING_STRATEGY_AND_NOTES_GUIDE.md)).

1. **읽기 전 직관 걸기 (`0~3`분)**: 논문 `PDF`를 열기 전 `01` 칸에 내 예상 방향과 이유를 1~2줄 먼저 적는다.
2. **화면 분할 3구간 집중 탐색 (`3~33`분)**: 왼쪽에 논문, 오른쪽에 GoodNotes 시트를 두고 **초록·결론 5분 -> 핵심 그림·표 15분 -> 예측이 틀린 원인 절 10분**만 먼저 해독한다(완독 의무 없음).
3. **1인칭 인출 · 코넬 잠금 (`33~43`분)**: 요약 대신 틀린 지점과 핵심 원리 1개, 저장소 연결(`04`)을 적고 하단 코넬 키워드 3개를 자력 설명한다.
4. **30분 반증 프로브 · 이중 필기 차단 (`43~45`분 + 선택 `30`분)**: `05` 칸에 반증 질문 `1`줄을 적는다. GoodNotes 필기를 다시 타이핑하지 않고 평소에는 손글씨 1쪽으로 마치며 큰 반전(`3~4`편 중 `1`편)만 [journal/INDEX.md](journal/INDEX.md)로 승격한다.

- **운영 기준**: 호기심 탐구 `70%` · 연구 원고 선별 `30%`. `2`회 연속 인지 갱신(예측 수정 · 두 원리 합류 · 30분 실험 의욕)이 없으면 즉시 다른 대립쌍으로 전환한다.
- **필기 템플릿**: [**GoodNotes 단편 A4 세로**](journal/templates/goodnotes-single-note-a4.pdf) · [**GoodNotes 대립쌍 A4 가로**](journal/templates/goodnotes-clash-pair-a4-landscape.pdf) · [**GoodNotes 누적 읽기 트래커 A4 세로**](journal/templates/goodnotes-reading-tracker-a4.pdf) · [마크다운 5블록](journal/_TEMPLATE.md)

---

## 2. 저장소 구조

```text
papers-i-must-read/
├── README.md                              # 경량 진입 지도 · 읽기 전략 · 72편 링크 표
├── journal/                               # GoodNotes PDF 템플릿 3종 · 5블록 서재 · reference-notes/ (9편·BibTeX)
├── docs/                                  # 01(72편) · 02(방법론) · 03(감사) · 04(이론) · 05(전략) · 06(근거63건) · 07(연구지도) · 08(AI투입근거)
├── catalog/                               # essential-canon.json (72편) · ipad-full-catalog.json (254편) · external-doi-ledger.json (81건) · adversarial-audit-ledger.json
└── scripts/                               # build_goodnotes_templates.py · build_ipad_edition.py (아이패드 254편 재현 생성기)
```

---

## 3. 빠른 시작

### 바로 꺼내 읽는 대립쌍 5선

| 대립쌍 | 묶어 읽는 2편 (공개 `PDF` · 원문 바로가기) | 확인하는 반전 | 가설 축 |
| :--- | :--- | :--- | :---: |
| **쌍 1. 산문 지침 대 구조 그래프** | [`EC-15` AGENTS.md](https://arxiv.org/pdf/2602.11988) + [`EC-23` TDAD 영향 그래프](https://arxiv.org/pdf/2603.17973) | 산문 지침 비용 `+20%+` · 프롬프트 테스트 주도 개발 회귀 악화 vs 영향 그래프 `-70%` | `H1` |
| **쌍 2. 문맥 초기화 대 캐시 유지** | [`EC-38` 다중 턴 붕괴](https://arxiv.org/pdf/2505.06120) 대 [`EC-40` 프리픽스 캐시](https://arxiv.org/pdf/2601.06007) | 다중 턴 평균 `-39%` 붕괴 vs 프리픽스 캐시 비용 `41~80%` 절감 | `H2` |
| **쌍 3. 형식 위축 대 도구 압축** | [`EC-34` 자유 추론 손실](https://aclanthology.org/2024.emnlp-industry.91.pdf) 대 [`EC-36` 적정 도구 수](https://arxiv.org/pdf/2605.24660) | 추론 중 `JSON` 강제 하락 vs `~7`개 적응형 도구 선별 상승 | `H3` |
| **쌍 4. 40년 고전 대 2025 실증** | [`EC-47` 자동화 역설](https://doi.org/10.1016/0005-1098%2883%2990046-8)·[`EC-48` 프로그램 이론](https://doi.org/10.1016/0165-6074%2885%2990032-8) 대 [`EC-43` METR 실증](https://arxiv.org/pdf/2507.09089)·[`EC-18` Meta 변이 오라클](https://arxiv.org/pdf/2501.12862) | 1983~85 자동화 역설·이론 단절 vs 2025 숙련자 `+19%` 지연·변이 수용 `73%` | `H4` |
| **쌍 5 (고전 워밍업). 충돌 전용 대 불변 원장** | [`EC-13` 충돌 전용 소프트웨어](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) + [`EC-61` 불변성 원전](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf) | 6~7쪽 원전 2편으로 강제 재기동과 불변 원장의 공통 원리 통합 | 탐구 |

### 전체 72편 원문 바로가기 (공개 `PDF` 직통 56 · 공식 `DOI` 랜딩 16)

번호를 누르면 논문 원문(`PDF` 우선)으로 바로 이동한다. 상세 요약, 전체 48개 저장소 매핑, 187개 `origin/main` 코드 대조 링크는 [01 문서](docs/01-ESSENTIAL_CANON_TOP_TIER.md)에 있다.

| 기둥 | 주제 (편수) | 논문 원문 바로가기 |
| :---: | :--- | :--- |
| **P1** | 다중 에이전트 한계 (6) | [`EC-01` 확장 법칙](https://arxiv.org/pdf/2512.08296) · [`EC-02` MAST 실패 분류](https://arxiv.org/pdf/2503.13657) · [`EC-03` 토론 대 투표](https://arxiv.org/pdf/2508.17536) · [`EC-04` 비동기 격리](https://arxiv.org/pdf/2603.21489) · [`EC-05` 상관 투표](https://doi.org/10.2307/2111584) · [`EC-06` 보편 확장성 법칙](https://doi.org/10.1007/978-3-540-31010-5) |
| **P2** | 에이전트 운영체제 · 격리 (7) | [`EC-07` AIOS](https://arxiv.org/pdf/2403.16971) · [`EC-08` Agentix](https://arxiv.org/pdf/2502.13965) · [`EC-09` MemGPT](https://arxiv.org/pdf/2310.08560) · [`EC-10` CaMeL 인젝션 방어](https://arxiv.org/pdf/2503.18813) · [`EC-11` Sandlock 격리](https://arxiv.org/pdf/2605.26298) · [`EC-12` 봉쇄 문제](https://doi.org/10.1145/362375.362389) · [`EC-13` 충돌 전용](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) |
| **P3** | 결정론 제어 · 오라클 (8) | [`EC-14` AgentSpec](https://arxiv.org/pdf/2503.18666) · [`EC-15` AGENTS.md](https://arxiv.org/pdf/2602.11988) · [`EC-16` 거부 목록 우회](https://arxiv.org/pdf/2606.15549) · [`EC-17` 자기수정 한계](https://arxiv.org/pdf/2310.01798) · [`EC-18` Meta 변이 오라클](https://arxiv.org/pdf/2501.12862) · [`EC-19` UTBoost](https://arxiv.org/pdf/2506.09289) · [`EC-20` 보상 해킹 은폐](https://arxiv.org/pdf/2503.11926) · [`EC-21` 오라클 서베이](https://ieeexplore.ieee.org/ielx7/32/7106034/06963470.pdf) |
| **P4** | 소프트웨어 공학 방법론 (5) | [`EC-22` 프로세스 대조](https://arxiv.org/pdf/2509.13942) · [`EC-23` TDAD 영향 그래프](https://arxiv.org/pdf/2603.17973) · [`EC-24` 계약 합성](https://arxiv.org/pdf/2510.12702) · [`EC-25` Req2Test](https://arxiv.org/pdf/2610.36584) · [`EC-26` Google 자동 수선](https://arxiv.org/pdf/2501.07531) |
| **P5** | 팩토리 · 지식 코드화 (4) | [`EC-27` 소프트웨어 팩토리](https://doi.org/10.1109/MS.1989.10017) · [`EC-28` Voyager 스킬](https://arxiv.org/pdf/2305.16291) · [`EC-29` CodeRAG](https://aclanthology.org/2025.findings-naacl.176.pdf) · [`EC-30` S-Code 진화](https://arxiv.org/pdf/2612.07455) |
| **P6** | 명령줄 · 도구 확장 (7) | [`EC-31` SyPet 타입 합성](https://doi.org/10.1145/3009837.3009851) · [`EC-32` SWE-agent](https://arxiv.org/pdf/2405.15793) · [`EC-33` CodeAct](https://arxiv.org/pdf/2402.01030) · [`EC-34` 자유 추론 손실](https://aclanthology.org/2024.emnlp-industry.91.pdf) · [`EC-35` ToolScope](https://aclanthology.org/2026.acl-long.1573.pdf) · [`EC-36` 적정 도구 수](https://arxiv.org/pdf/2605.24660) · [`EC-37` MCP 대 명령줄](https://arxiv.org/pdf/2610.30157) |
| **P7** | 문맥 · 캐시 · 명세 (5) | [`EC-38` 다중 턴 붕괴](https://arxiv.org/pdf/2505.06120) · [`EC-39` NoLiMa 장문맥](https://arxiv.org/pdf/2502.05167) · [`EC-40` 프리픽스 캐시](https://arxiv.org/pdf/2601.06007) · [`EC-41` 의미 붕괴](https://arxiv.org/pdf/2607.01953) · [`EC-42` 요구사항 논리](https://doi.org/10.1145/237432.237434) |
| **P8** | 사각지대 · 자동화 역설 (6) | [`EC-43` METR 숙련자 실험](https://arxiv.org/pdf/2507.09089) · [`EC-44` 에이전트 병합 요청](https://arxiv.org/pdf/2509.14745) · [`EC-45` 장기 코드 부채](https://arxiv.org/pdf/2603.28592) · [`EC-46` 벤치마크 암기 착시](https://arxiv.org/pdf/2506.12286) · [`EC-47` 자동화 역설](https://doi.org/10.1016/0005-1098%2883%2990046-8) · [`EC-48` 프로그램 이론](https://doi.org/10.1016/0165-6074%2885%2990032-8) |
| **P9** | 리팩토링 · 형식 검증 (5) | [`EC-49` EM-Assist](https://arxiv.org/pdf/2405.20551) · [`EC-50` 리팩토링 실증](https://doi.org/10.1109/TSE.2011.41) · [`EC-51` AWS Cedar](https://arxiv.org/pdf/2403.04651) · [`EC-52` AWS TLA+](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf) · [`EC-53` FoundationDB](https://www.foundationdb.org/files/fdb-paper.pdf) |
| **P10** | 커널 `eBPF` · 카나리 (5) | [`EC-54` 꼬리 지연](https://doi.org/10.1145/2408776.2408794) · [`EC-55` XDP 패킷 처리](https://raw.githubusercontent.com/tohojo/xdp-paper/master/xdp-the-express-data-path.pdf) · [`EC-56` DeepFlow](https://doi.org/10.1145/3603269.3604823) · [`EC-57` Gandalf 배포](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf) · [`EC-58` 표본 비율 불일치](https://doi.org/10.1145/3292500.3330722) |
| **P11** | 영속성 · 불변 원장 (4) | [`EC-59` PostgreSQL 직렬화](https://doi.org/10.1145/1620585.1620587) · [`EC-60` ORM 결함 실증](https://hyperloop-rails.github.io/220-HowNotStructure.pdf) · [`EC-61` 불변성 원전](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf) · [`EC-62` 스키마 공진화](https://doi.org/10.1145/2491411.2491431) |
| **P12** | PDF 흐름 · 문서 동기화 (5) | [`EC-63` DocLayNet](https://arxiv.org/pdf/2206.01062) · [`EC-64` OmniDocBench](https://arxiv.org/pdf/2412.07626) · [`EC-65` 읽기 순서 복원](https://aclanthology.org/2023.emnlp-main.846.pdf) · [`EC-66` 문서 결함 분류](https://doi.org/10.1109/ICSE.2019.00122) · [`EC-67` 커밋 시점 주석 검사](https://arxiv.org/pdf/2010.01625) |
| **P13** | 코드 리뷰 · 공급망 (5) | [`EC-68` 현대 코드 리뷰](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf) · [`EC-69` 동료 리뷰 수렴](https://doi.org/10.1145/2491411.2491444) · [`EC-70` SWR-Bench](https://arxiv.org/pdf/2509.01494) · [`EC-71` 공급망 공격 분류](https://arxiv.org/pdf/2204.04008) · [`EC-72` 재현 가능 빌드](https://arxiv.org/pdf/2104.06020) |

---

## 4. 문서 지도

| 구분 | 파일 | 핵심 내용 |
| :---: | :--- | :--- |
| **전략** | [05-READING_STRATEGY_AND_NOTES_GUIDE.md](docs/05-READING_STRATEGY_AND_NOTES_GUIDE.md) | 직관 반증 훈련 45분 읽기 루프 · 4개 층위 연결 · 해설 활용 조건 · GoodNotes 운영 |
| **서재** | [journal/INDEX.md](journal/INDEX.md) · [reference-notes/](journal/reference-notes/README.md) | GoodNotes `PDF` 템플릿 3종 · 5블록 템플릿 · 발췌독 참고 노트 9편·BibTeX |
| **01** | [01-ESSENTIAL_CANON_TOP_TIER.md](docs/01-ESSENTIAL_CANON_TOP_TIER.md) | 13대 기둥 72편 상세 요약 · 187개 `origin/main` 코드 대조 · 전체 48개 저장소 매핑 |
| **02** | [02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md](docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) | 19대 개발 방법론 · 실무 하네스 · 11개 글로벌 기업 프로덕션 사례 |
| **03** | [03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md](docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) | 20개 핵심 저장소 42건 적대적 감사 원장 · 전체 48개 저장소 정화 색인 |
| **04** | [04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md](docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) | 건전 수식 5종(직관 해설 포함) · 반증 가능 가설 `H1~H4` · 미해결 연구 과제 6선 |
| **06** | [06-AI_NATIVE_SOFTWARE_ENGINEERING_EVIDENCE.md](docs/06-AI_NATIVE_SOFTWARE_ENGINEERING_EVIDENCE.md) | 1972 고전 원전~2026 Anthropic·글로벌 기업 11곳 이해·검증 중심 개발 근거 원장 63건 |
| **07** | [07-RESEARCH_DOMAINS_AND_SUBJECT_MAP.md](docs/07-RESEARCH_DOMAINS_AND_SUBJECT_MAP.md) | 신뢰 가능한 AI 시스템 엔지니어링 지적 계보 · 4대 핵심 연구 영토 · 커리어 포지셔닝 지도 |
| **08** | [08-CURATED_KNOWLEDGE_FOR_AI_EVIDENCE.md](docs/08-CURATED_KNOWLEDGE_FOR_AI_EVIDENCE.md) | 정제된 교안·지식 자산을 인공지능에 투입할 때의 실패·성공 양측 논문 및 빅테크 사례 근거 |
| **정본** | [essential-canon.json](catalog/essential-canon.json) · [ipad-full-catalog.json](catalog/ipad-full-catalog.json) · [external-doi-ledger.json](catalog/external-doi-ledger.json) · [adversarial-audit-ledger.json](catalog/adversarial-audit-ledger.json) | 72편·254편·외부 81건 서지·워크북·코드 대조 단일 정본 `JSON` 및 감사 원장 데이터 |

---

## 5. 적용 경계 및 라이선스

- **저장소 숫자 기준**: `coralstay` GitHub 계정 전체 **52개 저장소**(공개 48개 · 비공개 4개 `central-docs`·`infra-cost-radar`·`learning-hub`·`upkeep`). `01`·`03` 문서의 `48`개 상세 감사는 감사 기준 시점 스냅샷이며, 코드 링크는 공개 저장소 `origin/main`만 대상으로 하고 비공개 저장소는 외부 링크에서 제외한다.
- **저작권 및 `PDF` 경계**: 외부 논문 원문 `PDF`는 포함하지 않으며(`.gitignore` 전역 `*.pdf` 차단), 자작 GoodNotes 필기 템플릿(`journal/templates/goodnotes-*.pdf`)만 `AGPL-3.0-only`로 포함한다.
- **무결성 검증 · 라이선스**: `docsync check . --strict` · `source-header lint --strict .` · `AGPL-3.0-only`([LICENSE](LICENSE)).
