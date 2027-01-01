# 직관 반증 훈련 — 논문 읽기 기록 서재 (`journal/`)

GoodNotes 손글씨 필기와 5블록 반전·감상 노트를 축적하는 공간이다.

전체 전략과 운영 원칙은 [05-READING_STRATEGY_AND_NOTES_GUIDE.md](../docs/05-READING_STRATEGY_AND_NOTES_GUIDE.md)를 따르며, 72편 원문 링크 지도는 [README.md](../README.md)와 [01-ESSENTIAL_CANON_TOP_TIER.md](../docs/01-ESSENTIAL_CANON_TOP_TIER.md)에 있다.

## 1. 템플릿 바로 열기

| 용도 | 파일 | 설명 |
| :--- | :--- | :--- |
| **GoodNotes 단편 노트 (A4 세로)** | [`templates/goodnotes-single-note-a4.pdf`](templates/goodnotes-single-note-a4.pdf) | 단일 논문 1편용 5블록·하단 코넬 키워드 3개 손글씨 시트 (5mm 도트 그리드 · 벡터 `PDF`) |
| **GoodNotes 대립쌍 시트 (A4 가로)** | [`templates/goodnotes-clash-pair-a4-landscape.pdf`](templates/goodnotes-clash-pair-a4-landscape.pdf) | 상충하는 2편(`논문 A` vs `논문 B`) 나란히 비교 · 교차 원리 스케치 시트 |
| **GoodNotes 누적 읽기 트래커 (A4 세로)** | [`templates/goodnotes-reading-tracker-a4.pdf`](templates/goodnotes-reading-tracker-a4.pdf) | 대립쌍 9선 체크리스트 및 회차별 누적 읽기 로그 시트 (벡터 `PDF`) |
| **마크다운 아카이브 템플릿** | [`_TEMPLATE.md`](_TEMPLATE.md) | GoodNotes 필기 핵심을 텍스트로 옮겨 `journal/YYYY-MM-DD-<slug>.md`로 축적할 때 사용 |
| **비공개 로컬 보관 경로** | `journal/private/` *(Git 제외)* | 미완성 메모·GoodNotes 원시 내보내기 `PDF`를 로컬에만 보관하는 `.gitignore` 경로 |

## 2. 우선 대립쌍 진행 체크리스트

- [ ] **쌍 1 (산문 지침 대 구조 그래프)**: [`EC-15` AGENTS.md](https://arxiv.org/pdf/2602.11988) + [`EC-23` TDAD 영향 그래프](https://arxiv.org/pdf/2603.17973) — `H1`

- [ ] **쌍 2 (문맥 초기화 대 프리픽스 캐시)**: [`EC-38` 다중 턴 붕괴](https://arxiv.org/pdf/2505.06120) 대 [`EC-40` 프리픽스 캐시](https://arxiv.org/pdf/2601.06007) — `H2`

- [ ] **쌍 3 (추론 위축 제약 대 공간 압축 제약)**: [`EC-34` 자유 추론 손실](https://aclanthology.org/2024.emnlp-industry.91.pdf) 대 [`EC-36` 적정 도구 수](https://arxiv.org/pdf/2605.24660) — `H3`

- [ ] **쌍 4 (40년 전 고전 대 2025 실증)**: [`EC-47` Bainbridge 자동화 역설](https://doi.org/10.1016/0005-1098%2883%2990046-8) + [`EC-48` Naur 프로그램 이론](https://doi.org/10.1016/0165-6074%2885%2990032-8) 대 [`EC-43` METR 숙련자 실험](https://arxiv.org/pdf/2507.09089) + [`EC-18` Meta ACH 변이 오라클](https://arxiv.org/pdf/2501.12862) — `H4`

- [ ] **쌍 5 (고전 워밍업 · 충돌 전용 대 불변 원장)**: [`EC-13` 충돌 전용 소프트웨어](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) + [`EC-61` 불변성 원전](https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf) — 탐구

## 3. 누적 읽기 노트 목록

| 날짜 | 파일 | 대상 문헌 | 깊이 | 관련 축 | 인지 갱신 · 한 줄 반전 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| *(대기)* | *(첫 회차 기록 예정)* | — | — | — | GoodNotes 첫 대립쌍 필기 후 등록 |

## 4. 참고 · 발췌독 요약 노트 (`reference-notes/`, `central-docs` 통합 이전)

`coralstay/central-docs/references/papers/`에서 통합 이전한 프롬프트·컨텍스트 계층 참고 요약 9편과 BibTeX 서지 정본이다. GoodNotes 1인칭 완독 기록(위 3절)과 구분해 관리한다.

- **목차 및 서지 정본**: [`reference-notes/README.md`](reference-notes/README.md) · [`reference-notes/BIBLIOGRAPHY.bib`](reference-notes/BIBLIOGRAPHY.bib)
- **수록 파일 (9편)**: [`01` Chip Huyen](reference-notes/01-chip-huyen-2025-ai-engineering-ch5-ch6.md) · [`02` Instruction Hierarchy](reference-notes/02-wallace-2024-instruction-hierarchy.md) · [`03` Lost in the Middle](reference-notes/03-liu-2023-lost-in-the-middle.md) · [`04` MemGPT](reference-notes/04-packer-2023-memgpt.md) · [`05` Prompt Report](reference-notes/05-schulhoff-2024-the-prompt-report.md) · [`06` Promptware](reference-notes/06-chen-2025-promptware-engineering.md) · [`07` SWE Agent Trajectories](reference-notes/07-bouzenia-pradel-2025-swe-agent-trajectories.md) · [`08` Context Engineering Survey](reference-notes/08-mei-2025-context-engineering-survey.md) · [`09` Anthropic Context Engineering](reference-notes/09-anthropic-2025-effective-context-engineering.md)
