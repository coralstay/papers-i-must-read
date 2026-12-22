---
title: papers-i-must-read
description: 알아가는 즐거움 중심의 논문 읽기 전략, GoodNotes 5블록 필기 템플릿, 그리고 coralstay 전체 49개 저장소(공개 47 · 비공개 2)와 연결된 13대 기둥 72편 원문 링크 아카이브
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-21'
---

# papers-i-must-read

- **소개**: `coralstay` 계정 전체 **49개 저장소**(공개 47[비포크 44 · 포크 3] · 비공개 2)의 공학 질문을 **알아가는 즐거움** 중심으로 탐구하는 72편 논문 아카이브.
- **실측 · 특징**: **13대 기둥 72편**(동료 심사 56 · 프리프린트 16 · 공개 `PDF` 직통 56 · 공식 `DOI` 16), 72편 전수 `origin/main` 코드 대조(187개 링크), 자작 GoodNotes 벡터 `PDF` 템플릿 2종.
- **핵심 정본 · 읽기 순서**: [대립쌍 5선 · 72편 바로가기](#3-빠른-시작) · [알아가는 즐거움 읽기 전략 (05)](docs/05-READING_STRATEGY_AND_NOTES_GUIDE.md) · [GoodNotes 기록 서재 (journal/)](journal/INDEX.md)
- **체계 · 문서 지도**: [72편 상세 · 코드 대조 (01)](docs/01-ESSENTIAL_CANON_TOP_TIER.md) · [방법론 · 기업 사례 (02)](docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) · [이론 · 가설 (04)](docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) · [전체 문서 (docs/)](docs/)
- **감사 · 출처**: [적대적 감사 원장 (03)](docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) · [72편 정본 JSON](catalog/essential-canon.json) · [감사 원장 JSON](catalog/adversarial-audit-ledger.json)

---

## 1. 핵심 구조

### 나는 이렇게 공부한다 — 알아가는 즐거움 중심 읽기 (1회차 40~45분)

요약 표 채우기 대신 **예측 오차(직관이 깨지는 순간) · 개념 통합(40년 전 고전과 오늘 코드의 합류) · 30분 반증 실험**에 집중한다([상세 가이드](docs/05-READING_STRATEGY_AND_NOTES_GUIDE.md)).

1. **읽기 전 직관 걸기 (3분 · GoodNotes 단독)**: 논문 `PDF`를 열기 전 `01` 칸에 내 예상과 이유를 1~2줄 먼저 적는다.
2. **화면 분할 3구간 축약 읽기 (30분 · 완독 의무 없음)**: 아이패드 화면 분할(`Split View`)로 왼쪽에 상충하는 대립쌍 `PDF`, 오른쪽에 GoodNotes 시트를 두고 **초록·결론 5분 -> 핵심 그림·표 15분 -> 내 예측이 틀린 원인 절 10분**만 집중해 읽는다.
3. **1인칭 손글씨 감상 · 마무리 (5~10분)**: 요약 대신 "어디서 착각했는지, 내 예전 코드 어디서 겪은 일인지"를 손글씨와 작은 곡선으로 남기고, 저장소 연결(`04`)·30분 반증 질문(`05`)·하단 인지 갱신 체크박스로 마친다.
4. **이중 필기 없이 `journal/` 축적**: GoodNotes 내용을 다시 타이핑하지 않는다. 필기 1쪽을 내보내 에이전트 전사로 `journal/` 초안을 만들거나, 평소에는 [journal/INDEX.md](journal/INDEX.md)에 한 줄 반전만 남기고 큰 발견(3~4편 중 1편)만 개별 파일로 승격한다.

- **운영 원칙**: 호기심 탐구 `70%` · 단일 연구 질문 원고 선별 `30%`. 2회 연속 인지 갱신(예측 수정 · 원리 합류 · 실험 의욕)이 없으면 즉시 다른 대립쌍으로 전환한다.
- **필기 · 기록 템플릿**: [**GoodNotes 단편 노트 PDF (A4 세로)**](journal/templates/goodnotes-single-note-a4.pdf) · [**GoodNotes 대립쌍 시트 PDF (A4 가로)**](journal/templates/goodnotes-clash-pair-a4-landscape.pdf) · [마크다운 5블록 템플릿](journal/_TEMPLATE.md) · [기록 서재](journal/INDEX.md)

---

## 2. 저장소 구조

```text
papers-i-must-read/
├── README.md                              # 읽기 전략 · GoodNotes 템플릿 · 72편 링크 지도
├── journal/                               # GoodNotes PDF 템플릿 2종 · 5블록 기록 서재 (private/ 제외)
├── docs/                                  # 01(72편·코드) · 02(방법론) · 03(감사) · 04(이론) · 05(읽기 전략)
├── catalog/                               # essential-canon.json (72편 · 전체 49개 저장소) · 감사 원장 JSON
└── scripts/build_goodnotes_templates.py   # GoodNotes 벡터 PDF 재생성기
```

---

## 3. 빠른 시작

### 바로 꺼내 읽는 대립쌍 5선

| 대립쌍 | 묶어 읽는 2편 (원문 · 공개 `PDF` 바로가기) | 확인하는 반전 | 축 |
| :--- | :--- | :--- | :---: |
| **쌍 1. 지침 대 그래프** | [`EC-15` AGENTS.md](https://arxiv.org/pdf/2602.11988) + [`EC-23` TDAD](https://arxiv.org/pdf/2603.17973) | 산문 지침 비용 `+20%+`·프롬프트 TDD 회귀 악화 vs 영향 그래프 `-70%` | `H1` |
| **쌍 2. 초기화 대 캐시** | [`EC-38` Multi-Turn](https://arxiv.org/pdf/2505.06120) 대 [`EC-40` Cache](https://arxiv.org/pdf/2601.06007) | 다중 턴 `-39%` 붕괴 vs 프리픽스 캐시 `41~80%` 절감 | `H2` |
| **쌍 3. 형식 위축 대 도구 압축** | [`EC-34` Speak Freely](https://aclanthology.org/2024.emnlp-industry.91.pdf) 대 [`EC-36` How Many Tools](https://arxiv.org/pdf/2605.24660) | 추론 중 `JSON` 강제 하락 vs `~7`개 적응형 도구 선별 상승 | `H3` |
| **쌍 4. 40년 고전 대 2025 실증** | [`EC-47`](https://doi.org/10.1016/0005-1098%2883%2990046-8)·[`EC-48`](https://doi.org/10.1016/0165-6074%2885%2990032-8) 대 [`EC-43` METR](https://arxiv.org/pdf/2507.09089)·[`EC-18` ACH](https://arxiv.org/pdf/2501.12862) | 1983~85 자동화 역설·이론 단절 vs 2025 숙련자 `+19%` 지연·변이 `73%` | `H4` |
| **고전 쌍. 충돌 전용 대 불변 원장** | [`EC-13` Crash-Only](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) + [`EC-61` Immutability](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf) | 6~7쪽 원전 2편으로 강제 재기동과 불변 원장의 공통 원리 통합 | 탐구 |

### 전체 72편 원문 바로가기 (`PDF` 직통 56 · `DOI` 16)

번호를 누르면 논문 원문(`PDF` 우선)으로 바로 이동한다. 상세 요약과 전체 49개 저장소 매핑·`origin/main` 코드 대조 링크는 [01 문서](docs/01-ESSENTIAL_CANON_TOP_TIER.md)에 있다.

| 기둥 | 주제 (편수) | 논문 원문 바로가기 |
| :---: | :--- | :--- |
| **P1** | 다중 에이전트 한계 (6) | [`EC-01` Scaling](https://arxiv.org/pdf/2512.08296) · [`EC-02` MAST](https://arxiv.org/pdf/2503.13657) · [`EC-03` Debate/Vote](https://arxiv.org/pdf/2508.17536) · [`EC-04` CAID](https://arxiv.org/pdf/2603.21489) · [`EC-05` Ladha](https://doi.org/10.2307/2111584) · [`EC-06` USL](https://doi.org/10.1007/978-3-540-31010-5) |
| **P2** | 에이전트 OS · 격리 (7) | [`EC-07` AIOS](https://arxiv.org/pdf/2403.16971) · [`EC-08` Agentix](https://arxiv.org/pdf/2502.13965) · [`EC-09` MemGPT](https://arxiv.org/pdf/2310.08560) · [`EC-10` CaMeL](https://arxiv.org/pdf/2503.18813) · [`EC-11` Sandlock](https://arxiv.org/pdf/2605.26298) · [`EC-12` Confinement](https://doi.org/10.1145/362375.362389) · [`EC-13` Crash-Only](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) |
| **P3** | 결정론 제어 · 오라클 (8) | [`EC-14` AgentSpec](https://arxiv.org/pdf/2503.18666) · [`EC-15` AGENTS.md](https://arxiv.org/pdf/2602.11988) · [`EC-16` Denylist](https://arxiv.org/pdf/2606.15549) · [`EC-17` Self-Correct](https://arxiv.org/pdf/2310.01798) · [`EC-18` Meta ACH](https://arxiv.org/pdf/2501.12862) · [`EC-19` UTBoost](https://arxiv.org/pdf/2506.09289) · [`EC-20` Obfuscation](https://arxiv.org/pdf/2503.11926) · [`EC-21` Oracle Survey](https://ieeexplore.ieee.org/ielx7/32/7106034/06963470.pdf) |
| **P4** | SE 방법론 실증 (5) | [`EC-22` Process Models](https://arxiv.org/pdf/2509.13942) · [`EC-23` TDAD](https://arxiv.org/pdf/2603.17973) · [`EC-24` Contracts](https://arxiv.org/pdf/2510.12702) · [`EC-25` Req2Test](https://arxiv.org/pdf/2610.36584) · [`EC-26` Google Repair](https://arxiv.org/pdf/2501.07531) |
| **P5** | 팩토리 · 지식 코드화 (4) | [`EC-27` Software Factory](https://doi.org/10.1109/MS.1989.10017) · [`EC-28` Voyager](https://arxiv.org/pdf/2305.16291) · [`EC-29` CodeRAG](https://aclanthology.org/2025.findings-naacl.176.pdf) · [`EC-30` S-Code](https://arxiv.org/pdf/2612.07455) |
| **P6** | CLI · 도구 스케일링 (7) | [`EC-31` SyPet](https://doi.org/10.1145/3009837.3009851) · [`EC-32` SWE-agent](https://arxiv.org/pdf/2405.15793) · [`EC-33` CodeAct](https://arxiv.org/pdf/2402.01030) · [`EC-34` Speak Freely](https://aclanthology.org/2024.emnlp-industry.91.pdf) · [`EC-35` ToolScope](https://aclanthology.org/2026.acl-long.1573.pdf) · [`EC-36` How Many Tools](https://arxiv.org/pdf/2605.24660) · [`EC-37` MCP vs CLI](https://arxiv.org/pdf/2610.30157) |
| **P7** | 문맥 · 캐시 · 명세 (5) | [`EC-38` Multi-Turn](https://arxiv.org/pdf/2505.06120) · [`EC-39` NoLiMa](https://arxiv.org/pdf/2502.05167) · [`EC-40` Prefix Cache](https://arxiv.org/pdf/2601.06007) · [`EC-41` Semantic Collapse](https://arxiv.org/pdf/2607.01953) · [`EC-42` Zave & Jackson](https://doi.org/10.1145/237432.237434) |
| **P8** | 사각지대 · 자동화 역설 (6) | [`EC-43` METR RCT](https://arxiv.org/pdf/2507.09089) · [`EC-44` Agentic PRs](https://arxiv.org/pdf/2509.14745) · [`EC-45` AI Code Debt](https://arxiv.org/pdf/2603.28592) · [`EC-46` SWE Illusion](https://arxiv.org/pdf/2506.12286) · [`EC-47` Bainbridge](https://doi.org/10.1016/0005-1098%2883%2990046-8) · [`EC-48` Naur](https://doi.org/10.1016/0165-6074%2885%2990032-8) |
| **P9** | 리팩토링 · 형식 검증 (5) | [`EC-49` EM-Assist](https://arxiv.org/pdf/2405.20551) · [`EC-50` How We Refactor](https://doi.org/10.1109/TSE.2011.41) · [`EC-51` AWS Cedar](https://arxiv.org/pdf/2403.04651) · [`EC-52` AWS TLA+](https://cdn.amazon.science/67/f9/92733d574c11ba1a11bd08bfb8ae/how-amazon-web-services-uses-formal-methods.pdf) · [`EC-53` FoundationDB](https://www.foundationdb.org/files/fdb-paper.pdf) |
| **P10** | 커널 `eBPF` · 카나리 (5) | [`EC-54` Tail at Scale](https://doi.org/10.1145/2408776.2408794) · [`EC-55` XDP](https://raw.githubusercontent.com/tohojo/xdp-paper/master/xdp-the-express-data-path.pdf) · [`EC-56` DeepFlow](https://doi.org/10.1145/3603269.3604823) · [`EC-57` Gandalf](https://files.usenix.org/s3fs-public/cdn/nsdi20-paper-li.pdf) · [`EC-58` SRM](https://doi.org/10.1145/3292500.3330722) |
| **P11** | 영속성 · 불변 원장 (4) | [`EC-59` PostgreSQL SSI](https://doi.org/10.1145/1620585.1620587) · [`EC-60` ORM Bugs](https://hyperloop-rails.github.io/220-HowNotStructure.pdf) · [`EC-61` Immutability](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf) · [`EC-62` Schema Co-Evol](https://doi.org/10.1145/2491411.2491431) |
| **P12** | PDF 흐름 · 문서 동기화 (5) | [`EC-63` DocLayNet](https://arxiv.org/pdf/2206.01062) · [`EC-64` OmniDocBench](https://arxiv.org/pdf/2412.07626) · [`EC-65` Reading Order](https://aclanthology.org/2023.emnlp-main.846.pdf) · [`EC-66` Doc Issues](https://doi.org/10.1109/ICSE.2019.00122) · [`EC-67` JIT Comment](https://arxiv.org/pdf/2010.01625) |
| **P13** | 코드 리뷰 · 공급망 (5) | [`EC-68` Modern Review](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf) · [`EC-69` Peer Review](https://doi.org/10.1145/2491411.2491444) · [`EC-70` SWR-Bench](https://arxiv.org/pdf/2509.01494) · [`EC-71` Supply Chain](https://arxiv.org/pdf/2204.04008) · [`EC-72` Reproducible](https://arxiv.org/pdf/2104.06020) |

---

## 4. 문서 지도

| 구분 | 파일 | 핵심 내용 |
| :---: | :--- | :--- |
| **전략** | [05-READING_STRATEGY_AND_NOTES_GUIDE.md](docs/05-READING_STRATEGY_AND_NOTES_GUIDE.md) | 알아가는 즐거움 읽기 루프 · 대립쌍 5선 · GoodNotes 운영 가이드 |
| **서재** | [journal/INDEX.md](journal/INDEX.md) | GoodNotes `PDF` 템플릿 2종 · 5블록 마크다운 템플릿 · 누적 읽기 노트 |
| **01** | [01-ESSENTIAL_CANON_TOP_TIER.md](docs/01-ESSENTIAL_CANON_TOP_TIER.md) | 13대 기둥 72편 상세 요약 · 187개 `origin/main` 코드 대조 · 전체 49개 저장소 매핑 |
| **02** | [02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md](docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md) | 19대 개발 방법론 · 실무 하네스 · 11개 기업 사례 |
| **03** | [03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md](docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md) | 20개 핵심 저장소 42건 적대적 감사 원장 · 전체 49개 저장소 정화 색인 |
| **04** | [04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md](docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md) | 건전 수식 5종 · 반증 가능 가설 `H1~H4` · 미해결 연구 과제 6선 |
| **정본** | [essential-canon.json](catalog/essential-canon.json) · [adversarial-audit-ledger.json](catalog/adversarial-audit-ledger.json) · [docs/](docs/) | 72편 서지·코드 대조 단일 정본 `JSON` 및 감사 원장 데이터 |

---

## 5. 적용 경계 및 라이선스

- **저장소 숫자 기준**: `coralstay` GitHub 계정 전체 **49개 저장소**(공개 47개[비포크 44 + 포크 3 `Backlog.md`·`langgraph`·`llama_index`] + 비공개 2개 `infra-cost-radar`·`upkeep`). 코드 링크는 공개 `origin/main` 기준이며 비공개 2개는 링크에서 제외한다.
- **저작권 및 PDF 경계**: 외부 논문 원문 `PDF`는 포함하지 않으며(`.gitignore` 전역 `*.pdf` 차단), 자작 GoodNotes 필기 템플릿(`journal/templates/goodnotes-*.pdf`)만 `AGPL-3.0-only`로 포함한다.
- **무결성 검증 · 라이선스**: `docsync check . --strict` · `source-header lint --strict .` · `AGPL-3.0-only`([LICENSE](LICENSE)).
