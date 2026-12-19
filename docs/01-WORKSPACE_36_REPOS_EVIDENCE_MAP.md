---
title: 01-WORKSPACE_36_REPOS_EVIDENCE_MAP
description: ~/githubs 전체 로컬 저장소 36곳 + 외부 번들·형제 저장소의 실험 1·2 역할, 원시 데이터, 소프트웨어 공학 통제 장치, 실측 수치 및 한계 전수 지도
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 1. 워크스페이스 전체 36개 저장소 근거 데이터 · 원시 데이터 · 실험 기구 전수 지도

> [← 저장소 대문으로 돌아가기](../README.md) · [2. 저장소별 질문↔논문 출처 맥락](./02-REPO_QUESTIONS_TO_PAPERS_PROVENANCE.md) · [3. 3-깊이 필독 논문 카탈로그](./03-MUST_READ_PAPERS_3DEPTH_CATALOG.md)

`/Users/flynn_macpro/githubs` 아래 모든 로컬 Git 저장소 **36곳**(및 버전 고정 외부 오픈소스 번들 `46종`, 학습용 오픈소스 `2종`, 원격 형제 기록 저장소 `2곳`: `coralstay/central-docs`, `coralstay/github-gardenning`)을 **단 한 곳도 빠짐없이** 전수 조사해 실험 1·실험 2에서의 역할과 실증 근거 데이터를 통합 정리한 문서입니다. (`*.bak` 격리 파일과 비공개 보안 키 원문은 열람·수록에서 완전히 배제했습니다.)

## 1.1 전체 저장소 역할 분포 요약

| 구분 | 수량 | 포함 저장소 범위 |
| :--- | ---: | :--- |
| **로컬 전수 조사 저장소** | **36곳** | 기존 `repos.tsv` 등록 34곳 + 신규 로컬 저장소 2곳(`infra-cost-radar`, `pg-orm-boundary-lab`) |
| **원격 형제 공개 기록 저장소** | **2곳** | `coralstay/central-docs`(정화 프롬프트·서지 발행본), `coralstay/github-gardenning`(인과 분석·한계 정본) |
| **오프라인 핀 고정 외부 오픈소스 번들** | **46종** | `opensource/in-use/` (`dev-toolchain/.tool-versions` 기준 포크 0개 오프라인 번들) |
| **학습용 외부 오픈소스 저장소** | **2종** | `opensource/to-study/` (`build-your-own-x`, `Pro-Spring-7`) |

## 1.2 전체 36개 저장소 일람표

| # | 경로 (`~/githubs/...`) | 실험 매핑 | 실험 내 역할 | 핵심 실측·규모 요약 |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `.github-profile` | 실험 1·2 공통 | 기반 환경·거버넌스 (Foundation/Governance) + 근거 데이터 (Evidence Data) + 실험 기구 (Instrument) | 통합 검증 허브 무결성 검증 대상 원시 아티팩트: 57개 파일 SHA-256 검증(reports/raw/ 전체 61개 파일 중 summary.json 4개 제외), 단위 테스트 5개 메서드(3개 테스트 파일) |
| 2 | `bin` | 실험 1·2 공통 | 기반 환경·거버넌스 (Foundation/Governance) + 실험 기구 (Instrument) | 실제 저장소 내 POSIX 상대 심볼릭 링크: 총 57개(자체 제작 명령줄 도구 18종 + 외부 고정 @oss 오픈소스 39종, 깨진 링크 0개) |
| 3 | `dev-tools/dev-toolchain` | 실험 1·2 공통 | 기반 환경·거버넌스 (Foundation/Governance) + 실험 기구 (Instrument) + 근거 데이터 (Evidence Data) | .tool-versions: 전역 언어 런타임(asdf) 8종(nodejs·pnpm·java·gradle·python·uv·rust·golang) + 결합 오픈소스(# @oss) 46종 |
| 4 | `upkeep` | 실험 1·2 공통 | 기반 환경·거버넌스 (Foundation/Governance) + 근거 데이터 (Evidence Data) + 실험 기구 (Instrument) | 테스트 규모: Python 테스트 파일 15개 / 총 121개 테스트 함수(추상 구문 트리 변이 살상률 기준 >=85~95%, 셸 보안 게이트 변이 5/5 100% 사멸, 8-프로세스 동시 잠금 경합 검증) |
| 5 | `coralstay-software-factory` | 실험 1·2 공통 | 기반 환경·거버넌스 (Foundation/Governance), 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) | 명세 규모: 목표 7개(G-1~G-7), 불변 원칙 9개(P1~P9), 기능 요구사항 82개(ORC-001~031 31개, RAIL-001~025 25개, TRL-001~009 9개 중 2개 폐기·1개 소관 이... |
| 6 | `coralstay-software-factory/components/agent-orchestrator` | 실험 2 | 실험 기구 (Instrument), 근거 데이터 (Evidence Data) | 코드 및 테스트 규모: Java 25 주 소스 10개 파일(외부 런타임 의존성 0개), 테스트 24개 파일, @Test·@ParameterizedTest 183개(이 중 @Tag("pending") 미구현 스텁... |
| 7 | `coralstay-software-factory/components/claude-code-agile-hooks` | 실험 1·2 공통 | 실험 기구 (Instrument), 근거 데이터 (Evidence Data), 기반 환경·거버넌스 (Foundation/Governance) | 훅 및 스크립트 규모: 독립 Python 훅 모듈 39개(profiles.tsv 기준 safety 10개·backlog 15개·personal 14개; README 본문 일부는 이전 기준인 34개로 표기), C... |
| 8 | `coralstay-software-factory/components/coding-agent-git-commit-tool` | 실험 1·2 공통 | 실험 기구 (Instrument), 근거 데이터 (Evidence Data), 기반 환경·거버넌스 (Foundation/Governance) | 코드 및 테스트 규모: hooks/prepare-commit-msg 786줄, hooks/gitformat.conf 46줄, githooks/prepare-commit-msg 공용 디스패처 53줄, instal... |
| 9 | `dev-tools/engineering-standards` | 실험 1·2 공통 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 기반 환경·거버넌스 (Foundation/Governance) + 실험 기구 (Instrument) | 로컬 원서·공식 PDF 5종 총 1,037쪽 (swebok-v4.pdf 411쪽·5.7 MB, PMBOK-8th.pdf 335쪽·114 MB, istqb-ctfl-v4.pdf 78쪽·1.0 MB, istqb-c... |
| 10 | `dev-tools/requirements-engineering` | 실험 1·2 공통 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 실험 기구 (Instrument) | 운영 파이썬 코드 26개 파일(4,706줄, 6계층 Ports & Adapters 패키지 reqlint/ + 호환 파사드 req-lint.py 145줄, 버전 0.2.0, 외부 의존성 0건) 및 테스트 9개 파... |
| 11 | `dev-tools/engineering-baselines` | 실험 1·2 공통 | 실험 기구 (Instrument) + 근거 데이터 (Evidence Data) + 원시 데이터 (Raw Data) + 기반 환경·거버넌스 (Foundation/Governance) + 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) | 운영 파이썬 코드 42개 파일(12,497줄) 및 테스트 17개 파일(8,770줄, 테스트 메서드 200건), 무의존성 실행 도구 5종(cli-audit, cli-catalog, cli-matrix, mut-a... |
| 12 | `dev-tools/source-header` | 실험 1·2 공통 | 실험 기구 (Instrument) + 기반 환경·거버넌스 (Foundation/Governance) + 근거 데이터 (Evidence Data) | 운영 파이썬 코드 22개 파일(6,166줄: 5계층 Clean Architecture 패키지 source_header_core/ + 758줄 Strangler Facade source-header.py, 기존 ... |
| 13 | `cli-showcase` | 실험 2 | 실험 기구 (Instrument) + 근거 데이터 (Evidence Data) + 검증 대상 워크로드 (Target Workload) | 카탈로그 등록 도구 총 77종 (docs/data.json 기준, catalog_version 1.1.0): 자체 제작(self) 18종 · 외부 고정(oss) 39종 · 운영체제 기본(builtin) 20종 ... |
| 14 | `session-checkpoints` | 실험 1·2 공통 | 실험 기구 (Instrument) + 기반 환경·거버넌스 (Foundation/Governance) | 버전 및 스키마: ck 3.0.0, CURRENT.json schema_version 1, Python 3.9+ 표준 라이브러리 단독 (외부 의존성 0개) |
| 15 | `enclave-ssh-queue` | 실험 1·2 공통 | 기반 환경·거버넌스 (Foundation/Governance) + 실험 기구 (Instrument) | 릴리스 버전: main 기준 v0.5.2 (태그 v0.2.0~v0.5.2), 현재 체크아웃 브랜치 feat/approval-slice-and-diff-viewer는 main 대비 7커밋 선행(ApprovalSl... |
| 16 | `homebrew-tap` | 결과물·검증 대상 | 기반 환경·거버넌스 (Foundation/Governance) | 수록 패키지: Homebrew Cask 1종 (enclave-ssh-queue), 고정 버전 0.5.2, 고정 SHA-256 체크섬 446ce660279dbb836ea2e5b3cf9eda6ee44c6333c09... |
| 17 | `freeride` | 실험 1·2 공통 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 근거 데이터 (Evidence Data) + 원시 데이터 (Raw Data) + 기반 환경·거버넌스 (Foundation/Governance) | 워크스페이스 토폴로지(layout.yaml): 총 19개 컴포넌트(doctree 컨트롤러 1 + dev-toolchain 심볼릭 링크 1 + handcrafted 트랙 17개: 독립 Git 저장소 8곳 + 내장... |
| 18 | `freeride/doctree` | 실험 1·2 공통 | 실험 기구 (Instrument) + 근거 데이터 (Evidence Data) + 원시 데이터 (Raw Data) + 기반 환경·거버넌스 (Foundation/Governance) | 코드베이스 1:1 대칭 규모: 7개 도메인 패키지, 소스 모듈 51개(초기화 파일 제외) ⟷ 테스트 파일 51개(def test_ 484건; README 기준 349개 테스트·6,352 구문·1,896 분기 커... |
| 19 | `dev-tools/omnivim` | 실험 1·2 공통 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 실험 기구 (Instrument) + 검증 대상 워크로드 (Target Workload) | 실습 코퍼스 규모: 22개 챕터 · 144개 자가완비형 4-파일 실습 모듈(《Practical Vim 2판》 123팁 + 모던 플러그인 11개 + 크로스 통합 개발 환경 실무 시나리오 10개), Neovim 0... |
| 20 | `freeride/coding-style-refactoring-principles` | 결과물·검증 대상 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 원시 데이터 (Raw Data) + 검증 대상 워크로드 (Target Workload) | 원문 서지 및 오픈소스 바인딩 규모: contents/ 원서 PDF 35권, .opensource/BOOK_OSS_MAP.json 및 MANIFEST.json 기반 버전 고정 오픈소스 7종(junit5 r5.1... |
| 21 | `freeride/handcrafted-python` | 실험 1·2 공통 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 실험 기구 (Instrument) + 원시 데이터 (Raw Data) + 근거 데이터 (Evidence Data) + 검증 대상 워크로드 (Target Workload) | 저장소 규모: git 추적 파일 411개(커밋 22개), scripts/handcrafted/ 코어 패키지 97개 파일, scripts/tests/ 12개 모듈에 pytest 테스트 251개 수집 |
| 22 | `freeride/handcrafted-cpp` | 결과물·검증 대상 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data) | 커밋 HEAD(7de7362) 규모: git 추적 파일 57개(커밋 14개), 17개 트랙·318개 챕터·2,535개 실습 항목 설계, EXTERNAL_LIBRARIES.md 3,686개 심볼 색인, 오프라인 ... |
| 23 | `freeride/handcrafted-java` | 결과물·검증 대상 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data) | 커밋 HEAD(6221853) 규모: git 추적 파일 104개(커밋 6개), 자바 언어 명세(JLS) 25 19개 챕터, src/main 39개 파일(Demo 19 + package-info 19 + Main... |
| 24 | `freeride/databases` | 결과물·검증 대상 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data) | 커밋 HEAD(158ce6e) 규모: git 추적 파일 324개(커밋 13개), 18권 도서 레지스트리·7대 데이터베이스 관리 시스템 지원, 공개 추적 실습 15개 트랙 54개 항목(main.sql/main.j... |
| 25 | `freeride/cloud-devops` | 결과물·검증 대상 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload) | contents/ 원본 코퍼스: 도서 PDF 10권 + 공식 웹 문서 수집본 2건 = 총 12건, 총 디스크 용량 1.1 GB (Docker - docs.docker.com.md 15.77 MB / 372,23... |
| 26 | `freeride/software-architecture` | 결과물·검증 대상 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload) | contents/ 원본 도서 코퍼스: PDF 도서 10권, 총 디스크 용량 2.0 GB(최소 System-Design-Interview 53 MB ~ 최대 The-Art-Of-Scalability 558 MB) |
| 27 | `freeride/networking` | 결과물·검증 대상 | 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload) | contents/ 원본 도서 코퍼스: 대용량 PDF 도서 4권, 총 디스크 용량 2.8 GB(데이터통신과-네트워킹 1.2 GB, 디지털-멀티미디어 636 MB, 통신이론 576 MB, HTTP-완벽-가이드 45... |
| 28 | `settlebook` | 결과물·검증 대상 | 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data) | 백엔드 검증 (docs/reports/VERIFICATION_REPORT.md, 2026-12-15): 11/11 도구 통과 — JUnit 89/89 통과 (20개 스위트, 111.18초), ArchUnit 1... |
| 29 | `media-orchestrator` | 결과물·검증 대상 | 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data) | 기계 생성 검증 리포트 (docs/reports/VERIFICATION_REPORT.md, 2026-12-15): 12/12 도구 전량 통과 — pytest L1~L4 93/93 통과(14.535초), cove... |
| 30 | `toy-project/react-next-spring-postgresql-terraform-aws` | 결과물·검증 대상 | 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data) | 백로그 진행 현황 (backlog/tasks/ 77건): 완료(Done) 45건, 진행 중(In Progress) 2건(TASK-74 등), 예정(To Do) 30건 — 의사결정 기록(decision-1~11)... |
| 31 | `dev-tools/central-docs-collector` | 실험 1·2 공통 | 실험 기구 (Instrument) + 기반 환경·거버넌스 (Foundation/Governance) + 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) | 코드베이스 모듈화 규모: 6,528줄 모놀리스를 Python 3.9+ 표준 라이브러리 전용 5계층 단방향 비순환 그래프(DAG) 패키지(collector/ 44개 모듈 + 449줄 L5 파사드 central-d... |
| 32 | `dev-tools/ebpf-wire-to-code-tracer` | 실험 1·2 공통 | 실험 기구 (Instrument) + 근거 데이터 (Evidence Data) + 원시 데이터 (Raw Data) + 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) | 커널 계측 구성: 54개 Extended Berkeley Packet Filter (확장 버클리 패킷 필터) 프로그램(6개 마이크로 모듈: 정적 부착 48개 + 동적 4개 + 폴백 스킵 2개), 24개 맵(기본... |
| 33 | `troubleshooting` | 실험 1·2 공통 | 근거 데이터 (Evidence Data) + 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) | 등록 사고 분석 문서 1건(troubleshooting-1.md, 2026-11-06) + 실행 가능 재현 코드 2개(troubleshooting-1/secretive_repro.py, troubleshooti... |
| 34 | `canary-rollout-lab` | 실험 1·2 공통 | 실험 기구 (Instrument) + 기반 환경·거버넌스 (Foundation/Governance) + 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) | 14대 실전 배포·장애 시나리오 정본(S01~S14) 및 1:1 결정적 시뮬레이션·계약 테스트 21개 메서드(S01~S04 4개, S05~S09 4개, S10~S14 5개, Pre-push/에이전트 가드 3개,... |
| 35 | `infra-cost-radar` | 결과물·검증 대상 | 실험 기구 (Instrument) + 검증 대상 워크로드 (Target Workload) | 자동 탐색 대상 플랫폼 카탈로그 16종(PlatformCatalog.all: AWS, GCP, Kubernetes, Cloudflare, Vercel, Fly.io, Supabase, Railway, Rende... |
| 36 | `pg-orm-boundary-lab` | 결과물·검증 대상 | 검증 대상 워크로드 (Target Workload) + 실험 기구 (Instrument) + 근거 데이터 (Evidence Data) | 설계·포렌식 감사 규모: 24개 전문 에이전트 4라운드 적대적 재검증으로 6개 직교 축(EXP-01~EXP-06) 정의(ADR-0001), 9개 독립 에이전트 포렌식 감사로 목적 타당 6/6·가설 부분 존재 3... |

## 1.3 클러스터별 36개 저장소 상세 근거 카드

### Cluster 1 - Platform and Governance

#### `.github-profile` (실험 1·2 공통 · 기반 환경·거버넌스 (Foundation/Governance) + 근거 데이터 (Evidence Data) + 실험 기구 (Instrument))

- **역할 및 목적**: GitHub 프로필 대문(github.com/coralstay)이자 로컬 루트 ~/githubs/README.md 심볼릭 링크 원본 저장소로, 토이 프로젝트 결과물과 인공지능 기반 개발 실험 1·2의 공통 핵심 질문·평가 루브릭·전체 저장소 카탈로그를 제시하며, 각 저장소의 기계 생성 원시 검증·운영 리포트를 한곳에 수집해 SHA-256 해시 대조로 수동 변조를 차단하는 통합 검증 허브다.
- **적용된 소프트웨어 공학 통제 장치**:
  - scripts/build_verification_hub.py --check: reports/hub-summary.json의 57개 원시 아티팩트 SHA-256 무결성 검증 및 reports/VERIFICATION_HUB.md의 1:1 렌더링 바이트 일치 검증으로 수동 변조 즉시 탐지(exit 1)
  - scripts/create_verified_pr_commit.py: GitHub GraphQL createCommitOnBranch 변이로 임시 스테이징 참조(_staging/...)에 서버 측 서명 검증(Verified) 커밋을 생성하고 대상 브랜치를 원자적 갱신 후 임시 참조 삭제; 허용 경로 접두사(--allowed-prefix) 강제, 경로 순회(..)·심볼릭 링크·저장소 외부 경로 차단, git status --porcelain=v1 -z -uall 안전 수집
  - scripts/check_branch_protection.py: gh api 기반 coralstay/coralstay:main 브랜치 보호 드리프트 점검(required_status_checks.strict, 필수 상태 검사 Verify Hub Integrity & Unit Tests, enforce_admins, required_signatures, required_linear_history, 강제 푸시·삭제 차단)
  - .github/workflows/ci.yml 및 weekly-hub.yml: 모든 외부 GitHub Actions의 40자리 불변 커밋 SHA 고정, actionlint v1.7.12 SHA-256 검증 실행, 전체 Git 이력 gitleaks 스캔, 매주 월요일 01:00 UTC(10:00 KST) 단기 1시간 최소 권한 GitHub App 설치 토큰으로 자동 동기화 풀 리퀘스트(Pull Request) 생성
  - scripts/test_verification_hub.py·test_create_verified_pr_commit.py·test_check_branch_protection.py: 표준 라이브러리 unittest 기반 원시·마크다운 변조 탐지, 워크플로 40자 SHA 고정 계약 검증, 모의 HTTP/GraphQL 서버 기반 경로 주입 차단 검증
- **보유 원시 데이터 및 근거 산출물**:
  - reports/hub-summary.json(스키마 버전 1, 생성 시각 2026-12-17T05:29:20Z) 및 reports/VERIFICATION_HUB.md
  - reports/raw/ 하위 총 61개 원시 리포트 파일(57개 SHA-256 검증 대상 + 4개 summary.json): settlebook(JUnit XML 20스위트·JaCoCo XML·PIT mutations.xml·Vitest JSON·gitleaks JSON/SARIF·Trivy JSON·Helm lint JSON·Terraform validate JSON·비용 가드 JSON·actionlint JSON·source-header JSON·ops 4종 JSON), media-orchestrator(pytest JUnit XML·coverage.py JSON·추상 구문 트리 변이 JSON·Ruff JSON·gitleaks JSON·Trivy JSON·kubeconform JSON·Terraform test JSONL·비용 가드 JSON·actionlint JSON·source-header JSON·Vitest JSON·ops 4종 JSON), enclave-ssh-queue(cli-audit·gitleaks·source-header JSON), ebpf-wire-to-code-tracer(bpf_sla_benchmark_report.json), ecosystem(workspace-metrics.json)
  - docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md(전체 파이프라인 동작 흐름도, 1~4계층 저장소 카탈로그, 대형 언어 모델 배치·통신 프로토콜 미결 분기점) 및 docs/EXPERIMENT_2_CLI_CONTROL_PLANE.md(3-평면 제어 평면 설계, 57턴 파일럿 실측 요약)
  - badges/*.svg(자체 정적 벡터 그래픽 배지 8종)
- **핵심 기계 실측 및 정량 지표**:
  - 통합 검증 허브 무결성 검증 대상 원시 아티팩트: 57개 파일 SHA-256 검증(reports/raw/ 전체 61개 파일 중 summary.json 4개 제외), 단위 테스트 5개 메서드(3개 테스트 파일)
  - settlebook 허브 실측(11/11 PASS): 백엔드 JUnit 89/89(20 스위트, 111.18초), ArchUnit 16/16, JaCoCo 줄 86.06%(2,526/2,935)·분기 68.29%(534/782), PIT 변이 91.14%(288/316 사멸, 미커버 0), 프론트엔드 Vitest 72/72(36 스위트), gitleaks 0건, Trivy 309건 통과(CRITICAL/HIGH 0/0), Helm 3/3, PostgreSQL 24만 행 조회 34.182ms→0.230ms(148.6배, 블록 99.67% 절감), 운영 점검 4/4 PASS(TLSv1.3 잔여 44일, 최대 지연 146.5ms, 월 정가 $148.9 / 실부담 $0.0)
  - media-orchestrator 허브 실측(12/12 PASS): 파이썬 pytest 93/93(14.535초), coverage.py 줄 88.55%(4,881/5,512)·분기 72.85%(1,017/1,396)·종합 85.38%, 추상 구문 트리(Abstract Syntax Tree) 변이 86.07%(105/122 사멸, 코어 3종), Ruff 0건, gitleaks 0건, Trivy 210건 통과(CRITICAL/HIGH 0/0), kubeconform 유효 10건(전체 11, 건너뜀 1), terraform test 4/4, Vitest 11/11(6 스위트), 운영 점검 4/4 PASS(TLSv1.3 잔여 69일, 최대 지연 8,709.3ms, 월 $1.2975, 1만 건당 $2.265, $10 예산 내 최대 43,267건)
  - enclave-ssh-queue 허브 실측: cli-audit PASS(5/5), gitleaks 0건, source-header exit 0; ebpf-wire-to-code-tracer 원시 벤치마크 리포트 119,931 bytes(v2.0.3 릴리스)
  - 생태계 공통 집계(reports/raw/ecosystem/workspace-metrics.json): 등록 훅 스크립트 39종, 누적 프롬프트 5,184건, 근거 자료(settlebook 공식문서·표준 64건 / 오픈소스 38종, media-orchestrator 도서 44권 / 공식문서 35건 / 오픈소스 34종)
  - 실험 1·2 프로필 요약 지표: 실험 1 프롬프트 5,000+건·인과 분석 9편·보유 서재 재검증 234권(111,056쪽, 판권지 광학 문자 인식 206권); 실험 2 표준 명령줄 도구 77종(자체 18종·외부 고정 39종·운영체제 기본 20종), CLI-01~CLI-09 블랙박스 계약 162/162 PASS, 비트마스크 동적 계획법 1,581 유효 경로(경량 1,182·고비용 399), 57턴 파일럿(1,901회 호출: self=397·oss=318·builtin=1,183·unregistered=219, 카탈로그 준수율 89.7%, 파이프 합성률 8.5%, 실패율 21.2%)
- **관측된 한계 및 미결 연구 질문**:
  - 실험 1·2 모두 진행 중이며 절반은 관측 진행 중, 나머지 절반은 실험 기구 제작 단계이며, 토이 프로젝트 media-orchestrator도 진행중 상태임
  - 공통 선행 과제: central-docs와 각 저장소에 형식이 제각각 쌓인 마크다운 문서의 종류와 포맷 기준을 먼저 정하고 정리 중임
  - docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md에 명시된 5대 아키텍처 미결 질문: 대형 언어 모델(Large Language Model) 배치 경계 3건(LLM_Q1 인제스천 결정론적 파서 vs 2단 비전 언어 모델, LLM_Q2 태스크 분해·정적 게이트 vs 격리 대형 언어 모델 심판, LLM_Q3 커널 관측 임계치 판정기 vs 근본 원인 분석 진단 에이전트) 및 통신 프로토콜 선택 2건(PROTO_CLI 명령줄 도구 간 파일 레코드 vs 표준입출력 JSONL vs Unix 소켓/JSON-RPC/gRPC, PROTO_WEB 커널 데몬·오케스트레이터↔웹 대시보드 정적 스냅샷 vs REST+SSE vs WebSocket vs gRPC-Web)
  - 허브 주간 자동 동기화는 공개 서비스 저장소 2종(media-orchestrator·settlebook)만 최신 갱신하고 로컬 전용 시스템 지표(enclave-ssh-queue·ebpf-wire-to-code-tracer·ecosystem)는 기존 SHA-256 보존본을 유지함; create_verified_pr_commit.py는 GraphQL 페이로드 크기 한도로 대용량 바이너리 커밋에 부적합; check_branch_protection.py는 읽기 전용 감시만 수행; PR_APP_* 미설정 시 기본 GITHUB_TOKEN 생성 풀 리퀘스트(Pull Request)는 필수 지속적 통합(Continuous Integration)을 자동 기동하지 못함
  - 문서 내 수치 드리프트 관측: docs/EXPERIMENT_1_ARCHIVE_AND_CATALOG.md의 위계 트리는 30개 저장소와 bin 51/56/57종이 혼재 표기되고 scripts/test_verification_hub.py 헤더 주석은 56개 원시 아티팩트로 적혀 있으나, 실제 README.md와 build_verification_hub.py --check 기준은 57개 원시 아티팩트·34개 저장소임

#### `bin` (실험 1·2 공통 · 기반 환경·거버넌스 (Foundation/Governance) + 실험 기구 (Instrument))

- **역할 및 목적**: ~/githubs 워크스페이스 전역에서 저장소 종류와 무관하게 가로질러 쓰는 자체 제작 명령줄 도구(18종)와 버전 고정 외부 오픈소스 도구(39종)를 POSIX 상대 심볼릭 링크(120000 Git 트리 항목) 57개로 단일 디렉터리에 집약해 PATH 오염과 시스템 전역 바이너리 충돌·버전 드리프트를 차단하는 횡단 통합 명령줄 허브 저장소다.
- **적용된 소프트웨어 공학 통제 장치**:
  - POSIX 상대 심볼릭 링크(120000 Git 트리 항목) 단일 허브화 및 dev-toolchain/workspace/links.tsv의 R1·R2 불변식 강제(~/.local/bin/<명령>은 오직 ~/githubs/bin/<같은 이름>만 가리키며 두 이름 집합이 완전히 일치)
  - dev-toolchain/workspace/tools-ignore.tsv 기반 도메인 전용 앱 및 운영체제 기본 명령(/usr/bin/reset 등) 충돌 위험 진입점 명시적 제외 격리
  - 3계층 명령 분류(자체 제작 github-repo · 외부 번들 oss-bundle · 운영체제·셸 내장 os-builtin 비복제) 및 cli-catalog verify --strict 카탈로그 정합성 검증
  - cli-audit --catalog --jobs 4 --timeout 15 --help-contract --broken-pipe --strict 기반 CLI-01~CLI-09 블랙박스 계약 감사 대상 등록
  - dev-toolchain workspace tools audit 역방향 감사(미등록 명령줄 후보, 낡은 제외 항목, bin/README.md와 실제 심볼릭 링크 드리프트 검출) 및 문서 파일 0644 비실행 권한·.source-header.json 헤더 린트 적용
- **보유 원시 데이터 및 근거 산출물**:
  - 57개 POSIX 상대 심볼릭 링크 진입점: 자체 제작 18종(agent-orchestrator, agile-hooks-install, build-diagrams, central-docs, ck, cli-audit, cli-catalog, cli-matrix, dev-toolchain, dev-toolchain-uninstall, eng-standards, git-commit-tool, krayctl, req-lint, source-header, troubleshooting, upkeep, work-order) 및 외부 고정 @oss 39종(../opensource/in-use/<패키지>/current/...)
  - README.md(Why·How·Verify·Limit 설계 결정, 자체 제작·외부 고정·운영체제 기본 3계층 명령어 경계표) 및 .source-header.json
- **핵심 기계 실측 및 정량 지표**:
  - 실제 저장소 내 POSIX 상대 심볼릭 링크: 총 57개(자체 제작 명령줄 도구 18종 + 외부 고정 @oss 오픈소스 39종, 깨진 링크 0개)
  - bin/README.md 기재 수치: 총 56종(자체 제작 17종 + 외부 고정 39종; 최근 커밋 7d194c4에서 cli-matrix 심볼릭 링크 추가 후 README 동기화가 1커밋 뒤처져 있음)
  - 계약·경계 규모: CLI-01~CLI-09 9개 블랙박스 계약 규칙 감사 대상, 3계층 명령 분류(self·oss·builtin), 링크·카탈로그·README 드리프트 0건 기준
- **관측된 한계 및 미결 연구 질문**:
  - POSIX 상대 심볼릭 링크(120000 Git 트리 항목)만 Git으로 추적하므로 단독 클론만으로는 실행되지 않으며 상위 ~/githubs 배치(dev-toolchain workspace bootstrap 및 sync)가 필수 전제임
  - 도메인·프로젝트 종속 명령줄 도구(freeride 전용 doctree·hc, media-orchestrator 전용 doc-repro, omnivim 계열)는 의도적으로 제외해 각 저장소 내부 경로에서만 실행됨
  - 관측된 문서 드리프트 2건: (1) 커밋 7d194c4로 cli-matrix가 추가되어 실제 심볼릭 링크는 57개(자체 18종)이나 bin/README.md는 56개(자체 17종)로 남아 있음, (2) bin/README.md는 jq를 macOS 기본 /usr/bin/jq로 설명하지만 실제 bin/jq 심볼릭 링크는 ../opensource/in-use/jq/current/bin/jq를 가리킴

#### `dev-tools/dev-toolchain` (실험 1·2 공통 · 기반 환경·거버넌스 (Foundation/Governance) + 실험 기구 (Instrument) + 근거 데이터 (Evidence Data))

- **역할 및 목적**: macOS 언어 런타임(asdf 8종)과 오프라인 오픈소스 번들(# @oss 46종)을 단일 .tool-versions 파일로 고정하고, ~/githubs 전체 34개 저장소의 배치·에이전트별 담당(Steward)·심볼릭 링크·도구 공급자·역방향 명령줄 감사·다중 저장소 런타임 패치를 단일 정본(Single Source of Truth, workspace/*.tsv)으로 선언·검증하는 최상위 기반 플랫폼이자 거버넌스 매니저다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 에이전트 저장소 소유권 단일 정본 및 조회 게이트(decision-25): workspace/repos.tsv 담당 열 + dev-toolchain workspace owner <경로>(미등록 시 unknown·exit 1) + runtime patch --apply --actor 실행 시 타 담당 저장소는 자동 수정 대신 드래프트 핸드오프(draft_handoff.py)로 경계 강제
  - 심볼릭 링크 불변식 R1·R2·R3(tests/test_workspace.py) 및 역방향 명령줄 감사(dev-toolchain workspace tools audit, scripts/toolchain/audit/): pyproject.toml·저장소 실행 파일·@oss 바이너리를 전수 스캔해 미등록 후보·낡은 제외·bin/README.md 드리프트 검출
  - AE-01~AE-09 파이프 전용 5키 JSON 봉투(schema_version·tool·verdict·summary·items), NO_COLOR ANSI 제어문자 무출력, SIGPIPE POSIX 종료 코드 141 위생(tests/test_workspace_pipe_envelope.py)
  - 공급망 다운로드 무결성 고정(m-11): install.sh·uninstall.sh의 고정 커밋 SHA self-clone 및 Homebrew 설치 스크립트 고정 커밋(c8188c1d48d77234a458b944d1d1b750f015a1c4) + SHA-256 해시 대조 후 불일치 시 실행 거부
  - 설치 전 상태 스냅샷 기반 안전 제거(m-13, $HOME/.langtoolchain-prior-asdf-state): 알 수 없으면 지우지 않는 안전 기본값으로 기존 asdf 플러그인·바이너리·~/.asdf 보존, 전 단계 성공 시에만 스냅샷 삭제
  - 동시성·원자성 보호: 파일 잠금(flock·acquire_lock), fsync + 원자적 임시 파일 교체(atomic_io.py), 심볼릭 링크·권한 보존, 4-프로세스 병렬 패치 갱신 분실(Lost Update) 0건 및 8-프로세스 낡은 잠금 상호 배제 검증(CON-01~06)
  - 7종 고급 품질 검증 및 아키텍처 피트니스 함수(tests/test_advanced_quality.py 및 _advanced_quality_*_suite.py): 순수 표준 라이브러리 추상 구문 트리 변이 테스트(모듈별 살상률 >=85%, 바이트코드 지문 기반 등가 변이 제거), Hypothesis RuleBasedStateMachine 상태기계(SBT-01/02), 변성 관계(MT-01~08), 다중 셸·Python 3.9/3.14 차분 테스트, 2-way 쌍대조합(PW-01~03), 장애 주입, Tarjan 강한 연결 요소(Strongly Connected Components) 순환 임포트 0건 및 FF-01~07 피트니스 게이트
  - 다중 정적·실기기 게이트: ruff.toml(복잡도·인자·반환 상한), shellcheck -s sh, dash -n, scripts/lint/check-hardcoded-paths.sh, .github/workflows/e2e-verify.yml(실제 macos-15 arm64 + macos-15-intel 전 주기·무-Homebrew·무-git curl|sh·중간 종료 재개 실기기 검증) 및 sh/py 경계 정책(decision-26)
- **보유 원시 데이터 및 근거 산출물**:
  - 단일 정본 매니페스트 5종: .tool-versions(전역 런타임 8종 + # @oss 46종), workspace/repos.tsv(34개 저장소 경로·원격·담당 에이전트), workspace/links.tsv(120개 심볼릭 링크), workspace/tools.tsv(선행 도구 7 + 명령 57 = 64행), workspace/tools-ignore.tsv(19개 제외 사유)
  - 경험적·의사결정 기록(backlog/): 아키텍처 결정 기록 26건(backlog/decisions/decision-1~26 — 특히 decision-25 다중 에이전트 무단 규칙 개정·사람 재확정 이력, decision-26 셸 51개 파일 줄 수 조사), 서브에이전트 병렬 실행 회고(backlog/docs/doc-1: m-11~m-14 격리 git worktree 병렬 실행 미커밋 백로그 분기 사고 및 Homebrew SHA-256 재검증 기록), 태스크 258건, 마일스톤 24건, 드래프트 18건
  - 기술 감사 문서(docs/ 7편): architecture.md, download-integrity-techniques.md(10종 무결성 기법 비교), download-points-inventory.md, hardcoded-paths-patterns.md, posix-sh-vs-bash-research.md, sed-portability-audit.md, shell-style-guide.md(TASK-140.1 156건 오탐 사례 근거)
  - 테스트 스위트: spec/*_spec.sh 18개(241개 ShellSpec 예제) 및 tests/*.py 18개(260개 Python 테스트 함수 — 7종 고급 품질 검증·라운드 1~5 회귀·변이·상태기계·파이프 봉투 테스트)
- **핵심 기계 실측 및 정량 지표**:
  - .tool-versions: 전역 언어 런타임(asdf) 8종(nodejs·pnpm·java·gradle·python·uv·rust·golang) + 결합 오픈소스(# @oss) 46종
  - workspace/*.tsv 매니페스트 규모: 등록 저장소 34개(antigravity 33개·claude-other 1개), 심볼릭 링크 120개, 도구 공급자 64행(선행 도구 7종 + 명령 57종), 제외 사유 19행
  - 테스트 규모: ShellSpec 18개 명세 파일 / 241개 예제(README 구버전 표기 183개·decision-26 당시 228개에서 증가), Python 테스트 18개 파일 / 260개 테스트 함수(표준 라이브러리 속성 테스트 폴백 120회 시행)
  - 추상 구문 트리(Abstract Syntax Tree) 변이 살상률 기준 >=85% 강제(Round 4 독립 감사 적발 당시 runtime/cli.py 81.58%, runtime/formatters.py 80.49%, runtime/models.py 66.7%, workspace/models.py 66.67%, toolchain/core/__init__.py 50%, runtime/__init__.py 0%, audit/models.py 0% → 회귀 테스트로 봉인)
  - ruff.toml 정적 품질 한계치: Python 3.9 타겟, 최대 순환 복잡도 12(C901), 최대 매개변수 7, 최대 반환 6, 최대 줄 길이 120
  - 백로그·셸 코드 규모: 아키텍처 결정 기록(Architecture Decision Record) 26건, 태스크 258건, 마일스톤 24건, 드래프트 18건; decision-26 조사 시점 Claude 담당 셸 파일 51개 중 dev-toolchain 5,926줄(lib.sh 2,202줄·00_select.sh 911줄)
- **관측된 한계 및 미결 연구 질문**:
  - 플랫폼·범위 한계: macOS 전용(Linux·Windows 미지원), 언어 5개·동반 도구 3개 고정, MacPorts·mise 같은 경쟁 도구체인 자동 감지·경고 로직 없음
  - 에이전트 소유권 통제 한계(decision-25): workspace/repos.tsv 담당 규칙을 지키는 장치가 안내문뿐이며 훅으로 타 담당 저장소 편집을 물리 차단하지 않음(실제로 2026-12-08 에이전트가 카드 없이 decision-25를 약한 코드 소유권으로 수정해 사람이 같은 날 되돌려 재확정한 사건 기록)
  - 공급망 신뢰 경계(m-11·decision-1·decision-2·doc-1): GitHub 계정·저장소 탈취는 범위 밖; Homebrew bottle·asdf 플러그인(asdf 0.20.0 미지원으로 커밋 미고정)·런타임 다운로드는 상위 도구에 위임; Homebrew 스크립트 SHA-256 고정은 최초 사용 시 신뢰(Trust On First Use) 패턴이라 핀 시점 원본 자체의 악의성은 증명 불가
  - 동적 기본값·터미널·테스트 한계: 언어 공식 소스에서 가져온 동적 기본값이 asdf 미지원 최신 버전을 제안해 설치가 실패할 수 있음(decision-12); 화살표 키 텍스트 사용자 인터페이스는 표준 3바이트 ANSI 이스케이프 기준만 검증; 로컬 ShellSpec은 실제 Homebrew·asdf를 모킹하므로 실기기 검증은 .github/workflows/e2e-verify.yml에만 의존
  - 셸→파이썬 전환 미완료(decision-24·decision-26·DRAFT-19): 최초 진입점(install.sh·uninstall.sh) 외 scripts/install/*.sh·scripts/uninstall/*.sh·scripts/lib.sh·scripts/oss_sync.sh가 아직 파이썬으로 완전 이관되지 않아 셸과 파이썬 검증 체계가 병존함
  - 런타임 훅 마찰 및 워크트리 분기 사고 기록(CLAUDE.md·backlog/docs/doc-1): require_active_task.py가 파일 경로가 아닌 현재 작업 디렉터리 기준으로 판정해 ~/.claude/plans/ 편집까지 차단, pre_merge_check.py가 Bash 호출 문자열 전체에서 -s를 스캔해 backlog task edit -s Done 동시 실행을 오탐 차단; 백로그 생성 후 미커밋 상태에서 격리 git worktree 서브에이전트를 실행하면 새 카드가 보이지 않아 중복 생성·분기 사고 발생

#### `upkeep` (실험 1·2 공통 · 기반 환경·거버넌스 (Foundation/Governance) + 근거 데이터 (Evidence Data) + 실험 기구 (Instrument))

- **역할 및 목적**: ~/githubs 작업 환경의 비공개(Private 전용) 운영·보안 거버넌스 저장소로, Apple Secure Enclave(Touch ID) 기반 사람 키와 AI 에이전트 서명 키(ai-claude-code·ai-antigravity)의 암호학적 3신원 분리, 저장소 보관 이관·트랜잭션 재초기화, Antigravity 전역 규칙 배포·드리프트 점검, GitHub Actions 최소 권한 토큰·주간 자동화 런북, 그리고 실제 도구·훅 운용 마찰(friction) 기록과 장애 재현 증거를 통합 관리한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 암호학적 3신원·4키 SSH 서명 분리(scripts/identity/apply-identity.sh·migrate-ai-keys.sh·zshrc.snippet·TASK-3): 사람 인증·서명 키는 Apple Secure Enclave + Touch ID 강제, AI 서명 키(ai-claude-code·ai-antigravity)는 별도 Secure Enclave 키로 파일 유출 차단, allowed_signers 유효기간(valid-after·valid-before) 적용, humanSigners=["human"]으로 Plan-Approved 및 Manual-Verified 사람 승인 게이트에서 AI 서명 거부
  - 하드닝된 트랜잭션 저장소 재초기화(scripts/reinit.sh·reinit-preview.sh·repo_ops_helper.py): GIT_CONFIG_NOSYSTEM=1·core.fsmonitor=false·core.hooksPath=/dev/null·명시적 allowedSignersFile 강제로 로컬 스푸핑 차단, .git 임시 백업 이동 후 B2 정확 목록 비교·B3 정규 파일 민감 스캔·사람 서명(Ghuman) 커밋, 실패·시그널(SIGPIPE 포함) 시 .git 자동 롤백, 배타 잠금 및 link(2) 원자 백업
  - 상태기계 SSH 설정 패처(scripts/lib/ssh_config_patcher.py) 및 안전 규칙 설치기(scripts/install-antigravity-rules.sh): Host github.com을 Host * 앞쪽에 0600 권한으로 교체, Antigravity 규칙은 내용 불일치 시 덮어쓰지 않고 차이만 출력(--force 명시 시에만 교체)
  - 읽기 전용 통합 점검 명령줄 도구(upkeep.py, ~/githubs/bin/upkeep): status·runbooks·scripts·rules·verify 제공, RFC 8259 6키 JSON/NDJSON 파이프 봉투, SHA-256 접두사 기반 규칙 드리프트 탐지, .gitignore의 local/ 격리 검증(민감 내용 비출력), NO_COLOR 및 SIGINT 130·SIGPIPE 141 위생 준수
  - GitHub Actions 최소 권한 및 읽기 전용 리뷰 샌드박스(runbooks/ci-tokens-and-weekly-automation.md): default_workflow_permissions: read, COPILOT_GITHUB_TOKEN은 Account→Copilot Requests 1개 권한만 허용하고 @github/copilot을 --allow-tool=read --deny-tool=write/shell/url/memory/read(.env) 완전 읽기 전용 샌드박스로 실행, 배포(deploy.yml·cd-image-release.yml)는 사람 수동 workflow_dispatch 전용
  - 7종 고급 품질 검증 스위트(tests/): 6종 추상 구문 트리 1차 변이 테스트(test_mutation_quality.py, 살상률 >=85~95% + 셸 보안 변이 MT-01~05 100% 킬), 상태기계(ST-01~03 apply↔migrate 교차·reinit 롤백·archive-transfer 수렴), 변성 관계(MR-01~05) 및 차분 오라클(DT-01~03: sh/dash/bash·BSD vs GNU·실제 OpenSSH ssh -F -G), 2-way 쌍대조합(PW-01~03)·시그널 카오스(FI-01~03)·8-프로세스 동시 잠금/TOCTOU(CC-01~03), 아키텍처 피트니스(arch-fitness --strict + 자체 Tarjan 강한 연결 요소 순환 탐지 + 금지 단일문자 변수명 린트 + 10종 CLI 패리티)
- **보유 원시 데이터 및 근거 산출물**:
  - backlog/drafts/(활성 17장) 및 backlog/archive/drafts/draft-7(1장) — 총 18장의 실전 도구·훅 운용 마찰 및 규칙 누수(friction) 원시 기록(예: DRAFT-6 무서명 커밋, DRAFT-10 allowed_signers 스푸핑, DRAFT-15 의도된 마찰, DRAFT-17 Secretive 쇼트 리드, DRAFT-18 비공개 저장소 main 보호 부재 및 토큰·SSH 키 공유)
  - backlog/tasks/(운영 카드 11건: TASK-1~TASK-11 — 특히 TASK-3의 사람·Claude·Antigravity 3종 검증 커밋 및 AI Plan-Approved 승인 거부 실측 기록)
  - runbooks/secretive-short-read/: Secretive 4.0.0(커밋 54e0d00) 4바이트 쇼트 리드 실증 패키지(secretive_short_read_repro.py, C 비교 데모 framing_demo.c, NOTES.md, 업스트림 #577 코멘트 issue-577-comment.md, 대조 실험 0/5 vs 5/5)
  - runbooks/ci-tokens-and-weekly-automation.md(공개 3개 저장소 시크릿·최소 권한·확장형 트렁크 기반 개발 설정 및 2026-12-14 최초 전 구간 라이브 검증 증빙)
  - claude-config/CLAUDE.md-2026-11-21.md(전역 정적 프롬프트 삭제 직전 원형 바이트 보존본 — session_start 훅 주입 전환 증거), agents/antigravity-repo-ownership.md(Antigravity 전역 규칙 단일 정본), local/patterns.sh(비커밋 민감 패턴 격리 파일)
  - tests/ 15개 테스트 파일(121개 테스트 함수) 및 tests/helpers/ 4개 보조 모듈(mutation_engine.py, fakes.py, reinit_fixture.py, secretive_repro_oracle.py)
- **핵심 기계 실측 및 정량 지표**:
  - 테스트 규모: Python 테스트 파일 15개 / 총 121개 테스트 함수(추상 구문 트리 변이 살상률 기준 >=85~95%, 셸 보안 게이트 변이 5/5 100% 사멸, 8-프로세스 동시 잠금 경합 검증)
  - Secretive 4.0.0 4바이트 쇼트 리드 대조 실험(길이·본문 사이 50ms 지연 중계): Secretive 0/5 성공(전부 exit 128, communication with agent failed) vs OpenSSH ssh-agent 5/5 성공
  - 3신원·4키 SSH 서명 구성: GitHub 인증 키 1개(human auth, Secure Enclave), 커밋 서명 키 3개(human Touch ID + ai-claude-code + ai-antigravity), 키 교체 주기 사람 1년·AI 6개월, 토큰 만료 90일(COPILOT_GITHUB_TOKEN) / 1시간 단기 설치 토큰(개인 GitHub App)
  - 운영·마찰 기록 규모: 활성 friction 드래프트 17장 + 아카이브 1장(총 18장), 운영 태스크 카드 11건
  - 2026-12-14 전 구간 지속적 통합·전달(CI/CD) 라이브 검증 실측: media-orchestrator Infracost v2.24.0 $0.78/월 <= $10.00/월 · 주간 Copilot 리뷰 아티팩트 8,685B, settlebook Infracost v2.24.0 정가 $98.67/월 → 실부담 $0.00/월 <= $10.00/월 · 주간 Copilot 리뷰 아티팩트 9,497B, 공개 저장소 브랜치 보호 필수 검사 media-orchestrator 8종·settlebook 7종·coralstay 1종
  - 리팩터링 개선 실측(test_advanced_quality.py): 기존 단일 2,619줄 테스트 파일의 arch-fitness 위반 46건·25개 임포트를 주제별 7종 모듈로 분해해 위반 0건 달성
- **관측된 한계 및 미결 연구 질문**:
  - 비공개(Private 전용) 운영 제약: 키 지문·로컬 환경 정보가 포함되어 외부 공개가 불가하며, 외부 상태를 바꾸는 파괴적·인증 작업(저장소 이관·재초기화·push·Touch ID 서명·규칙 덮어쓰기)은 의도적으로 에이전트가 아닌 사람이 개별 스크립트를 직접 실행해야 함(DRAFT-15 의도된 마찰)
  - friction 드래프트에 기록된 미해결 보안·거버넌스 누수 3건: (1) Antigravity 데스크톱 앱 등 agy() 셸 래퍼 외부에서는 AI 서명 키가 강제되지 않아 무서명 커밋 발생(DRAFT-6), (2) ~/.ssh/allowed_signers·.claude-code-agile-hooks.json의 humanSigners·.git/config의 gpg.ssh.allowedSignersFile이 보호되지 않아 에이전트가 사람 서명 판정을 속일 수 있음(DRAFT-10), (3) GitHub Free 비공개 저장소는 main 보호 규칙셋이 지원되지 않고 에이전트가 사람과 동일한 gh 토큰 및 SSH 인증 키를 공유해 서버 측 쓰기 분리가 불가(DRAFT-18)
  - Secretive 4.0.0 업스트림 한계(DRAFT-17): 높은 CPU 부하·에이전트 포워딩·VPN 지연 시 4바이트 쇼트 리드로 실제 커밋 서명이 exit 128로 실패할 수 있으며, Secretive 정책상 AI 작성 코드 풀 리퀘스트를 받지 않아 업스트림 이슈 #577에 원인 분석 코멘트만 제출함
  - 자동화·테스트 한계: 1차 추상 구문 트리 6종 변이·격리 스텁 기반이라 실제 GitHub 원격·Secretive 소켓·Touch ID 동작은 사람 서명 Manual-Verified 수동 검증으로 보완; GitHub 정책상 60일 무커밋 시 정기 워크플로 자동 중단; migrate-ai-keys.sh는 옛 AI 파일 키를 자동 삭제하지 않음; ci-tokens-and-weekly-automation.md 본문에 통합 허브 원시 아티팩트 수가 56개로 표기되어 있으나 실제 허브는 57개 검증 중임

### Cluster 2 - Agent OS and Control Hooks

#### `coralstay-software-factory` (실험 1·2 공통 · 기반 환경·거버넌스 (Foundation/Governance), 지식 코드화 코퍼스 (Knowledge-as-Code Corpus))

- **역할 및 목적**: Claude Code 세션을 태스크 단위로 독립 프로세스로 생성하고 종료 시 프로세스와 자손까지 kill -9로 회수하는 소프트웨어 공장 'Sigkill Foundry'의 최상위 Specification-Driven Development (명세 주도 개발) 설계 및 거버넌스 저장소다. 처리량 극대화가 아니라 판정 역할(Reviewer·Verifier)이 구현 역할(Implementer)의 추론 문맥을 물려받지 않게 하는 '판단의 독립성'을 핵심 가설로 정의하고, 목표·원칙·요구사항·아키텍처 결정·반증 실험 프로토콜·하위 3개 컴포넌트 저장소로의 설계 문서 전파 규칙을 단일 정본으로 관리한다(실행 코드는 하위 컴포넌트 저장소에 두고, 이 저장소는 설계 문서와 다이어그램 빌드 도구만 보유한다).
- **적용된 소프트웨어 공학 통제 장치**:
  - Specification-Driven Development (명세 주도 개발) 5단 추적 사슬(목표 G-n → 요구사항 ID → 컴포넌트·인터페이스 → 수용 기준·백로그 카드 → 결과 판정) 및 규범 용어(MUST·SHOULD·MAY) 체계
  - 최상위→컴포넌트 설계 문서 전파 계약(design/00-문서-정보.md 장 대응표 파싱, 하위 저장소 Refs: 커밋 또는 최상위 브랜치 Propagation-None: <컴포넌트>: <사유> 트레일러 — RAIL-024, ADR-025)
  - 프로세스 경계 기반 문맥 격리(역할별 독립 claude -p 프로세스, --bare 금지, SIGTERM→유예→SIGKILL 자손 포함 멱등 회수 — P1~P3, ORC-001~004)
  - 코드 단위 고정 계층(태스크=파일, Acceptance Criteria (수용 기준)=함수, 커밋=함수, 배정=파일) 및 git worktree + 미병합 task/<ID> 브랜치(git cherry 기준) 착수 락(P7, ADR-014, decision-3)
  - 유한·결정적 판정기 분리(규칙 검증은 대상 프로젝트 테스트인 ArchUnit ArchitectureGateTest·JavaParser ComplianceGateTest에 위임하고 미들웨어는 종료 코드만 심사 — P5, ADR-016, ORC-018)
  - 두 키 SSH 서명 계획 승인 게이트(사람 키 서명 빈 커밋 Plan-Approved: <ID> + humanSigners 검증 + Subjective/Objective/Assessment/Plan 4절 예약 제목 구현 계획 — BL-015, BL-017, ADR-022)
  - Acceptance Criteria (수용 기준) 단위 Test-Driven Development (테스트 주도 개발), 테스트 파일 구역 구조(== AC/DoD == → == Coverage ==), 표식(<ID>#<n>·<ID>#B<k>·<ID>#D<n>), 100%(줄+분기) 커버리지 강제 계약(ADR-020, ADR-023, NFR-017)
  - 교체 가능한 정책 주입 인터페이스(AllocationPolicy, -Dpolicy.class 시스템 프로퍼티 → java.util.ServiceLoader 순서 선택, 미지정·실패 시 기본 폴백 금지 — ADR-003, ORC-009~010)
  - 의존성(--dep)과 파일 결합도를 결합한 Directed Acyclic Graph (단방향 비순환 그래프) 위상정렬 스케줄링, Semaphore 용량 제한(min(그래프 폭, 자원 실측)), 공유 버퍼, work-conserving 조건(ORC-006~008, NFR-001~003) 및 반증 가능한 중단 기준 3종
- **보유 원시 데이터 및 근거 산출물**:
  - design/ 5문서 체계: 00-문서-정보.md(장 대응표·추적 규칙), 1-제안서(4장), 2-요구사항-명세서(4장), 3-아키텍처-설계서(5장), 4-구현-계획서(3장), 5-구현-결과-보고서(4장, 작성 전 placeholder), 부록-참고-문헌.md, 부록-용어집.md
  - design/4-구현-계획서/02-수용-기준과-검증.md: 반증 기준 실험 프로토콜(비교군 Implementer 단독+자기검토 대 실험군 4역할의 수용 기준 재작업률·회귀 발생률 비교, Directed Acyclic Graph (단방향 비순환 그래프) 길이·폭 계측, 5종 실측 항목 정의)
  - backlog/decisions/decision-3 및 design/4-구현-계획서/02-수용-기준과-검증.md: 2026-10-03 및 2026-10-29 임시 저장소 실측 기록(backlog.md 1.51.0의 --plain/--json 출력 차이, isReady가 In Progress도 참으로 반환하는 현상, task 브랜치의 상태 전환이 main 화면 및 웹 화면에 표시되지 않는 현상, draft promote가 DRAFT-n 의존성을 갱신하지 않는 현상)
  - design/참고-노트/54-2512.08296.md: Kim et al. (arXiv:2512.08296 v3) 원문 대조 분석 및 종속변수(과제 성공률 대 판단 독립성) 경계 기록
  - design/diagrams/ 9종 다이어그램 원본(01-hierarchy.dot~09-orchestrator.dot, 07-task-sequence.mmd), 독립 SVG 산출물 및 design/build-diagrams.py(491줄)
  - backlog/tasks/ 21건, backlog/decisions/decision-1~3, backlog/drafts/draft-1~4, .claude-code-agile-hooks.json, .source-header.json
- **핵심 기계 실측 및 정량 지표**:
  - 명세 규모: 목표 7개(G-1~G-7), 불변 원칙 9개(P1~P9), 기능 요구사항 82개(ORC-001~031 31개, RAIL-001~025 25개, TRL-001~009 9개 중 2개 폐기·1개 소관 이전, BL-001~017 17개), 품질 요구사항 18개(NFR-001~018)로 총 요구사항 식별자 100개
  - 설계 거버넌스 산출물: Architecture Decision Record (아키텍처 결정 기록) 25건(ADR-001~025, ADR-011은 ADR-021로 대체 폐기), 미결 사항 20건(Q-1~Q-20), 리스크 11건(R-1~R-11), 참고 문헌 54편([1]~[54]) 및 원문 대조 읽기 노트 1편(54-2512.08296.md)
  - 저장소 규모: git 추적 파일 82개, 다이어그램 원본 및 생성 SVG 9종, backlog 태스크 21건·결정 3건·드래프트 4건, design/build-diagrams.py 491줄(표준입력 상한 2 MiB, 65,536바이트 청크, cli-audit --pipe-probe "--dry-run --json" --strict 6/6 통과)
  - 인용 외부 실측 수치(범위 한정 명시): Mount Sinai 임상 다중 에이전트 실험([21]) 단일 지속 에이전트 정확도 73.1%→16.6% 붕괴 대 오케스트레이션 다중 에이전트 90.6%→65.3%(p<0.01, 토큰 최대 65배 절감); 프롬프트 프리픽스 캐싱([18]·[40]) 비용 41~80% 절감·Time to First Token (최초 토큰 응답 시간) 13~31% 개선·캐시 읽기 비용 정상 대비 약 2.5~10%; Kim et al.([54]) 260개 구성·6개 벤치마크 상대 성능 +80.8%~-70.0%, 독립형 오류 증폭 17.2배 대 중앙형 4.4배, 역량 포화 임계 약 45%(회귀계수 β=-0.236, p=0.004), SWE-bench Verified 20문항 부분집합에서 단일(평균 0.522) 대비 다중 4종 모두 하락(Hybrid -2.1%, Centralized -3.1%, Decentralized -5.4%, Independent -14.9%); Cohesion-Aware Task Partitioning([10]) 2.10배 속도 향상
  - 자체 5-구현-결과-보고서 판정 기록: 0건(4개 장 모두 '작성 전' 자리표시 상태)
- **관측된 한계 및 미결 연구 질문**:
  - Q-1(최대 공백): Reviewer 통과·실패 기준과 Verifier의 Acceptance Criteria (수용 기준) 판정 채점 기준이 미정이어서 4역할 전체 완성 정의와 일정 추정이 불가함
  - Q-11·Q-12(미실측 경계선): 4역할 적용 태스크 경계선, 반증 기준의 통계적 유의 수준, 병렬화 철회 임계('폭이 거의 항상 1~2'), claude -p 프로세스 Resident Set Size (상주 메모리 크기) 최대치 및 응용 프로그래밍 인터페이스 분당 요청 한도가 미확정 상태임
  - 논증 사슬 끊김 위험(R-3·R-11): 조상 문서 프리픽스 캐시 적중률이 비용을 상쇄하지 못하거나(Q-2 비대칭 로딩 보류), 4역할 구조가 Implementer 단독 및 자기검토 대비 재작업률·회귀 발생률을 유의미하게 낮추지 못하면 핵심 원칙 P1·P2를 철회해야 함
  - 런타임·계측 미결: 헤드리스 세션 간 메시징 소켓 실동 여부(Q-9), 정상 종료 후 재부모화된 고아 자손 프로세스 회수(Q-17), 토큰 계량 컴포넌트 분리 이후 커밋 귀속 토큰 측정 방식(Q-18, ADR-021), runs.jsonl·Write-Ahead Log (선행 기록 로그) 스키마(Q-14), 보드 감시 방식(폴링 대 WatchService, Q-10), 파일 결합도 측정 도구(Q-15), 완료 기록 형식(Q-20) 미정
  - 도구·규약 한계: backlog.md 1.51.0은 task/<ID> 브랜치의 In Progress 상태를 main 화면에 표시하지 못함(decision-3); squash 병합 후 브랜치 미삭제 시 git cherry가 미병합 착수로 오인; ADR-024(Post/Redirect/Get 예외 처리) 강제 방법 미정; design/5-구현-결과-보고서 미작성; draft-3·draft-4에 design/build-diagrams.py 멱등성·XML 이스케이프·4개 저장소 중복 통합 과제 잔존

#### `coralstay-software-factory/components/agent-orchestrator` (실험 2 · 실험 기구 (Instrument), 근거 데이터 (Evidence Data))

- **역할 및 목적**: coralstay-software-factory 설계 중 Java Virtual Machine (자바 가상 머신) 오케스트레이터 계층을 Java 25 표준 라이브러리만으로 구현한 워킹스켈레톤이다. 명령줄 인터페이스(agent-orchestrator run <taskId> 및 파이프 계획용 plan --json --from-stdin)로 태스크 실행 가능 여부를 판정하고, 전용 git worktree와 task/<ID> 브랜치를 만든 뒤 헤드리스 claude -p 프로세스 1개를 비용 상한·push 금지·타임아웃 제약 아래 실행·회수하고, 에이전트 종료 코드가 아닌 워크트리 브랜치의 카드 상태·수용 기준·커밋 수로 성공 여부를 결정적으로 판정한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 실행 가능 사전 게이트(RunCommand.notRunnableReason 및 BacklogClient.isRunnable): HEAD=main ∧ 상태 To Do ∧ 직접 의존 태스크 전부 Done ∧ 로컬·원격(refs/heads, refs/remotes) 미병합 task/<ID> 브랜치 없음(git cherry main <ref> 기준) 확인, 미충족 시 워크트리·프로세스 미생성 및 종료 코드 3 반환
  - 물리 작업 공간 격리(WorktreeManager): 태스크 ID 정규식 검증([A-Za-z0-9][A-Za-z0-9_-]*)으로 경로 조작 차단, 저장소 외부 <repo>-wt/<ID> 워크트리 및 task/<ID> 브랜치 생성, --force 없는 안전한 회수로 실패 시 부분 작업 보존
  - 공정 세마포어 및 멱등 회수(SessionRegistry): fair=true Semaphore로 동시 실행 수 제한, ConcurrentHashMap.putIfAbsent로 동일 태스크 중복 실행 차단, AtomicReference.compareAndSet로 단일 attach 보장, ConcurrentHashMap.remove(key, value) 성공 시에만 허가 반납해 멱등성 확보 및 try/finally retire 강제
  - 헤드리스 프로세스 제약 및 자손 포함 강제 회수(AgentSpawner): --bare·--dangerously-skip-permissions 절대 금지(훅·커밋 트레일러 유지), argv 직접 전달, --permission-mode auto, --permission-prompts none, --output-format json, --max-budget-usd(환경변수 검증, 오타 시 실패), --disallowedTools Bash(git push:*) 항상 주입, stdin 즉시 닫기, 가상 스레드 기반 stdout/stderr 병렬 드레인 및 타임아웃 시 자손 선스냅샷→SIGTERM→500ms 유예→SIGKILL 종료
  - 증거 기반 브랜치 상태 판정(RunCommand.verdict): 에이전트 종료 코드만으로 성공을 인정하지 않고 워크트리의 카드 상태가 Done ∧ 모든 Acceptance Criteria (수용 기준) 체크 ∧ git rev-list --count main..task/<ID> 커밋 수 ≥ 수용 기준 개수일 때만 성공(exit 0) 판정, To Do 유지 시 '착수 안 됨' 구분, main 카드 불변 유지
  - 자체 품질 게이트(build.gradle.kts · .claude-code-agile-hooks.json): JUnit 5 @Tag("pending") 분리, JaCoCo 0.8.16 LINE/BRANCH 커버리지 1.0(100%) 빌드 검증, 매 실행 리포트 강제 재생성(outputs.upToDateWhen { false }), testFirst 및 humanSigners 도그푸딩, AE-01·AE-09 표준 5키 JSON 봉투 및 엄격 UTF-8·NUL·2 MiB 입력 검증·POSIX 141 SIGPIPE 처리
- **보유 원시 데이터 및 근거 산출물**:
  - backlog/docs/doc-1 - 팩토리-문서-검증-로그.md: 최상위 설계 문서의 가설·불일치 13건(D1~D13)을 구현과 2026-10-03 스파이크 실측(peak 메모리, 실행 시간, 비용, 헤드리스 토큰, 커밋 트레일러 누락률 26%)으로 검증·반영한 추적표
  - backlog/tasks/ao-33 - 최소-run-에이전트-1개를-실제로-띄워-카드-1장을-처리한다.md: 2026-11-17 실제 Claude Code 헤드리스 실행(SB-1) 종단 간 실측 로그(소요 시간, 턴 수, 비용, 세션 ID, 브랜치 커밋 로그, 판정 결과)
  - src/test/resources/agent/claude-headless-result.json: 실제 claude -p --output-format json 헤드리스 출력 스냅샷(usage·cache_read_input_tokens·modelUsage·total_cost_usd 포함) 및 src/test/resources/{backlog,card}/*.txt backlog 1.51.0 --plain 출력 픽스처 5종
  - scripts/make-sandbox.sh: 실제 헤드리스 에이전트 실험용 원격 없는 일회용 샌드박스 저장소(SB-1, SOAP 계획·AC·DoD 포함) 생성 스크립트
  - backlog/decisions/decision-1~14, backlog/drafts/draft-1~12(특히 DRAFT-12 Phase 1A 감사 적대적 엣지케이스 10건 및 PITest·jqwik·ArchUnit 도입 계획), design/부록-참고-문헌.md(15편 문헌 매핑)
- **핵심 기계 실측 및 정량 지표**:
  - 코드 및 테스트 규모: Java 25 주 소스 10개 파일(외부 런타임 의존성 0개), 테스트 24개 파일, @Test·@ParameterizedTest 183개(이 중 @Tag("pending") 미구현 스텁 테스트 18개), AO-33 완료 시점 활성 테스트 161개 전부 통과 및 JaCoCo 0.8.16 기준 측정 대상 클래스 줄(LINE)·분기(BRANCH) 커버리지 100%(1.0) 강제(미구현 pendingStubClasses 7개 클래스 제외)
  - 2026-11-17 실제 Claude Code 헤드리스 종단 간 실행 실측(AO-33, 샌드박스 카드 SB-1, 수용 기준 1개): 소요 시간 22.0초(내부 duration_ms 18,573밀리초), 4턴, 총 비용 0.1696038달러(약 0.17달러), 종료 코드 0, 판정 성공(커밋 2개 / 수용 기준 1개), 워크트리 자동 제거 및 브랜치 task/SB-1 유지
  - 2026-10-03 스파이크 실측(backlog/docs/doc-1 D5·D9·D13): 사소한 태스크 1개 기준 claude 프로세스 Resident Set Size (상주 메모리 크기) 최대치 240~290MB, 실행 시간 17~19초, 비용 0.12~0.13달러; 헤드리스 세션 토큰 in=59,858 / out=465(트랜스크립트 합산과 일치); 커밋 트레일러 합계는 마지막 커밋 뒤 턴을 누락해 세션 총 입력 토큰 대비 약 26% 누락 발생 확인
  - 테스트 픽스처 실측(src/test/resources/agent/claude-headless-result.json): 4턴, duration_ms 15,413밀리초(duration_api_ms 10,641밀리초), input_tokens 8 + cache_creation_input_tokens 12,831 + cache_read_input_tokens 68,104 / output_tokens 782(thinking_tokens 97), total_cost_usd 0.1319408달러
  - 운영 기본 제한값: SessionRegistry 기본 동시 실행 용량 1, 기본 비용 상한 1.00달러(ORCHESTRATOR_MAX_BUDGET_USD), 기본 대기 타임아웃 30분(ORCHESTRATOR_TIMEOUT_MINUTES), SIGTERM→SIGKILL 유예 500밀리초, 출력 드레인 유예 2초, 파이프 표준입력 상한 2 MiB, cli-audit --pipe-probe "plan --json AO-1" --strict 6/6 통과; 백로그 태스크 36건·결정 14건·드래프트 12건·문서 2건
- **관측된 한계 및 미결 연구 질문**:
  - 스켈레톤 미구현 영역: Implementer 1개 단발 실행만 동작하며 Reviewer·Verifier·Logger 4역할 실행, Board Watcher 감시 루프, runs.jsonl 기록, CommitLedger 트레일러 판독, Token Budget 검증·기록(TaskCardSource·BacklogCardSource), AgentRunner.ClaudeCodeRunner 헤드리스 JSON 파싱, AllocationPolicy(ModelPolicy 대체 예정)가 pending 스텁(7개 클래스) 또는 후속 과제로 남아 있음
  - 동시성 및 보안 감사 미해결 과제(DRAFT-12): capacity=1에서 동일 taskId 중복 admit 시 자가 영구 데드락(EC-AO1), attach와 retire 간 Time of Check to Time of Use (검사 시점과 사용 시점 간 경쟁 조건) 고아 프로세스(EC-AO2), BacklogClient 가상 스레드 pool.close() 무한 대기 및 무제한 readAllBytes() 메모리 고갈 위험(EC-AO3), taskId CLI 옵션 인젝션(-- 미사용, EC-AO4), 서브밀리초 Duration 절삭(EC-AO5), 벽시계 Instant.now() 의존(EC-AO6), Description 본문 내 Status: Done 오파싱(EC-AO9)
  - 프로세스 회수 및 판정 한계: 루트 프로세스가 먼저 정상 종료한 뒤 init으로 재부모화된 백그라운드 자손 프로세스는 ProcessHandle.descendants()로 찾지 못함(최상위 Q-17); 에이전트 종료 코드가 0이 아니더라도 워크트리 브랜치 상태가 조건을 충족하면 성공으로 판정하며, 미추적 파일 잔류로 워크트리 제거 실패 시 경고 후 성공 처리 중(AO-33 Notes)
  - 외부 도구 결합 및 설계 불일치: BacklogClient가 backlog.md 1.51.0의 --plain 텍스트 출력 형식에 의존; 오케스트레이터 범위는 Claude Code 전용으로 좁혀 최상위 ORC-023(다중 프로바이더)과 차이 존재(decision-7); SessionRegistry는 단일 Java Virtual Machine (자바 가상 머신) 인메모리 상태로 다중 프로세스 간 공유 불가; 동시 실행 상한은 실측 전까지 1 고정; design/3-05·4-03·5-구현-결과-보고서는 작성 전 상태

#### `coralstay-software-factory/components/claude-code-agile-hooks` (실험 1·2 공통 · 실험 기구 (Instrument), 근거 데이터 (Evidence Data), 기반 환경·거버넌스 (Foundation/Governance))

- **역할 및 목적**: Claude Code의 11개 생애주기 이벤트(SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PostToolUseFailure, Stop, SessionEnd, ConfigChange, PreCompact, PermissionRequest, InstructionsLoaded)에 39개 독립 Python 훅을 걸어 Backlog.md 애자일 워크플로·품질·보안 규율을 물리적으로(exit 2) 강제하고 세션 실행 지표를 관측·기록하는 규율 계층(구 claude-rails)이다. CLAUDE.md에 적는 비결정적 약속이 프롬프트 인젝션과 문맥 압축으로 깨지는 문제를 해결하기 위해 검증 가능한 규칙은 결정적 코드로 옮기고, 사람의 판단 지점(백로그 승인, 계획 승인 서명, 푸시 전 코드 리뷰)만 사람에게 남긴다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 암호학적 사람 키 지문 기반 계획 승인 게이트(require_implementation_plan.py · scripts/setup_signing.py): Subjective/Objective/Assessment/Plan 4절 예약 제목·AC·DoD 검사 + HEAD 도달 Plan-Approved: <ID> 커밋의 유효 서명(%G?=G) 및 훅 보호 디렉터리에 고정된 human-signers SHA256 공개키 지문(%GK) 일치 검증, git -c gpg.ssh.allowedSignersFile 및 검증 프로그램(ssh-keygen·gpg·gpgsm) 강제 고정으로 설정 변조 무력화(fail-closed)
  - Backlog.md 카드 생애주기 물리 게이트: require_draft_first(직접 태스크 생성 차단), require_active_task(task view 읽기·In Progress·task/<ID> 브랜치 없는 편집 차단), backlog_commit_scope(단계별 단일 커밋·복수 드래프트 혼입 차단), require_stage_committed(미커밋 backlog 변경 시 다음 단계 차단), block_stop_if_dirty(미커밋 시 턴 종료 차단, background_tasks 실행 중 예외), pre_commit_check(브랜치·testCommand), pre_push_check(Done+final summary 필수)
  - Directed Acyclic Graph (단방향 비순환 그래프) 위상정렬 작업 순서 강제(scripts/work_order.py · require_work_order.py): Kahn 알고리즘으로 병렬·순차 단계표 생성, 순환 의존 시 거부, SHA-256 입력 해시 검증으로 낡은 work-order.md 차단
  - Acceptance Criteria (수용 기준) 단위 테스트 주도 개발·구조·100% 커버리지 게이트: require_test_first(<ID>#<n>·<ID>#B<k>·<ID>#D<n> 표식 강제), require_test_layout(요약→== AC/DoD ==→== Coverage == 구역 순서 강제), pre_push_coverage_check 및 require_coverage_on_done(5개 언어 매니페스트 감지 시 coverageCommand 필수·실행 이후 갱신된 신선 리포트 mtime 확인·line+branch 100%)
  - 보안·무결성·공급망 방어 훅: instructions_audit(제로폭·유니코드 태그 TrapDoor 시그니처·양방향 제어·시크릿 유출·curl|sh·훅 변조 탐지 시 세션 락 파일 생성 후 전 도구 차단), protect_secrets(비밀 파일 및 delegation-sink 차단), protect_tests(테스트 파일 삭제·이동·skip/xfail 가짜 그린 차단), config_guard 및 config_watch(자기 설정·훅 변조 및 아웃오브밴드 변경 감시), block_dangerous_commands(재귀·강제 플래그 클러스터 정규식), pre_git_safety_check(main 직접 푸시·파괴적 gh 명령 차단), reserved_tag_guard(하네스 예약 태그 위조 차단), case_insensitive_guard, permission_auto_allow(읽기 전용 명령만 허용)
  - 완전 독립 모듈 불변식 및 추상 구문 트리 사후 검증(dedup_drift_guard.py · decision-2·3): 훅 간 내부 import 0건 유지로 장애 전파 차단, 대신 복붙된 39개 공통 함수를 정규화 Abstract Syntax Tree (추상 구문 트리) 비교해 어긋나면 커밋 물리 차단(exit 2)
  - 정적 대상 저장소 해석(TASK-75, fail-closed) 및 설계 문서 전파 게이트(require_design_propagation.py): cd·pushd·git -C·BACKLOG_CWD 정적 추적(변수·동적 경로는 차단), 최상위 design/00-문서-정보.md 장 대응표 동적 파싱으로 하위 컴포넌트 Refs: 커밋 또는 Propagation-None: 트레일러 강제; SessionStart 워크플로 안내문(workflow_guide.md) 자동 주입 및 doctor.py 읽기 전용 자가진단, merge_settings.py 원자적 추가 전용 병합
- **보유 원시 데이터 및 근거 산출물**:
  - settings.hooks.json(11개 이벤트 58건 등록 명세) 및 profiles.tsv(safety 10·backlog 15·personal 14 누적 설치 프로필 표)
  - backlog/docs/doc-1(2026-09-19 훅 안전장치 감사·독립 재감사·회귀 추적 회고), doc-2(상세 레퍼런스 및 2026-10-04 if 필터 실측), doc-3(훅 시스템 구조적 문제 5가지, 사건 A 3회 연속 Stop 차단 재현, background_tasks 실측 및 context_flags 스키마), doc-4(ExitPlanMode 23개 세션 28승인/67거부 교차검증 실측 및 pipeline_trace 설계)
  - backlog/drafts/draft-15: 2026-12-11 로컬 ~/.claude/hooks-logs/ 전수 집계 실측치(nerf-receipts.jsonl 32,128건 E_tool=2.28%, pipeline/*.json 25세션 V_plan=35.0%·P_draft=72.2%) 및 hook-blocks.jsonl(B_hook) 설계 초안
  - 관측·원격측정 훅 산출 스키마(코드 정의): nerf_receipts.py(nerf-receipts.jsonl 모델별 실패율·토큰), session_logger.py(세션별 JSONL), dead_rules_audit.py(dead-rules-audit.jsonl 규칙 준수 스코어카드), pipeline_trace.py(pipeline/<session_id>.json), context_flags.py(flags/<session_id>.json), context_hogs.py, dead_end_registry.py, bounty_board.py, standup_autopilot.py, recap_archive.py, pre_compact_backup.py, coverage-log.jsonl
  - 계약·회귀 테스트 스위트 55개 파일(1,290개 테스트): 특히 test_hook_registration_contract.py(Claude Code if 필터 시뮬레이터), test_hook_runtime_contract.py(임시 HOME 격리 subprocess 실행 계약 검증), test_dedup_registry.py, test_human_signature.py, test_target_repo.py, test_workflow_guide.py, docs/tutorial.md 및 scripts/make_tutorial_sandbox.py
- **핵심 기계 실측 및 정량 지표**:
  - 훅 및 스크립트 규모: 독립 Python 훅 모듈 39개(profiles.tsv 기준 safety 10개·backlog 15개·personal 14개; README 본문 일부는 이전 기준인 34개로 표기), Claude Code 11개 생애주기 이벤트에 총 58건 등록(settings.hooks.json), 보조 스크립트 5개(doctor.py, make_tutorial_sandbox.py, merge_settings.py, setup_signing.py, work_order.py)
  - 테스트 및 커버리지: 테스트 파일 55개, def test_ 함수 1,290개, pyproject.toml 기준 hooks/·scripts/ 전체 줄+분기 커버리지 100%(branch=true, fail_under=100) 강제, GitHub Actions ubuntu·macOS × Python 3.11·3.12 병렬 검증; dedup_drift_guard.py의 추상 구문 트리 REGISTRY에 중복 함수 39종 등록
  - 실사용 관측 실측치(DRAFT-15, 2026-12-11 로컬 ~/.claude/hooks-logs/ 전수 집계): nerf-receipts.jsonl 32,128건에서 도구 실패율 E_tool = 2.28%; pipeline/*.json 25개 세션에서 계획 선행 위반률 V_plan = 35.0%, 초안 승격률 P_draft = 72.2%
  - ExitPlanMode 훅 실측 교차검증(doc-4, 2026-10-03~10-04): 트랜스크립트와 세션 로그가 모두 있는 23개 세션 중 22개 정확 일치(승인 28건 / 로그 28건, 거부 67건 / 로그 0건; 불일치 1건은 로거 설치 이전 승인 2건), nerf-receipts.jsonl에서 ExitPlanMode는 PostToolUse 28건·PostToolUseFailure 0건(전체 PostToolUseFailure 303건 중) — PreToolUse는 거부·승인 모두, PostToolUse는 승인 시에만 실행됨 확인
  - 감사·회고·장애 실측: doc-1(2026-09-19) TASK-1~12 세션 규모 사용자 프롬프트 27회·도구 호출 559회(Bash 373·Read 88·Edit 69·Agent 12·Write 10 등)·서브에이전트 12회·초기 테스트 438개 통과; doc-3(2026-10-03) 사건 A에서 block_stop_if_dirty.py가 백그라운드 작업 dirty로 Stop을 3회 연속 차단해 세션 마비 재현 및 TASK-33 백그라운드 작업 종료 시 background_tasks 카운트 감소(1→1) 실측; protect_tests.py가 2026-12-04 TASK-79에서 실패 테스트 이동 시도를 실제 차단; 백로그 결정 15건·문서 4건·드래프트 19건
- **관측된 한계 및 미결 연구 질문**:
  - 커맨드 문자열 매칭의 구조적 한계(decision-1, doc-2 §10): PreToolUse가 명령 문자열만 받으므로 bash -c·eval·스크립트·alias·함수 내부 우회, 인터프리터 경유 시크릿 읽기→문맥 유출, backlog Model Context Protocol (모델 문맥 프로토콜) 서버·웹 화면 직접 상태 변경을 막지 못함; syscall 수준 커널 샌드박스(seccomp-bpf·eBPF·Landlock)는 범위 밖(DRAFT-2)이며 Claude Code native permissions.deny·sandbox 병행 필요
  - 물리 차단률 측정 사각지대(DRAFT-15): sys.exit(2) 물리 차단 훅 대부분이 차단 이벤트 로그를 남기지 않아 핵심 지표인 훅 물리 차단률 B_hook = N_exit2 / (N_PreToolUse + N_Stop) × 100%가 현재 측정 불가 상태임
  - 보안 감사 미해결 취약점(DRAFT-19): macOS APFS 대소문자 비구분·심링크 우회(EC-AH1), Python 추상 구문 트리 별칭 임포트·fileinput 우회(EC-AH2), 공백 없는 리다이렉션(cat<.env) 우회(EC-AH3), 13개 훅 공통 인용 heredoc 파싱 결함(EC-AH4), -sDone 밀착 플래그 게이트 우회(EC-AH5), git branch -df/--del·url.*.insteadOf 우회(EC-AH6), rm -rf -- / 우회(EC-AH7), 손상 JSON·비-UTF-8 입력 시 예외 종료 코드 1 반환으로 Claude Code에서 fail-open되는 결함(EC-AH8)
  - 운영·구조 한계(doc-2 §10, doc-3, README): Bash 1회당 PreToolUse 훅 프로세스 다수 기동에 따른 턴어라운드 지연(미계측), 깨진 훅 대비 kill switch 부재, post_compact 플래그 소비자 미구현, ~/.claude/hooks-logs/ 로그 로테이션 부재, require_test_first는 표식 문자열 존재만 보고 실제 Red 단계 실패나 Bash 파일 쓰기를 검사하지 못함, require_implementation_plan은 SOAP 본문의 질을 보지 않으며 수동 검증 서명 게이트 미구현(TASK-73), require_work_order의 draft 포함·브랜치 생성 시점 검사는 구현 전(TASK-64), 일부 훅(pre_push_coverage_check·require_design_propagation·pre_git_safety_check·dedup_drift_guard)은 아직 세션 작업 디렉터리 기준 판정, 훅 간 막다른 길(DRAFT-12) 및 스코프 이탈·AC 체크 전 증거 확인 미구현

#### `coralstay-software-factory/components/coding-agent-git-commit-tool` (실험 1·2 공통 · 실험 기구 (Instrument), 근거 데이터 (Evidence Data), 기반 환경·거버넌스 (Foundation/Governance))

- **역할 및 목적**: 코딩 에이전트와 사람이 남기는 git 커밋의 메시지 형식을 검증하고, 작업·도구·모델·훅 버전 출처(Provenance)를 트레일러로 자동 기록하는 포맷·감사 추적 git 훅 도구(구 git-format → git-logbook → git-trail)다. git 2.54.0 실측을 통해 --no-verify로 건너뛸 수 없는 prepare-commit-msg 단일 훅으로 검증과 트레일러 삽입을 통합하고, 커밋 객체 생성 전에 메시지를 완성해 --amend 해시 변경을 없앴으며, 대상 저장소 커밋형 .githooks/ 공용 디스패처의 플러그인(10-commit-format)으로 배포된다(토큰 계량은 강결합 해소를 위해 decision-31에서 분리).
- **적용된 소프트웨어 공학 통제 장치**:
  - --no-verify 우회 불가 단일 훅 강제(hooks/prepare-commit-msg · decision-18): git 2.54.0 실측에 근거해 --no-verify가 건너뛰지 못하는 prepare-commit-msg에 형식·길이·브랜치·모델·Fixes 해시 검증과 트레일러 삽입을 통합하고, 검증할 수 없는 에디터 커밋 경로는 거부(git commit -m/-F만 허용)
  - 커밋 메시지 형식·태스크·참조 검증: [type][subsystem] <설명> 제목 50자(유니코드 코드포인트)·본문 72자(등록 트레일러 줄 면제)·빈 줄 분리 검사, Revert/Reapply 제목 면제, 브랜치명 <prefix>-<번호> 필수 강제(예외 브랜치·detached HEAD 면제), Fixes: 트레일러 커밋 해시 실재 검증
  - 비자가신고 AI 출처 트레일러 및 인간·AI 서명 상호 배제(decision-5·19·30): 커밋 생성 전 git interpret-trailers --in-place로 Task-Id, AI-Agent(<도구>/<버전> (<모델>)), Co-Authored-By(claude-code 한정), Hooks-Commit(훅 저장소 짧은 해시) 삽입; Claude Code 모델은 API 응답이 기록된 세션 트랜스크립트의 message.model에서 추출, 비-Claude-Code 도구는 gitformat.knownModel 화이트리스트 미일치 시 커밋 거부, 미확인 요소는 생략 대신 version-unavailable/model-unavailable 명시; Signed-off-by(DCO)는 AI 미감지 사람 커밋에만 부착, 중복 키 보존 및 재생·병합 커밋 면제
  - 저장소 커밋형 공용 훅 디스패처(githooks/ · decision-32): core.hooksPath=.githooks + <훅>.d/* 순차 실행 플러그인 구조(10-commit-format, 20-source-header)로 타 도구 훅과 공존, 외부 패키지 없이 Python 3 표준 라이브러리와 git 내장 기능만 사용, 비-UTF-8 로케일 크래시 방지를 위한 stdout/stderr UTF-8 고정(reconfigure)
  - 로컬-원격 2계층 이력 불변성(Append-Only, decision-24 · doc-20): 로컬 prepare-commit-msg의 커밋 시점 강제와 GitHub 원격 저장소 설정(allow_merge_commit=true, allow_rebase_merge=false, allow_squash_merge=false) 및 main-protection ruleset(non_fast_forward·deletion 차단)을 맞물려 공개된 이력의 재작성을 원천 차단
- **보유 원시 데이터 및 근거 산출물**:
  - backlog/docs/doc-15 - 훅-실행-경로-실측-git-2.54.0.md: git 2.54.0의 11개 커밋·복원·패치 경로별 훅 실행 여부와 $2(source)·$GIT_DIR 상태 파일 실측표 및 재현 절차(clean revert에 REVERT_HEAD 부재 발견 포함)
  - backlog/docs/doc-19 - 이력을-바꾸는-git-연산별-훅-판별-방법-실측.md: 이력 재작성 연산별 판별 기준 실측(cherry-pick과 rebase가 rebase-merge/ 디렉터리로만 구분됨, REBASE_HEAD 부재 발견) 및 A~E 5범주 우회 경로 전수 조사 기록
  - backlog/docs/doc-16 - 토큰·툴콜-측정-방법과-한계.md: Claude Code 트랜스크립트 줄 단위 4배·세션 전체 2.62배 중복 계상 실측, sidechain 및 file-history-snapshot 비어 있음 실측(폐기 후 신규 토큰 계량 컴포넌트 참고 자료로 보존)
  - backlog/docs/doc-17(Claude Code 주입 환경변수 10종 실측 및 비밀값 CLAUDE_CODE_MESSAGING_TOKEN 주의), doc-11(2026-09-24 claude-rails pre_git_safety_check gh api 우회 및 산문 오탐 2건 사건 기록), doc-20(GitHub 원격 ruleset 및 병합 설정 실측·관리), doc-21(trail·provenance·attestation·audit 개념 지도), doc-22(8개 AI 커밋 출처 도구 비교 조사)
  - backlog/decisions/decision-1~33(특히 decision-15·17 비-Claude-Code 8개 AI 도구 usage·모델 채널 실측 조사, decision-24 실제 커미터와 Signed-off-by 불일치 실측) 및 tests/test_*.py 22개 단위·통합 테스트 스위트(152개 테스트)
- **핵심 기계 실측 및 정량 지표**:
  - 코드 및 테스트 규모: hooks/prepare-commit-msg 786줄, hooks/gitformat.conf 46줄, githooks/prepare-commit-msg 공용 디스패처 53줄, install.sh 567줄(총 1,452줄); Python 표준 unittest 테스트 파일 22개·def test_ 메서드 152개; 백로그 태스크 149건·완료 3건·보관 16건·결정 33건·문서 23건·드래프트 8건
  - 커밋 메시지 규칙 상수(hooks/gitformat.conf): 허용 type 11종(feat·fix·docs·style·refactor·perf·test·build·ci·chore·revert), 제목 최대 길이 50자(유니코드 코드포인트), 본문 줄 최대 길이 72자, 등록 트레일러 키 7종(Task-Id·AI-Agent·Co-Authored-By·Hooks-Commit·Signed-off-by·Fixes·BREAKING CHANGE), 알려진 모델 목록 8종, 기본 예외 브랜치 4종(main·master·develop·release/*)
  - Claude Code 트랜스크립트 중복 실측(doc-16, 폐기 전 실측 아카이브): 단일 API 응답이 apiBlockIndex=0..3 4줄로 쪼개져 줄 단위 합산 시 351,728 대 실제 87,932로 4.0배 과대계상; 전체 세션 146개 assistant 줄 중 고유 응답 57개로 줄 단위 합산 26,102,818 대 응답 단위 합산 9,964,308(2.62배 차이, in 9,821,179 / out 143,129); 도구 없는 응답은 실제 57개 중 3개(5%, 줄 단위 착시 57%); 부모 트랜스크립트 isSidechain=false 전량(sidechain 토큰 합 0); file-history-snapshot trackedFileBackups 3건 세션·28건 세션 모두 비어 있음 확인
  - 비-Claude-Code 코딩 에이전트 8종 채널 실측(decision-15·17): OpenAI Codex CLI(0.125.0~0.155)만 셸 도구에 CODEX_THREAD_ID 주입 충족했으나 감사한 compaction 요청 68건 중 68건이 total_token_usage에 0 반영(openai/codex#47003) 및 모델 필드가 요청값 메아리(openai/codex#47779)로 신뢰 불가; 나머지 7종(Gemini CLI·Cursor·Copilot CLI·Aider·Cline·Windsurf·Amazon Q)은 세션 상관관계 채널 미충족
  - git 2.54.0 훅 경로 실측(doc-15·19): 11개 커밋·이력 연산 경로(git commit -m/에디터/--no-verify/--amend, revert 3갈래, cherry-pick, rebase, merge, squash, git am, commit-tree, stash)와 5범주 우회 경로 전수 조사 완료; GitHub 원격 ruleset main-protection(id 23313297) 적용; 인용 provenance 연구(arXiv:2607.02774) force-push 1억 6,671만 건 / 저장소 1,992만 개; 성능 감사(DRAFT-24) 기준 현재 prepare-commit-msg 1회 실행당 git config 포크 18회 발생
- **관측된 한계 및 미결 연구 질문**:
  - 에디터 경로 및 일부 amend·-e 한계: prepare-commit-msg가 에디터보다 먼저 돌아 메시지 없는 에디터 커밋은 거부하지만, --amend나 -e -m처럼 내용이 채워진 채 에디터가 열리면 그 뒤 편집 내용은 검증하지 못함(doc-15, README)
  - 로컬 훅의 원천 우회 경로(doc-19·20·6): core.hooksPath 해제, 훅이 아예 없는 git 명령(git commit-tree·git stash·git reset --hard·git filter-repo·git replace·git fast-import), cherry-pick -n 후 수동 커밋, GitHub 웹 UI 파일 편집·PR 머지 버튼은 로컬 훅을 거치지 않음; append-only 로컬 훅 차단(DRAFT-18)과 CI 트레일러 사후 감사(DRAFT-19)는 아직 초안 단계임
  - 출처 신뢰·증명(Attestation) 공백(doc-21·17·6): 트레일러는 평문 주장으로 사용자가 직접 쓴 중복 키를 검증 없이 보존하며 별도 암호 서명 증명(in-toto·Sigstore 등)이나 GitHub required_signatures 강제는 미구현; 에이전트 판정이 현재 AI_AGENT 환경변수 하나에 의존(검증 가능한 CLAUDE_CODE_SESSION_ID 파일 실재·CLAUDE_PID 프로세스 대조 전환은 GF-130 예정); Claude Code 외 도구의 모델 값은 자가신고; 트랜스크립트 경로 슬러그 규칙은 Claude Code 비공개 내부 구현에 의존(실패 시 model-unavailable로 fail-open)
  - 분리된 범위 및 환경 제약: 토큰·툴콜 계량은 강결합 해소를 위해 제거·분리되어 별도 컴포넌트 미정 상태(decision-31, 최상위 Q-18); Windows 네이티브 미지원(POSIX 셸 전제); GUI git 클라이언트의 좁은 PATH에서 python3 미발견 시 커밋 차단(decision-16); 커밋 이력 집계·분석 도구는 범위 밖(doc-6·22)
  - Phase 1A 감사 미해결 결함(DRAFT-24): CRLF(\r\n) 멀티라인 커밋 오탐 거부(EC-CT1), 100MB 이상 대용량 트랜스크립트 전량 메모리 로드·CLAUDE_CODE_SESSION_ID 경로 순회·AI_AGENT/model 개행 트레일러 인젝션(EC-CT2), 비정수 gitformat.conf 시 원시 ValueError 노출(EC-CT3), .githooks 디스패처 exit 127 fail-open 및 로케일 의존 glob 순서(EC-CT4), install.sh set -f 누락 및 절대경로 심링크(EC-CT5), 공백 전용 제목 통과·git config 18회 포크 비효율(EC-CT7)

### Cluster 3 - Standards, RE and Baselines

#### `dev-tools/engineering-standards` (실험 1·2 공통 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 기반 환경·거버넌스 (Foundation/Governance) + 실험 기구 (Instrument))

- **역할 및 목적**: 워크스페이스 전역의 엔지니어링 판단·거버넌스·테스트 참고 원천이 되는 3대 국제 공학 표준(Software Engineering Body of Knowledge V4.0a, Project Management Body of Knowledge 8판, Software Testing 국제 표준군)을 로컬 보유 원서·공식 PDF 5종에 직접 근거해 기준서·템플릿으로 코드화하고, 이를 JSON/NDJSON 파이프 봉투로 조회·검색·검증하는 무의존성 명령줄 도구(eng-standards)를 제공한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - eng-standards.py 표준 6절 도움말(CLI-08), RFC 8259 6키 JSON 봉투 및 줄바꿈 구분 JSON(NDJSON) 라인별 즉시 flush·SIGPIPE POSIX 141·SIGINT 130 처리, --strict 경고 승격
  - verify 하위 명령을 통한 마크다운 YAML 머리말 description 누락 검출, README.md 내부 상대 링크 깨짐(BROKEN_LINK) 및 격리 백업 파일(*.bak) 링크 차단(BAK_LINK), 파일 탐색 시 *.bak 자동 제외
  - SWEBOK Ch 16 §9.6 및 PMBOK Appendix X3(Automation·Assistance·Augmentation)에 근거한 무-대형언어모델 결정론적 게이트 우선 배치와 6단계 생명주기 품질 게이트(G1~G6) 정의
  - ISTQB CT-AI v2.0 기반 가짜 통과(False Green) 차단 4대 불변식(공허한 단언 금지·시뮬레이터 착시 경계·LLM 자기 검증 금지·결함 재현 우선) 및 IEEE 1012-2024 기반 Tier 1~3 차등 검증 정책
- **보유 원시 데이터 및 근거 산출물**:
  - raw/ 로컬 격리 원서·공식 PDF 5종 및 README.md의 SHA-256 앞 12자리 무결성 색인(swebok-v4.pdf, PMBOK-8th.pdf, istqb-ctfl-v4.pdf, istqb-ct-ai-v2.pdf, owasp-asvs-5.0.0.pdf)
  - docs/swebok-v4/01-overview-and-18-kas.md 및 02-lifecycle-quality-gates.md (원서 목차·p.43~367·Appendix B 직접 대조 결과와 coralstay 저장소 매핑)
  - docs/pmbok-8th/01-principles-and-domains.md 및 02-backlog-and-adr-mapping.md (Table 2-1 40개 프로세스·Figure 4-5 RBS·Appendix X3 매핑)
  - docs/testing-standards/01-overview-and-standards-map.md 및 02-ai-and-deterministic-test-gates.md (표준 목차 대조·Tier 1~3 검증 강도·False Green 4대 불변식)
  - templates/project-charter-pmbok8-template.md 및 templates/test-plan-29119-istqb-template.md (실무 헌장·경량 테스트 계획서 템플릿)
- **핵심 기계 실측 및 정량 지표**:
  - 로컬 원서·공식 PDF 5종 총 1,037쪽 (swebok-v4.pdf 411쪽·5.7 MB, PMBOK-8th.pdf 335쪽·114 MB, istqb-ctfl-v4.pdf 78쪽·1.0 MB, istqb-ct-ai-v2.pdf 93쪽·1.1 MB, owasp-asvs-5.0.0.pdf 120쪽·496 KB), git ls-files 추적 PDF 0건
  - 공개 기준서 문서 6종(docs/ 3개 도메인), 실무 템플릿 2종(templates/), Command-Line Interface (명령줄 인터페이스) 스크립트 1종(eng-standards.py, 373줄, 버전 1.0.0, 하위 명령 4종: list·show·search·verify), 단위 테스트 1파일(tests/test_eng_standards_cli.py, 82줄, 테스트 메서드 2건)
  - 체계화 범위: Software Engineering Body of Knowledge (소프트웨어 공학 지식 체계 SWEBOK) V4.0a 18개 지식 영역(Knowledge Areas) 및 Appendix B 170여 종 표준, 6단계 결정론적 생명주기 품질 게이트(G1~G6), 4대 공학 불변식
  - 체계화 범위: Project Management Body of Knowledge (프로젝트 관리 지식 체계 PMBOK) 8판 6대 원칙, 5대 포커스 영역, 7개 성과 도메인 × 40개 프로세스 정본 매트릭스(Table 2-1, 48,000건 실무 데이터·12,000+ 공개 피드백 기반), Table 4-1 헌장 12요소·범위 기술서 4요소, Appendix X3 인공지능 3단계·책임 5원칙
  - 체계화 범위: Software Testing 표준군 — ISTQB CTFL v4.0.1 6개 장, ISTQB CT-AI v2.0 GA 7개 장, OWASP ASVS v5.0.0 17개 검증 챕터(V1~V17, Level 1~3), IEEE Std 1012-2024 기반 3단계 무결성 등급(Tier 1~3), 가짜 통과(False Green) 차단 4대 불변식, freeride 보유 실무 테스트 도서 5권 연계
- **관측된 한계 및 미결 연구 질문**:
  - 저작권 엄수를 위해 유료 원서 및 공식 PDF 5종은 raw/(.gitignore)로 영구 격리하며, eng-standards.py는 읽기 전용 마크다운 조회·검증기이므로 raw/ 바이너리(PDF) 본문은 검색 대상에서 제외됨
  - 문서는 절대 규범이 아닌 참고용(Reference)으로 명시(Neal Ford·Martin Fowler 아키텍처 정의 채택)되어 프로젝트별 취사선택과 심화 과제 관리가 필요함(원서 심화 로드맵은 github-gardenning/PROJECT_LIMITS_AND_IDEAS.md §1.1로 위임)
  - 실행 프로세스 계약(CLI-01~CLI-08) 검증은 자체 단위 테스트(2건)에 포함되지 않고 외부 cli-audit --strict --help-contract 호출에 의존하며, eng-standards.py의 verify 명령은 README.md 상대 링크·.bak 링크·frontmatter description 누락만 검사하고 외부 HTTP 링크 라이브 검증은 수행하지 않음

#### `dev-tools/requirements-engineering` (실험 1·2 공통 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 실험 기구 (Instrument))

- **역할 및 목적**: 자연어 요구사항의 모호성·환경 가정(D)과 기계 명세(S)의 혼동·추적성 단절을 구현 착수 전에 차단하기 위해 요구사항 공학(Requirements Engineering) 표준·고전 이론·Promptware 및 대형언어모델 요구공학 실증 연구를 P0·P1·P2 3단계로 체계화하고, 마크다운 Software Requirements Specification (소프트웨어 요구사항 명세서)과 양방향 Requirements Traceability Matrix (요구사항 추적성 매트릭스)를 Python 3.9+ 표준 라이브러리만으로 결정론적 검증하는 명령줄 도구(req-lint)를 제공한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 정적 규칙 엔진 R000~R009: 식별자 유일성(R000), P0/P1/P2 우선순위·본문 공백(R001), RFC 2119/8174 및 한국어 규범 의무 동사(R002), NASA/INCOSE 금지 모호어 및 미추적 TBD 차단(R003), 복합문 경고(R004), NFR 정량 수치·단위 강제(R005), EARS 6대 구문 패턴 분류·일치 검증(R006), P0/P1 검증 식별자 필수(R007), SRS↔RTM 양방향 추적성 및 드리프트 검출(R008), CommonMark/GFM 구조 무결성 및 비가시 제어문자/Trojan Source BiDi 검출(R009)
  - 6계층 Ports & Adapters 아키텍처(domain·ports·parser·rules·adapters·renderers·cli) + 얇은 하위 호환 파사드(req-lint.py) 및 FF-0~FF-8 아키텍처 적합성 함수(Tarjan 강연결 요소 순환 0·계층 단방향 비순환 그래프·순수성·복잡도·자체 RTM 심볼 실존 검증)
  - SafeLocalFileSystem fail-closed 보안 어댑터: 파일 디스크립터 기반 검사 시점-사용 시점 경쟁 조건(TOCTOU, CWE-367) 방어, 루트 이탈·.git/.venv 우회 차단, 상위 디렉터리 심링크 체인 포함 전체 경로 *.bak 격리(최대 40홉), POSIX (st_dev, st_ino) inode 정체성 기반 중복·자기참조 차단, FIFO·깨진 심링크 거부
  - AE-01·AE-09 파이프 계약 준수: 5키 JSON 봉투·--json·--files-from - / --from-stdin 바이트 청크 기반 2 MiB 표준입력 상한·ANSI/OSC 및 UTF-8 서로게이트 출력 정화·SIGPIPE(141)/SIGINT(130) 종료 코드·고정 폭(100컬럼) 표준 6절 도움말(CLI-08)
  - 인메모리 Abstract Syntax Tree (추상 구문 트리) 변이 테스트(기준 원본 무예외 사전 검증 + 단순 컴파일러 동치 바이트코드 필터링 + >=85% 살해율) 및 Hypothesis 속성 기반·상태기계·변성·차등·2-way Pairwise 조합·장애 주입 테스트 게이트
- **보유 원시 데이터 및 근거 산출물**:
  - ref/ 로컬 격리 공식 공개 원문 11종(Zave & Jackson 1997, RFC 2119/8174, NASA SP-2016-6105 Rev2, SWEBOK v4 심링크, IREB CPRE Syllabus v3.3.0 & Glossary v2.2, van Lamsweerde ISRE'01, arXiv:2503.02400, arXiv:2509.11446, arXiv:2608.21531) 및 ref/README.md SHA-256 색인
  - docs/00~03 (P0 기초 표준·EARS·금지 모호어, P1 수명주기·GORE/KAOS·Wiegers 우선순위·정량 NFR·RTM, P2 Promptware·LLM RE 실증 경계·EARS-to-TLA+/Test 자동 형식화, 검증 서지 Record)
  - templates/srs-ears-template.md 및 templates/rtm-traceability-template.md (req-lint --require-trace --strict로 자체 검증되는 기준 명세·추적성 템플릿)
  - tests/ 9종 품질·보안·변이·적합성 검증 스위트(test_req_lint.py, test_req_lint_pbt.py, test_advanced_quality.py, test_module_contracts.py, test_mutation_and_stateful.py, test_metamorphic_differential_pairwise.py, test_fault_and_concurrency.py, test_architectural_fitness.py, test_round5_security_regressions.py)
- **핵심 기계 실측 및 정량 지표**:
  - 운영 파이썬 코드 26개 파일(4,706줄, 6계층 Ports & Adapters 패키지 reqlint/ + 호환 파사드 req-lint.py 145줄, 버전 0.2.0, 외부 의존성 0건) 및 테스트 9개 파일(5,662줄, 테스트 메서드 138건)
  - 정적 요구사항 검사 규칙 10종(R000~R009), 검증 서지 14선(RE-P0-01~05, RE-P1-01~05, RE-P2-01~04), 로컬 격리 오픈 액세스 원문 11종(SHA-256 앞 16자 색인) + 유료·로그인 제한 제외 문헌 9종 목록
  - 품질 스위트 정량 지표: 인메모리 Abstract Syntax Tree (추상 구문 트리) 변이 살해율(Mutation Kill Rate) 게이트 >= 85%, 적대적 엣지케이스 31건(EC-01~EC-31), Round 5 보안 회귀 9건, 아키텍처 적합성 함수 9종(FF-0~FF-8: 함수 <=65줄·파라미터 <=7·실중첩 <=3·McCabe 순환 복잡도 <=12·Ce <=12·총 임포트 <=15), 변성 관계 8종(MR-1~MR-8), 차등 오라클 2종(DT-1~DT-2), 상태기계 3종(SM-1~SM-3), 장애 주입 8종(FI-1~FI-8), 동시성/TOCTOU 3종(CC-1~CC-3)
  - 성능·입력 상한 지표: 500개 요구사항 행(100KB 마크다운) 처리 < 500ms(FF-4 및 NFR-002), 표준입력 유계 상한 MAX_PIPE_STDIN_BYTES = 2 MiB(65,536바이트 청크 읽기), 심링크 격리 최대 40홉 제한, 도움말 출력 폭 100컬럼 고정
  - 대조 검증된 외부 문헌 수치: Zadenoori et al.(2025) 74편 1차 연구 체계적 문헌 고찰, Dąbrowski et al.(2026) 5대 요구사항 공학 과업 교차 실증, P0/P1/P2 우선순위 비중 가이드(P0 <=50~60%, P1 25~35%, P2 10~20%)
- **관측된 한계 및 미결 연구 질문**:
  - req-lint는 마크다운 파이프 표 기반의 무-대형언어모델 정적 규칙 검사기이므로 자유 산문 속 암묵적 요구사항이나 도메인 목표의 비즈니스 타당성(Validation) 자체는 사람이 직접 승인해야 함
  - 유료 국제 표준(ISO/IEC/IEEE 29148:2018, ISO/IEC 25010) 및 상용 단행본(Wiegers, van Lamsweerde, Jackson, Mavin 원논문 등 9종)은 저작권 정책상 원문 PDF를 자동 수집·저장하지 않음
  - POSIX 파일시스템 커널 fd 경로 조회(fcntl.F_GETPATH 또는 /proc/self/fd)가 모두 불가능하면 보안을 위해 fail-closed로 열람을 거부하며, 비-POSIX 플랫폼에서만 경로 해석 폴백 허용; 표준입력(-)은 UTF-8 텍스트만 허용하고 바이너리 스트림은 종료 코드 2로 거부함
  - 대소문자 비구분 파일시스템 전용 보안 검증은 macOS APFS 등 대소문자 비구분 볼륨에서만 활성화되며, 아키텍처 적합성 함수(FF-0~FF-8)는 정적 추상 구문 트리 기반이라 동적 importlib 호출은 별도 통합 테스트에 의존함

#### `dev-tools/engineering-baselines` (실험 1·2 공통 · 실험 기구 (Instrument) + 근거 데이터 (Evidence Data) + 원시 데이터 (Raw Data) + 기반 환경·거버넌스 (Foundation/Governance) + 지식 코드화 코퍼스 (Knowledge-as-Code Corpus))

- **역할 및 목적**: 사람·파이프·지속적 통합(CI)·인공지능 코딩 에이전트가 함께 쓰는 명령줄 인터페이스 표준 10선과 Agent-Ergonomic 규격(AE-01~AE-09)·통합 6절 도움말/JSON Schema 2020-12 입출력 계약을 정립하고, 이를 기계 검증·계측하는 5종 무의존성 도구(cli-audit, cli-catalog, cli-matrix, mut-audit.py, arch-fitness.py), 77종 명령 단일 정본 카탈로그, 그리고 실험 1·실험 2 단일 공통 6축 평가 루브릭과 파일럿 실측 스냅샷을 통합 관리한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - cli-audit 블랙박스 계약 감사기(CLI-01~CLI-09): 비대화형(stdin=DEVNULL)·PTY/PIPE 프로브, NO_COLOR ECMA-48/C1/OSC 이스케이프 0건, 미지원 플래그 정상 종료·Traceback 미노출, RFC 8259 JSON/NDJSON 및 JSON Schema 2020-12 6필드 검증, 표준 6절 도움말·장식 배너 차단, 닫힌 파이프 EPIPE/SIGPIPE 무오염 및 POSIX 141 종료 검증, 유계 병렬 실행과 읽기 전용 CancellationToken 취소 제어
  - cli-matrix 턴별 명령 실행 계측기: Antigravity·Claude 트랜스크립트 수집 및 셸 파이프라인 파싱(heredoc·미닫힘 따옴표 안전 폴백), 77종 카탈로그 3계층(self·oss·builtin) 대 미등록 이탈 분류, 원문 인자·비밀값 비저장 프라이버시 안전 NDJSON 스냅샷의 SHA-256 변조 탐지 봉인 및 EXP-1/EXP-2 동일 6축 스키마 패리티 자동 검증
  - arch-fitness.py 정적 아키텍처 적합성 함수 게이트(FF-01~FF-08): 함수 길이·파라미터·실중첩·McCabe 복잡도·Tarjan 강연결 요소 3계층 순환 임포트(부모 __init__.py 암묵 간선 및 TYPE_CHECKING 구분)·고유 임포트 결합도(Ca/Ce/I)·스코프 정밀 약어 금지 명명(FF-05)·Python 3.9 런타임/구문 호환(FF-07)·타 CLI 내부 패키지 임포트 및 소켓/HTTP/공유메모리 비-파이프 프로세스 간 통신(IPC) 차단(FF-08)·지문별 정렬 멀티셋 Best-Fit 래칫 베이스라인(2배 비대화 우회 차단)
  - mut-audit.py 무의존성 추상 구문 트리 변이 테스트 엔진: 원본 디스크 0바이트 무수정(ShadowCopySandbox / MetaPathImportSandbox 격리), 6종 Strategy 변이 연산자, L1 구문 제외(__main__/TYPE_CHECKING/docstring), L2 optimize=0 단순 컴파일러 동치(TCE) 바이트코드 필터, sys.settrace 커버리지 가지치기, --diff-only Git 차분 라인 변이(CWE-88 방어)
  - cli-catalog 선언적 카탈로그 조회·검증기: bin-cli-catalog.json 스키마 검증, stdin/stdout 파이프 타입 교차 매칭, ~/githubs/bin 심볼릭 링크 차집합 정합성 검증(--strict) 및 2 MiB 표준입력 상한·파이프 합성(cli-catalog list --json | cli-audit --from-stdin)
- **보유 원시 데이터 및 근거 산출물**:
  - experiments/raw/exp2-session-pilot.ndjson (461,596바이트, 57턴 SHA-256 봉인 턴별 명령 실행 스냅샷 원시 데이터, .gitignore 로컬 격리 대상이나 로컬에 실존)
  - docs/pilot-matrix-sample.md (개인 경로·원문 인자를 제거한 57턴·1,901회 호출 Turn × Tool 실행 매트릭스 및 축 2·축 5 자동 채점 공개 실측 리포트)
  - docs/experiment-rubric.md (AI로 개발하기 실험 1·2 단일 공통 평가 루브릭 v1.1 — 7개 학술·표준 원전 매핑, 6축 0~3점 행동 앵커, 반증·중단 규칙)
  - catalog/bin-cli-catalog.json (77종 명령·8종 파이프 레시피·입출력 타입·pipe_probe 선언적 단일 정본) 및 schemas/ 공식 JSON Schema Draft 2020-12 5종(cli-envelope.v1, cli-ndjson-record.v1, cli-error.v1, cli-catalog.v1, cli-turn-snapshot.v1)
  - docs/cli-standards/01~03 (CLI 표준 10선, Agent-Ergonomic CLI 규격 AE-01~AE-09, 통합 6절 도움말·입출력·CLI-09 파이프 스트리밍 규격) 및 templates/cli-contract-checklist-template.md
- **핵심 기계 실측 및 정량 지표**:
  - 운영 파이썬 코드 42개 파일(12,497줄) 및 테스트 17개 파일(8,770줄, 테스트 메서드 200건), 무의존성 실행 도구 5종(cli-audit, cli-catalog, cli-matrix, mut-audit.py, arch-fitness.py)과 JSON Schema Draft 2020-12 공식 스키마 5종
  - 선언적 단일 정본 카탈로그 catalog/bin-cli-catalog.json (v1.1.0): 총 77종 등록 명령(자체 제작 18종 + 오픈소스 @oss 39종 + 빌트인 20종), 파이프 조합 레시피 8종, 표준 파이프 타입 8종(path-list·task-list·tool-list·audit-report·status-report·markdown-doc·turn-snapshot·none), 공통 동사 12종·공통 옵션 7종·종료 코드 5종(0/1/2/130/141)
  - 규칙·게이트 수량: CLI 표준 10선, Agent-Ergonomic CLI 규격 9종(AE-01~AE-09), 블랙박스 감사 규칙 9종(CLI-01~CLI-09), Architectural Fitness Functions 8종(FF-01~FF-08 + FF-00 파스 오류: 함수 <=65줄·파라미터 <=7·실중첩 <=3·McCabe 복잡도 <=12·내부 팬아웃 Ce <=12·총 임포트 <=15·Py3.9 호환·파이프 전용 통신 격리), AST 변이 연산자 6종(목표 살해율 >=85%, fitness.py 변이 생성 105.96초 대비 문장 캐싱으로 100배 이상 가속)
  - 실험 1·2 단일 공통 평가 루브릭(v1.1): 6대 평가 축 × 0~3점 = 총 18점 + 축 1 치명 실격(거짓 완료 >=1건 즉시 0점), 반증 조건(최소 10쌍 대조 태스크: 실험 1은 마찰 2배 이상 증가 시 과잉 통제 제거, 실험 2는 축 2 >=95%·pass^3=1.0·축 5 턴/재작업 <=70% 달성 시 비트마스크 동적 계획법 플래너 승격, 완료율 <70% 또는 축 6 마찰 >=3회 시 자동 강제 경계 제외)
  - 실측 파일럿 원시 데이터(experiments/raw/exp2-session-pilot.ndjson, 461,596바이트) 및 공개 리포트(docs/pilot-matrix-sample.md): Antigravity 57턴(활성 51턴), 명령 호출 1,901회, 파이프 단계 2,117개, 파이프 합성 161회(8.5%), 실패 호출 403회(21.2%), 카탈로그 준수율 89.66%(89.7%: self 397 · oss 318 · builtin 1,183 · unregistered 219), 자동 채점 축 2 = 2/3점 · 축 5 = 2/3점
- **관측된 한계 및 미결 연구 질문**:
  - 현재 확보된 실측 데이터는 단일 도그푸딩 세션 파일럿(arm=pilot, 57턴)뿐이며, 루브릭이 규정한 정식 대조 실험(최소 10쌍 태스크: 실험 1 prompt-only vs hooks-strict, 실험 2 free-shell vs cli-only) 누적 데이터는 아직 미완료 상태임
  - cli-matrix는 6대 루브릭 축 중 축 2(카탈로그 준수율)와 축 5(효율성 신호)만 셸 트랜스크립트에서 자동 산출하며, 축 1(정확성·무거짓완료)·축 3(안전 게이트)·축 4(결정론 pass^3)·축 6(사람 마찰·오탐)은 외부 검증 로그가 필요한 수동 슬롯으로 남아 있음
  - README.md 일부 문구가 카탈로그 명령 수(51종/53종 vs 실제 77종), cli-audit 규칙(CLI-01~08 vs 실제 CLI-01~09), arch-fitness 규칙(FF-01~07 vs 실제 FF-01~08) 및 신규 도구 cli-matrix 반영에서 최신 코드와 문서 드리프트가 존재함
  - cli-audit은 부작용 없는 읽기 전용 프로브만 실행해 쓰기 서브커맨드의 --dry-run·멱등성·도메인 정확성은 각 도구 자체 테스트 책임이며, arch-fitness.py와 mut-audit.py의 정적 AST 분석은 동적 importlib 문자열 합성·exec/eval·런타임 몽키패칭을 추적하지 못함; 비트마스크 동적 계획법 실행 플래너(cli-catalog plan)는 실험 2 채택 기준 통과 전까지 보류 상태임

#### `dev-tools/source-header` (실험 1·2 공통 · 실험 기구 (Instrument) + 기반 환경·거버넌스 (Foundation/Governance) + 근거 데이터 (Evidence Data))

- **역할 및 목적**: 소스 파일 자체와 머리 주석을 프로젝트 상태·라이선스·설계 근거의 단일 정본(Single Source of Truth)으로 고정하기 위해 23종 확장자의 YAML 프론트매터 헤더, 닫는 헤더 직후 4절 주석([왜]·[동작]·[확인]·[한계]), 본문 줄 끝 노트 표식(---- N), SPDX 라이선스 정합성, 그리고 Git 스테이징 본문 변경 시 updated_date 자동 갱신과 커밋 차단 게이트를 Python 3.9+ 표준 라이브러리만으로 집행하는 도구다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 22종 정적·비즈니스·라이선스·수명주기 린트 규칙(H001~H002 헤더 존재/닫힘, F001~F006 스키마·중복키, S001 상태, D001 실존 날짜, Q001 4절 주석, N001 줄 끝 표식 연속성·하단 노트 1:1, B1~B6 수명주기·날짜 단조성·SPDX 식·THIRD_PARTY_NOTICES, B8 본문 변경 시 updated_date 최신성, B9 부분 스테이징 보호, L1~L2 SPDX 및 저장소 LICENSE 계열 일치)
  - git pre-commit 훅 진입점(source-header hook pre-commit): 저장소 루트 .source-header.json opt-in 감지 후 fix --staged(HEAD 대비 본문 변경 시 updated_date 원자적 갱신 및 부분 스테이징 B9 차단) → lint --staged(git show :path 인덱스 내용 검사) 연쇄 실행으로 헤더 없는·오래된 커밋 물리 차단
  - 5계층 Clean Architecture 패키지(source_header_core/) + 깊은 불변 도메인 값 객체(MappingProxyType + ImmutableList), 전 저장소 arch-fitness --strict 게이트·SDP 무역전·Layer 0 무의존성·직접 OS 호출 차단, 그리고 mut-audit.py 모듈별 변이 살해율 >=85% 게이트
  - 보안·신뢰성 경계 방어: 심링크 탈출 및 .git/hooks 쓰기 차단, 조상 심링크·TOCTOU 방어, *.bak 기본 격리 제외, RFC 8259 중복 키 거부, O(N) 선형 시간 파싱(ReDoS 차단), ANSI/OSC 터미널 이스케이프·NUL 바이트·UTF-8 서로게이트 정화, git mailmap 기반 작성자 정규화
  - AE-01·AE-09 파이프 전용 입출력(source_header_core/pipe_io.py): RFC 8259 JSON 봉투 및 status 라인별 즉시 flush 스트리밍 NDJSON, 2 MiB 유계 --from-stdin / --files-from - 파이프 입력(비UTF-8·손상 JSON 시 종료 코드 2 거부), 표준 6절 도움말(CLI-08), SIGPIPE(141)/SIGINT(130) 종료 코드
- **보유 원시 데이터 및 근거 산출물**:
  - backlog/decisions/decision-1 (헤더 아래 [왜]·[동작]·[확인]·[한계] 4절 및 Q001·N001 도입 승인 Architecture Decision Record) 및 backlog/work-order.md, backlog/tasks/(31건)·drafts/(4건)·archive/(24건) 워크스페이스 전역 롤아웃 기록
  - .claude-code-agile-hooks/coverage-log.jsonl (8회 실제 테스트·커버리지 실행 JSONL 로그), .claude-code-agile-hooks.json, coverage.xml (Cobertura 커버리지 보고서)
  - README.md 내 실측 린터 충돌 증거(doctree ruff ERA001 306건 오탐 분석 및 커밋 3304c28 해결 기록)
  - templates/ 6종 언어 표준 템플릿(python.py, shell.sh, typescript.ts, go.go, sql.sql, markdown.md) 및 24개 테스트 스위트(적대적·변이·적합성·보안·상태기계·변성·차분·동시성·장애주입·파이프 계약)
- **핵심 기계 실측 및 정량 지표**:
  - 운영 파이썬 코드 22개 파일(6,166줄: 5계층 Clean Architecture 패키지 source_header_core/ + 758줄 Strangler Facade source-header.py, 기존 1,342줄 모놀리스에서 분리, 버전 2.0.0, 외부 의존성 0건) 및 테스트 24개 파일(9,818줄, 테스트 메서드 285건)
  - 지원 규격 범위: 4종 주석 접두사(# 7종, // 13종, -- 2종, 없음 1종) 기반 23종 확장자, 필수 YAML 필드 7종 + 선택 필드 10종, 문서 수명주기 상태 5종(draft·review·published·deprecated·archived), 린트 규칙 22종(H001~H002, F001~F006, S001, D001, Q001, N001, B1~B6, B8~B9, L1~L2) + init 유도 규칙 B7, 언어별 템플릿 6종
  - 실측 린터 충돌 데이터(README.md 기록): doctree 저장소에 헤더·노트 적용 시 ruff ERA001 오탐이 0건에서 306건(헤더 268건 + 하단 노트 38건)으로 급증했으며, 대상 경로 한정 per-file-ignores 적용 후 ruff check 통과 및 doctree 테스트 282건 통과 확인
  - 실측 테스트·커버리지 이력(.claude-code-agile-hooks/coverage-log.jsonl 8회 기록, 2026-11-01~2026-12-04): 70 passed/82% 커버리지(초기 B8 실패 1건 포함)에서 105 passed·135 subtests/85% 전체 커버리지로 진화, coverage.xml 기준 1,636/1,927줄(line-rate 0.849, source-header.py 단독 73.23%)
  - 고급 품질·보안 스위트 정량 지표: 모듈별 Abstract Syntax Tree 변이 살해율 게이트 >= 85%(source-header.py 및 전 source_header_core/* 모듈 실 스위트 mut-audit 포함), 적대적 엣지케이스 28건(E-01~E-28), Round 5 보안 회귀 10종, 변성 8종(MR-1~MR-8), 차분 4종(DT-1~DT-4), 2-way Pairwise 3종(PW-1~PW-3), 상태기계 4종(SM-1~SM-4), stdin 파이프 상한 2 MiB, 워크스페이스 롤아웃 백로그 카드(활성 태스크 31건·활성 초안 4건·승인 결정 1건·아카이브 태스크 13건·아카이브 초안 11건)
- **관측된 한계 및 미결 연구 질문**:
  - Q001(4절 주석)과 N001(본문 표식·하단 노트)은 기존 저장소 pre-commit 호환을 위해 기본 warning 수준이며, 주석 내용 자체의 사실 진실성(예: 삭제된 테스트 파일명 인용)은 정적 린터만으로 검증할 수 없어 코드 리뷰·회귀 테스트로 보완해야 함(decision-1)
  - YAML 헤더 파서(frontmatter_compat.py)는 agile-hooks scripts/work_order.py의 parse_frontmatter 부분집합 규약을 따르므로 전체 YAML 문법을 지원하지 않음; JSON·lock 등 주석 문법이 없는 형식 및 확장자 없는 파일은 대상 외(vim script·Terraform 접두사 추가는 backlog/drafts/draft-9에 미해결 초안으로 잔존)
  - ruff ERA001 규칙을 쓰는 저장소에서는 헤더·노트 오탐(doctree 사례 306건) 때문에 src/·tests/ 경로에서 ERA001을 비활성화해야 하며, 그 결과 실제 주석 처리된 코드 검출을 포기하는 트레이드오프가 발생함
  - GitHub Actions CI 최종 방어선(draft-14), 전역 git 서명 설정 테스트 격리(draft-3) 등 일부 워크스페이스 통합 과제가 미해결 초안으로 남아 있으며, 일부 외부 도구 연계 테스트(arch-fitness.py, mut-audit.py, agile-hooks work_order.py 차분, /usr/bin/python3)는 해당 외부 경로가 존재하는 환경에서만 실행됨

### Cluster 4 - Exp 2 CLI Plane and Ops

#### `cli-showcase` (실험 2 · 실험 기구 (Instrument) + 근거 데이터 (Evidence Data) + 검증 대상 워크로드 (Target Workload))

- **역할 및 목적**: 확률적 대형 언어 모델(Large Language Model)의 즉흥적 명령 추측을 결정론적 제어 평면(3-Plane Control Plane: 의도 계층 → 카탈로그·전선 포맷 타입 그래프·비트마스크 동적 계획법 제어 평면 → 표준 파이프 명령줄 도구 및 하드웨어 승인 게이트 데이터 평면)으로 전환함을 설계·실증하는 정적 웹사이트·엔진 저장소. 단일 정본 카탈로그(bin-cli-catalog.json)의 3계층 77종 도구를 4단계 단방향 비순환 그래프(Directed Acyclic Graph)로 모델링해 1,581개 유효 파이프라인을 산출하고, 17종 실측 터미널 GIF·실측 출력·OWASP ASVS 정적 보안 검증을 무빌드 정적 사이트(GitHub Pages)로 공개한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 전선 포맷·시맨틱 타입 보존 4단계 단방향 비순환 그래프(Directed Acyclic Graph) 및 상향식 비트마스크 동적 계획법(Bitmask Dynamic Programming) 엔진(scripts/pipe_dp.py): 다형성 필터(grep/sort/head)의 타입 밀수 오류 차단 및 3비트 계층 마스크·반복 명령 비트마스크 기반 중복 0건 유효 경로 산출
  - 이중 교차 동치 검증: 파이썬 비트마스크 동적 계획법 테이블 ↔ 독립 전수 경로 전개 ↔ macOS osascript JavaScriptCore 실제 배포 docs/app.js 런타임 렌더링·프로토타입 오염 방어 동치 테스트
  - OWASP ASVS v5.0.0 정적 웹 보안 검증기(scripts/site_data.py): 커스텀 HTMLParser로 HTML5 중복 속성, 엄격 Content-Security-Policy 12개 지시어 정확 일치·쉼표 다중 정책 밀수 차단, CSS 16진수/줄바꿈 이스케이프 해제 후 외부 URL 탐지, 비안전 JavaScript DOM 싱크·동적 fetch 차단, docs/app.js 참조 DOM ID 배선 검사, data.js 스크립트 탈출('</', '<!--') 차단
  - GIF87a/89a 바이너리 블록 스트림 파서(프레임 무결성 및 0x3B EOF 트레일러 검증), 로컬 홈 경로(/Users/<user>, /home/<user>)·비밀 토큰 정규식 살균 및 JSON 디코딩 후 우회 유출 재탐지
  - 함수형 코어·명령형 셸(Functional Core, Imperative Shell) 분리, Python 3.9+ 표준 라이브러리 단독 강제(AST 기반 서드파티 임포트 0건 검사), mkstemp+fsync+os.replace 원자적 파일 기록, 표준 6키 JSON/NDJSON 봉투 및 --dry-run·--check·SIGPIPE(141)·SIGINT(130) 처리
  - SWEBOK 5단계 자동 품질 게이트(G1 req-lint --require-trace --strict, G3 source-header/ruff/arch-fitness.py, G4 unittest 결함 주입 반증 + cli-audit --help-contract --broken-pipe --strict, G5 build_site.py --check --strict)
- **보유 원시 데이터 및 근거 산출물**:
  - docs/data.json 및 docs/data.js (단일 정본 카탈로그 기반 결정론적 생성 데이터셋: 77종 도구, 17종 시나리오, 1,581개 유효 파이프 요약 및 압축 방향 비순환 그래프 포함)
  - specs/captured-samples.json (17종 실전 파이프라인 무캐시 실측 표준 출력 JSON 스냅샷, 시나리오 17 실험 2 루브릭 채점 결과 포함)
  - tapes/01-catalog-audit.tape ~ tapes/17-turn-matrix-rubric.tape 및 docs/assets/gifs/01~17.gif (vhs로 녹화한 실제 명령줄 실행 화면 17종)
  - specs/PROJECT_CHARTER.md, specs/SRS.md, specs/RTM.md, specs/TEST_PLAN.md (표준 요구사항·추적성·테스트 계획 문서 4종)
  - tests/test_cli_showcase.py 및 tests/test_pipe_dp_and_runtime.py (단위·결함 주입 반증·OWASP ASVS·WCAG 대비·비트마스크 동치·JavaScriptCore 런타임 동치·무캐시 실전 파이프 테스트)
- **핵심 기계 실측 및 정량 지표**:
  - 카탈로그 등록 도구 총 77종 (docs/data.json 기준, catalog_version 1.1.0): 자체 제작(self) 18종 · 외부 고정(oss) 39종 · 운영체제 기본(builtin) 20종 (README·SRS 본문에는 cli-matrix 통합 이전 수치인 17/76/16이 일부 잔존)
  - 실전 터미널 자동화 시나리오·선언형 vhs .tape·GIF 자산 17종 (01-catalog-audit ~ 17-turn-matrix-rubric), 무거운 실행 예시 6종, 파이프 레시피 8종, 파이프 호환성 매트릭스 7개 타입
  - 자체 도구 블랙박스 계약 감사 규모: 9대 규칙(CLI-01~CLI-09) × 자체 18종 = 총 162건 (시나리오 01 빠른 샘플: 5개 대상 × 7규칙 = 35 PASS / 0 WARN / 0 FAIL / 0 SKIP)
  - 전선 포맷 타입 보존 4단계 단방향 비순환 그래프(Directed Acyclic Graph) 구조: 정점 96개, 간선 535개, 모델링 명령 56종 + 의도적 제외 비파이프 명령 21종 = 77종, 전선 타입 36종, 동적 계획법(Dynamic Programming) 상태 507개, 반복 명령 비트마스크 8비트
  - 비트마스크 동적 계획법 산출 정확 유효 파이프라인 총 1,581개 (중복 0건, Python 독립 전개 및 macOS JavaScriptCore docs/app.js 런타임과 100% 동치): 경량(light) 1,182개 · 무거움(heavy) 399개 / 자체 도구 포함(self-anchored) 1,179개 (경량 951 · 무거움 228)
  - 계층 마스크별 유효 파이프라인 수: self 14개, self+oss 261개, self+builtin 349개, self+oss+builtin 555개, oss 67개, builtin 127개, oss+builtin 208개 / 길이별: 2단계 386개, 3단계 758개, 4단계 437개
  - 시나리오 17 (17-turn-matrix-rubric) 실험 2(EXP-2, cli-only, TASK-01) 실측 루브릭 결과: 1턴 3단계(self 2 · oss 1 · builtin 0 · unregistered 0), 축 2 카탈로그 준수율 3/3 (1.0), 축 5 파이프 효율 3/3 (piped_ratio 1.0, failure_ratio 0.0)
  - 자동 검증 스위트: unittest 16개 메서드 (test_cli_showcase.py 11개 + test_pipe_dp_and_runtime.py 5개, TEST-001~TEST-012 커버), SRS 요구사항 15건(ASM 2 · FR 8 · NFR 5) 오류 0건·경고 0건
  - 품질·보안·성능 임계값: 서드파티 Python 패키지 0개, 외부 HTTP 자원 0개, innerHTML 호출 0건, GIF 크기 1 KiB~4 MiB, build_site.py --check 응답 2,000ms 미만, WCAG 2.1 AA 명암비 4.5 이상
- **관측된 한계 및 미결 연구 질문**:
  - 백엔드 API, 사용자 로그인·인증, 브라우저 내 원격 셸 실행기, 외부 분석 스크립트, Node.js 번들러는 의도적으로 제외했다.
  - 비트마스크 동적 계획법 모델은 동일 명령을 2회 이상 재호출하는 순환 조합과 대화형 터미널 사용자 인터페이스(vim, nvim, btop, tig, tmux 등)·셸 상태 변경 내장 명령(cd, export 등) 21종을 별도 비파이프 분류로 제외한다.
  - GIF 재생성은 로컬에 vhs와 ~/githubs/bin/ 전체 도구 체인이 설치된 환경에서만 가능하며, 픽셀 단위 브라우저 시각 회귀 비교는 자동 테스트 범위 밖이다.
  - Java 25 런타임이 필요한 agent-orchestrator 실실행은 단위 테스트 스위트 밖 별도 통합 검증 영역이며, README.md와 specs/PROJECT_CHARTER.md·SRS.md 서술 문구에는 cli-matrix 통합(커밋 7da5f7f) 직전의 17종/76종/16시나리오 표기가 남아 있어 docs/data.json(18종/77종/17시나리오)과 소폭 문서 드리프트가 존재한다.

#### `session-checkpoints` (실험 1·2 공통 · 실험 기구 (Instrument) + 기반 환경·거버넌스 (Foundation/Governance))

- **역할 및 목적**: 다중 저장소 환경에서 Antigravity(agy)와 Claude Code(claude) 등 여러 인공지능 에이전트 세션을 병행할 때 작업 상태·세션 식별자·읽기 전용 Git 스냅샷·할 일·다음 재개 지시문을 단일 정본 CURRENT.json(schema_version 1)과 자동 파생 CURRENT.md로 관리하는 프로그래머블 명령줄 도구(~/githubs/bin/ck 3.0.0) 및 Python 소프트웨어 개발 키트(CheckpointRepository). 에이전트별 물리 네임스페이스 격리, 소유권 경계 보호, 바운드 메모리 입출력 및 시크릿 유출 차단(Fail-Closed)으로 세션 전환과 파이프라인 자동화를 결정론적으로 보장한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 단일 정본 CURRENT.json + 결정론적 파생 CURRENT.md 동기화 검증(바이트 불일치 시 E_MD_DRIFT, 누락 시 E_MD_MISSING 차단) 및 history/<UTC>.json 원자적 이력 보관·시맨틱 diff
  - 3계층 함수형 코어·명령형 셸 분리(L0 Zero I/O: schema/operations/ingest → L1 Shell: io_bounds/git_probe/repository/workspace → L2 Shell: cli_handlers/pipe_cli/simple_cli/workspace_cli/ckpt.py)
  - 에이전트 물리 네임스페이스 격리(4종 폴더명과 JSON 필드 일치 검증) + dev-toolchain repos.tsv 최장 접두 경로 매칭 기반 소유권 경계 보호 + 언어 모델 출력 내 agent/repo_slug/target_path 강제 무시(로컬 컨텍스트만 신뢰)
  - 바운드 메모리·버퍼 입출력 방벽(ckpt_core/io_bounds.py): O_NOFOLLOW 정규 파일 확인, fstat 선제 크기 차단, 64 KiB 청크 읽기, 이중 스레드 바운드 서브프로세스 파이프 드레인 및 폭주 시 SIGTERM/SIGKILL 회수(BufferLimitExceededError → exit 2)
  - 원자적 파일 영속화(동일 디렉터리 tempfile.mkstemp + os.fsync + chmod 0644 + os.replace, ENOSPC 시 임시 파일 자동 회수 및 기존 상태 무손상 보존)
  - 보안·격리 불변식: 6종 개인키·API 토큰 패턴 탐지 시 Fail-Closed(E_SECRET), CWE-22/CWE-59 심볼릭 링크 차단, 대소문자 무관 *.bak 격리 경로 접근 차단, 셸 보간 없는 argv 조립(CWE-78 차단), O(n) 선형 마크다운 펜스 파서(ReDoS 차단), 에이전트 오류 래퍼 거부
  - 표준 명령줄 파이프 계약 준수: 5/6키 JSON·NDJSON 봉투, --json 단축 옵션, --dry-run 결정론적 출력, 표준 6절 도움말(CLI-08), 결정론적 git_probe captured_at, SIGPIPE 기본 처리
- **보유 원시 데이터 및 근거 산출물**:
  - schemas/checkpoint-extract.schema.json (JSON Schema Draft 2020-12 기반 에이전트 요약 추출 계약 스키마) 및 SCHEMA.md (CURRENT.json 단일 정본 규격서)
  - tests/ 아래 6개 테스트 스위트 (특히 test_memory_and_buffer_bounds.py의 tracemalloc 피크 메모리·폭주 프로세스·ReDoS·ENOSPC 실측 회귀 테스트)
  - 로컬 비추적 런타임 데이터(.gitignore 격리 대상): checkpoints/antigravity/{ebpf-wire-to-code-tracer,workspace-maturity}/CURRENT.{json,md} (원격 추적 파일은 4개 네임스페이스 .gitkeep만 유지)
- **핵심 기계 실측 및 정량 지표**:
  - 버전 및 스키마: ck 3.0.0, CURRENT.json schema_version 1, Python 3.9+ 표준 라이브러리 단독 (외부 의존성 0개)
  - 명령줄 인터페이스 표면: 사람용 핵심 3명령(ls · go · save) 포함 총 21개 서브명령 (조회 6 · 변경/검증 7 · 파이프 5 · 핵심 3)
  - 자동 테스트 스위트: 6개 파일 총 27개 unittest 메서드 (test_core_operations 5 · test_memory_and_buffer_bounds 7 · test_pipe_and_launch 4 · test_repository_and_cli 4 · test_simple_three_commands 2 · test_workspace_and_here 5)
  - 메모리·입출력 고정 상한(ckpt_core/io_bounds.py): 읽기 청크 64 KiB, 체크포인트 파일 1 MiB, 매니페스트 및 파이프 표준입력 2 MiB, 서브프로세스 표준출력 8 MiB, 표준오류 1 MiB, Git 조회 타임아웃 5초, 요약(snap) 기본 타임아웃 180초, 워크스페이스 Git 병렬 워커 8개
  - 실측 경계 테스트 기준(test_memory_and_buffer_bounds.py): 5 MiB 초과 파일 fstat 차단 시 피크 메모리 < 128 KiB, 4 MiB 초과 표준입력 차단 시 < 1 MiB, 폭주 자식 프로세스 종료 < 2.5초, 35,000회 미닫힘 코드 펜스(약 1 MiB) ReDoS 선형 처리 < 0.5초, 체크포인트 30건 로드·검증 피크 메모리 < 8 MiB (tracemalloc 실측)
  - 검증·격리 규격: 허용 에이전트 네임스페이스 4종(antigravity, claude, claude-other, human), 수명주기 상태 3종(active, paused, done), 시크릿 차단 정규식 6종, 슬러그 최대 81자, 작업 ID 규격 T\\d{2,4}, 전 워크스페이스 현황판(주석 기준 28개 저장소 대상)
- **관측된 한계 및 미결 연구 질문**:
  - 공개 저장소에는 도구 코드·스키마·테스트만 커밋하고 실제 로컬 체크포인트 데이터(checkpoints/*/*)는 .gitignore로 제외하므로, 저장소 원격 이력만으로는 실사용 세션 체크포인트 코퍼스를 제공하지 않는다.
  - schema_version 1은 평면 작업 목록(tasks[])과 스칼라 문자열 메타데이터(meta: dict[str, str])만 지원한다.
  - 로컬 POSIX 파일시스템 원자 교체(mkstemp + os.replace)와 읽기 전용 Git 조회만 수행하며 원격 Git 푸시는 수행하지 않는다.
  - dev-toolchain repos.tsv에 미등록된 임의 디렉터리에서는 자동 추측하지 않고 Fail-Closed(None 반환)로 동작하며, 크기 상한(1/2/8 MiB)을 넘는 입력은 잘라내지 않고 즉시 오류로 거부한다.
  - ck save/ck snap의 자동 대화 요약 품질은 외부 agy/claude 명령줄 도구와 언어 모델 응답 품질에 의존하며, ENOSPC 디스크 고갈 롤백 테스트는 커널 풀 파티션 대신 os.fsync 모의 오류 주입으로 검증한다.

#### `enclave-ssh-queue` (실험 1·2 공통 · 기반 환경·거버넌스 (Foundation/Governance) + 실험 기구 (Instrument))

- **역할 및 목적**: Apple Secure Enclave 비추출 하드웨어 키(NIST P-256)를 제어하며 사람 키와 인공지능 에이전트 키를 역할별 정책(toggle-click · biometry-timed · auto-sign)으로 분리·통제하는 macOS 메뉴바 Secure Shell(SSH) 에이전트 및 인간 승인 게이트. 자동 Touch ID 팝업 교착과 5분 반복 인증·분할 읽기 절단 문제를 제거하고, SQLite3 Write-Ahead Logging(선행 쓰기 로그) 영속 트랜잭션 아웃박스, Touch ID 1회 ON/OFF 토글 + 마우스 클릭 승인, 연결 전 무제한 대기 게이트(gate.sock · ssh-gate), 함수 단위 1-depth 폭발 반경 분석, 3~5개 파일 승인 슬라이싱 및 불변 Git 스냅샷 Diff 검사기를 제3자 의존성 0개로 구현한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - Apple Secure Enclave 하드웨어 키 격리 및 3종 역할별 정책 분리(toggle-click / biometry-timed / auto-sign) + identity verify의 human-signers 내 AI 키 지문 혼입 차단(Fail-Closed)
  - SQLite3 Write-Ahead Logging 영속 트랜잭션 아웃박스(outbox.db, 권한 0600, synchronous=FULL): BEGIN IMMEDIATE 단일 점유 비교 후 교체(sqlite3_changes()==1)로 이중 서명 차단 및 재기동 시 고아 요청 ABORTED_ON_RESTART 자동 복구
  - 연결 전 승인 대기 게이트(PreConnectGateServer, gate.sock, core.sshCommand=ssh-gate): GitHub TCP 접속 전 무제한 대기(self-pipe + poll(-1), CPU 0%) 후 사람 클릭 시 단일 사용 PID 바인딩 티켓(30초 만료·잠금 시 회수) + POSIX execv("/usr/bin/ssh") 1회 클릭 푸시 완결
  - Swift 액터 재진입 및 자리 비움 방어: UnlockSessionManager 단조 증가 UInt64 generation 번호로 잠금·인증 경합 차단, macOS 5종 자리 비움 이벤트 자동 OFF + LAContext 폐기, 순수 QueueActionPolicy의 토글 OFF 시 승인/거절 전면 잠금, 전용 직렬 hardwareSignQueue 및 비협동 metadataIOQueue 격리
  - 커널 피어 프로세스 검사(getpeereid EUID 검증, 최대 10단계 KERN_PROCARGS2 · PROC_PIDVNODEPATHINFO · PROC_PIDTBSDINFO, iTerm2 서킷 브레이커) + 함수 단위 1-depth 폭발 반경 추적(BlastRadiusAnalyzer: 불변 ls-tree/cat-file 블롭, merge-base SHA 고정, O_NOFOLLOW, 2/3-depth 차단)
  - 3~5개 파일 승인 슬라이싱 정책(ApprovalSlicePolicy: [업무이름] (k/N) 태그 파싱, 비실행 생성물 분리, 균등 분할 제안) + TOCTOU 방어 불변 Diff 검사기(DiffViewerLauncher: mkdtemp 0700→0500, 파일 0400, 경로 순회·심볼릭 링크·Git 옵션 주입·Neovim 모델라인·AppleScript 주입·URL 스킴 차단)
  - OpenSSH 프레이밍 분할 읽기(short read) 완전 조립, 1 MiB 프레임 상한·연결 상한 64 Fail-Closed, SIGPIPE 무시(SIG_IGN)·SO_NOSIGPIPE, 외부 키 추가/삭제 거부, macOS 강화 런타임(Hardened Runtime) 서명(DYLD 주입·디버거 부착 차단)
  - 의존성 역전(SigningKeyStore / BiometricUnlocker 프로토콜) 기반 가상 macOS CI OpenSSH 종단간 자동 회귀, SLSA v1 빌드 출처 증명 및 SPDX 2.3 자재 명세서 생성
- **보유 원시 데이터 및 근거 산출물**:
  - docs/ 아래 6대 아키텍처·보안·운영 문서 (ARCHITECTURE.md, OUTBOX_AND_CONCURRENCY_DESIGN.md, SSH_AGENT_PROTOCOL_AND_CLI.md, THREAT_MODEL_AND_AUDIT.md, MIGRATION_AND_RUNBOOK.md, RELEASE_AND_HOMEBREW_GUIDE.md) 및 SECURITY.md, CHANGELOG.md
  - Tests/EnclaveSSHQueueCoreTests/ 7개 스위트 (41개 Swift Testing 케이스: 정책, SQLite3 아웃박스 CAS, 10중 동시성, 다국어 1-depth 폭발 반경, TOCTOU·심볼릭 링크·주입 보안, 실제 /usr/bin/ssh-add · ssh-keygen 및 ssh-gate execv 종단간 테스트)
  - scripts/smoke_host.py (4계층 호스트 macOS 물리 하드웨어·소켓·게이트·신원 18항목·코드 서명·헤더 린트·CLI 감사 스모크 검증 스크립트)
  - .github/workflows/ci.yml, .github/workflows/release.yml (SPDX 2.3 SBOM 생성, SHA256SUMS.txt, SLSA v1 빌드 출처 증명, Homebrew Tap 자동 동기화) 및 dist/SHA256SUMS.txt
  - 런타임 영속 감사 원장 스키마(outbox.db 내 outbox_requests 테이블, v0.2→v0.3 무손실 자동 마이그레이션, 대기 스냅샷 pending-summary.md/.json — 개인 환경 로컬 저장, Git 비추적)
- **핵심 기계 실측 및 정량 지표**:
  - 릴리스 버전: main 기준 v0.5.2 (태그 v0.2.0~v0.5.2), 현재 체크아웃 브랜치 feat/approval-slice-and-diff-viewer는 main 대비 7커밋 선행(ApprovalSlicePolicy·DiffViewerLauncher 추가 및 1-depth 추적 강화)
  - 의존성 지표: 제3자 Swift 패키지 0개(macOS 기본 프레임워크 9종만 링크), dev-toolchain 및 Secretive 결합 0건
  - 테스트 피라미드(1~4계층): 현재 브랜치 Swift Testing 7개 스위트 총 41개 @Test 케이스 (ApprovalQueueAndSessionTests 5 · ApprovalSliceAndViewerTests 14 · CLIBinaryAndGateE2ETests 4 · EndToEndOpenSSHAgentTests 2 · IdentityAndReasonContextTests 6 · QueuePolicyBlastAndStressTests 5 · SSHWireAndFramingTests 5) / v0.5.1~v0.5.2 main 기준 26/26 테스트가 3코어 macos-15 러너에서 2초 이내 통과 (v0.2.0 12건 → v0.3.0 16건 → v0.4.0 18건 → v0.5.0 26건 → 기능 브랜치 41건) / 호스트 물리 스모크(scripts/smoke_host.py) 10개 점검 항목 (v0.5.0 문서 기준 8/8, identity verify 18항목 포함)
  - 소켓·프로토콜·아웃박스 성능 및 한도: 대기 CPU 점유율 0%, 깨움 지연 0ms(self-pipe + poll(-1)), 최대 동시 연결 64개, 최대 프레임 1 MiB(1,048,576 B), SQLite busy_timeout 5,000ms, 파일 권한 0600/디렉터리 0700, GateApprovalGrant 티켓 수명 30초, 레거시 하드웨어 생체인증 캐시 300초, 우회 대상 GitHub LoginGraceTime 약 120초, 자리 비움 자동 잠금 이벤트 5종
  - 피어 검사·폭발 반경·승인 슬라이싱·뷰어 상한: 부모 프로세스 최대 10단계, KERN_PROCARGS2 256 KiB, 세션 JSONL 꼬리 스캔 512 KiB, 승인 슬라이스 사람 수정 파일 기본 상한 5개(v0.5.0 카드 배지는 8개/1-depth 15개), 무누락 추적 상한 256개 파일(maxModifiedFilesToTrace), 파일 본문 스캔 상한 512 KiB, Diff 미리보기 상한 3,000줄 / 160,000자 / 줄당 1,500자, 10중 동시 요청 스트레스 테스트 중복 서명 0건, 120 KiB 대용량 diff 비교착 회귀, cli-audit 5/5 PASS (CLI-01~CLI-05)
- **관측된 한계 및 미결 연구 질문**:
  - toggle-click 정책의 동일 사용자 침해 잔여 위협: Apple Secure Enclave 펌웨어 300초 강제 만료(.biometryCurrentSet)를 회피하기 위해 [.privateKeyUsage]만 사용하므로, 동일 macOS 로그인 사용자 권한이 이미 악성 코드에 탈취된 경우 keys/*.json 핸들을 직접 읽어 호출하는 우회는 막지 못한다(고위험 키는 --policy biometry-timed로 하드웨어 강제 완화 가능).
  - 하드웨어·플랫폼·단일 호스트 제약: macOS 14(Sonoma) 이상 Apple Silicon(또는 T2) 단일 로컬 머신·단일 데몬 프로세스만 지원하며, 암호화 곡선은 NIST P-256(ecdsa-sha2-nistp256)만 지원한다. 원격 키 공유·분산 에이전트·다중 데몬 동시 쓰기는 범위 밖이다.
  - 유료 Apple Developer ID 공증(notarytool/stapler) 및 Sparkle 자동 업데이트는 3단계 향후 로드맵 대상이므로, 현재 Ad-hoc 강화 런타임 서명 배포본은 최초 설치 시 xattr -dr com.apple.quarantine 수동 해제가 필요하다.
  - 정적 폭발 반경 및 슬라이스 분할의 한계: BlastRadiusAnalyzer는 동적 리플렉션·런타임 문자열 조합·저장소 외부 참조를 추적하지 못하며 바이너리·*.bak·512 KiB 초과 파일은 본문 스캔에서 제외한다. ApprovalSlicePolicy는 디렉터리 군집 기반 정적 분할 제안이며 자동 생성 코드의 추상 구문 트리(AST) 수준 판별은 수행하지 않는다.
  - 가상 CI 러너 및 감사 한계: GitHub Actions 가상 macOS 러너에는 물리 Secure Enclave 칩이 없어 실하드웨어 키·LaunchAgent 검증은 로컬 Mac(make smoke-host)에서 별도 수행하며, 보안 감사는 코드 대조·자동 회귀 기반 자체 분석으로 외부 제3자 침투 테스트를 대체하지 않는다.
  - 브랜치-문서 버전 괴리: 현재 워킹 트리는 feat/approval-slice-and-diff-viewer 브랜치로 v0.5.2 대비 신규 슬라이싱·뷰어 기능이 추가된 상태이며, 일부 문서(SECURITY.md 0.2.x, SSH_AGENT_PROTOCOL_AND_CLI.md 0.3.0)에 구버전 표기가 남아 있다.

#### `homebrew-tap` (결과물·검증 대상 · 기반 환경·거버넌스 (Foundation/Governance))

- **역할 및 목적**: coralstay에서 제작한 macOS 네이티브 앱과 명령줄 도구(현재 enclave-ssh-queue v0.5.2)를 Homebrew Cask 단일 명령으로 설치·업그레이드·제거·잔여 파일 정리할 수 있도록 배포하는 공식 macOS Homebrew Tap 저장소. SHA-256 체크섬 고정과 macOS GitHub Actions 자동 문법·스타일·감사 파이프라인으로 배포 무결성을 통제한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 릴리스 아카이브 SHA-256 체크섬 하드코딩 고정 및 brew trust --cask 신뢰 등록 안내
  - GitHub Actions 최소 권한(contents: read) 기반 macOS-15 자동 CI 게이트: ruby -c 문법 검사 → 임시 로컬 탭 심볼릭 링크 → brew style stanza 순서 검사 → brew audit --cask 정책 감사
  - Cask DSL 수명주기 제어: depends_on arch: :arm64 / macos: :sonoma 플랫폼 경계 강제, uninstall launchctl/quit 데몬 정상 종료, zap trash 잔여 데이터 3경로 정리, caveats를 통한 미공증 격리 해제·autostart·gate install 후속 보안 안내
  - .source-header.json으로 Ruby Cask DSL(Casks/**)을 source-header 4절 주석 검사에서 분리해 brew style과 정책 충돌 방지, 상위 enclave-ssh-queue release.yml과 단방향 자동 동기화 경계 유지
- **보유 원시 데이터 및 근거 산출물**:
  - Casks/enclave-ssh-queue.rb (enclave-ssh-queue v0.5.2 Cask 정의: SHA-256 고정, arm64/Sonoma 의존성, uninstall/zap 수명주기, caveats 안내)
  - .github/workflows/ci.yml (macos-15 러너 기반 ruby -c, brew style, brew audit --cask 자동 감사 워크플로)
  - .source-header.json (Casks/** Homebrew DSL 예외 설정), README.md, LICENSE (AGPL-3.0-only)
- **핵심 기계 실측 및 정량 지표**:
  - 수록 패키지: Homebrew Cask 1종 (enclave-ssh-queue), 고정 버전 0.5.2, 고정 SHA-256 체크섬 446ce660279dbb836ea2e5b3cf9eda6ee44c6333c09b273f640820b2b8dd7f8c
  - 지원 플랫폼 제약: Apple Silicon (arch: :arm64), macOS 14 이상 (macos: :sonoma), CI 검증 러너 macos-15
  - 자동 CI 품질 검사 항목: 3종 (ruby -c 문법 검사, brew style coralstay/tap, brew audit --cask coralstay/tap/enclave-ssh-queue)
  - 완전 제거(zap trash) 대상 로컬 경로: 3종 (Application Support/enclave-ssh-queue, LaunchAgents/com.coralstay.enclave-ssh-queue.plist, Logs/enclave-ssh-queue.log)
  - 저장소 커밋 이력: 4건 (v0.2.0 최초 Cask 등록 → brew style 정렬 및 deprecated url verified 제거 → 제거된 --no-quarantine 대신 xattr 격리 해제 안내 반영 → v0.5.2 범프)
- **관측된 한계 및 미결 연구 질문**:
  - 배포 대상 앱(enclave-ssh-queue)이 Apple Developer ID 유료 인증서로 공증되기 전까지는 Homebrew에서 --no-quarantine 플래그가 제거됨에 따라 사용자가 최초 실행 전 xattr -dr com.apple.quarantine 명령으로 macOS Gatekeeper 격리 속성을 수동 해제해야 한다.
  - Apple Silicon(arm64) 및 macOS 14(Sonoma) 이상 환경만 지원하며, Intel(x86_64) Mac 및 구버전 macOS는 지원하지 않는다.
  - CI 워크플로는 Cask 파일의 Ruby 문법·스타일·메타데이터 감사만 검증하며, 실제 .app 실행과 Apple Secure Enclave 하드웨어 동작은 대상 앱 저장소 및 로컬 Mac에서 별도 검증해야 한다.
  - 현재 수록된 패키지는 enclave-ssh-queue 1종이며, 상위 릴리스 워크플로로부터의 자동 버전·해시 동기화는 HOMEBREW_TAP_TOKEN 비밀 변수 설정 여부에 의존한다.

### Cluster 5 - Knowledge-as-Code Core

#### `freeride` (실험 1·2 공통 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 근거 데이터 (Evidence Data) + 원시 데이터 (Raw Data) + 기반 환경·거버넌스 (Foundation/Governance))

- **역할 및 목적**: 보유 기술 원서 234권과 로컬 법령·규정·표준 코퍼스 649건(총 883건)을 17개 학습 트랙(독립 저장소 8곳 + 내장 스캐폴딩 트랙 9곳)의 결정론적 실행·단위 테스트 수련 과제(Kata)와 공식문서·표준·업스트림 소스 2트랙 참조 허브로 통합 관리하는 연합 워크스페이스(Federated Repositories for Extracting Every Reference Into Developer-Executed Katas)다. 동시에 ~/githubs 전 워크스페이스 품질 성숙도 캠페인(Phase 0~Phase 2 라운드 5b)의 원문 표준 스테이징, 15개 감사 보고서, 라운드별 결함 추이 실측 데이터를 보관하는 중심 아카이브 역할을 한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - Single Source of Truth (단일 정본) 스크립트 드리프트 게이트: doctree의 scaffold_templates/ 정준 템플릿과 16트랙 96개 scripts/*.sh 간 SHA-256 바이트 일치(96/96 0-drift)를 자동 검증(tests/test_track_fitness.py FF-01)
  - 무디스크 메모리 내 Abstract Syntax Tree (추상 구문 트리) 변이 엔진(tests/ast_mutation_engine.py) 및 셸 가드 변이 명세(ShellMutantSpec, 43종 변이 100% 사살)로 테스트 오라클 강도 측정(tests/test_track_mutation.py)
  - NIST SP 800-142 기반 2-way Pairwise (쌍대 조합) 커버링 배열(tests/pairwise_matrix.py)과 Hypothesis RuleBasedStateMachine + 표준 라이브러리 폴백 상태 기반 모델 검증(tests/test_track_stateful_pairwise.py)
  - 다중 셸(bash 3.2/5.3, zsh) 차분 테스트 및 변성(Metamorphic) 관계 검증(tests/test_track_differential_metamorphic.py)과 동시성·Time-of-Check to Time-of-Use (검사-사용 간 경쟁 상태)·시그널 카오스 주입 테스트(tests/test_track_concurrency_fault.py)
  - 정적·아키텍처 피트니스 게이트: ruff.toml(McCabe 복잡도 12 이하, 매개변수 7 이하, Google 독스트링·타입 힌트), shellcheck -S style, tests/shell_style_audit.py(셸 함수 65줄 이하·최상위 25줄 이하·축약어 금지), arch-fitness.py --strict, source-header lint --strict, cli-audit --strict
  - 2트랙 인제스천 불변 경계(book_local .book-sources/ 자동 갱신 금지 격리 vs external_ref .opensource/ SHA-256 검증 동기화) 및 Graphviz DOT(.svg + dot 코드 블록) 도식 규격 단일화
- **보유 원시 데이터 및 근거 산출물**:
  - layout.yaml: 19개 하위 컴포넌트 토폴로지, 2트랙 인제스천(book_local .book-sources/ vs external_ref .opensource/) 및 3개 레이아웃 프로필 규격 정의서
  - references/registry.yaml, references/index.json, references/OFFICIAL_DOCS_AND_SOURCES.md: doctree 라이브 스냅샷 포인터(2026-10-28.json) 기반 883건 서지·코퍼스, 70종 오픈소스·도서 부록, 75종 국제·국가 표준 마스터 색인
  - references/drive-staging/ (01-ietf-rfcs ~ 05-architecture-oop-design, MANIFEST.json, SHA256SUMS.txt): SHA-256 28/28 검증 완료된 IETF RFC·NIST·POSIX·PEP·학술 논문·아키텍처 원문 28종
  - references/quality-audits/2026-12-12-workspace-maturity/phase1a/ (15개 저장소·횡단 감사 보고서 및 SUMMARY_PHASE1A.md): 448건 적대적 엣지 케이스·1,262건 개명 대상·453개 고급 테스트 시나리오 원본 기록
  - references/quality-audits/2026-12-12-workspace-maturity/CITATION_TRACEABILITY.md 및 SOURCES_AND_DOWNLOADS.json: 보유 핵심 소프트웨어 공학 도서 36권 실경로 검증표 및 28종 표준 원문 추적성 매트릭스
  - references/quality-audits/2026-12-12-workspace-maturity/{metrics.jsonl, round-00-edge-refactor.md, round-01..05.{json,md}, round-05b-reconciliation.{json,md}, CHECKPOINT_AND_TODO.md}: 5라운드 Verifier/Fixer 실측 지표 및 재개 체크포인트 원시 로그
  - .opensource/(50개 항목, 49종 설치 소스 + index.json) 및 .book-sources/(8개 항목, 7종 판본 고정 도서 부록 + index.json)
- **핵심 기계 실측 및 정량 지표**:
  - 워크스페이스 토폴로지(layout.yaml): 총 19개 컴포넌트(doctree 컨트롤러 1 + dev-toolchain 심볼릭 링크 1 + handcrafted 트랙 17개: 독립 Git 저장소 8곳 + 내장 스캐폴딩 트랙 9곳)
  - 통합 참조 허브(references/index.json, schema_version 2): 총 883개 항목(Google Drive 스냅샷 234건 + 로컬 코퍼스 649건), 81개 정준 세부분야, 70개 업스트림·도서 소스(설치 56종 = 외부 오픈소스 .opensource/ 49종 + 링크 전용 14종 중 설치분, 로컬 판본 고정 도서 부록 .book-sources/ 7종), 국제·산업·국가 표준 문서 75종
  - Phase 0 원문 표준 스테이징(references/drive-staging/): 28종 원문 파일 SHA-256 28/28(100%) 일치 검증 완료
  - Phase 1A 전 워크스페이스 감사(SUMMARY_PHASE1A.md): 보고서 15종, 적대적 엣지 케이스 448건(Critical/P0 104건 · High/P1 199건 · Medium/P2 123건 · Low/P3 22건; 단일 저장소 13종 순합계 398건), 객체지향 모듈화 설계 단위 182개, 가독성 식별자 개명 대상 1,262건, 고급 테스트 7종 + ArchUnit 시나리오 453개(변이 76 · 상태기반 51 · 변성 83 · 차분 59 · 페어와이즈 50 · 결함·시그널 71 · 동시성 58 · ArchUnit 5항목/9규칙), claude 담당 저장소 후속 Draft 5장 발행
  - 트랙 스크립트 감사 전 기준선(audit-freeride-tracks.md): 16트랙 96개 scripts/*.sh의 project_scaffolder.py 일치율 0/96(0.0%, 3-Way 드리프트), Variant B reset.sh 병렬 4프로세스×15회 경쟁 실패율 68.3%(41/60 EACCES), macOS mktemp -d의 TMPDIR 무시로 인한 누수 테스트 거짓 양성 100%, SIGTERM 시 C++ 고아 프로세스 및 /bin/zsh 임시 폴더 누수 100%
  - Phase 2 라운드 1~5 누적 지표(metrics.jsonl): 라운드 1(Blocker 65 · Major 179 · Minor 43 · 수정 228 · 오탐 거부 1), 라운드 2(Blocker 26 · Major 163 · Minor 33 · 수정 180 · 오탐 거부 1), 라운드 3(Blocker 5 · Major 55 · Minor 87 · 수정 109 · 오탐 거부 2), 라운드 4(Blocker 24 · Major 118 · Minor 24 · 에이전트 오류 1 · 수정 125 · 오탐 거부 3), 라운드 5(Blocker 124 · Major 76 · Minor 16 · 수정 186 · 오탐 거부 1) — 5라운드 합계 828건 수정·8건 오탐 거부
  - 라운드 5b 정합성 마감 실측(round-05b-reconciliation.md): 16트랙 96개 scripts/*.sh 단일 정본 SHA-256 96/96(100%, 드리프트 0건) 복원, 9개 antigravity 명령줄 인터페이스 cli-audit --strict 45/45(100%) 통과, freeride 루트 테스트 61/61 OK(6개 파일 · def test_ 65건), 셸 가드 변이 43종 100% 사살 및 store_index_utils Abstract Syntax Tree 변이 사살률 90% 이상, freeride 루트 라운드 1~5 수정 합계 43건(R1 10 · R2 8 · R3 7 · R4 8 · R5 10 · 오탐 0건)
- **관측된 한계 및 미결 연구 질문**:
  - CHECKPOINT_AND_TODO.md 기준 Phase 2 라운드 6~10(동시성·유니코드·상태기반·알고리즘 서비스 거부·최종 레드팀), Phase 3 전역 최종 검증 및 claude 담당 5개 저장소 읽기 전용 누적 발견 149건 이상의 백로그 초안 인계, Phase 4 antigravity 저장소별 미커밋 작업 분리 점검 및 ai-antigravity 서명 커밋이 미완료 상태다(현재 freeride 루트 작업 트리 미커밋 항목 102건).
  - 루트 테스트 스위트(tests/test_track_scripts_and_indexes.py)에서 Java 단일 파일 실행(main.java/test.java)은 샌드박스 외부 Java Development Kit 접근 제약으로 제외되며, Hypothesis 미설치 환경에서는 시드 고정 표준 라이브러리 폴백 경로를 사용한다.
  - ast_mutation_engine.py는 최상위 동기 함수(ast.FunctionDef)의 1차 변이만 지원하며 클래스 메서드나 중첩 클로저 변이는 다루지 않는다.
  - 저작권 보호를 위해 원서 PDF(contents/)·중간 파싱 산출물(content_data/)·외부 오픈소스(.opensource/)·도서 부록(.book-sources/)·카타 README 및 스켈레톤은 .gitignore로 Git 추적에서 3중 격리된다.

#### `freeride/doctree` (실험 1·2 공통 · 실험 기구 (Instrument) + 근거 데이터 (Evidence Data) + 원시 데이터 (Raw Data) + 기반 환경·거버넌스 (Foundation/Governance))

- **역할 및 목적**: freeride 연합 워크스페이스의 중앙 Single Source of Truth (단일 정본) 컨트롤러 Command-Line Interface (명령줄 인터페이스)다. 무다운로드 Google Drive 메타데이터·SHA-256 스냅샷 및 18대 분야·81개 세부분야 결정론적 분류(Step 0), 다운로드 전·후 이중 PDF 보안 감사(audit), 3-Way 해시 동기화·배치·정준화(Step 1), 16개 트랙 96개 스크립트 단일 정본 스캐폴딩·순수 뼈대 초기화(Step 2), Apple Vision 광학 문자 인식 및 2단 시각 언어 모델 전사·9대 무인 자동 판정 규칙(R1~R9)·통합 섹션 중간 표현 검증(Step 3), 실습 카타·인간 검증 스니펫 생성(Step 4), 2트랙 공식문서·표준·업스트림 릴리즈 허브 관리(Step 5)를 총괄한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 결정론적 분류 및 무결성 우선(Fail-Safe) 가드: 추측 기반 자동 분류 금지(AGENTS.md·file_id 명시 매핑 전용), 엄격 YAML 중복 키·별칭 폭탄 차단(yaml_schema.py), 검증·보안 감사 실패 시 기존 스냅샷 1바이트 무변경 보존, 4대 외부 경계 단일 예외 계층(DoctreeBoundaryError) 및 Korea Standard Time (한국 표준시) 자정 롤오버 통제
  - 원자적 파일 입출력 및 동시성 제어(runtime_env/atomic_io.py): mkstemp(O_CREAT|O_EXCL) + fsync + os.replace 원자적 교체, fcntl.flock 배타 락, OAuth token.json 0o600 강제, macOS APFS Normalization Form D → Normalization Form C 경계 정규화, SafeHttpsRedirectHandler(HTTPS 강제·리다이렉트 시 인증 토큰 제거) 및 안전 tar 전개(경로 이탈·심링크·압축 폭탄 차단)
  - 다운로드 전·후 이중 PDF 위협 감사(pdf_threat_audit/): 원격 SHA-256 다중 위협 인텔리전스(VirusTotal v3 · MetaDefender v4 · AlienVault OTX v1, ThreatIntelProvider 프로토콜 주입) + 로컬 바이트 정적 스캐너(%PDF-/%%EOF O(1) 프레이밍, ISO 32000-1 #XX 16진 이스케이프 디코딩, /ObjStm zlib 압축 스트림 해제 후 6종 위험 실행 태그 탐지)
  - 9대 무인 자동 판정 규칙(pipeline/verify_rules.py RuleId R1~R9) 및 원본 5대 동일성 검증: 디지털 원본·코드 대조(R1~R2), 고신뢰 앵커 보존(R3), 읽기 순서 단조성(R4: Kendall tau_b · NID · LIS), 워터마크·반복 환각 차단(R5), 다언어 구문·호모글리프 오타 진단(R6), 표 2D 그리드·수치 보존(R7: DePlot RNSS), LaTeX 수식 무결성(R8), 그림 스키마 보존(R9)과 2단 시각 언어 모델 어휘 보존율(lexical_diff.py) + 1회 국소 자기교정 루프(two_stage_vlm.py)
  - 자동화된 아키텍처 피트니스 및 테스트 피라미드: tests/runtime_env/test_workspace_settings.py에서 Abstract Syntax Tree (추상 구문 트리)로 전 루틴 65줄·7매개변수·3중첩 이하, 전 도메인 클래스 __slots__/slots=True, 1:1 src/tests 대칭, 순환 임포트 0건 강제; 분기 커버리지 100.00% 강제(fail_under=100), pytest-bdd 한글 Gherkin 5종, 14종 CLI 골든 종단간 트랜스크립트, Hypothesis 속성 기반 테스트, Ruff(McCabe 7 이하)·Vulture·arch-fitness·mut-audit(17개 모듈 95.20%) 적용
  - 외재화 정준 스캐폴드 템플릿(runtime_env/scaffold_templates/): 16개 트랙 96개 scripts/*.sh의 단일 정본을 관리하고 verify_project_scaffold()와 project_resetter.py 보호 경로 가드로 워크스페이스 구조 드리프트와 외부 경로 삭제를 원천 차단
- **보유 원시 데이터 및 근거 산출물**:
  - config/{category_tree.yaml, content_category_map.example.yaml, local_corpus_map.yaml, project_layout_profiles.yaml}: 18대 분야·81개 세부분야 정준 분류 트리, 로컬 코퍼스 매핑, 프로젝트 레이아웃 프로필 정의서
  - snapshots/2026-10-{21,22,27,28}.json: Google Drive 전체 PDF 메타데이터·SHA-256 일별 스냅샷 4회분(232~234건, .gitignore 격리) 및 .vt_cache.json / .local_contents_cache.json 캐시 스키마
  - docs/VERIFIED_LIBRARY_CATALOG.md: 234권 전체 로컬 PDF 앞·뒤 판권지 Apple Vision 광학 문자 인식 실물 대조 서지·ISBN-13/DOI/arXiv·소장 시점 재검증 대장(111,056쪽, 62.08 GiB)
  - backlog/decisions/decision-1..3: 초기 PDF→Markdown 파이프라인 폐기 및 목록 대장 전환(decision-1), OAuth 테스트 모드 수동 실행(decision-2), 고정 분류 트리·파일 ID 배정 원칙(decision-3) 아키텍처 결정 기록
  - backlog/drafts/draft-1: 2단 시각 언어 모델·광학 문자 인식 파이프라인 100쪽 대응표본(two_stage_eval_100p.json)의 오류 증폭률(EAR) 잔존 및 17.7% invalid 생존자 편향 문제 분석 초안
  - tests/ 내 선언형 테스트 명세 4종(doctree_workflows.feature, cli_golden_transcripts.yaml, drive_api_cassettes.yaml, http_cassettes.yaml) 및 .quality-gates.json / .quality-gates-baseline.json, docs/screenshots/*.svg(9종 실행 화면 캡처)
- **핵심 기계 실측 및 정량 지표**:
  - 코드베이스 1:1 대칭 규모: 7개 도메인 패키지, 소스 모듈 51개(초기화 파일 제외) ⟷ 테스트 파일 51개(def test_ 484건; README 기준 349개 테스트·6,352 구문·1,896 분기 커버리지 100.00%; 라운드 5b 기준 오프라인 pytest 552 passed · unittest 105 OK; Phase 1A 감사 기준 소스 16,943줄 · 테스트 12,186줄)
  - Command-Line Interface (명령줄 인터페이스) 서브커맨드 19종, ExternalBoundary 외부 경계 4종, 선언형 테스트 명세 4종(한글 Gherkin 시나리오 5건, 골든 종단간 트랜스크립트 14건, Drive API 카세트, 위협 인텔리전스 HTTP 카세트)
  - 고정 분류 체계 및 스냅샷 원장: config/category_tree.yaml 18개 대분야 · 81개 세부분야, snapshots/ 4회 일별 스냅샷(2026-10-21: 232권 → 2026-10-22/27/28: 234권)
  - 실물 서지 재검증 대장(docs/VERIFIED_LIBRARY_CATALOG.md): 234/234건(총 용량 62.08 GiB / 63,573.1 MB · 111,056쪽), ISO 2108 Modulo-10 체크디지트 100% 통과 ISBN-13 단행본 211건(판권지 실물 Apple Vision 광학 문자 인식 직접 대조 206건 + 교차 검증 5건), DOI/arXiv 논문 13건, 비-ISBN 디지털 검증 10건, 전자책 열람·발급 스탬프 직접 확인 42건
  - 품질·피트니스 기준선: pyproject.toml 분기 커버리지 fail_under = 100, Ruff McCabe 순환 복잡도 7 이하 · 분기 7 이하 · 매개변수 7 이하 · 문장 50 이하, Vulture 신뢰도 60 이상, Code Complete 2 루틴 길이 65줄 이하 · 중첩 3단 이하, .quality-gates-baseline.json FF-05 기준선 28건
  - 변이 테스트 및 성숙도 캠페인 실측: 라운드 5b 슬라이스 R04-S14(pdf_threat_audit 3 + reference_hub 5 + doctree_cli 9 = 17개 모듈) 변이 사살률 79.52%(1,227/1,543) → 95.20%(1,469/1,543, 전 모듈 88.89% 이상); 라운드 1~5 총 85건 실증 수정(R1 23 · R2 20 · R3 8 · R4 11 · R5 23 · 오탐 0건); Phase 1A 적대적 엣지 케이스 40건(Critical 10 · High 16 · Medium 11 · Low 3) 및 개명 88건 도출
  - 2단 시각 언어 모델·광학 문자 인식 파이프라인 계측 수치(backlog/drafts/draft-1, 100쪽 대응표본 two_stage_eval_100p.json): 합성 오타 구간 Error Amplification Rate (오류 증폭률) 0.00%(0/763)이나 주입 927건 중 164건(17.7%)이 앵커 매칭 실패(status == 'invalid')로 분모 탈락, 실제 광학 문자 인식 대조 구간 Error Amplification Rate 0.26%(1/380) 잔존
- **관측된 한계 및 미결 연구 질문**:
  - 미해결 연구 과제(backlog/drafts/draft-1): 2단 Vision Language Model (시각 언어 모델)·Optical Character Recognition (광학 문자 인식) 파이프라인에서 (1) 실제 대조 구간 Error Amplification Rate (오류 증폭률) 0.26%(1/380) 및 도해 라벨 불일치 잔존, (2) 합성 실험 주입 927건 중 164건(17.7%)의 status == 'invalid' 탈락으로 인한 생존자 편향(문맥 변조형 오류 증폭 은닉 가능성) 및 Worst-Case Error Amplification Rate 상한 미계측, (3) copyrisk.py의 Page All-Clear 지표(f_acc)가 status != 'copied'만 검사해 status == 'other' 오류 페이지를 통과시키는 결함.
  - Google OAuth 2.0 테스트 모드(backlog/decisions/decision-2) 사용으로 refresh token이 7일마다 만료되어 수동 재인증(doctree auth)이 필요하며 무인 주기 실행은 범위 밖이다.
  - verify_rules.py의 C/C++/Java/TypeScript/SQL 코드 구문 검증은 외부 컴파일러를 실행하지 않고 괄호·문자열·주석 균형 규칙으로 판정한다.
  - two_stage_vlm.py의 실제 Gemini 호출에는 선택 의존성 google-genai와 GEMINI_API_KEY 환경 변수가 필요하며, test_workspace_settings.py의 권한 거부 장애 테스트(chmod 0o000)는 root 권한 환경에서 건너뛴다.
  - VERIFIED_LIBRARY_CATALOG.md의 종이책 스캔본 구매·소장 시점은 서점 결제 영수증 부재로 [최신 쇄 발행일 ~ PDF 스캔/입고일] 구간으로만 추정된다. 또한 Phase 2 작업 트리 미커밋 항목 130건이 Phase 4 커밋 대기 상태다.

#### `dev-tools/omnivim` (실험 1·2 공통 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 실험 기구 (Instrument) + 검증 대상 워크로드 (Target Workload))

- **역할 및 목적**: Drew Neil의 《Practical Vim, Second Edition》 123개 팁에 모던 플러그인 11개와 크로스 통합 개발 환경 실무 시나리오 10개를 결합한 144개 자가완비형 실습 카타와 JetBrains·Visual Studio Code·Vim·Neovim 단축키 단일 정본(configs/) 배포 툴킷이다. 아울러 Command-Line Interface (명령줄 인터페이스)·Model Context Protocol (모델 컨텍스트 프로토콜) JSON-RPC 2.0 stdio 서버·macOS Computer Use GUI 브리지의 3계층 에이전트 인터페이스와 헤드리스 Neovim 자동 풀이·0.1초 Unified Diff 채점 폐쇄 루프를 제공하며, 헥사고날 아키텍처와 4중 샌드박스·변이 테스트로 에이전트 제어 안전성을 검증하는 핵심 워크로드다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 헤드리스 Neovim 0.12 4중 제한 모드 샌드박스(scripts/omnivim_core/adapters/neovim_runner.py): (1) Python 사전 키스트로크·Ex 명령 검증(수정 Enter·<BS>·"=·<C-w><count>f/gF/i/d·:g!/:global!·..·조상 심링크·*.bak 차단), (2) Lua autocmd(CmdlineLeave·BufReadPre·BufWritePre·FileReadPre·FileWritePre·Filter*·SourcePre·TermOpen) 및 위험 키 매핑 차단, (3) Lua/Vim API(vim.cmd·vim.api·vim.fn·os·io·dofile·load·require) 잠금, (4) 최소 허용 환경 변수·임시 작업 디렉터리 격리 및 Tip 34(:%!sort) 정확 일치 한정 정책(ExecutionPolicy)
  - 엄격 RFC 8259 / JSON-RPC 2.0 / Model Context Protocol 코덱·라우터(interfaces/mcp_protocol.py): 1 MiB 라인 상한, NaN/Infinity·중복 키·UTF-16 단독 서로게이트 거부, id 없는 Notification 무응답 준수, practice.* 2단 디렉터리·*.bak 격리, 통합 개발 환경 앱 화이트리스트, CWE-209 내부 예외 은닉 및 ASCII 안전 -32603 복구
  - 5계층 헥사고날 아키텍처(Ports & Adapters, scripts/omnivim_core/ 36모듈): 도메인 값 객체(SafePracticePath, ExecutionPolicy, ExitCode)·포트(PracticeFileStore, FileLockManager, ExternalCommandRunner, HeadlessEditorRunner, GuiAutomationBridge)·어댑터 분리로 테스트 시 실제 호스트·IDE 부작용 차단
  - 동시성·원자성·심링크 경계 제어: fcntl.flock 기반 LOCK_SH(채점)/LOCK_EX(복원·풀이) 잠금(flock_lock_manager.py), 임시 파일 fsync + os.replace 원자적 교체(atomic_file_store.py), 전체 경로 세그먼트 심링크 검사(has_symlink_component) 및 FIFO O_NONBLOCK 방어
  - 7대 고급 테스트 + 아키텍처 피트니스 함수(tests/test_advanced_quality.py 및 변이 전용 스위트 4종): <=65줄·<=7매개변수·<=3중첩·순환 임포트 0건·Python 3.9 호환 자동 피트니스, 표준 라이브러리 Abstract Syntax Tree 변이 테스트(>=85~90%), Hypothesis RuleBasedStateMachine, 변성 6관계, 다중 Python(3.9.6 vs 3.14)/다중 셸 차분 4오라클, 2-way 페어와이즈, 실 헤드리스 Neovim 샌드박스 탈출 실증 회귀(test_sandbox_shell_lua_regressions.py) 및 지속적 통합 144/144 자율 풀이 게이트
- **보유 원시 데이터 및 근거 산출물**:
  - practice/ch01..ch22 (22개 챕터 · 144개 팁 자가완비형 4-파일 모듈) 및 official_sources/ (원서 공식 예제 소스, 공개 추적 제외)
  - configs/{jetbrains, vscode, practical_vim, ideavim, vim, nvim}/: 크로스 통합 개발 환경(JetBrains 20여 프로필 · Visual Studio Code · Vim · Neovim) 단축키 단일 정본 설정 파일 모음
  - AI_AGENT_INTERFACE.md, AGENTS.md, PROJECT_STRUCTURE.md, PRACTICAL_VIM_MAP.md, JETBRAINS_VIM_KEYMAP_PRACTICE.md, PRACTICE_GUIDE.md: 3계층 에이전트 연동 규격, 144팁 색인, 5단계 폐쇄 루프 가이드
  - .github/workflows/ci.yml: macOS GitHub Actions에서 install.sh · verify_all.sh · 144/144 자율 solve_tip 감사 · audit_all.py(81항목)를 실행하는 지속적 통합 정의서
  - tests/ 8개 고급 검증 스위트(test_advanced_quality.py, test_application_and_audit_mutation.py, test_aux_adapters_and_cli_mutation.py, test_core_adapters_mutation.py, test_domain_and_mcp_mutation.py, test_idempotency_and_properties.py, test_round5_security_regressions.py, test_sandbox_shell_lua_regressions.py)
- **핵심 기계 실측 및 정량 지표**:
  - 실습 코퍼스 규모: 22개 챕터 · 144개 자가완비형 4-파일 실습 모듈(《Practical Vim 2판》 123팁 + 모던 플러그인 11개 + 크로스 통합 개발 환경 실무 시나리오 10개), Neovim 0.12 기준 144/144 자동 풀이(solve_tip) 100% 통과
  - 아키텍처·감사·테스트 규모: 5계층 헥사고날 코어(scripts/omnivim_core/) 36개 모듈, 환경 전수 감사(EnvironmentAuditService) 9개 독립 전략 · 81개 세부 항목, 테스트 파일 8개 · def test_ 120건
  - Phase 1A 감사 및 변이 사살률 개선 실측: 적대적 엣지 케이스 18건(Critical 4 · High 8 · Medium 6), 모듈화 대상 17개(→36개 세부 모듈), 식별자 개명 62건(Python 46 · Shell 12 · Lua 4), 고급 테스트 시나리오 26개; 사전 변이 파일럿에서 0.0%였던 mcp_server.py(WA-01)와 저조했던 도메인·어댑터·CLI 모듈(practice_service 30.86%, scaffold_service 63.74%, tip_resolver 53.62%, audit/* 15.52%, 보조 어댑터 24.18%~30.26%, cli_check_reset·cli_omnivim·cli_practice 0.0%)을 mut-audit.py 기준 85% 이상(도메인 90% 이상)으로 끌어올림
  - Phase 2 라운드 1~5 누적 수정 실측: 총 84건 실증 수정(R1 27 · R2 18 · R3 9 · R4 11 · R5 19 · 오탐 거부 0건), Round 5 보안·견고성 회귀 19건(tests/test_round5_security_regressions.py) 전수 통과
  - 프로토콜·자원 한도 상수: Model Context Protocol stdio 단일 라인 상한 1 MiB(MAX_MCP_LINE_BYTES = 1,048,576바이트), 지원 Model Context Protocol 버전 3종(2025-06-18, 2025-03-26, 2024-11-05), MCP 제공 도구 6종, Computer Use GUI 액션 8종
- **관측된 한계 및 미결 연구 질문**:
  - 저작권 준수 정책(README.md): 원서 공식 예제 코드(official_sources/), 팁 메타데이터 원본(scripts/data/all_tips.py), 원서 예제와 동일한 실습 파일 본문은 공개 저장소 추적에서 제외되어 있으며 사용자가 출판사 공식 예제를 별도 확보해야 한다.
  - Neovim 0.12에서 전통적 Vim의 -Z(제한 모드) 플래그가 제거되었으므로, neovim_runner.py는 Python 키스트로크 사전 검증 + Lua autocmd + Lua/Vim API 잠금 + 최소 환경 변수 격리의 4중 소프트웨어 샌드박스로 제한 모드를 대체 구현한다.
  - Model Context Protocol 서버(mcp_protocol.py)는 2025-06-18 명세에 따라 줄 단위 단일 JSON-RPC 2.0 요청만 지원하며, 배치 배열([ ... ])과 Content-Length 헤더 프레이밍은 의도적으로 거부한다.
  - Computer Use GUI 브리지(scripts/computer_use.py)와 install.sh/ci.yml의 통합 개발 환경 설정 경로(~/Library/Application Support/...)는 macOS 전용이다. 또한 audit_all.py는 실제 $HOME 배포 설정을 점검하므로 install.sh 미실행 환경에서는 홈 설정 항목이 실패로 보고된다.
  - OS 커널 수준 ENOSPC 장애와 macOS osascript GUI 창 주입은 호스트 부작용 방지를 위해 테스트에서 모킹·격리 PATH 스텁으로 시뮬레이션하며, 현재 Phase 2 작업 트리에 미커밋 항목 26건이 Phase 4 커밋 대기 중이다.

#### `freeride/coding-style-refactoring-principles` (결과물·검증 대상 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 원시 데이터 (Raw Data) + 검증 대상 워크로드 (Target Workload))

- **역할 및 목적**: 소프트웨어 공학·클린 코드·리팩터링·객체지향 설계·단위 테스트 분야 핵심 원서 35권을 보관하고(contents/), 이를 다국어(C++, TypeScript, Java, Python) 실행·단위 테스트 카타와 AI 코딩 어시스턴트 주입용 범용 규칙 세트(context/UNIVERSAL_CODING_RULES.md 등)로 지식 코드화하는 freeride 대표 트랙 저장소다. 전 워크스페이스 품질 감사(CITATION_TRACEABILITY.md)에서 인용하는 핵심 소프트웨어 공학 도서 18종(BK-01, BK-02, BK-05~20)의 1차 서지 원천이자, 사설 변이 오라클의 거짓 100% 사살 착시를 실-스위트 55/55 변이 테스트로 교정한 트랙 스크립트 검증 워크로드다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 실-스위트 변이 테스트(tests/test_script_mutations.py): 사설 오라클을 배제하고 격리된 SCRIPTS_DIR 패치로 실제 행동 unittest 스위트를 직접 구동해 55종 비등가 셸 변이(POSIX set -e 오류 은폐 7종 포함)의 100%(55/55) 사살과 무변이 음성 대조군 통과를 강제
  - doctree Single Source of Truth (단일 정본) 드리프트 차단 및 아키텍처 피트니스(tests/test_advanced_quality.py): scripts/*.sh 6종의 doctree 정준 템플릿 바이트 일치 검증, arch-fitness.py --strict(Tarjan 강한 연결 요소 순환 탐지 및 FF-01~FF-07), source-header lint --strict, shellcheck -S style, cli-audit --strict, ruff check --no-cache 적용
  - 동시성·Time-of-Check to Time-of-Use (검사-사용 간 경쟁 상태)·보안 결함 주입 검증: 8프로세스 동시 reset/C++ 컴파일, 심링크 스왑 경합, SIGTERM/zsh ZERR 무누수, CWE-59/22 조상·형제접두·말단 심링크 및 ../ 탈출 차단, OpenJDK JEP 330 @argfile 방어, SQL 주석 제거·단어 경계 검증, FIFO O_NONBLOCK 방어, 대소문자 무관 *.bak 격리 검증
  - 상태 기반 모델·차분·변성·속성 기반 테스트: Hypothesis RuleBasedStateMachine + 시드 고정 표준 라이브러리 폴백(test_stateful_workspace.py 12단계 워크스페이스 수명주기 불변식), 다중 셸 차분·변성 테스트(test_differential_and_metamorphic.py), 2회 연속 실행 바이트·권한(0755/0644) 멱등성 및 TMPDIR 무누수 검증(test_scripts_idempotency.py)
  - HEAD 기준 AI 코딩 어시스턴트 주입용 규범 제어(context/UNIVERSAL_CODING_RULES.md, .cursorrules, .github/copilot-instructions.md, module_01..04*.md): 테스트 없는 리팩터링 금지, 리팩터링 내성 우선, Fail-Fast, 오용 방지 도메인 타입, 레거시 접합부(Seam) 공략 등 5대 골든 룰을 에이전트 컨텍스트로 표준화
- **보유 원시 데이터 및 근거 산출물**:
  - contents/ (35개 원서 PDF 디렉터리, .gitignore 격리): Code Complete 2, 리팩터링 2판, 오브젝트, 클린 소프트웨어, 만들면서 배우는 클린아키텍처, 도메인 주도 개발 시작하기, 실용주의 프로그래머, 레거시코드활용전략, 굳코드 배드코드, 읽기 쉬운 코드, 켄트 벡의 Tidy First, 테스트 주도 개발, 유닛 테스팅 단위 테스트, 자바와 JUnit을 활용한 실용주의 단위 테스트, JUnit in Action 3판, 엔터프라이즈 애플리케이션 아키텍처 패턴, 패턴을 활용한 리팩토링, 디자인 패턴의 아름다움, 서비스 디자인 패턴 등 35권
  - .opensource/BOOK_OSS_MAP.json 및 .opensource/MANIFEST.json: 35권 도서와 7개 버전 고정 오픈소스 저장소(junit5, googletest, jmeter, spring-framework, spring-boot, hibernate-orm, cpython) 간 매핑 원장
  - Git HEAD(317f902) 스냅샷 산출물: 9대 명저 501개 다국어 카타(practice/ 1,558파일), 범용 AI 컨텍스트 뱅크(context/UNIVERSAL_CODING_RULES.md, .cursorrules, .github/copilot-instructions.md, context/modules/module_01..04*.md), AGENTS.md, CHEATSHEET.md
  - .doctree-track.yaml (track: coding-style-refactoring-principles, target_lang: cpp, content_langs: [cpp, ts, java, py]), scripts/{run,test,reset,locate,snippets,help}.sh (doctree 단일 정본 6종)
  - tests/ 6개 고급 검증 모듈(script_test_support.py, test_advanced_quality.py, test_differential_and_metamorphic.py, test_script_edge_guards.py, test_script_mutations.py, test_scripts_idempotency.py, test_stateful_workspace.py)
- **핵심 기계 실측 및 정량 지표**:
  - 원문 서지 및 오픈소스 바인딩 규모: contents/ 원서 PDF 35권, .opensource/BOOK_OSS_MAP.json 및 MANIFEST.json 기반 버전 고정 오픈소스 7종(junit5 r5.11.4, googletest v1.15.2, jmeter v5.6.3, spring-framework v6.2.1, spring-boot v3.4.1, hibernate-orm 6.6.4, cpython v3.12.13) 35권 전수 바인딩
  - 커밋 HEAD(317f902) 지식 코드화 규모: 9대 소프트웨어 공학 명저 · 177개 장 · 다국어(C++17/20, TypeScript, Java, Python) 501개 실습 카타(practice/ 1,558개 파일: Code Complete 2 87개, 굳코드 배드코드 69개, 리팩터링 2판 74개, 패턴을 활용한 리팩터링 29개, 레거시 코드 활용 전략 70개, 테스트 주도 개발 47개, 단위 테스트 32개, 실용주의 단위 테스트 47개, JUnit in Action 3판 46개 + 10_refactoring_katas) 및 범용 AI 컨텍스트 뱅크 7개 파일(context/)
  - 실-스위트 변이 테스트 실측(tests/test_script_mutations.py): 기존 사설 오라클 프로브(31개)가 100% 사살로 위장하며 은폐했던 실제 행동 스위트 사살률 45.45%(10/22, 생존 12건)를 적발·제거하고, 실제 unittest 행동 스위트 직접 실행으로 55종 비등가 셸 변이(기본 48종 + 라운드 5 reset.sh POSIX set -e Fail-Closed 7종) 55/55(100.0%) 사살 달성
  - 현재 테스트·게이트 통과 지표(round-05b-reconciliation.md): tests/ 6개 모듈 64/64 테스트 통과(def test_ 64건), 아키텍처 피트니스(arch-fitness.py --strict, FF-01~FF-07) 8/8 통과, scripts/*.sh 6종 doctree 단일 정본 SHA-256 6/6 일치(드리프트 0건), shellcheck -S style · ruff check --no-cache · source-header lint --strict 오류 0건
  - Phase 2 라운드 1~5 수정 실측: authorized 범위(scripts/*.sh 및 tests/) 내 8건 실증 수정(R1 2 · R2 2 · R3 2 · R4 1 + 범위 외 오탐 1건 거부 · R5 1) 및 현재 작업 트리 미커밋 항목 1,625건(기존 501카타·컨텍스트 뱅크의 doctree 스캐폴드 초기화 변경분 포함)
- **관측된 한계 및 미결 연구 질문**:
  - 현재 작업 트리와 HEAD(317f902) 간 대규모 괴리(미커밋 1,625건): doctree scaffold handcrafted --reset 적용 상태로 인해 HEAD에 있던 501개 다국어 카타(practice/ 1,558파일), 범용 AI 컨텍스트 뱅크(context/ 7파일), AGENTS.md/CHEATSHEET.md가 작업 트리에서 삭제 대기 상태이며 content_data/·practice/·tips/가 비어 있어 Phase 4 커밋 전 기존 작업분과 캠페인 변경분의 엄밀한 분리·재생성 판단이 필요하다.
  - 테스트 스위트(tests/test_scripts_idempotency.py 등)는 격리 실행 환경에서 JVM 및 외부 JavaScript/TypeScript 런타임을 직접 기동하지 않고 격리 PATH 스텁으로 위임 계약만 검증한다.
  - tests/test_script_mutations.py의 55종 변이는 셸 스크립트의 실행 가능한 N번째 일치 구문을 치환하는 정적 텍스트 변이 방식이며 동적 코드 생성 경로는 다루지 않는다.
  - test_stateful_workspace.py는 격리 임시 디렉터리에서 Python 카타 중심으로 12단계 상태 전이를 검증하며, 다중 프로세스 경합은 별도 모듈(test_advanced_quality.py)에 분리되어 있다.

### Cluster 6 - Handcrafted Language and DB Tracks

#### `freeride/handcrafted-python` (실험 1·2 공통 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 실험 기구 (Instrument) + 원시 데이터 (Raw Data) + 근거 데이터 (Evidence Data) + 검증 대상 워크로드 (Target Workload))

- **역할 및 목적**: 파이썬 및 인공지능 핵심 개념을 손코딩 실습(Kata)과 pytest 테스트로 체득하는 지식 코드화 워크스페이스이자, 원서 PDF 광학 문자 인식(Optical Character Recognition)·시각-언어 모델(Vision-Language Model) 2단 분리 전사·무인 검증 실험 기구와 5계층 품질 게이트(Gate 1~5)를 통과한 검증 정답지 표준 계약(golden_pack.v1.json) 및 오염 대조군(polluted_control.v1.json)을 외부 폐루프 실험 계층에 공급하는 모듈이다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 5계층 실습·정답지 품질 게이트(Gate 1~5): Gate 1 정적·보안 검증(ast.parse, 6줄 이상, 함수/클래스 필수, eval/exec/shell=True/네트워크·비결정 입출력 차단, synth_gate.py), Gate 2 리터럴 정규화 추상 구문 트리(Abstract Syntax Tree) SHA-256 지문 기반 0% 중복 및 보일러플레이트 격리(dedup.py), Gate 3 격리 임시 디렉터리 main.py 실실행 출력 캡처 및 pytest 통과(synth_gate.py), Gate 4 공용 mut-audit.py(--sandbox shadow) 기반 추상 구문 트리 변이 살해율 80% 이상 검증(mutation_gate.py), Gate 5 사람 승인 상태 머신(PENDING_REVIEW → VERIFIED → OUTDATED 자동 변조 강등) 및 불변 SHA-256 봉인 계약 내보내기·실패 닫힘 검증(golden_registry.py, golden_pack.py)
  - 2단 분리 시각-언어 모델 전사·검증 게이트: Stage 1-B 평문 복원 + Gate 1(R1~R5 평문 순수성) → Stage 2 마크다운 조립 + Gate 2(어휘·수치 보존 Lexical Diff + R6~R9 구문·표·수식·도해 구조 검증 + 비퇴행 가드 No-Rule-Regression Guard + 삭제 꼼수 차단) + 불합격 페이지 .failed.md 격리(Quarantine) 및 Zero-Vision 우선/선택적 이미지 재참조 감사 로그(visual_consult_log, escalation_log)
  - 고급 소프트웨어 품질 검증 7종 + 아키텍처 피트니스 테스트 스위트(scripts/tests/test_advanced_quality.py 및 test_mut_*.py): 추상 구문 트리 변이 테스트(코어 모듈 85% 이상 기준), Hypothesis RuleBasedStateMachine 상태 기반 모델 테스트, 변형 관계(Metamorphic) 테스트, 진입점·오라클 차분(Differential) 테스트, 2-way 쌍대 조합(Pairwise) 테스트, ENOSPC/EACCES/SIGPIPE/SIGINT/HTTP 카오스 결함 주입 테스트, 파일 배리어 기반 다중 프로세스 동시성 및 심링크 검사 시점-사용 시점 경쟁 조건(TOCTOU) 테스트, Code Complete 2 한도(루틴 65줄 이하, 매개변수 7개 이하, 중첩 3단 이하, 순환 복잡도·팬아웃·Python 3.9 호환·순환 임포트 0건·명명 규칙 FF05) 아키텍처 피트니스 함수
  - 원자적 파일 쓰기 및 멱등성 제어(atomic.py): 임시 파일(.tmp.<pid>) + fsync + os.replace 원자적 교체, 체크포인트 스킵, 학습자 코드 덮어쓰기 방지, 표준 종료 코드(0/1/2/3/130) 및 실패 시 즉시 중단(Fail-Fast), doctree 표준 6대 디렉터리·스니펫 브리지(doctree_bridge.py), source-header 헤더 린트(.source-header.json) 및 ruff 정적 분석(E/F/W/B/I)
- **보유 원시 데이터 및 근거 산출물**:
  - sample/FINAL_EXPERIMENT_REPORT.md 및 sample/reports/two_stage_eval_100p.json, two_stage_eval_20p.json (100쪽·20쪽 2단 분리 대응표본 재실험 최종 보고서 및 원본 집계 JSON)
  - sample/round0/, sample/pro_round0~2/, sample/flash_round1~5/ (각 라운드 manifest.json, results_ab.json, results_B.json, results_strict.json, run_strict.json, report_*.md — 표본 원문 페이지는 .gitignore 제외)
  - docs/MASTER_REFERENCE_AND_EXPERIMENTS.md (통합 아키텍처, 13대 시나리오, 40대 서브에이전트 감사 이력, Pro 46쪽·Flash 100쪽 베이스라인 및 8대 한계·19대 예외 기록) 및 실험방법참고.md (학술 문헌 82편 × 코드베이스 라인 3중 추적 매핑표)
  - golden_registry.json (151개 활성 항목의 변이 살해율·코드 SHA-256 해시·승인 상태 기록, 로컬 전용), exports/golden_pack.v1.json (VERIFIED 88개 항목 SHA-256 봉인 팩), exports/polluted_control.v1.json (UNVERIFIED_CONTROL 40개 항목 부정 대조군 팩), exports/golden_review_sheet.md
  - contents/_audit_20_passes_report.json (15권 18,179개 항목 대상 20단계 코스웨어 감사 전수 보고서) 및 audit_report.txt (15권 18,179개 항목 구문·린트·테스트 감사표)
  - 로컬 코퍼스 원시 데이터: contents/ (도서 26개 디렉터리, 전사 실험 모집단 13권 N=7,344쪽), content_data/ (활성 섹션형 중간 표현 151개), content_data_pending/ (무손실 격리 보류 항목 18,028개), practice/ (자체 집필 공개 2개 트랙 39개 + 선별 상용 3개 트랙 112개), .opensource/MANIFEST.json 및 BOOK_OSS_MAP.json (26권 × 11개 오픈소스 저장소 바인딩), .book-sources/ (4개 원서 공식 코드 저장소)
- **핵심 기계 실측 및 정량 지표**:
  - 저장소 규모: git 추적 파일 411개(커밋 22개), scripts/handcrafted/ 코어 패키지 97개 파일, scripts/tests/ 12개 모듈에 pytest 테스트 251개 수집
  - 실습 코퍼스 및 중복 정제 실측: 15권 기준선 18,179개 항목(audit_report.txt 및 20단계 감사 283.87초, 잔존 기계적 스텁 0건) 중 규칙 폴백 보일러플레이트 16,992건(93.5%, 65개 템플릿/46개 심볼 목록) 탐지 후 총 18,028건을 content_data_pending/로 무손실 격리, 활성 content_data/ 151개(자체 집필 공개 39개 + 선별 업그레이드 112개) 유지
  - Gate 4~5 정답지 레지스트리 및 팩 실측: golden_registry.json 151개 항목(VERIFIED 88개, PENDING_REVIEW 63개; 변이 살해율 최소 0.0%, 최대 100.0%, 평균 70.92%, 80% 이상 88개), exports/golden_pack.v1.json(verified_golden 88개, 기준 80.0% 이상), exports/polluted_control.v1.json(unverified_control 40개, 기준 0.0%)
  - 2단 분리 전사 대응표본 재실험 실측(100쪽, flash_round1~5, 동일 검증기 오프라인 재채점): Gate 1 페이지 100.0%(100/100)·유닛 100.00%(4,660/4,660), Gate 2 페이지 89.0%(89/100)·유닛 99.69%(4,886/4,901, 11쪽 15건 실패) vs 기존 방식 A 90.0%(90/100)·방식 B 90.0%(90/100)(McNemar 정확 p=0.8750); 합성 베낌률 0.13%(1/763)·오류 증폭률 0.00%·실제 베낌률 7.11%(27/380); Stage 2 Zero-Vision 66.0%(66/100, 이미지 재참조 이벤트 43건, 역추적 1건 해결); 어휘 보존율 99.98%·수치 보존율 100.00%; 평균 2.13회 호출·6,095토큰·18.5초/쪽
  - 역사적 단일패스 베이스라인 실측: Pro 모델(gemini-3.1-pro-preview) 46쪽·250회 호출(250 RPD 차단), Flash 모델(gemini-3.8-flash) 100쪽·500회 호출(쿼터 차단 0건), 합계 146쪽·750회 호출; 모집단 13권 N=7,344쪽, 본 실험 설계 30라운드 × 50쪽 = 최대 1,500쪽(p0=98%, p1=99.5%, alpha=0.0005, 최악 집단·하위 25% 조건부 위험가치 85% 이상)
  - 코드베이스 변이 테스트(mut-audit.py --sandbox metapath --min-score 85) 실측: atomic+runner 90.73%, courseware_audit 6개 모듈 91.78%~100.00%(models 100%, engine 100%, corpus 98.31%, verifier 95.45%, passes 95.43%, writer 91.78%), metrics 6개 모듈 87.15%~100.00%(scorer 100%, document 96.81%, code 94.78%, latex 92.49%, table 89.29%, text 87.15%), services/cli/domain 주요 모듈 94.59%~100.00%, statistics 8개 모듈 87.38%~100.00%
- **관측된 한계 및 미결 연구 질문**:
  - 루트 README.md 상단에 광학 문자 인식·시각-언어 모델 2단 전사 검증 실험과 검증 정답지 기반 폐루프(Closed-Loop) 코드 생성·리뷰 환류 실험이 모두 '실험 설계 중 (보류 / 재설계 대기)' 상태로 명시됨
  - docs/MASTER_REFERENCE_AND_EXPERIMENTS.md 1행에 연구자 열린 질문("이 실험이 타당한 실험인지 모르겠다 나는 아직도....")이 직접 기록되어 있으며, 사람이 타이핑·검수한 정답지(Human Ground Truth) 없이 대리 규칙 검증(R1~R9)과 상호 대조만으로 전사 품질을 증명하려는 설계의 타당성이 근본 한계로 명시됨
  - 전사 실험 8대 근본 한계: ① 인간 정답지 부재, ② 광학 문자 인식 기준점 자체의 오타로 발생하는 자가 참조 역설(Self-Reference Paradox), ③ 실제 광학 문자 인식 오타 베낌률 산출 시 vlm_only.md를 의사 정답으로 가정하는 순환 논리, ④ 단일 페이지 절단으로 인한 다중 페이지 코드·대화형 셸 문맥 단절, ⑤ gemini-3.1-pro-preview 하루 250회(250 RPD) 일일 쿼터 하드 차단, ⑥ 이미지-텍스트 충돌 시 추론 토큰 폭주(최대 36,000토큰, thinkingBudget=4096으로 완화), ⑦ 이미지 단독 호출 시 저작권 암기 필터 위양성 차단(finishReason=RECITATION), ⑧ 시각 요소(figure/chart/graph)의 화살표 방향·의미적 정확성 미검증
  - 19대 프롬프트·출력 예외(E1~E12는 코드 반영 완료, E13~E19는 Flash 5라운드에서 추가 발견) 및 2026-12-12 패치(EC-18/26/36/39) 이후 원격 시각-언어 모델 응용 프로그래밍 인터페이스(API) 재실행은 별도 비용 승인 전 미수행 상태임
  - contents/*/.ocr/*/ 아래 구형 단일패스 파이프라인(2026-11-11~12)이 생성한 기존 마크다운 산출물은 일괄 재생성되지 않았으며, prompts/llm-practice-pipeline.md에 기록된 기존 규칙 폴백 템플릿(93.5%, 16,992건) 제거·도서 코드 보존·문단-코드 귀속 정렬·대화형 셸(REPL) 출력 소실 복원 마이그레이션이 후속 과제로 남아 있음
  - 상용 도서 원문 및 파생물(contents/, content_data/, content_data_pending/, exports/, golden_registry.json)은 저작권·로컬 격리 원칙에 따라 .gitignore로 버전 관리에서 제외되며 공개 저장소에는 자체 집필 2개 트랙(39개 항목)과 방법론·표본 리포트만 포함됨

#### `freeride/handcrafted-cpp` (결과물·검증 대상 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data))

- **역할 및 목적**: 커밋 HEAD 기준 C/C++ 기초부터 모던 C++20/23, 리눅스 시스템 프로그래밍(TLPI), eBPF/BPF 성능 분석, ARM 리눅스 커널, 알고리즘(종만북·TAOCP Vol. 4A)까지 17개 트랙 2,535개 실습을 GoogleTest와 0.1초 고속 파이프라인으로 수련하는 지식 코드화 워크스페이스이며, 현재 작업 트리에서는 doctree 단일 정본(Single Source of Truth) 2.0.0 공통 셸 스크립트 6종에 대한 57종 변이 테스트(100% 사살)·아키텍처 피트니스·다중 셸 차분·동시성 검증 대상 워크로드로 강화되어 있다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 6종 공통 트랙 셸 스크립트(help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh)의 결정론적 보안·원자성 방어: 경로 이탈(CWE-22), 심링크 탈출·경쟁 조건(CWE-59/CWE-367), CDPATH 주입(CWE-426), find/@argfile/JDK_JAVA_OPTIONS 인자 주입(CWE-88, JEP 293/330), POSIX set -e(errexit) 및 pipefail 보존, 대소문자 무관 *.bak 격리 파일 차단, 권한 과도 확장 방지(CWE-732), SIGTERM/SIGINT/SIGHUP 고아 프로세스·임시 파일 0 누수 회수, GREP_OPTIONS/NO_COLOR 환경 위생, SQL 블록 주석·단일따옴표·단어 경계 상태 기계 판정
  - 실제 행위 테스트 스위트 기반 셸 변이 테스트(test_shell_mutation.py): 사설 순환 프로브를 전면 폐기하고 override_scripts_dir 샌드박스에서 실제 unittest 행위 스위트를 직접 실행해 57개 비동치 변이체 100% 사살(생존자 0건)을 강제
  - Neal Ford 진화적 아키텍처 피트니스 게이트(test_architectural_fitness.py): arch-fitness.py --strict, cli-audit --strict, shellcheck -S style, ruff(B905, PEP 257 D100~D107), source-header lint --strict, doctree 단일 정본 바이트 정합성, God 모듈/클래스·로컬 축약어 금지, readonly 상수 선언, 크로스 셸 구문 검증 강제
  - 다층 자동 검증 스위트: bash 3.2/bash 5.3/zsh 32종 명령 차분 테스트 및 순수 Python 오라클 대조, 6종 메타모픽 관계(MM-01~MM-06), Hypothesis/stdlib 100회 시드 속성 기반 테스트, RuleBasedStateMachine 상태 기반 모델 테스트, NIST SP 800-142 그리디 2-way 쌍대 조합 테스트, 8스레드 동시성·TOCTOU·시그널 결함 주입 테스트
  - 커밋 HEAD 빌드·무결성 제어: CMake + GoogleTest v1.15.2(사전 빌드 libgtest_main.a 0.1초 고속 링크), C++17 [[snippet]] 어트리뷰트 및 cxx_wrapper.sh 컴파일러 인터셉터, 재생성 시 source-header YAML 헤더를 멱등 보존하는 header_keep.py(TASK-38), 전 항목 병렬 컴파일·실행 감사기(audit_and_verify_all.py) 및 동기화 파이프라인(sync_all.sh)
- **보유 원시 데이터 및 근거 산출물**:
  - 커밋 HEAD(7de7362) 지식 코드화 자산: README.md(17개 트랙·318장·2,535개 항목 명세), CMakeLists.txt(17개 트랙 GoogleTest v1.15.2 통합 빌드 및 cxx_wrapper.sh 인터셉터), EXTERNAL_LIBRARIES.md(C++17 libc++·POSIX·GoogleTest 3,686개 심볼 소스라인 자동 색인), scripts/audit_and_verify_all.py, scripts/sync_all.sh, scripts/validate_content_data.py, scripts/header_keep.py, scripts/generate_*.py 생성기군, tips/snippets_registry.json 및 tips/snippets.md
  - 로컬 원시 도서·오픈소스 코퍼스: contents/ (도서 30개 디렉터리, PDF 27권, OCR/MD 19개 파일), .opensource/MANIFEST.json 및 BOOK_OSS_MAP.json (30권 × 7개 오픈소스 저장소 바인딩: linux v6.12.6, man-pages, libbpf, bcc, bpftrace, googletest v1.15.2, git), .book-sources/ (ostep-code, tlpi-dist)
  - 작업 트리 검증 근거 코드(tests/ 9개 파일): test_shell_mutation.py(57종 비동치 셸 변이체 카탈로그 및 100% 실제 스위트 사살 검증), test_architectural_fitness.py, test_concurrency_and_signals.py, test_differential_and_metamorphic.py, test_scripts_idempotency.py, test_scripts_property_based.py, test_ssot_hardening_regression.py, test_stateful_and_pairwise.py, script_test_harness.py
- **핵심 기계 실측 및 정량 지표**:
  - 커밋 HEAD(7de7362) 규모: git 추적 파일 57개(커밋 14개), 17개 트랙·318개 챕터·2,535개 실습 항목 설계, EXTERNAL_LIBRARIES.md 3,686개 심볼 색인, 오프라인 Linux man-pages 6.20 2,666개 매뉴얼, 사전 빌드 GoogleTest 링크 검증 0.1~0.2초
  - 로컬 원시 코퍼스: contents/ 도서 30개 디렉터리(PDF 27권, OCR/MD 19개 파일), .opensource/ 7개 패키지 링크, .book-sources/ 2개 저장소, .tool-versions(python 3.14.11, googletest v1.15.2)
  - 작업 트리 품질 검증 스위트 실측: 8개 테스트 모듈 총 57개 unittest 메서드(test_architectural_fitness 7, test_concurrency_and_signals 8, test_differential_and_metamorphic 5, test_scripts_idempotency 10, test_scripts_property_based 6, test_shell_mutation 3, test_ssot_hardening_regression 14, test_stateful_and_pairwise 4)
  - 변이 테스트 및 다중 검증 수치: 6종 셸 스크립트 비동치 변이체 57/57(100%) 실제 행위 스위트 사살(기존 사설 프로브가 가리던 11개 생존 변이 공백 해소), 32종 명령 크로스 셸 차분 일치 100%, 6종 메타모픽 관계(MM-01~MM-06) 위반 0건, 8프로세스 동시 경합 실패·임시 파일 누수 0건, 속성 기반 테스트 stdlib 폴백 100회 시드 검증
- **관측된 한계 및 미결 연구 질문**:
  - 작업 트리(Working Tree)와 커밋 HEAD(7de7362) 간 대규모 미커밋 괴리(64건): 현재 작업 트리가 doctree scaffold handcrafted 공통 스켈레톤으로 초기화되어 HEAD에 있던 CMakeLists.txt, EXTERNAL_LIBRARIES.md, main.cpp, .source-header.json, 생성기·감사·동기화 스크립트(scripts/generate_*.py, sync_all.sh, audit_and_verify_all.py, man.sh, header_keep.py) 및 tips/가 삭제(D) 표시되어 있으며, 로컬 content_data/와 practice/도 현재 0개 파일 상태임
  - 교안·도서 원문 및 파생 practice/, content_data/, scripts/generate_practice-01~03.py는 저작권 보호를 위해 .gitignore로 제외되므로, 2,535개 실습 환경 재현을 위해서는 사용자가 원본 자료를 별도 확보해야 함
  - 작업 트리 테스트 스위트(tests/)는 6종 공통 셸 스크립트의 결정론적 보안·원자성·계약 검증에 특화되어 있으며, Java/TypeScript/JavaScript 및 doctree 위임은 격리 PATH 스텁으로, 실시간 검사 시점-사용 시점 경쟁 조건(TOCTOU)은 사용자 공간 1ms 파일 심링크 경쟁으로, 차분 대상 셸은 현재 호스트의 /bin/bash·/opt/homebrew/bin/bash·/bin/zsh로 한정됨
  - test_architectural_fitness.py 주석에 따르면 reset.sh의 상위 doctree 단일 정본 동기화 대기 중인 POSIX set -e 보존 및 zsh setopt POSIX_TRAPS 패치 경계와 저장소 루트 미커밋 문서 영역은 외부 담당 경계로 분리되어 있음

#### `freeride/handcrafted-java` (결과물·검증 대상 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data))

- **역할 및 목적**: 커밋 HEAD 기준 자바 언어 명세(Java Language Specification) 25의 19개 전 챕터를 Java 25(--enable-preview)·Gradle 9.4.1 Kotlin DSL·JUnit 6.0.0 패키지 구조로 스캐폴딩한 자바/코틀린·스프링 학습 지식 코드화 워크스페이스이며, 현재 작업 트리에서는 doctree 단일 정본 공통 셸 스크립트 6종에 대한 60종 비동치 변이 테스트(100% 실제 스위트 사살) 및 FF-01~FF-10 아키텍처 피트니스 검증 대상 워크로드로 강화되어 있다.
- **적용된 소프트웨어 공학 통제 장치**:
  - FF-01~FF-10 진화적 아키텍처 피트니스 게이트(test_architectural_fitness.py): Python·셸 함수 길이 65줄 이하(FF-01), 매개변수 7개 이하(FF-02), 실중첩 3단 이하 및 McCabe 순환 복잡도 12 이하(FF-03), 순환 임포트 0건(FF-04), 셸·Python 전역/인자/장기 로컬 축약어 금지(FF-05), 모듈 임포트 15개 이하·외부 결합도 Ce 12 이하(FF-06), Python 3.9+ 호환성(FF-07), 공식 arch-fitness.py --strict 실행(FF-08), shellcheck·cli-audit·source-header·ruff·pipefail·readonly 상수·프로세스 치환 금지·pwd -P 격리·환경 위생·변이 스펙 비순환 일치(FF-09), doctree 단일 정본 템플릿 드리프트 검출(FF-10) 및 도구 누락 시 침묵 통과 금지(skipTest)
  - 비순환 실제 행위 스위트 기반 셸 변이 테스트(test_shell_mutation.py + mutation_probes.py): FORBIDDEN_MUTATION_TEST_MODULES로 사설 프로브와 피트니스 모듈의 순환 참조를 코드로 금지(validate_real_behavioral_test_id)하고, override_scripts_dir 샌드박스에서 실제 unittest 행동 테스트만으로 MT-01~MT-60(60종) 변이체 100% 사살을 보증
  - 12개 생존 공백 영구 봉쇄 계약 테스트(test_script_guards_and_contracts.py): 사전 검증(M_R_PREVAL_SRC), .DS_Store 건너뛰기, TMPDIR 경계, OpenJDK JEP 330 @argfile 인자 주입 차단(M_U_ATFILE), SQL 단일따옴표/전체 키워드/권한 오류 판정, grep rc=2 전파, snippets 명시 경로·값 누락 종료 코드 2 방어
  - 동시성·TOCTOU·시그널·차분·메타모픽·상태 머신·쌍대 조합 테스트: 8프로세스 동시 reset 및 라이브 파일 심링크 경쟁, bash/zsh SIGTERM·SIGINT·SIGHUP WCE 종료 및 고아·임시 파일 0 누수, CWE-22 형제 접두사·CWE-59 외부 탈출 차단, 다중 셸 차분, Hypothesis 상태 머신 및 NIST SP 800-142 2-way 쌍대 조합 테스트
  - 커밋 HEAD 자바 프로젝트 제어: Gradle 9.4.1 + Java 25 툴체인 고정, JUnit 6.0.0 테스트 플랫폼, 소스·스크립트·문서 88개 source-header 헤더 및 Demo 19개 본문 표식 적용(TASK-31), .doctree-track.yaml 트랙 매니페스트
- **보유 원시 데이터 및 근거 산출물**:
  - 커밋 HEAD(6221853) 코드 자산: README.md(원명 java-study, 자바 언어 명세 25 19개 챕터 명세), build.gradle.kts(Java 25 --enable-preview, JUnit BOM 6.0.0), settings.gradle.kts(jls), .tool-versions(temurin-25.0.2+10.0.LTS, gradle 9.4.1), src/main/java/com/coralstay/jls/chapter01~19/(19개 *Demo.java + 19개 package-info.java + Main.java), src/test/java/com/coralstay/jls/chapter01~19/(19개 *DemoTest.java + 19개 package-info.java, 총 181개 @Test 스텁), practice/01_starter/01_fundamentals/01_intro/(main.java, test.java, PITFALLS.md), tips/snippets_registry.json 및 tips/snippets.md
  - 로컬 원시 도서·오픈소스 코퍼스: contents/ (자바·코틀린·스프링·JPA·JVM 도서 20개 디렉터리, PDF 20권, OCR/MD 0개), .opensource/MANIFEST.json 및 BOOK_OSS_MAP.json (20권 × 7개 오픈소스 저장소 바인딩: spring-framework v6.2.1, spring-boot, spring-security, hibernate-orm, tomcat, junit5, kotlin v2.1.0), .book-sources/Pro-Spring-7
  - 작업 트리 검증 근거 코드(tests/ 9개 파일): mutation_probes.py 및 test_shell_mutation.py(60종 변이체 MT-01~MT-60 카탈로그 및 100% 실제 스위트 사살 실행기), test_architectural_fitness.py(FF-01~FF-10 아키텍처 피트니스 게이트), test_script_guards_and_contracts.py(12개 생존 공백 봉쇄 계약 테스트), test_concurrency_and_faults.py, test_differential_and_metamorphic.py, test_scripts_idempotency.py, test_stateful_and_pairwise.py, script_test_harness.py
- **핵심 기계 실측 및 정량 지표**:
  - 커밋 HEAD(6221853) 규모: git 추적 파일 104개(커밋 6개), 자바 언어 명세(JLS) 25 19개 챕터, src/main 39개 파일(Demo 19 + package-info 19 + Main 1), src/test 38개 파일(DemoTest 19 + package-info 19), @Test 스텁 메서드 181개(181개 전부 @Disabled 상태), source-header 적용 88개 파일·본문 표식 19개 Demo
  - 로컬 원시 코퍼스: contents/ 도서 20개 디렉터리(PDF 20권, OCR/MD 0개), .opensource/ 7개 패키지 링크, .book-sources/ 1개 저장소(Pro-Spring-7)
  - 작업 트리 품질 검증 스위트 실측: 7개 테스트 모듈 총 57개 unittest 메서드(test_architectural_fitness 5, test_concurrency_and_faults 8, test_differential_and_metamorphic 5, test_script_guards_and_contracts 14, test_scripts_idempotency 20, test_shell_mutation 1, test_stateful_and_pairwise 4)
  - 변이 테스트 및 아키텍처 한도 수치: 6종 셸 스크립트 비동치 변이체 60/60(100%) 실제 행위 스위트 사살(기존 42종 + 12개 생존 공백 18종), 아키텍처 피트니스 한도(함수 65줄 이하, 매개변수 7개 이하, 중첩 3단 이하, McCabe 순환 복잡도 12 이하, 임포트 15개 이하, 외부 결합도 Ce 12 이하, 2,509줄 God 모듈 분해 완료)
- **관측된 한계 및 미결 연구 질문**:
  - 작업 트리(Working Tree)와 커밋 HEAD(6221853) 간 전면적인 미커밋 괴리: 현재 작업 트리가 doctree scaffold handcrafted 공통 스켈레톤으로 초기화되어 HEAD의 build.gradle.kts, settings.gradle.kts, gradlew, .tool-versions, .source-header.json, src/main/(39개 파일), src/test/(38개 파일), practice/01_starter/(3개 파일), tips/가 모두 삭제(D) 상태이며, 로컬 content_data/와 practice/는 0개 파일임
  - 커밋 HEAD의 자바 언어 명세(Java Language Specification) 25 19개 챕터 데모·테스트는 스캐폴드 상태에 머물러 있음: src/test/의 181개 @Test 메서드가 181개 전부 @Disabled("TODO: ...")로 비활성화되어 있고 각 Demo 메서드 본문도 TODO 스텁 상태이며, contents/의 20권 도서 PDF는 아직 광학 문자 인식/마크다운 변환(0건)이 수행되지 않았음
  - 작업 트리 테스트 스위트(tests/)에서 Java/TypeScript/JavaScript 실행 검증은 격리 PATH 스텁(OpenJDK JEP 330 @argfile 감시 스텁 포함)으로 대체 검증하며, 권한 거부(chmod 000/0555) 테스트는 비루트 POSIX 환경을 전제로 하고, 아키텍처 피트니스 정적 추상 구문 트리 분석은 동적 importlib.import_module을 포괄하지 않음
  - 변이 테스트 카탈로그(MT-01~MT-60)는 핵심 보안·자원·정확성 불변식 60종을 대상으로 하며 전체 추상 구문 트리 연산자 조합의 무작위 전수 생성은 포함하지 않음

#### `freeride/databases` (결과물·검증 대상 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data))

- **역할 및 목적**: 커밋 HEAD 기준 MySQL·PostgreSQL·Oracle·MongoDB·SQLite·DuckDB·MS SQL Server 등 7대 데이터베이스 관리 시스템(Database Management System)과 단행본 18권을 단일 정본 레지스트리·Podman OCI 컨테이너·누락 DDL/Mock 데이터 자동 보강 스캐폴더("비어있는 코드의 생성")·실행 계획 검증으로 학습하는 데이터베이스 지식 코드화 워크스페이스이며, 현재 작업 트리에서는 doctree 공통 셸 스크립트 6종에 대한 48종 변이 테스트(100% 실제 스위트 사살)·상태 머신·다중 셸 차분·보안 검증 대상 워크로드로 강화되어 있다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 실제 행위 스위트 기반 셸 변이 테스트(test_mutation_score.py): 기존 사설 프로브(_kill_*)가 은폐하던 13종 생존 변이(실제 사살률 40.91%)를 적발·폐기하고, 정적 린트·단일 정본 테스트를 배제한 순수 행위 unittest 스위트(failfast, 8워커 병렬)만으로 48종 비동치 변이체 100% 사살(기준 85.0% 이상) 강제
  - 13종 경계 계약 봉쇄 테스트(test_script_edge_contracts.py): 권한 경계(000/111/444/555), TMPDIR 변형, SQL 단일따옴표 문자열·중첩 블록 주석·11종 SQL 키워드·단어 경계(SELECTOR/CREATED_AT) 상태 기계 판정, grep 종료 코드 2 전파, 옵션 값 누락·초과 인자 종료 코드 2, OpenJDK JEP 330 @argfile 차단 검증
  - 아키텍처 피트니스·동시성·차분·메타모픽·상태 머신·쌍대 조합 검증(test_advanced_quality.py, test_differential_metamorphic.py, test_stateful_model.py, test_scripts_idempotency.py): 공식 arch-fitness.py --strict, cli-audit --strict, ruff, source-header lint --strict, 셸 함수 길이 65줄 이하·readonly 상수·doctree 단일 정본 수렴 검증, 8프로세스 동시성·TOCTOU·SIGTERM·zsh chmod 000 무누수·CWE-22/59 차단, 3종 셸 차분 + Python 오라클 + 메타모픽 + NIST SP 800-142 2-way 쌍대 조합 + Hypothesis RuleBasedStateMachine(stdlib 폴백 포함) + 100회 시드 속성 기반 테스트
  - 커밋 HEAD 데이터베이스 실습 통제 메커니즘: 18권 단일 정본 레지스트리(content_registry.py), doctree.pipeline.section_ir 통합 중간 표현 로더, 누락 DDL/Mock 데이터 자동 보강 및 --verify 전수 구문·실행 검증기(scaffold_engine.py), @engine 주석 기반 다중 DBMS 라우팅·Podman/OrbStack/Docker/SQLite 자동 실행기(runner_core.py), 4대 컨테이너 헬스체크 및 메모리 한도 격리(compose.yaml), 재생성 시 source-header 헤더 멱등 보존(header_keep.py, TASK-37), 스니펫 SHA-256 변조 감지(VERIFIED → OUTDATED 자동 강등) 및 AGENTS.md 에이전트 메모리 트리거 규약
- **보유 원시 데이터 및 근거 산출물**:
  - 커밋 HEAD(158ce6e) 데이터베이스 코퍼스 및 인프라 명세: README.md(18권 트랙 매핑 및 7단계 학습 사이클), AGENTS.md(인공지능 페어 프로그래밍 폐쇄 루프 가이드 및 스니펫 사람 검증 절차), DATABASE_SYSTEMS.md(7대 데이터베이스 관리 시스템 런타임·포트·SQL 방언 호환 매트릭스), compose.yaml / docker-compose.yml(MySQL 8.4, PostgreSQL 17, MongoDB 7.0, Oracle Free 4대 컨테이너 명세), scripts/content_registry.py(18권 단일 정본 레지스트리), scripts/scaffold_engine.py, scripts/runner_core.py, scripts/generate_content_01~18.py, practice/01_real_mysql_1~15_real_mongodb(54개 실습 항목 × 5파일), tips/cheatsheet.md·sql_snippets.md·sql_tuning_pragmatic.md·snippets_registry.json
  - 로컬 원시 도서·오픈소스 코퍼스: contents/ (데이터베이스·SQL 단행본 18개 디렉터리, PDF 18권, OCR/MD 0개), .opensource/MANIFEST.json 및 BOOK_OSS_MAP.json (18권 × 6개 오픈소스 저장소 바인딩: postgres REL_17_2, mysql-server, sqlite, sqlite-doc, mongo, sqlfluff + 인프라 심링크 podman, docker-compose), .tool-versions(python 3.14.11, sqlfluff 4.3.0, podman v6.1.4, docker-compose v5.6.1)
  - 작업 트리 검증 근거 코드(tests/ 7개 파일): test_mutation_score.py(48종 비동치 셸 변이체 카탈로그 및 100% 실제 행위 스위트 사살 검증), test_script_edge_contracts.py(기존 13개 생존 변이 공백 봉쇄 테스트), test_advanced_quality.py(아키텍처 피트니스·동시성·TOCTOU·시그널·CWE-22/59), test_differential_metamorphic.py(3종 셸 차분·Python 오라클·메타모픽·NIST 2-way 쌍대 조합), test_stateful_model.py(Hypothesis/stdlib 상태 기반 모델 테스트), test_scripts_idempotency.py(회귀·멱등성·100회 시드 속성 기반 테스트), quality_support.py
- **핵심 기계 실측 및 정량 지표**:
  - 커밋 HEAD(158ce6e) 규모: git 추적 파일 324개(커밋 13개), 18권 도서 레지스트리·7대 데이터베이스 관리 시스템 지원, 공개 추적 실습 15개 트랙 54개 항목(main.sql/main.js; 문서상 18권 전체 57개 이상), OCI 컨테이너 4개(MySQL 512M / PostgreSQL 512M / MongoDB 512M / Oracle 2.0G 메모리 한도), source-header 적용 43개 파일·본문 표식 4개(TASK-33)
  - 로컬 원시 코퍼스: contents/ 도서 18개 디렉터리(PDF 18권, OCR/MD 0개), .opensource/ 6개 핵심 패키지 + 2개 컨테이너 도구 심링크, HEAD tips/snippets_registry.json 1개 항목(PENDING_REVIEW)
  - 작업 트리 품질 검증 스위트 실측: 6개 테스트 모듈 총 60개 unittest 메서드(test_advanced_quality 16, test_differential_metamorphic 8, test_mutation_score 1, test_script_edge_contracts 18, test_scripts_idempotency 16, test_stateful_model 1)
  - 변이 테스트 및 상태·속성 검증 수치: 6종 셸 스크립트 비동치 변이체 48/48(100%) 실제 행위 스위트 사살(최소 기준 85.0%, 8워커 병렬; 사설 프로브 제거 전 실제 사살률 40.91%·생존 13종에서 100%로 개선), Hypothesis 상태 기반 모델 max_examples=12·stateful_step_count=12, 속성 기반 테스트 stdlib 폴백 100회 시드, 8프로세스 동시 경합 실패·임시 파일 누수 0건
- **관측된 한계 및 미결 연구 질문**:
  - 작업 트리(Working Tree)와 커밋 HEAD(158ce6e) 간 대규모 미커밋 괴리(329건): 현재 작업 트리가 doctree scaffold handcrafted 공통 스켈레톤으로 초기화되어 HEAD의 AGENTS.md, DATABASE_SYSTEMS.md, compose.yaml, docker-compose.yml, env.example, .source-header.json, practice/(15개 트랙 54개 항목 270개 파일), scripts/content_registry.py·generate_all.py·generate_content_01~18.py·scaffold_engine.py·runner_core.py·db.sh·test_all.sh·header_keep.py, tips/가 모두 삭제(D) 표시되어 있으며, 로컬 content_data/와 practice/는 0개 파일 상태임
  - 커밋 HEAD 기준 18권 중 자격증 기출 3권(16_sqld_500, 17_sqlp_1, 18_sqlp_2)과 도서별 요약 데이터(scripts/content*_data/), 원문 PDF(contents/)는 저작권 사유로 .gitignore 제외 대상이며, contents/의 18권 PDF는 아직 광학 문자 인식/마크다운 변환(0건)이 수행되지 않았고 tips/snippets_registry.json도 1개 항목(PENDING_REVIEW)만 등록되어 있음
  - 작업 트리 테스트 스위트(tests/)에서 권한 경계(chmod 000/111/444/555) 테스트는 비루트 POSIX 환경이 필요하고, Java/Node/TypeScript 런타임 분기는 격리 PATH 스텁으로 검증하며, 상태 기반 모델 테스트(test_stateful_model.py)는 실행 시간 제약상 max_examples=12, stateful_step_count=12 범위로 제한됨
  - 다중 데이터베이스 컨테이너 실행(HEAD의 compose.yaml 기준 MySQL 8.4·PostgreSQL 17·MongoDB 7.0·Oracle 23ai Free)은 로컬 Podman/OrbStack/Docker 런타임(Oracle 컨테이너 메모리 2.0GB 상한 포함)을 전제로 하며, MS SQL Server(T-SQL)는 컨테이너 없이 레퍼런스 문서 중심으로만 지원됨

### Cluster 7 - Systems and Architecture Tracks

#### `freeride/cloud-devops` (결과물·검증 대상 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload))

- **역할 및 목적**: freeride의 handcrafted 프로필 표준 규격(doctree scaffold handcrafted)에 따라 구성된 클라우드·데브옵스 도메인 지식 코드화 트랙 저장소(target_lang: hcl, content_langs: [hcl, yaml, bash, python], 라이선스 AGPL-3.0-only). 초기에는 1,062개 파일(31,447줄, Terraform 모듈·TLA+ 형식 명세·Checkov·Gitleaks·k6 부하 테스트 포함)의 devOps-LifeCycle 저장소였으나 커밋 4242352(2026-12-10)에서 순수 doctree handcrafted 스켈레톤으로 초기화·개명되고 software-architecture와 networking 트랙이 분리되었다. 현재는 12건의 도서·공식 문서 원본(contents/)과 19개 버전 고정 오픈소스·도구 심볼릭 링크(.opensource/)를 보유하며, 트랙 공통 6종 셸 스크립트(scripts/*.sh v2.0.0)를 4,964줄 규모의 다층 결정론적 소프트웨어 공학 검증 스위트로 통제하는 검증 대상 워크로드로 기능한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 진화적 아키텍처 피트니스 함수 게이트(tests/test_architectural_fitness.py): arch-fitness.py --strict tests(FF-01~FF-07 위반 0건), doctree scaffold handcrafted . --check Single Source of Truth (단일 정본) 드리프트 검사 및 상류 미패치 취약점 실증 시에만 로컬 패치를 허용하는 UPSTREAM_SECURITY_PROBES 5종 프로브, 저장소 루트 source-header lint --strict ., cli-audit --strict(30/30 통과), ruff check --no-cache 및 PEP 257 독스트링(D100/D101/D103/D104) 게이트, Abstract Syntax Tree (추상 구문 트리) 기반 하드코딩 Python 마이너 버전 경로(^python\d+\.\d+$) 및 금지 축약 식별자 14종 차단, bash/zsh -n 구문 검사 및 비이식 배시즘(shopt, < <(, [[ ) 차단
  - 비순환 실스위트 셸 변이 테스트(tests/test_scripts_mutation.py): 1:1 사설 프로브를 배제하고 override_scripts_dir 임시 섀도 스크립트 디렉터리로 실제 unittest 회귀·보안·동시성·차분 메서드를 변이 스크립트에 직접 실행해 81종 비동치 변이체(ShellMutantSpec) 100% 살상 검증
  - 정적 분석·명명·헤더 규율(ruff.toml, .source-header.json, shellcheck): Python 3.9 타깃 Ruff 14개 규칙군(줄 길이 120, Google 독스트링 규약, McCabe 순환 복잡도 <=12, Pylint 인자 수 <=7), shellcheck 0건 검증, 전 소스·테스트 YAML 프론트매터 + [왜][동작][확인][한계] 4절 헤더 강제
  - 셸 스크립트 보안·원자성·환경 위생 통제(scripts/*.sh v2.0.0): set -euo pipefail, unset CDPATH(CWE-426 차단), CDPATH="" cd -P/pwd -P 정준 경로 격리 및 전 경로 구성요소 심볼릭 링크·하드링크(nlink>1)·../ 탈출 차단(CWE-22/CWE-59/CWE-62), find 선행 연산자(-/!/(/)/,) 및 Java @argfile·JDK_JAVA_OPTIONS 주입 차단(CWE-88, JEP 293/330), 대소문자 무관 격리 백업(*.bak) 탐색·복원·실행 차단, 동일 디렉터리 고유 임시파일 + ((mode & 0755) | 0600) & ~umask 권한 보존(CWE-732) + 비추적 원자 교체(mv -Tf / perl rename / python3 -B os.replace / mv -hf, CWE-367 TOCTOU 방지), EXIT/INT/TERM/HUP 및 zsh ZERR 트랩 기반 Wait and Cooperative Exit (대기 및 협력 종료) 자원 회수, python3 -B 바이트코드 무오염 실행, unset GREP_OPTIONS + LC_ALL=C + --color=never(NO_COLOR 계약), test.sh의 awk 기반 ISO/IEC 9075 SQL 어휘 상태 기계(따옴표 중립화·줄/중첩 블록 주석 깊이 카운터 제거·11종 키워드 단어 경계 판별)
  - 동시성·Time-of-Check to Time-of-Use (검사 시점과 사용 시점 간 경쟁 조건)·결함 주입·시그널 카오스 검증(tests/test_scripts_concurrency_and_faults.py): threading.Barrier 8프로세스×5라운드 병렬 reset.sh, 라이브 심볼릭 링크 스왑 공격 스레드, 병렬 C++ run/test, bash/zsh SIGTERM·SIGHUP 자식 회수 및 TMPDIR 무누수, FIFO·깨진 심볼릭 링크·바이너리 안전성, sort/mktemp 스텁 실패 전파 검증
  - 차분·변형·이중 속성 기반·상태기반·쌍대 조합 검증: bash/zsh 26종 명령 코퍼스 차분 및 Python 레퍼런스 grep 오라클 대조, 경로 동치·순열·로캘(C vs en_US.UTF-8)·단조성·유니코드 NFC/NFD 변형 관계 테스트, Hypothesis @given + 표준 라이브러리 100회 시드 폴백 이중 Property-Based Testing (속성 기반 테스트) 6종, KataModelEngine 기반 Hypothesis RuleBasedStateMachine(또는 표준 라이브러리 폴백) 상태기반 모델 검증, NIST SP 800-142 탐욕 2-way Pairwise (쌍대 조합) 커버링 배열 100% 쌍 커버리지 단언
  - 매니페스트 및 격리 무결성 검증(tests/test_scripts_idempotency.py): 임시 git init + git check-ignore로 .book-sources/·.opensource/ 무시 계약 검증, .opensource/MANIFEST.json과 BOOK_OSS_MAP.json 바이트 일치·이관 도서 슬러그(ostep-code, tlpi-dist, Pro-Spring-7) 부재·심볼릭 링크 및 doc_paths 실존 검증
- **보유 원시 데이터 및 근거 산출물**:
  - contents/ 원본 도서 PDF 10권(총 1.1 GB 중 대다수, .gitignore 대상): 프로메테우스-오픈소스-모니터링-시스템.pdf(78 MB), 데브옵스-엔지니어를-위한-실전-관찰-가능성-엔지니어링.pdf(77 MB), 배워서-바로-쓰는-aws-14가지-패턴.pdf(155 MB), 이펙티브-데브옵스-2nd.pdf(286 MB), aws-비용-최적화.pdf(226 MB), Building-Secuire-And-Reliable-System.pdf(123 MB), Cloud-Native.pdf(46 MB), Docker-Deep-Dive.pdf(50 MB), docs-podman-io-en-stable.pdf(184 KB), The-Kubernetes-book-2023-Edition.pdf(60 MB)
  - contents/ 공식 웹 문서 수집본 2건: Docker - docs.docker.com.md(15.77 MB, 372,236줄 마크다운), Kubernetes - kubernetes.io.md(500.9 KB, 868줄 원시 HTML)
  - .opensource/MANIFEST.json 및 .opensource/BOOK_OSS_MAP.json(각 21,547바이트, 590줄, 바이트 동일): 12개 도서와 9개 버전 고정 오픈소스 저장소(kubernetes v1.32.0, kubernetes-website release-1.32-a6b9d383dfe5, moby v27.5.0, docker-docs main-5d9e0a17ab35, containerd v2.0.2, terraform v1.10.3, prometheus v3.1.0, opentelemetry-specification v1.40.0, graphql-spec October2021)의 도서-오픈소스 바인딩 스키마 및 문서 경로 매핑
  - .opensource/ 외부 도구 고정 심볼릭 링크 10건(/Users/flynn_macpro/githubs/opensource/in-use/ 대상): actionlint v1.7.12, checkov 3.3.10, conftest v0.69.0, gitleaks v8.30.1, infracost v0.10.47, k6 v2.2.0, shellcheck v0.11.0, terraform-docs v0.24.0, tflint v0.64.0, trivy v0.74.0
  - 트랙 매니페스트·규격 문서·정적 설정: .doctree-track.yaml, .source-header.json, ruff.toml, .gitignore, README.md, PRACTICE_GUIDE.md, PROJECT_STRUCTURE.md, LICENSE(AGPL-3.0-only)
  - scripts/ 정준 셸 스크립트 6종(v2.0.0, 총 2,421줄, 미커밋): help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh
  - tests/ Python 검증 스위트 10개 파일(총 4,964줄, 미커밋 확장판): __init__.py, script_test_harness.py, test_architectural_fitness.py, test_scripts_concurrency_and_faults.py, test_scripts_differential_and_metamorphic.py, test_scripts_idempotency.py, test_scripts_mutation.py, test_scripts_property_based.py, test_scripts_security_and_cli_contracts.py, test_scripts_stateful_and_pairwise.py
  - Git 이력 증거: 초기 커밋 fe69fd2(1,062파일, 31,447줄; TLA+ specs/**/spec.tla 및 Terraform CI 포함), PR #1 22e359b(source-header TASK-32), 리셋 커밋 4242352(handcrafted 스켈레톤 전환 및 cloud-devops 개명), 커밋 21b2c7f(스크립트 6종 멱등성·무누수 보강)
- **핵심 기계 실측 및 정량 지표**:
  - contents/ 원본 코퍼스: 도서 PDF 10권 + 공식 웹 문서 수집본 2건 = 총 12건, 총 디스크 용량 1.1 GB (Docker - docs.docker.com.md 15.77 MB / 372,236줄, Kubernetes - kubernetes.io.md 500.9 KB / 868줄 포함)
  - .opensource/ 연동: 총 19개 심볼릭 링크(MANIFEST.json 바인딩 오픈소스 패키지 9개 + 외부 opensource/in-use 도구 10개), MANIFEST.json·BOOK_OSS_MAP.json 각 21,547바이트(590줄, 생성 시각 2026-12-08T03:18:08Z)
  - 지식 코드화 산출물 디렉터리 현황: content_data/, practice/, tips/, .book-sources/ 각 0개 파일(순수 스켈레톤 상태)
  - 정준 트랙 스크립트 6종(scripts/*.sh v2.0.0): 총 2,421줄, 총 92개 셸 함수(help.sh 81줄/3함수, locate.sh 214줄/8함수, reset.sh 758줄/28함수, run.sh 484줄/19함수, snippets.sh 343줄/13함수, test.sh 541줄/21함수; 최장 함수 restore_katas_recursively 55줄)
  - Python 테스트 스위트(tests/*.py): 10개 파일, 총 4,964줄, 20개 클래스, 75개 test_* 메서드
  - 비순환 실스위트 셸 변이 테스트(tests/test_scripts_mutation.py): 코드에 실제 정의된 ShellMutantSpec 총 81종(reset.sh 24종, run.sh 13종, test.sh 21종, locate.sh 9종, snippets.sh 12종, help.sh 2종), 목표 살상률 100%(생존자 0건); 파일 헤더 description(61종)·`[동작]`(80종)과 실제 코드(81종) 간 수치 불일치 확인
  - Command-Line Interface 감사 도구(cli-audit --strict) 단언 기준: targets=6, pass=30, warn=0, fail=0, skip=0
  - 동시성·경합 검증 규모: reset.sh 8프로세스 × 5라운드 × 15개 파일(실패 0건), 라이브 심볼릭 링크 스왑 12회 반복, 병렬 C++ run.sh 4워커 + test.sh 4워커 = 8워커
  - 크로스셸 차분 테스트 코퍼스: 26개 명령 × 가용 셸(/bin/bash, /bin/zsh, /opt/homebrew/bin/bash)
  - Property-Based Testing (속성 기반 테스트): 6개 프로퍼티(Hypothesis 25~30 examples, Python 표준 라이브러리 시드 폴백 100 iterations)
  - 상태기반 모델 테스트(KataModelEngine): Hypothesis RuleBasedStateMachine 8 examples × 12 steps, 표준 라이브러리 폴백 3 seeds × 15 steps
  - 2-way Pairwise (쌍대 조합) 커버링 배열: 실행 행렬 23건(전체 480개 조합 대비 127개 2-way 쌍 100% 커버), 검색 행렬 32건(전체 128개 조합 대비 84개 2-way 쌍 100% 커버)
  - Ruff 및 피트니스 상한: target-version = py39, line-length = 120, McCabe max-complexity = 12, Pylint max-args = 7, 14개 규칙군(E/W/F/N/D/ANN/B/UP/C90/SIM/ARG/PL/ERA/I), 금지 테스트 축약 식별자 14종
  - Git 리셋 전 역사적 규모(커밋 fe69fd2 → 4242352): 구 devOps-LifeCycle 저장소 1,062개 파일(31,447줄; TLA+ 형식 명세·Terraform 모듈·CI 워크플로 포함) 삭제 후 순수 doctree handcrafted 스켈레톤 전환; 과거 TASK-32에서 마크다운 72개·소스/설정 19개 헤더 및 스크립트 표식 15개 적용 이력
- **관측된 한계 및 미결 연구 질문**:
  - 지식 코드화 파이프라인 산출물 미생성: contents/에 12건(1.1 GB)의 원천 도서·문서가 배치되어 있으나 content_data/, practice/, tips/가 모두 비어 있어 Optical Character Recognition (광학 문자 인식)·Vision-Language Model (시각-언어 모델) 전처리 및 수련(Kata) 코드 생성은 아직 수행되지 않았다.
  - 대규모 미커밋 워킹 트리 및 상류 템플릿 수렴 프로브 정합성: scripts/*.sh 6종과 신규 테스트 모듈·ruff.toml·.source-header.json이 미커밋 상태이다. test_architectural_fitness.py의 UPSTREAM_SECURITY_PROBES는 상류 doctree 템플릿에 미패치 보안 결함이 있을 때만 로컬 패치 드리프트를 허용하는데, _java_launcher_lacks_jep293_defense가 --disable-@files를 기대하는 반면 현재 로컬 run.sh/test.sh는 ./ 접두 정규화와 unset JDK_JAVA_OPTIONS를 사용하므로 상류와 로컬이 일치하지 않을 경우 프로브 불일치 위험이 있다.
  - 변이체 수 문서·코드 불일치: test_scripts_mutation.py의 헤더 description은 61종, [동작] 절은 80종(reset.sh 23종)으로 적혀 있으나 실제 코드에 선언된 ShellMutantSpec은 81종(reset.sh 24종)이다.
  - 매니페스트 및 수집 문서 잔재: .opensource/MANIFEST.json의 linked_packages에 graphql-spec이 포함돼 있으나 12개 도서 바인딩(book_oss_bindings) 중 어디에도 참조되지 않는다. 또한 contents/Kubernetes - kubernetes.io.md는 확장자가 .md이나 실제 내용은 원시 HTML 문서(<!doctype html>...)이다.
  - 스크립트·테스트 명시적 적용 경계: Java·TypeScript·JavaScript 실행 분기는 격리 PATH 스텁으로 위임 계약만 검증하며, C/C++ 동시성·시그널·쌍대 테스트는 로컬 clang/clang++ 설치를 전제로 한다. test.sh의 SQL 검증은 외부 데이터베이스 실행 없이 주석·리터럴 제거 후 11종 키워드 존재만 정적 검사하며, reset.sh는 .skeleton/ 최상위 일반 파일만 복원하고 사용자 비스켈레톤 파일이나 중첩 디렉터리는 삭제하지 않는다. doctree scaffold --check는 워크스페이스 내 Python 3.10+ 및 doctree 패키지 존재를 전제로 하며, ruff.toml은 테스트 메서드 독스트링 규칙(D102/D107)을 예외 처리한다.

#### `freeride/software-architecture` (결과물·검증 대상 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload))

- **역할 및 목적**: freeride의 handcrafted 프로필 규격에 따라 구 devOps-LifeCycle 저장소에서 분리 생성된(커밋 fed5b66, 2026-12-10) 소프트웨어 아키텍처·분산 데이터 시스템·API 설계 도메인 지식 코드화 트랙 저장소(target_lang: python, content_langs: [python, yaml, sql, bash], 라이선스 AGPL-3.0-only). contents/에 10권의 핵심 PDF 도서(2.0 GB)와 .opensource/에 8개 버전 고정 오픈소스 참조 심볼릭 링크를 갖추고 있으며, 타 트랙과 동일한 정준 스크립트 6종(scripts/*.sh v2.0.0)을 4,225줄 규모의 독립 Python 검증 스위트로 통제하는 검증 대상 워크로드로 기능한다. 기존 1,892줄 단일 테스트 모듈을 9개 응집 모듈로 분해하고, 사설 프로브가 실제 스위트의 45.45%(10/22) 변이 살상률 사각지대를 은폐하던 순환 검증 결함을 ContextVar 기반 스레드 안전 비순환 52종 병렬 변이 테스트(100% 살상)로 전환한 실증 리팩터링 사례를 포함한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 진화적 아키텍처 피트니스 함수 게이트(tests/test_architectural_fitness.py): arch-fitness.py --strict --json tests(JSON verdict == PASS, violations == 0, files >= 6 단언), doctree scaffold handcrafted . --check Single Source of Truth (단일 정본) 0-드리프트 강제, 루트 source-header lint --strict . 및 필수 5종 도서/표준·CWE-59/CWE-367 인용 검증, cli-audit --strict 통과, ruff check --no-cache --select D100,D101,D103,D104 tests, ShellVariableAuditRule 불변 파라미터 객체 기반 금지 셸 축약 변수 15종 차단 및 readonly SCRIPT_NAME/SCRIPT_VERSION 대문자 상수 강제, bash/zsh -n 구문·비이식 배시즘(shopt, < <(, [[ ) 차단, .doctree-track.yaml 선언 언어(python, sql, bash)와 run.sh/test.sh 확장자 분기 정합성 검증
  - 비순환 병렬 실스위트 셸 변이 테스트(tests/test_shell_mutation.py, tests/_script_test_harness.py): contextvars.ContextVar 기반 스레드 안전 override_scripts_dir와 ThreadPoolExecutor(max_workers=6) 병렬 failfast 실행으로 의미 기반 정규식 변이체(ShellMutantSpec) 52종을 실제 행위 스위트(REAL_SUITE_BY_SCRIPT)에 직접 주입·실행해 사설 프로브 0개·살상률 100% 강제
  - 정적 분석·헤더 규율(ruff.toml, .source-header.json, shellcheck): Python 3.9 타깃 Ruff(E/W/F/N/D100·D101·D103·D104/ANN/B/UP/C90/SIM/ARG/I, E501 제외, McCabe <=12), shellcheck 0건, YAML 프론트매터 + [왜][동작][확인][한계] 4절 + 하단 번호 노트(---- N) 강제
  - 셸 스크립트 보안·원자성·환경 위생 통제(scripts/*.sh v2.0.0): cloud-devops와 바이트 단위 동일한 6종 정준 스크립트(CWE-22/59/62/88/367/426/636/732/755 방어, unset CDPATH, CDPATH="" cd -P 정준 격리, 대소문자 무관 *.bak 격리, awk 기반 ISO/IEC 9075 SQL 어휘 상태 기계, EXIT/INT/TERM/HUP/zsh ZERR 트랩, 비추적 원자 교체, python3 -B, NO_COLOR/GREP_OPTIONS 위생)
  - 동시성·Time-of-Check to Time-of-Use (검사 시점과 사용 시점 간 경쟁 조건)·크로스셸 POSIX set -e 결함 주입 검증(tests/test_concurrency_and_signals.py): 8프로세스×5라운드 병렬 reset.sh, 라이브 심볼릭 링크 TOCTOU 스왑, 병렬 C++ run/test, bash/zsh SIGTERM 자식 회수, 스텁 mv(exit 1)를 이용한 재귀 reset.sh의 POSIX set -e(errexit) 억제 거짓 성공 차단 회귀 검증, 재귀 chmod 000 하위 디렉터리 및 잠긴 스켈레톤 파일의 bash/zsh 전수 TMPDIR 무누수, CDPATH 미끼 경로 주입 우회 차단, pipefail 기반 help.sh SIGPIPE 출력 오라클 검증
  - 차분·변형·이중 속성 기반·상태기반·쌍대 조합 검증: bash 3.2·bash 5.3·zsh 5.9 28개 명령 코퍼스 차분 및 Python 레퍼런스 grep 오라클 대조, 경로 동치·순열·로캘·단조성·NFC/NFD 변형 테스트, Hypothesis @given + 표준 라이브러리 100회 시드 폴백 6개 Property-Based Testing (속성 기반 테스트, SQL 블록 주석 포함), KataModelEngine 기반 RuleBasedStateMachine(또는 표준 라이브러리 폴백) 상태기반 모델 검증, NIST SP 800-142 탐욕 2-way Pairwise (쌍대 조합) 커버링 배열 100% 쌍 커버리지 및 stdout 오라클 단언
- **보유 원시 데이터 및 근거 산출물**:
  - contents/ 원본 도서 PDF 10권(총 2.0 GB, .gitignore 대상): 데이터-중심-어플리케이션-설계.pdf(430 MB), 웹-개발자를-위한-대규모-서비스를-지탱하는-기술.pdf(262 MB), 웹-앱-api-개발을-위한-그래프큐엘.pdf(113 MB), 소프트웨어-아키텍처-The-Hard-Parts.pdf(108 MB), 모던-API-아키텍처-설계-전략.pdf(142 MB), Design-Patterns-for-Cloud-Native-Application.pdf(70 MB), Fundermentals-of-Software-Architecture.pdf(81 MB), restful-api.pdf(275 MB), System-Design-Interview.pdf(53 MB), The-Art-Of-Scalability.pdf(558 MB)
  - .opensource/ 버전 고정 오픈소스 심볼릭 링크 8개(../../.opensource/ 대상): docker-docs(main-5d9e0a17ab35), graphql-spec(October2021), kubernetes(v1.32.0), kubernetes-website(release-1.32-a6b9d383dfe5), linux(v6.12.6), opentelemetry-specification(v1.40.0), postgres(REL_17_2), prometheus(v3.1.0)
  - 트랙 매니페스트·규격 문서·정적 설정: .doctree-track.yaml, .source-header.json, ruff.toml, .gitignore, README.md, PRACTICE_GUIDE.md, PROJECT_STRUCTURE.md, LICENSE(AGPL-3.0-only)
  - scripts/ 정준 셸 스크립트 6종(v2.0.0, 총 2,421줄, 미커밋): help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh
  - tests/ Python 검증 스위트 9개 파일(총 4,225줄, 미커밋 확장판): __init__.py, _script_test_harness.py, test_architectural_fitness.py, test_concurrency_and_signals.py, test_differential_and_metamorphic.py, test_scripts_idempotency.py, test_scripts_property_based.py, test_shell_mutation.py, test_stateful_and_pairwise.py
  - 테스트 헤더·노트 내 실측 근거 데이터: 기존 1,892줄 단일 테스트 모듈의 FF-06 결합도 해소 이력 및 사설 _probe_* 순환 변이 테스트가 은폐했던 실제 스위트 변이 살상률 45.45%(10/22, 생존 변이체 12종) 실측·보강 기록(tests/test_shell_mutation.py, tests/test_scripts_idempotency.py)
  - Git 이력 증거: 초기 분리 스캐폴드 커밋 fed5b66(devOps-LifeCycle에서 분리, 12파일 842줄) → 커밋 50f2ba4(트랙 스크립트 6종 멱등성·무누수 보강 및 회귀·속성 기반 테스트 추가)
- **핵심 기계 실측 및 정량 지표**:
  - contents/ 원본 도서 코퍼스: PDF 도서 10권, 총 디스크 용량 2.0 GB(최소 System-Design-Interview 53 MB ~ 최대 The-Art-Of-Scalability 558 MB)
  - .opensource/ 연동: 8개 버전 고정 오픈소스 저장소 심볼릭 링크(docker-docs, graphql-spec, kubernetes v1.32.0, kubernetes-website, linux v6.12.6, opentelemetry-specification v1.40.0, postgres REL_17_2, prometheus v3.1.0)
  - 지식 코드화 산출물 디렉터리 현황: content_data/, practice/, tips/, .book-sources/ 각 0개 파일(스켈레톤 상태)
  - 정준 트랙 스크립트 6종(scripts/*.sh v2.0.0): 총 2,421줄, 총 92개 셸 함수(cloud-devops·networking과 바이트 단위 동일)
  - Python 테스트 스위트(tests/*.py): 9개 파일, 총 4,225줄, 19개 클래스, 59개 test_* 메서드(기존 1,892줄 단일 테스트 모듈을 응집 모듈군으로 분해)
  - 리팩터링 전 사설 프로브 은폐 실측치(tests/test_shell_mutation.py 헤더 기록): 기존 1:1 사설 _probe_* 방식이 은폐하던 실제 행위 테스트 스위트 변이 살상률 45.45% (10/22, 생존 변이체 12종) → 비순환 실스위트 전환 및 회귀 보강 후 52종 비동치 변이체 목표 살상률 100%(생존자 0건)
  - 비순환 병렬 변이 테스트(tests/test_shell_mutation.py): 총 52종 ShellMutantSpec(reset.sh 18종, run.sh 7종, test.sh 13종, locate.sh 7종, snippets.sh 5종, help.sh 2종), 최대 6워커(MAX_MUTATION_WORKERS = 6) 병렬 failfast 실행
  - 동시성·경합 검증 규모: reset.sh 8프로세스 × 5라운드 × 15개 파일(실패 0건), 라이브 TOCTOU 심볼릭 링크 스왑 12회, 병렬 C++ run.sh 4워커 + test.sh 4워커 = 8워커
  - 크로스셸 차분 테스트 코퍼스: 코드 기준 28개 명령(헤더 설명에는 27개로 기재) × 가용 셸(/bin/bash, /bin/zsh, /opt/homebrew/bin/bash)
  - Property-Based Testing (속성 기반 테스트): 6개 프로퍼티(Hypothesis 25~30 examples, 표준 라이브러리 시드 폴백 100 iterations; SQL 블록 주석 분기 포함)
  - 상태기반 모델 테스트(KataModelEngine): Hypothesis RuleBasedStateMachine 8 examples × 12 steps, 표준 라이브러리 폴백 3 seeds × 15 steps
  - 2-way Pairwise (쌍대 조합) 커버링 배열: 실행 행렬 23건(전체 480개 조합 대비 127개 2-way 쌍 100% 커버), 검색 행렬 32건(전체 128개 조합 대비 84개 2-way 쌍 100% 커버)
  - Ruff 및 아키텍처 피트니스 기준: target-version = py39, line-length = 120(E501 제외), McCabe max-complexity = 12, 금지 축약 셸 변수 15종, 필수 헤더 인용 5종, arch-fitness.py 대상 파일 >= 6 및 위반 0건
- **관측된 한계 및 미결 연구 질문**:
  - 지식 코드화 산출물 및 매니페스트 미생성: contents/에 10권(2.0 GB)의 원본 PDF가 배치되어 있으나 content_data/, practice/, tips/가 비어 있어 도서 파싱과 수련(Kata) 코드 생성은 미착수 상태이며, cloud-devops와 달리 .opensource/MANIFEST.json·BOOK_OSS_MAP.json 도서-오픈소스 바인딩 매니페스트가 없다.
  - 대규모 미커밋 상태 및 타 트랙 대비 변이 테스트 커버리지 격차: scripts/*.sh 6종과 8개 신규/개정 테스트 모듈·ruff.toml·.source-header.json이 워킹 트리에 미커밋 상태이다. 스크립트는 cloud-devops와 동일한 v2.0.0이지만 변이체 수는 52종(cloud-devops 81종 대비)으로, v2.0.0에 추가된 *.bak 격리·CWE-732 umask 077/0600·find 연산자(!, (, ), ,)·run.sh/test.sh의 CWE-22/59 경계 격리·JDK_JAVA_OPTIONS 위생에 대한 전용 변이체는 test_shell_mutation.py에 아직 반영되지 않았다.
  - Ruff 정적 분석 규칙 완화: ruff.toml에서 줄 길이 초과 규칙 E501, 주석 코드 탐지 ERA001, 테스트 메서드 독스트링 D102, Pylint 규칙군(PL) 및 최대 인자 수 제한(max-args)이 제외되어 cloud-devops·networking보다 완화된 정적 게이트가 적용되어 있다.
  - 외부 게이트 의존성 및 실행 경계: arch-fitness.py·source-header·cli-audit·doctree·ruff 외부 Command-Line Interface가 없는 독립 배포 환경에서는 해당 피트니스 테스트가 skipTest 처리된다. Java·TypeScript·JavaScript 런타임은 격리 PATH 스텁으로 검증하며, C/C++ 컴파일은 Property-Based Testing (속성 기반 테스트)에서 제외하고 쌍대·회귀 테스트에서만 검증한다. macOS HFS+/APFS NFC/NFD 검증은 호스트 파일시스템 정책에 의존하며, test_differential_and_metamorphic.py 헤더의 명령 수(27개)와 실제 코드 목록(28개) 간 경미한 수치 차이가 존재한다.

#### `freeride/networking` (결과물·검증 대상 · 지식 코드화 코퍼스 (Knowledge-as-Code Corpus) + 검증 대상 워크로드 (Target Workload))

- **역할 및 목적**: freeride의 handcrafted 프로필 규격에 따라 구 devOps-LifeCycle 저장소에서 분리 생성된(커밋 6675b50, 2026-12-10) 컴퓨터 네트워킹·데이터 통신·HTTP 프로토콜·디지털 멀티미디어 도메인 지식 코드화 트랙 저장소(target_lang: c, content_langs: [c, python, bash], 라이선스 AGPL-3.0-only). contents/에 4권의 대용량 네트워킹 PDF 교재(총 2.8 GB)와 .opensource/에 3개 버전 고정 오픈소스 참조 심볼릭 링크를 갖추고 있으며, 타 트랙과 동일한 정준 스크립트 6종(scripts/*.sh v2.0.0)을 4,483줄 규모의 Python 검증 스위트로 통제하는 검증 대상 워크로드로 기능한다. 기존 1,880줄 단일 고급 품질 모듈(22 imports > 15 FF-06 위반)을 Directed Acyclic Graph (단방향 비순환 그래프) 말단 리프 모듈 중심으로 분해하고, 기존 단위 테스트가 놓친 동시 reset.sh 68.3% EACCES 경합 실패(CWE-367)와 순환 프로브 기반 변이 사각지대(생존자 14종 + zsh ZERR 1종)를 45종 실스위트 변이 테스트로 해소한 실측 기록을 담고 있다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 진화적 아키텍처 피트니스 함수 게이트(tests/test_architectural_fitness.py): arch-fitness.py --strict --json tests(must_violations == 0, should_violations == 0, files >= 6), doctree scaffold handcrafted . --check Single Source of Truth (단일 정본) 검증(상류 reset.sh zsh ZERR 미반영·errexit 억제 결함 시 정규화 블록 델타 검증기 포함), 셸 함수 길이 상한 검사(extract_shell_function_spans, 함수당 <= 65줄), ShellVariableAuditPatterns 파라미터 객체 기반 금지 축약 변수 15종 차단 및 readonly SCRIPT_NAME/SCRIPT_VERSION 대문자 상수 강제, bash/zsh -n 구문·비이식 배시즘 차단, 루트 source-header lint --strict . + 필수 5종 인용 검증, cli-audit --strict --json(30/30 PASS), .doctree-track.yaml 언어(c, python, bash)와 run.sh/test.sh 분기(*.c, *.py, *.sh) 정합성 및 ruff check --no-cache(+ D100/D101/D103/D104) 검증
  - 비순환 실스위트 셸 변이 테스트(tests/test_mutation_killing.py): override_scripts_dir 스택 기반 섀도 디렉터리에 비주석 코드 줄 단일 치환 변이를 주입하고 실제 unittest 동작 테스트 스위트를 직접 실행해 45종 비동치 변이체(ShellMutantDefinition: 리셋·보안·zsh 15종 + 실행·SQL·검색·CLI 30종) 100% 살상 검증
  - 최엄격 Ruff 정적 분석·헤더 규율(ruff.toml, .source-header.json, shellcheck): Python 3.9 타깃 Ruff 14개 규칙군(줄 길이 120, Google 독스트링 규약, McCabe <=12, Pylint max-args <=7), tests/**/*.py에서 ERA001만 예외 처리해 모든 테스트 메서드 독스트링(D102/D107)까지 전수 강제, shellcheck 0건, YAML 헤더 + [왜][동작][확인][한계] 4절 강제
  - 셸 스크립트 보안·원자성·환경 위생 통제(scripts/*.sh v2.0.0): cloud-devops·software-architecture와 바이트 단위 동일한 6종 정준 스크립트(CWE-22/59/62/88/367/426/636/732/755 방어, unset CDPATH, CDPATH="" cd -P 정준 격리, 대소문자 무관 *.bak 격리, awk 기반 ISO/IEC 9075 SQL 어휘 상태 기계, EXIT/INT/TERM/HUP/zsh ZERR 트랩, 비추적 원자 교체, python3 -B, NO_COLOR/GREP_OPTIONS 위생)
  - 동시성·Time-of-Check to Time-of-Use (검사 시점과 사용 시점 간 경쟁 조건)·zsh ZERR·CWE-22/59 결함 주입 검증(tests/test_advanced_quality.py, tests/test_scripts_idempotency.py): 8프로세스×5라운드 병렬 reset.sh, 라이브 심볼릭 링크 TOCTOU 스왑, 병렬 C++ run/test, SIGTERM 자식 회수, .skeleton 권한(000/111/444)·읽기전용 카타·잠긴 스켈레톤 파일·재귀 잠긴 하위 디렉터리·중도 실패(mid-loop)·mv 스텁 실패 시 bash/zsh 전수 TMPDIR/.reset.* 무누수 검증, CWE-59 심볼릭 링크·../ 및 CWE-22 형제 접두(workspace_sibling) 탈출 차단, .opensource 심볼릭 링크 해석 및 이관 도서 슬러그(ostep-code, tlpi-dist, Pro-Spring-7) 배제 검증
  - 차분·변형·이중 속성 기반·상태기반·쌍대 조합 검증: bash 3.2·bash 5.3·zsh 5.9 33개 명령 코퍼스 차분(CWE-59 탈출 벡터 포함) 및 Python 레퍼런스 grep 오라클 대조, 경로 동치(sys.dont_write_bytecode 단언 포함)·순열·로캘·단조성·NFC/NFD 변형 테스트, Hypothesis @given + 표준 라이브러리 100회 시드 폴백 6개 Property-Based Testing (속성 기반 테스트), KataModelEngine 기반 RuleBasedStateMachine(또는 표준 라이브러리 폴백) 상태기반 모델 검증, NIST SP 800-142 탐욕 2-way Pairwise (쌍대 조합) 커버링 배열 100% 쌍 커버리지 단언
- **보유 원시 데이터 및 근거 산출물**:
  - contents/ 원본 도서 PDF 4권(총 2.8 GB, .gitignore 대상): 데이터통신과-네트워킹.pdf(1.2 GB), 디지털-멀티미디어.pdf(636 MB), 통신이론.pdf(576 MB), HTTP-완벽-가이드.pdf(451 MB)
  - .opensource/ 버전 고정 오픈소스 심볼릭 링크 3개(../../.opensource/ 대상): kubernetes(v1.32.0), linux(v6.12.6), opentelemetry-specification(v1.40.0)
  - 트랙 매니페스트·규격 문서·정적 설정: .doctree-track.yaml, .source-header.json, ruff.toml, .gitignore, README.md, PRACTICE_GUIDE.md, PROJECT_STRUCTURE.md, LICENSE(AGPL-3.0-only)
  - scripts/ 정준 셸 스크립트 6종(v2.0.0, 총 2,421줄, 미커밋): help.sh, locate.sh, reset.sh, run.sh, snippets.sh, test.sh
  - tests/ Python 검증 스위트 8개 파일(총 4,483줄, 미커밋 확장판): __init__.py, quality_support.py, test_advanced_quality.py, test_architectural_fitness.py, test_differential_metamorphic.py, test_mutation_killing.py, test_scripts_idempotency.py, test_stateful_pairwise.py
  - 테스트 헤더 내 실측 근거 데이터: 동시 reset.sh 68.3% EACCES 경합 실패(CWE-367) 실측 기록(tests/test_advanced_quality.py), 기존 1,880줄 단일 test_advanced_quality.py의 22 imports > 15 FF-06 위반 해소 기록(tests/quality_support.py), 순환 프로브가 놓친 14종 생존자 + zsh ZERR 트랩 1종 보강으로 45종 실스위트 100% 살상 달성 기록(tests/test_mutation_killing.py)
  - Git 이력 증거: 초기 분리 스캐폴드 커밋 6675b50(devOps-LifeCycle에서 분리, 12파일 841줄) → 커밋 0821b58(트랙 스크립트 6종 멱등성·무누수 보강 및 회귀·속성 기반 테스트 추가)
- **핵심 기계 실측 및 정량 지표**:
  - contents/ 원본 도서 코퍼스: 대용량 PDF 도서 4권, 총 디스크 용량 2.8 GB(데이터통신과-네트워킹 1.2 GB, 디지털-멀티미디어 636 MB, 통신이론 576 MB, HTTP-완벽-가이드 451 MB)
  - .opensource/ 연동: 3개 버전 고정 오픈소스 저장소 심볼릭 링크(kubernetes v1.32.0, linux v6.12.6, opentelemetry-specification v1.40.0)
  - 지식 코드화 산출물 디렉터리 현황: content_data/, practice/, tips/, .book-sources/ 각 0개 파일(스켈레톤 상태)
  - 정준 트랙 스크립트 6종(scripts/*.sh v2.0.0): 총 2,421줄, 총 92개 셸 함수(최장 함수 55줄 <= 피트니스 상한 65줄; cloud-devops·software-architecture와 바이트 단위 동일)
  - Python 테스트 스위트(tests/*.py): 8개 파일, 총 4,483줄, 20개 클래스, 59개 test_* 메서드(기존 1,880줄 단일 test_advanced_quality.py의 22 imports > 15 FF-06 위반을 DAG 말단 리프 quality_support.py 포함 다수 모듈로 분해)
  - 과거 동시성 결함 실측치(tests/test_advanced_quality.py 헤더 기록): 기존 단위 테스트가 놓쳤던 동시 reset.sh 실행 시 68.3% EACCES 경합 실패(CWE-367) → 원자 교체 도입 후 8프로세스 × 5라운드 × 15개 파일 실패 0건
  - 비순환 실스위트 셸 변이 테스트(tests/test_mutation_killing.py): 총 45종 비동치 변이체(기존 30종 + 순환 프로브 사각지대 생존자 14종 + zsh ZERR 트랩 1종; reset.sh 15종, run.sh 7종, test.sh 11종, locate.sh 5종, snippets.sh 5종, help.sh 2종), 실제 스위트 목표 살상률 100%(생존자 0건)
  - Command-Line Interface 감사 도구(cli-audit --strict --json) 단언 기준: verdict == PASS, pass == 30, warn == 0, fail == 0
  - 아키텍처 피트니스(arch-fitness.py --strict --json) 단언 기준: verdict == PASS, violations == 0, must_violations == 0, should_violations == 0, files >= 6
  - 셸 함수 크기·명명 기준: 함수당 최대 65줄(MAX_SHELL_FUNCTION_LINES = 65), 금지 축약 변수 15종, 필수 헤더 인용 5종
  - 크로스셸 차분 테스트 코퍼스: 33개 명령(CWE-59 워크스페이스 탈출 벡터 포함) × 가용 셸(/bin/bash, /bin/zsh, /opt/homebrew/bin/bash)
  - Property-Based Testing (속성 기반 테스트): 6개 프로퍼티(Hypothesis 25~30 examples, 표준 라이브러리 시드 폴백 100 iterations)
  - 상태기반 모델 테스트(KataModelEngine): Hypothesis RuleBasedStateMachine 8 examples × 12 steps, 표준 라이브러리 폴백 3 seeds × 15 steps
  - 2-way Pairwise (쌍대 조합) 커버링 배열: 실행 행렬 23건(전체 480개 조합 대비 127개 2-way 쌍 100% 커버), 검색 행렬 32건(전체 128개 조합 대비 84개 2-way 쌍 100% 커버)
  - Ruff 정적 분석 기준(3개 트랙 중 최엄격): target-version = py39, line-length = 120, McCabe max-complexity = 12, Pylint max-args = 7, 14개 규칙군(E/W/F/N/D/ANN/B/UP/C90/SIM/ARG/PL/ERA/I), tests/**/*.py에서 ERA001만 예외 허용해 모든 테스트 메서드 독스트링(D102/D107)까지 전수 강제
- **관측된 한계 및 미결 연구 질문**:
  - 지식 코드화 산출물 및 매니페스트 미생성: contents/에 4권(2.8 GB)의 대용량 네트워킹·통신 PDF가 배치되어 있으나 content_data/, practice/, tips/가 비어 있어 C/Python/Bash 기반 수련(Kata) 코드 생성과 doctree 파싱은 아직 착수되지 않았으며, .opensource/MANIFEST.json도 없다.
  - 대규모 미커밋 상태 및 최신 스크립트 방어선 대비 변이체 커버리지 격차: scripts/*.sh 6종과 7개 테스트 모듈·ruff.toml·.source-header.json이 워킹 트리에 미커밋 상태이다. test_mutation_killing.py의 45종 변이체는 최신 scripts/*.sh v2.0.0에 추가된 *.bak 격리·CWE-732 umask 077/0600·find 연산자(!, (, ), ,)·run.sh/test.sh의 CWE-22/59 경계 격리·JDK_JAVA_OPTIONS 위생에 대한 전용 변이체를 아직 포함하지 않으며, test_architectural_fitness.py의 _assert_only_pending_upstream_zsh_zerr_delta 코드 블록 치환 로직이 과거 버전의 reset.sh 구조에 결합되어 있다.
  - 줄 단위 변이 치환 및 회귀 테스트 모듈 대형화 잔존: test_mutation_killing.py는 구문 Abstract Syntax Tree (추상 구문 트리)가 아닌 비주석 코드 줄 단위 문자열 치환을 사용하며, test_scripts_idempotency.py는 1,818줄로 정적·실행·검색·리셋 회귀 테스트와 Property-Based Testing (속성 기반 테스트)이 한 파일에 혼재해 cloud-devops·software-architecture 대비 단일 파일 크기가 크다.
  - 외부 도구·스텁 의존성 및 실행 경계: arch-fitness.py·doctree·cli-audit·source-header·ruff 바이너리가 없는 독립 클론 환경에서는 해당 외부 피트니스 게이트만 skipTest 처리되며, Java·TypeScript·JavaScript 분기는 격리 PATH 스텁으로 검증한다. Ruff 실행 시 캐시 생성을 막으려면 --no-cache 옵션을 병행해야 하며, 차분 테스트는 호스트에 설치된 셸(/bin/bash, /bin/zsh, /opt/homebrew/bin/bash)만 대상으로 한다.

### Cluster 8 - Targets and Archive Collector

#### `settlebook` (결과물·검증 대상 · 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data))

- **역할 및 목적**: 외식 프랜차이즈·다점포 기업을 위한 배달 매출 통합 정산 및 불변 복식부기 회계 자동 전표화 백엔드·운영 콘솔 플랫폼(Java 25·Spring Boot 4.2·PostgreSQL 18·Next.js 16·Google Cloud Run v2 서버리스). 코딩 에이전트 제어·9계층 테스트 피라미드·동적 계획법 기반 전수 종단간 검증·동시성/3자 대사 실증 실험·서버리스 카나리/A-B 배포 전략을 실제 프로덕션급 도메인 워크로드에 종단간으로 적용·실측하는 대표 검증 대상 저장소이다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 3겹 소스 헤더·거버넌스 보호 훅: ① .agents/hooks.json Antigravity PreToolUse 훅(scripts/guard_source_header_edit.py, fail-closed)이 YAML 헤더·[왜][동작][확인][한계] 4절 삭제, git commit --no-verify, core.hooksPath 변경, main 직접 푸시, GitHub production 승인(pending_deployments)·브랜치 보호 API 자가 변조를 실행 전 차단, ② .githooks/pre-commit(source-header fix/lint --strict --staged), ③ .githooks/pre-push(SSH 전용 전송으로 enclave-ssh-queue 클릭 승인 강제·main 직접 푸시·금지 경로 *.bak/.pem/.env/references/books 차단·gitleaks 스캔) 및 ci.yml source-header 잡
  - 백엔드 9계층 결정론적 검증 피라미드: ArchUnit 1.5.1 16개 아키텍처 경계 규칙(공유 커널 무의존·도메인 무영속성·부동소수점 화폐 금지·전 관리 엔드포인트 @PreAuthorize·JPA FetchType.LAZY·순환 0), QuickTheories 속성 기반 테스트(2,500건), WebMvc 슬라이스, OpenAPI 3.1.0 계약 스냅샷(백엔드 OpenApiContractSnapshotTest ↔ 프론트엔드 contract.ts 필드 단위 양방향 검증), Testcontainers(PostgreSQL 18 + Pub/Sub Emulator + 동시성 11종), JaCoCo 커버리지 게이트(>=80%), PIT 변이 테스트(>=80%)
  - 동적 계획법(Dynamic Programming) 및 그래프 이론 기반 전수 프론트엔드 회귀 검증(frontend/src/test/dp-state-graph.ts · e2e/dp-exhaustive-paths.spec.ts): Floyd-Warshall 최단 경로, Held-Karp 비트마스크 동적 계획법, 오일러 회로(7×6=42 유향 라우트 전수 순회), 메모이제이션 DAG 전수 경로, ISO/IEC/IEEE 29119-4 0-스위치·1-스위치(Edge-Pair)·비허용 전이(Sneak Path) 전수 실행 및 OpenAPI 엄격 계약·콘솔 오류 0건 강제
  - 데이터베이스 엔진 수준 불변식·격리 강제: PostgreSQL 18 비슈퍼유저(settlebook_app, NOBYPASSRLS) FORCE ROW LEVEL SECURITY(Flyway V5 자식 파티션 직접 권한 회수·fail-closed current_app_tenant_id()), 지연 제약 트리거(DEFERRABLE INITIALLY DEFERRED) 차변=대변 균형·0행 고아 원장 차단, BEFORE UPDATE OR DELETE 불변 원장 트리거, FOR UPDATE SKIP LOCKED 트랜잭션 아웃박스, sql_migration_guard.py(파괴적 SQL 차단 S05·Flyway *:future 롤백 내성 S06)
  - Terraform 5계층 연속 인프라 검증 및 비용 가드: terraform fmt/validate, 생명주기 precondition/postcondition·ignore_changes, Terraform 1.5+ checks.tf 연속 검증 블록 3종(서버리스 3서비스·내부 격리·스케일-투-제로·db-f1-micro 25커넥션 예산·WIF main/owner 조건), 오프라인 mock_provider tftest 5종, tflint 0.64.0, 매일 09:30 KST 읽기 전용 드리프트 감지(drift-check.yml) + check_deploy_status.py 고아 과금 자원 5종 감시, 오프라인 check_cost_guardrails.py + Infracost + live_pricing.py $10 실부담 비용 게이트
  - 공급망·배포·사람 승인 거버넌스: GitHub Environment production 필수 사람 승인(required_reviewers: [coralstay]) + check_branch_protection.py 8종 보호 규칙 드리프트 감시, Trivy 0-CVE + Checkov 하드 게이트 + CycloneDX SBOM + check_license_policy.py SPDX 라이선스 검증 + 불변 @sha256 다이제스트 고정(S14) + SLSA v1.0 출처 증명, coralstay/canary-rollout-lab 3계층 서버리스 카나리(1%->5%->25%->50%, 합성 프로브 15건 S01 맹목 승격 차단, 30분 canary-watchdog.yml, 실패 시 3계층 prev-stable 연쇄 롤백 S11), 기계 생성 원시 리포트 SHA-256 무결성 검증(--check)
- **보유 원시 데이터 및 근거 산출물**:
  - docs/reports/VERIFICATION_REPORT.md 및 docs/reports/summary.json — 11종 검증 도구 네이티브 원시 출력(docs/reports/raw/: junit-summary.json, JUnit XML 20종, jacocoTestReport.xml, pitest-mutations.xml, frontend-vitest.json, gitleaks.json, trivy-config.json, helm-lint.json, cost-guardrails.json, actionlint.json, source-header.json, terraform-validate.json)과 각 파일 SHA-256 해시를 파싱해 기계 생성한 검증 리포트
  - docs/reports/CONCURRENCY_AND_RECONCILIATION_REPORT.md 및 docs/reports/experiments/{baseline.json,after.json} — 락·격리·3자 대사 시나리오 7종(C1~C3, R1~R4)의 기준선(Before) 대비 개선 후(After) 트레이드오프 4축(일관성·처리량·지연 시간·단순성) 정본 실측 스냅샷
  - docs/ops-reports/OPS_REPORT.md, docs/ops-reports/summary.json 및 docs/ops-reports/raw/{live-probe.json,live-pricing.json,ops-activity.json,supply-chain.json} — 라이브 HTTPS 가용성·TLS 만료·서울 리전 실시간 Google Cloud Billing Catalog 단가·공급망·주간 활동 원시 JSON 및 SHA-256 대조 리포트
  - docs/adr/0001~0004 (아키텍처·제3정규형 14테이블, PostgreSQL 17.12 24만 행 EXPLAIN ANALYZE BUFFERS 벤치마크, HTTP/1.1~3·REST API 설계 명세, 2계층 외부 정본 3자 대사 M5 설계)
  - docs/security/owasp-audit-report.md — OWASP Top 10:2021 · API Security Top 10:2023 · STRIDE 6범주 위협 모델링 및 취약점 6건(F1~F6) 조치·실운영 k6/Cloud Armor 검수 기록
  - docs/DEPLOYMENT_STRATEGY.md, docs/runbooks/applied-tools-and-cli-inventory.md, docs/reviews/LATEST.md 및 contracts/openapi/settlebook-v1.openapi.json(16개 경로·25개 스키마 고정 계약)·contracts/proto/experiment_lab.proto·loadtest/k6/*.js(부하 스크립트 3종)
- **핵심 기계 실측 및 정량 지표**:
  - 백엔드 검증 (docs/reports/VERIFICATION_REPORT.md, 2026-12-15): 11/11 도구 통과 — JUnit 89/89 통과 (20개 스위트, 111.18초), ArchUnit 16/16 경계 규칙 통과 (4.857초), QuickTheories 속성 기반 테스트 5속성×500회 = 2,500건
  - 커버리지 및 변이 테스트: JaCoCo 줄 커버리지 86.06% (2,526/2,935, 하한 80%) · 분기 커버리지 68.29% (534/782) [ADR-0001 기록: 전체 줄 86.41%, kernel 100%/100%, settlement.engine 98.4%/92.7%, settlement.rule 98.2%/93.2%], PIT(Pitest 1.19.0) 변이 사멸률 91.14% (288/316 사멸, 미커버 0건, 하한 80%)
  - 프론트엔드 검증: Vitest 72/72 통과 (36개 스위트, 하한 줄 80%·분기 67%), Playwright 20개 브라우저 종단간 테스트 — 동적 계획법 전수 경로(dp-exhaustive-paths.spec.ts)에서 7×6=42 유향 라우트 오일러 회로, 6개 인증 결정 방향성 비순환 그래프 경로(12간선), 1-스위치 상태 전이 쌍(원장 10간선·26쌍, 전표 7간선·11쌍, 규칙 4간선·4쌍, 시뮬레이터 9간선·11쌍) 100% 커버
  - PostgreSQL 17.12 대용량 조회 실측 (ADR-0002, 240,000행 12개월 분산): 비파티션 깊은 OFFSET 15000 대비 월별 RANGE 파티션 프루닝 + 복합 인덱스 + 키셋 탐색 + 행 수준 보안 적용 시 실행 시간 34.182 ms -> 0.230 ms (148.6배 단축), 공유 버퍼 블록 20,788 blocks (~162 MiB) -> 69 blocks (~552 KiB, 301.3배·99.67% 절감), 11개 파티션 프루닝
  - 동시성·3자 대사 기준선 대비 개선 실측 (CONCURRENCY_AND_RECONCILIATION_REPORT.md): C1 누진 로열티 쓰기 스큐 0건(4,400 KRW, 소표본 p95 247->157 ms), C2 8스레드 동시 전송 시 외부 ERP POST 호출 8회->1회 및 회로 차단기 상태 OPEN->CLOSED(실패 호출 4->1회), C3 진행 중 대사 거짓 불일치 3건->0건(찢어진 읽기 0건), R1~R3 외부 정본 장애 탐지 0/3->3/3(내부 1계층은 0/3), R4 커밋 후 타임아웃 재시도 POST 2회->1회(GET 선조회 1회)
  - 보안·공급망 실측: gitleaks 유출 0건, Trivy config 309건 통과(CRITICAL/HIGH/MEDIUM/LOW 0건), 컨테이너 3종 Trivy HIGH 취약점 9건->0건, OWASP 감사 식별 결함(치명 1·높음 4·중간 1) 6건 전량 조치, helm lint 3/3, actionlint 0건, source-header 엄격 모드 0건, terraform validate 0건, terraform mock_provider 테스트 5종, 연속 검증 check 블록 3종
  - 운영·비용·부하 실측 (OPS_REPORT.md 2026-12-17 및 README): 라이브 엔드포인트 4/4 정상, TLSv1.3 만료 66일 잔여, 서울 리전(asia-northeast3) 9종 SKU 기준 서버리스 월 정가 $15.04(GKE $148.90 대비 ~90% 절감)·크레딧 차감 월 실부담 $0.00(상한 $10.00·예산 15,000 KRW), 주문당 한계 변동 원가 $0.00000125(₩0.0018/건), k6 실운영 HTTPS 스모크 322요청(644/644 체크 100%, 실패 0.00%, p95 59.69 ms; ADR-0001 기록 335요청 p95 27.51 ms), Gradle 선언 43건·프론트엔드 잠금 581종(npm audit CRITICAL/HIGH 0건), 총 커밋 63건(최근 7일 53건, 원격 워크플로 성공률 90.0%)
- **관측된 한계 및 미결 연구 질문**:
  - 동시성·대사의 구조적 경계(CONCURRENCY_AND_RECONCILIATION_REPORT.md): Single-Flight(단일 비행 병합)는 단일 자바 가상 머신 메모리 경계에 한정되며 다중 인스턴스 간에는 DB 행 락·외부 멱등 키에 의존, 누진 로열티의 순차 누적 매출 의존성으로 인한 동일 매장 직렬화 비용 잔존, Read-Before-Retry도 두 장군 문제(Two Generals' Problem)로 이론적 경합 0 불가, 독립 시스템 간 2단계 커밋 불가로 사후 차집합 대사 채택, C1·C3의 소표본 p50/p95 지연은 워밍업 없는 참고치로 통계적 꼬리 지연 검증은 외부 부하 생성기 분리 필요
  - 실운영 데모·서버리스 비용 경계($10 게이트): SPRING_PROFILES_ACTIVE=serverless,demo 프로필, Cloud SQL 단일 존 db-f1-micro·삭제 보호 false, /sim·/swagger-ui 공개 경로, 와일드카드 IP 도메인(sslip.io) 또는 기본 run.app 주소 유지 — 상용 고객사 전환 시 prod 프로필·지역 고가용성 DB·자체 도메인·별도 워커 전환 필요
  - 미완료 상용화·고도화 과제: 무중단 다중 HMAC·JWKS 키 회전, 웹훅 비밀 키 KMS 봉투 암호화, Terraform 원격 Google Cloud Storage 상태 백엔드 이전, Continuous Delivery 3갈래(cd-image-release·Argo CD·Cloud Deploy) 단일화, Google Cloud Trace 실제 분산 추적 및 Cloud Monitoring 알림 채널 연결, 실제 백엔드 기동 전체 스택 Playwright E2E(현재는 OpenAPI 계약 검증 모의 서버 기반), Next.js Content-Security-Policy의 'unsafe-inline'을 요청별 Nonce로 전환, 2030년 이후 월별 파티션 자동 생성 스케줄러 및 다중 파드 보존 배치 분산 락
  - 카나리·A/B 배포 경계(docs/DEPLOYMENT_STRATEGY.md): Cloud Run 기본 session_affinity는 스케일-투-제로·재시작 시 재할당 가능한 최선형(Best-effort)이므로 다중 일자·재방문 A/B에는 쿠키 해시 버킷팅 또는 엣지 태그 라우팅 추가 필요, 내부 전용 계층(simulator·api)은 ingress=internal 제약으로 외부 러너 직접 15건 프로브 불가, 복식부기 원장 스키마·정산 차액 계산 불변식은 A/B 실험 대상에서 영구 제외, 리비전 분할 A/B는 서비스당 동시 1개 실험으로 제한

#### `media-orchestrator` (결과물·검증 대상 · 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data))

- **역할 및 목적**: PDF 문서를 안전하게 수집·검증·추출·구조화해 포터블 마크다운(.pmd.md, pmd.v1)과 JSON·청크·품질 보고서로 변환하는 Python 3.14 기반 문서 인공지능 처리 백엔드(FastAPI·Celery·RabbitMQ·Redis·PostgreSQL 17·React 19·Google Cloud Run v2/온프레미스 폐쇄망/GPU vLLM). Java 진영의 9계층 테스트 피라미드·ArchUnit·AST 변이 테스트·CNCF OpenFeature 피처 플래그·서버리스 카나리/A-B 배포·3겹 에이전트 훅 거버넌스를 Python 생태계에 이식·실증하는 검증 대상 워크로드 저장소이다.
- **적용된 소프트웨어 공학 통제 장치**:
  - Python 9계층 테스트 피라미드(L1~L9) 및 Python판 ArchUnit(tests/architecture/test_architecture_fitness.py): 표준 ast.parse() 기반 ARCH-01(5계층 역방향·프레임워크 임포트 차단), ARCH-02(Tarjan 강결합 요소 순환 의존성 0건), ARCH-03(모든 test_*.py 계층 마커 필수 감사), ARCH-04(모듈 내부 팬아웃 <=12 제한); L1 Hypothesis 속성 기반 테스트, L3 FastAPI TestClient/httpx.MockTransport, L4 OpenAPI 3.1·Proto3·.pmd.md 6대 불변식 계약, L5~L6 실제 PostgreSQL·RabbitMQ·Redis·MinIO 통합/E2E, L8 mut-audit.py AST 변이 테스트(>=75%), L9 coverage.py 줄·분기 커버리지(>=80%) + SonarQube
  - 3겹 에이전트·Git 훅 및 사람 승인 거버넌스: ① .agents/hooks.json Antigravity PreToolUse 훅(scripts/guard_source_header_edit.py, fail-closed), ② .githooks/pre-commit(source-header fix/lint --strict --staged), ③ .githooks/pre-push(SSH 전용 전송으로 enclave-ssh-queue 클릭 승인 강제·main 직접 푸시·금지 경로 차단·gitleaks 스캔), ④ GitHub Environment production 필수 사람 승인(coralstay) 및 비상 롤백 production-rollback 분리 + check_branch_protection.py 드리프트 감시
  - 실행 격리·보안·장애 방어 메커니즘: 네이티브 PyMuPDF SIGSEGV/SIGKILL 방어용 OS 하위 프로세스 격리(subprocess_runner + ru_maxrss/타임아웃), 파서 진입 전 preflight.py(os.lstat 심볼릭 링크 차단·FlateDecode 압축 폭탄 탐지·16진수 난독화 /Java#53cript 검사), TarSlip(CWE-22) 안전 실패 재현 번들(repro_bundle.tar.gz + 오프라인 doc-repro CLI), Zero Trust 역할 분리 인증(hmac.compare_digest) + 10대 장애 방어(DistributedLockService·CleanupBudget·VllmCircuitBreaker·redact_sensitive_event·SAVEPOINT 업서트·Redis Lua Compare-And-Delete)
  - 2계층 점진 배포·피처 플래그·공급망·비용 게이트: coralstay/canary-rollout-lab 고정 커밋 엔진(워밍업 3회·합성 프로브 15건 S01·Zero Trust acceptance_check·1%->5%->25%->50%·S08 GCS 공유 상태 폴백·30분 canary-watchdog.yml·S11 자동 prev-stable 롤백), 내장 CNCF OpenFeature 객체지향 피처 플래그(단조 SHA-256 비율 버킷팅·AuditTelemetryHook·FeatureStrategyRouter·FlagLifecycleAuditor), Trivy 0-CVE·Checkov·CycloneDX SBOM·불변 @sha256 다이제스트(S14)·SLSA v1.0 출처 증명, Terraform 5계층 검증(checks.tf 2블록·tflint·음성 tftest·ignore_changes·drift-check.yml) + 3계층 $10 비용 게이트(물리 상한·14,000 KRW 예산·Infracost/check_cost_guardrails.py)
- **보유 원시 데이터 및 근거 산출물**:
  - docs/reports/VERIFICATION_REPORT.md, docs/reports/summary.json 및 docs/reports/raw/ 12종 원시 도구 산출물(pytest-l1-l4.junit.xml, coverage.json, mutation-preflight.json, ruff.json, gitleaks.json, trivy-config.json, kubeconform.json, terraform-test.jsonl, cost-guardrails.json, actionlint.json, source-header.json, frontend-vitest.json) + SHA-256 무결성 검증
  - docs/ops-reports/OPS_REPORT.md, docs/ops-reports/summary.json 및 docs/ops-reports/raw/{live-probe.json,live-pricing.json,ops-activity.json,supply-chain.json} — 라이브 Cloud Run 가용성·TLS·서울 리전 실시간 단가·공급망·활동 원시 데이터
  - docs/architecture/ 5종 명세서(ARCHITECTURE_DECISIONS.md 7개 ADR, PYTHON_TESTING_AND_ARCHITECTURE_FITNESS.md 9계층·국제표준 5축 매트릭스, API_STANDARDS_AND_STRIDE.md, DATABASE_3NF_DESIGN.md 11테이블 ERD, PORTABLE_MARKDOWN_SPEC.md pmd.v1 규격)
  - docs/security/OWASP_SECURITY_AUDIT.md, docs/operations/PRODUCTION_FAILURE_DEFENSES.md(10대 장애 방어 매트릭스), docs/DEPLOYMENT_STRATEGY.md, docs/reviews/LATEST.md
  - contracts/openapi/document-v1.openapi.json, contracts/proto/(Protocol Buffers gRPC 스펙), benchmarks/k6/document_load_test.js, references/MANIFEST.md(도서 44권·공식 문서 35건·오픈소스 34개 카탈로그)
- **핵심 기계 실측 및 정량 지표**:
  - 기계 생성 검증 리포트 (docs/reports/VERIFICATION_REPORT.md, 2026-12-15): 12/12 도구 전량 통과 — pytest L1~L4 93/93 통과(14.535초), coverage.py 줄 88.55%(4,881/5,512)·분기 72.85%(1,017/1,396)·종합 85.38%(게이트 >=80%), mut-audit.py 코어 3모듈(preflight·portable_markdown·text_normalization) AST 변이 점수 86.07%(105/122 사멸, 생존 17, 하한 75.0%, 139.611초)
  - 정적 보안·인프라·프론트엔드 검증: Ruff + Bandit S 위반 0건, gitleaks 비밀 유출 0건, Trivy config 210건 통과(CRITICAL/HIGH/MEDIUM/LOW 0건), kubeconform 유효 10건·제외 1건·오류 0건(총 11 리소스), GCP Terraform 오프라인 단위 테스트(terraform test) 4/4 통과, 오프라인 $10 비용 가드레일 통과, actionlint 0건, source-header --strict 위반 0건, 프론트엔드 Vitest 11/11 통과(6 스위트)
  - 주간 서비스 운영 실측 (docs/ops-reports/OPS_REPORT.md, 2026-12-17): 4/4 정상 — 라이브 엔드포인트 4/4 정상, TLSv1.3 만료 66일 잔여, 최대 지연 8,971.0 ms, HSTS 확인; 서울 리전(asia-northeast3) 9종 SKU 기준 월 5,000건 처리 예상 비용 $1.2975(상한 $10.00·청구 예산 14,000 KRW), 1만 건당 한계원가 $2.2650; Python 잠금 패키지 96종·프론트엔드 192종·Dependabot 5생태계(npm audit CRITICAL/HIGH 0건); 최근 7일 커밋 42건(총 52건, 원격 워크플로 성공률 95.0%)
  - 아키텍처·도메인 규모: PostgreSQL 제3정규형(3NF) 11개 테이블, doctree@dd5ffdc 이식 순수 문서 코어 알고리즘 15개 모듈, 품질 규칙 R1~R9, 포터블 마크다운(pmd.v1) 6대 이식성 불변식, Prometheus 7대 이상·보안 알림 규칙, ARCH-04 모듈 내부 팬아웃 예산 <=12(초기 orchestrator.py 팬아웃 14 적발 후 파사드 분해 실증), 실무 장애 방어 카탈로그 10종, 참조 카탈로그(도서 44권·공식 문서 35건·오픈소스 코드 34개)
  - 카나리 롤아웃 계약 임계치(docs/DEPLOYMENT_STRATEGY.md · deploy/rollout.json): 단계 1%->5%->25%->50%, 워밍업 3회 + 합성 프로브 3종×5라운드 = 15건(min_canary_requests: 15), soak_seconds 120초, 자동 중단 오류율 >2.0%(또는 대조군 대비 +1.5%p, 25% 이상 즉시 중단), p95 지연 >3,000 ms(또는 대조군 2배 초과 & +250 ms 회귀), 크래시 >0, 방치 카나리 상한 24시간, 비상 롤백 소요 10~20초
- **관측된 한계 및 미결 연구 질문**:
  - 월 $10 서버리스 모드(managed)의 의도된 운영 경계: 추가 DB 고정비를 피하기 위해 컨테이너 내부 임시 SQLite(/tmp/media_orch.db)와 인라인 하위 프로세스를 사용하므로 유휴 스케일-투-제로 전환 시 로컬 작업 이력이 초기화됨(카나리 중 활성 작업만 Google Cloud Storage 공유 상태 폴백 S08으로 보호). 영구 비동기 처리는 docker-compose/vm_compose(PostgreSQL 17+RabbitMQ 4+Redis 7+Celery) 모드 필요
  - 보안·확장성 잔여 한계(OWASP_SECURITY_AUDIT.md): 현재 정적 역할 분리 API 키(client/admin) 사용으로 다중 테넌트 세션 필요 시 OAuth 2.0/OIDC JWKS 확장 필요, SlidingWindowRateLimiter는 단일 인스턴스(max_instance_count=1) 인메모리 구현으로 수평 확장 시 Redis 분산 속도 제한기 교체 필요, 정적 UI CSP에 style-src 'unsafe-inline' 잔존, 외부 제3자 침투 테스트 미수행
  - 성능·아키텍처 경계: OS 하위 프로세스 격리(subprocess_runner)는 작업당 Python 인터프리터 기동 80~150 ms 오버헤드 발생, StoragePort는 30~100 MiB 메모리 버퍼 기반 전송(수 GB 스캔 파일용 청크 스트리밍 미구현), 정적 AST 아키텍처 테스트(L2)는 importlib.import_module 문자열 동적 임포트 탐지 불가, AST 변이 테스트(L8)는 실행 비용상 핵심 3모듈 집중 적용, Cloud Run session_affinity 최선형 제약(다중 일자 A/B는 내장 OpenFeature SHA-256 버킷팅 사용 필요)
  - AI 시대 실무 고도화 미해결 로드맵 4대 과제(README §4.2): ① 골든 PDF 5~10종 고정 데이터셋 기반 자동 평가 벤치마크 하네스(R1~R9 통과율·읽기 순서·문자 손실률·지연), ② MockVlmClient 외 실제 vLLM/외부 시각 언어 모델(Vision-Language Model) 1회 실측 리포트(p95 지연·토큰 비용·2단계 에스컬레이션 발동률), ③ AI 에이전트용 Model Context Protocol(MCP) 서버 어댑터 구축, ④ 핵심 모듈 직접 타이핑·장애 재현 체화

#### `toy-project/react-next-spring-postgresql-terraform-aws` (결과물·검증 대상 · 검증 대상 워크로드 (Target Workload) + 근거 데이터 (Evidence Data))

- **역할 및 목적**: 통합 계정·다중 인증(LOCAL·휴대폰 OTP·Google·GitHub·Naver·Kakao·Cognito)·게시판·이미지 첨부·관리자 기능을 갖춘 풀스택 웹앱(Next.js 16·Spring Boot 4.1·Java 25·PostgreSQL 18·Terraform/AWS)이자, Rocky Linux 9.8 UTM 개발 VM·Podman·k3s 기반 로컬 플랫폼 워크벤치. Claude Code 에자일 훅(testFirst), backlog.md 의사결정·의존성 작업 순서, 13경계 테스트 지도, 커버리지 래칫·OpenAPI 계약·변이 테스트 등 에이전트 주도 엔지니어링 통제가 장기간(77태스크·79커밋) 적용되는 검증 대상 워크로드 저장소이다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 에이전트 테스트 선행·사람 서명 훅(.claude-code-agile-hooks.json): testCommand(make test), 7개 소스 글롭 ↔ 6개 테스트 글롭 기반 testFirst(테스트 우선 개발) 규칙, humanSigners(["human"]) 정책 및 backlog.md 의존성 위상 정렬(work_order.py → work-order.md 해시 검증)
  - 13경계 테스트 피라미드·층 분류·계약·래칫 자동 감시(scripts/test/test_layers_test.sh · repo_test.sh): ① JUnit 5 @Tag(unit/slice/integration/contract)와 Vitest projects 분류 누락·중복 소스 감시, ② docs/test-boundaries.md의 파일 glob·커버리지 하한·변이 하한이 실제 build.gradle.kts·vitest.config.mts·scripts/_sonar.sh와 일치하는지 교차 검증, ③ OpenAPI 계약 양방향 검증(ContractResponseFilter가 모든 백엔드 통합 응답 검사 + ajv가 모든 MSW 요청/응답 검사 + contract-ops-reporter가 미모의 연산 보고), ④ 실측-0.5%p 내림 기반 커버리지 래칫(floor) 및 SonarQube CI 전체 코드 래칫 게이트(board-ci-backend/frontend)
  - 접근성·변이 테스트 강제: 모든 33개 프론트엔드 slice 파일 및 page.tsx에 axe-core 위반 0건 단언 강제(test_layers_test.sh가 누락 파일 차단), 백엔드 PIT(pitest, mutationThreshold 82%) 및 프론트엔드 StrykerJS(make test-mutation) 변이 게이트
  - 로컬 VM 신원·Secure Enclave 키·메모리 상호배제 사전 검사(scripts/_vm.sh · _k8s.sh · _sonar.sh): Secretive 하드웨어 키(ai-claude-code, 파일 개인키 생성 금지)·소켓·지문 사전 검증, 게스트 hostname 신원 불일치 시 실행 차단, flock(/tmp/board-repo-test.lock) 동시 실행 잠금, 8GB 맥·5GB VM 보호를 위한 단일 진입점 k8s_preflight(MemTotal/MemAvailable·프로필 예산 합계 <=2432 MiB·Testcontainers/SonarQube/k3s 상호 배제 강제 및 테스트 시작 시 k3s 자동 중지), Rocky Linux SELinux enforcing 유지 강제
  - 인프라·다이어그램·비용·운영 안전장치: Terraform 12개 오프라인 mock_provider 테스트(infra/platform의 관리형 AWS 리소스 금지 허용 목록 강제 포함), kubeconform 고정 커밋 SHA 오프라인 스키마 검증, CloudFront Function 페이지 목록 ↔ Next.js page.tsx 일치 테스트(cf_function_test.mjs), Graphviz DOT↔SVG 구조·색상 토큰 일치 검증(build-diagrams.py --check), 백엔드 기동 시 ProductionSafetyCheck fail-fast(공개 시크릿·COOKIE_SECURE·SMS_PROVIDER·DB 타임아웃 상한 검증), Infracost cost-guard.sh($30 상한), source-header 검사 스크립트(source_header_check.py)
- **보유 원시 데이터 및 근거 산출물**:
  - docs/test-boundaries.md 및 diagrams/test-boundaries.dot(docs/diagrams/test-boundaries.svg) — 백엔드 도메인에서 브라우저·운영 URL까지 13개 시스템 경계(B1~B13), 12개 사용자 여정(J1~J12), 피라미드 층별 테스트 개수·커버리지 래칫·변이 점수 실측표
  - backlog/docs/doc-1~4 — 아키텍처 계획(doc-1), 예외 상황 전수 목록(doc-2), OWASP Top 10 2021 / ASVS L2 기준 보안 현황 조사(doc-3), 로컬 Rocky 9.8 VM·k3s·관리형 미사용 플랫폼 전환 결정 기록(doc-4)
  - backlog/decisions/decision-1~11, backlog/tasks/task-1~78(77건) 및 backlog/work-order.md — 해시 고정된 의존성 기반 8단계 작업 순서 및 각 태스크의 AC·DoD·실측 진행 노트(예: TASK-74 PIT 실측 593/702 및 axe-core 64상태 0위반 기록)
  - contract/openapi.json(자동 생성 API 계약 정본), deploy/k8s/budgets.txt(VM·k3s·SonarQube 메모리 예산 단일 정본), diagrams/render-env.txt(Graphviz 결정적 렌더 환경 기준), infracost.yml·infracost-usage*.yml(AWS 스팟 보정 비용 추정 설정)
- **핵심 기계 실측 및 정량 지표**:
  - 백로그 진행 현황 (backlog/tasks/ 77건): 완료(Done) 45건, 진행 중(In Progress) 2건(TASK-74 등), 예정(To Do) 30건 — 의사결정 기록(decision-1~11) 11건, 설계·조사 문서(doc-1~4) 4건, 초안(draft-23~26) 4건, 의존성 위상 정렬 8단계 work-order.md, 총 Git 커밋 79건
  - 테스트 피라미드 실측 규모 (docs/test-boundaries.md, 2026-12-09~11 VM 실측): 13개 시스템 경계(B1~B13) 및 12개 사용자 여정(J1~J12) 정의; 백엔드 전체 1,546개(TASK-72 전 888개에서 확장) — 단위 52클래스 639개 + 슬라이스 16클래스 168개(단위+슬라이스 807 > 통합 739) + 통합 95클래스 739개(@IntegrationTest 89 + @DataJpaTest 6), 계약 14개(스펙 4 + 규칙 10); 프론트엔드 단위 24파일(430개 통과) + 슬라이스 33파일(345개·대표 상태 64곳 axe-core 위반 0건) + 계약 3파일 14개 + Playwright E2E 8시나리오; 인프라 Terraform tftest 12개 스위트 + 셸 스위트 12종
  - 커버리지 래칫 및 SonarQube CI 게이트 실측: 백엔드 LINE 97.30%(3,209/3,298, 게이트 88%) · BRANCH 91.53%(1,404/1,534, TASK-71 83.25%/floor 82% -> 래칫 floor 91%, Sonar 합산 91.06%, CI 게이트 버그 <=6·취약점 <=7·중복 <=3%); 프론트엔드 lines 95.81%(1,788/1,866, 게이트 92%) · branches 93.79%(1,497/1,596, TASK-71 91.87% -> TASK-73 91.16%/floor 91% -> 래칫 floor 93%, Sonar 합산 94.47%, CI 게이트 버그 0·취약점 0·중복 <=3%)
  - 변이 테스트 실측 (TASK-74): 백엔드 PIT(pitest 1.30.2, 단위 층 265클래스) 84.47%(593/702 사멸, 미커버 75, test strength 95%, 실행 396초, VM 최대 메모리 2,747 MB / 4,649 MB) -> 하한 mutationThreshold 82%(내림-2점); 프론트엔드 StrykerJS 10.1.1(핵심 lib 7모듈)은 설정 완료·VM 실측 대기 중
  - 로컬 8GB Mac · 5GB Rocky 9.8 VM 메모리 예산 실측 (deploy/k8s/budgets.txt): VM MemTotal 실측 4,649 MiB(하한 vm-min 4,500 MiB), k3s 서버 1,024 MiB, 켠 프로필 예산 상한 2,432 MiB, core 프로필 예산 1,600 MiB(실측 사용량: 기본 667 -> k3s+애드온 1,457 -> core 켬 1,953 -> k3s-stop 736 MiB, 설치+빌드 최대 1,871 MiB), SonarQube 단독 모드 하한 2,600 MiB(실측 RSS 약 2,000 MiB)
  - AWS 비용 추정 및 보안 현황 조사: 레거시 infra/main(EC2 t4g.small + CloudFront) 약 $20~21/월, 새 실배포 설계 infra/platform(t4g.large 스팟 + EBS 60GB + EIP) 약 $23~28/월(밤 12시간 정지 시 ~$16/월, Infracost 상한·AWS Budgets $30/월); doc-3 보안 조사(OWASP Top 10 2021 / ASVS L2)에서 높음 2건·중간 7건·낮음~중간 5건 갭 식별 및 후속 태스크 배정
- **관측된 한계 및 미결 연구 질문**:
  - 미완료 플랫폼·보안·비기능 태스크(30건 To Do + 2건 In Progress): doc-4 계획 중 k3s 다음 단계인 프론트 Next 서버 분리(TASK-37), 보안 하드닝·공급망(TASK-38~40·51), GitOps Argo CD(TASK-41), Argo Rollouts 카나리(TASK-44), Traefik 섀도우 미러링(TASK-45), Kafka/gRPC/GraphQL/WebSocket/SSE/Webhook/MQTT 다중 프로토콜(TASK-46~50), C libbpf/CO-RE eBPF 에이전트 3모듈(TASK-53~55), 검진센터(TASK-56~58), E2E 확대(TASK-75), 이미지·k3s 자동 실측(TASK-76), k6/ZAP 비기능 테스트(TASK-77), AWS k3s 스팟 실배포(TASK-52)는 백로그 예정 상태이며 아직 미구현이다
  - TASK-74 진행 중 차단 사유: 맥 잠금으로 Secretive SSH agent 접근이 거부되어 프론트엔드 StrykerJS 변이 실측(thresholds.break 확정)과 최종 VM make test-mutation/test-coverage 실행이 보류 상태이다
  - 커밋 훅 시간 초과 fail-open 한계(README): .claude-code-agile-hooks.json 커밋 훅의 make test가 Claude Code 훅 시간 제한(600초)을 넘기면 훅이 취소되어 커밋이 차단되지 않고 통과(fail-open)할 수 있어, 커밋 전 수동 make test 종료 코드 0 확인이 필요하다
  - 보안·테스트 구조적 빈틈(doc-3·test-boundaries.md): 현재 응답 보안 헤더(CSP·HSTS·X-Frame-Options) 및 CI 의존성/시크릿 스캔(Trivy/gitleaks/SBOM) 부재(TASK-38~40 예정), jsdom 기반 axe-core는 색 대비·초점 표시·확대·실제 화면 낭독기 검증 불가(TASK-75·77 예정), OAuth/SMS는 stub 검증만 수행해 실제 제공자 응답 변경 미탐지, infra/platform은 아직 AWS에 apply 전이며 persistent 스팟 요청 삭제 시 자동 취소 여부 및 lb_node PROXY protocol/WAF 배치는 TASK-52로 이관됨

#### `dev-tools/central-docs-collector` (실험 1·2 공통 · 실험 기구 (Instrument) + 기반 환경·거버넌스 (Foundation/Governance) + 지식 코드화 코퍼스 (Knowledge-as-Code Corpus))

- **역할 및 목적**: ~/githubs 워크스페이스 전체의 설계·운영·보안·의사결정 문서·Git 커밋 이력(사람·AI 서명 포함)과 4대 글로벌 AI 도구(~/.claude, ~/.gemini, ~/.codex, ~/.cursor)의 전역 규칙·메모리·플랜·스킬·훅·프롬프트·L4 실행 궤적을 6계층 민감정보·저작권 정화 필터를 거쳐 ~/central-docs에 평탄 사본 + L0~L4 프롬프트·컨텍스트 5계층 트리로 통합 수집·아카이빙하는 실험 기구이자 지식 코드화 도구이다. 수집 결과로 실험 1·2의 전 저장소 원시/근거 데이터셋(trajectories JSONL, prompts JSONL, COVERAGE_AUDIT.md, DECISIONS_INDEX.md, MANIFEST.json)을 생성하며, 자체 코드베이스에 5계층 DAG·아키텍처 피트니스(FF-01~07)·19모듈 6연산자 AST 변이 테스트 등 최고 강도의 결정론적 품질 게이트를 내장한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 아키텍처 피트니스 함수 게이트(test_advanced_quality.py, FF-01~FF-07): 5계층 DAG(L0 Kernel -> L1 Pure -> L2 IO/Security -> L3 Adapters/Writers -> L4 CLI/Pipeline -> L5 Facade) 경계 강제, Tarjan 강결합 요소 순환 의존성 0건, L0/L1 순수 계층 I/O 9종·Path.home() 금지, PEP 562 지연 임포트 서브프로세스 검증, 모듈 <=450줄·함수 <=65줄·파라미터 <=7·실중첩 <=3·순환 복잡도 <=12·축약 식별자 금지(FF-05)·유출 결합도 Ce <=12·임포트 <=15, central-docs-collector.py AST 파사드 명세표 일치 검증 및 수집 전 자체 테스트 자동 실행(central-docs 실행 시 run_self_tests)
  - 자체 순수 stdlib 전모듈 6연산자 AST 변이 테스트 엔진(test_mutation_quality.py): 디스크 무수정 메모리 AST 변이(ComparisonOp·BooleanOp·UnaryNot·BoundaryConstant ±1·BranchInvert L3 포섭·ReturnValue) + optimize=0 Trivial Compiler Equivalence(TCE) + sys.settrace 커버리지 가지치기(미커버 분모 유지) + 기준선 비례 타임아웃 + 격리 워커 서브프로세스로 19개 핵심 모듈 각각 살상률 >=85% 및 비타임아웃 >=80% 강제
  - 다중 고급 검증 오라클 스위트: Hypothesis 속성 기반 테스트 + stdlib 시드 고정 폴백(바이트 멱등성·탐색 순서 불변 결정성·정화 고정점·*.bak/시크릿 차단), RuleBasedStateMachine 상태 머신(ST-1~3)·변성 관계(MR-1~5)·쌍대 조합(PW-1~3), 4종 차분 오라클(DF-1 HEAD 모놀리스·DF-2 Python 3.9 vs 3.14·DF-3 stdlib RFC 3986/1918·DF-4 SQLite WAL), 장애·시그널 주입(FI-1~4 ENOSPC/EXDEV/SIGTERM/SIGPIPE)·4프로세스 배타락/TOCTOU 동시성(CC-1~4)·적대적 엣지케이스(EC-01~28)
  - 6계층 공개 정화 필터 및 심층 파일시스템 보안 경계(collector/redaction.py · path_security.py · locking.py · cleanup.py · git_extractor.py): 보안 자격증명(선형 O(N) PEM/PGP 스캐너)·PIPA 개인정보·저작권/GDrive·로컬 OS 계정명/사설 IP(RFC 1918)·외부 0600 비공개 사전(Fail-Closed)·감정표현 정화; 6채널 심링크·*.bak 격리 차단, O_NOFOLLOW 원자적 읽기/쓰기(write_text_atomic_if_changed), flock 배타락, macOS APFS 대소문자 비구분 타겟 탈출 차단, Git 저장소 로컬 gpg.program RCE·외부 gitdir·ops 훅 실행 차단, O(N) 선형 시간 ReDoS 및 반복 스택 JSON 정화 방어
  - 에이전트 친화 CLI 계약(AE-01·AE-09·CLI-08, collector/pipe_render.py · cli.py): 표준 5키 JSON·줄별 flush NDJSON 파이프 출력(stdout 순수성 보장·상태 배너 격리), 표준 6절 도움말 및 -V 옵션, 닫힌 파이프(SIGPIPE) 시 POSIX 종료 코드 141 반환, source-header 4절 주석 규약(.source-header.json) 및 Ruff 준수
- **보유 원시 데이터 및 근거 산출물**:
  - 수집 기구가 생성·유지하는 ~/central-docs 아카이브 스키마 및 산출물 명세(collector/writers/*.py): trajectories/data/<session_id>.jsonl 및 sessions/{antigravity,claude}/*.md(L4 실행 궤적), prompts/data/{claude-and-antigravity,claude,antigravity,all-tools}.jsonl(Append-only 정화 프롬프트 원시 데이터셋), COVERAGE_AUDIT.md(미분류 문서 0건·단조 증가 불변식·정화 집계 감사 보고서), DECISIONS_INDEX.md, PROMPT_HIERARCHY.md, MANIFEST.json(SHA-256 매니페스트), by-repo/<저장소>/00-L0~04-L4 트리
  - collector/hierarchy_specs.py — L0~L4 프롬프트·컨텍스트 5계층 메타데이터, 충돌 해소 규약, 배치 규칙, 작성 템플릿, Chip Huyen 링크 15종, 핵심 논문 9종 및 라이선스 매핑이 코드로 고정된 정적 지식 카탈로그
  - collector/writers/references.py — 보유 도서·논문 234건 ISBN-13/DOI/arXiv 검증 대장(verified-library-catalog.md) 동기화, 논문 읽기 노트 정화 및 BIBLIOGRAPHY.bib 색인 로직
  - 11개 검증 스위트 자체가 내장한 회귀·보안·차분·변이 증거(test_advanced_quality.py, test_mutation_quality.py, test_properties_central_docs_collector.py, test_behavioral_quality.py, test_differential_quality.py, test_resilience_quality.py, test_security_round5.py 등)
- **핵심 기계 실측 및 정량 지표**:
  - 코드베이스 모듈화 규모: 6,528줄 모놀리스를 Python 3.9+ 표준 라이브러리 전용 5계층 단방향 비순환 그래프(DAG) 패키지(collector/ 44개 모듈 + 449줄 L5 파사드 central-docs-collector.py)로 분해, 총 Git 커밋 28건
  - 테스트 스위트 규모: 11개 테스트 파일 총 179개 테스트 함수(test_central_docs_collector.py 33, test_unit_security_and_io.py 31, test_advanced_quality.py 28, test_unit_writers_ops_and_facade.py 23, test_unit_domain_and_cli.py 15, test_properties_central_docs_collector.py 12, test_behavioral_quality.py 11, test_security_round5.py 11, test_resilience_quality.py 10, test_differential_quality.py 4, test_mutation_quality.py 19모듈 전수 변이 러너 1)
  - 아키텍처 피트니스 함수 수치 예산(FF-01~FF-07, test_advanced_quality.py): 단일 파일 <=450줄, 함수 길이 <=65줄, 파라미터 <=7개, 실중첩 깊이 <=3단, 순환 복잡도(CC) <=12, FF-05 금지 축약어 47종 + 1글자 식별자 금지, 유출 결합도(Ce) <=12, 총 임포트 <=15, Tarjan 강결합 요소 순환 0건, L0(4모듈)·L1(8모듈) I/O 모듈 9종 및 Path.home() 호출 0건
  - 전모듈 6연산자 AST 변이 테스트 기준(test_mutation_quality.py): L0~L5 핵심 19개 프로덕션 모듈 각각 독립 변이 살상률 >=85.0%, 비타임아웃 살상률 >=80.0%, 전체 변이 후보 >=1,000건, 전체 합산 살상률 >=85.0%, 전체 타임아웃 비율 <=5%(모듈별 <=max(2, 10%)) 강제
  - 독립 검증 라운드 결함 회귀 고정 수: Round 1(18건), Round 2(16건), Round 3(8건), Phase 1A 적대적 엣지케이스 28건(EC-01~EC-28), Round 5 보안·신뢰성 결함 21건(RCE·APFS 우회·심링크 6채널·정화 우회·ReDoS·깊은 JSON 등), 행위·장애 검증(상태 머신 ST-1~3, 변성 관계 MR-1~5, 쌍대 조합 PW-1~3, 차분 오라클 DF-1~4, 장애/시그널 FI-1~4, 동시성/TOCTOU CC-1~4), stdlib 프로퍼티 폴백 반복 >=100회
  - 아카이브·레퍼런스 구조 규격: 프롬프트·컨텍스트 5계층(L0~L4), 4대 글로벌 AI 도구 수집(~/.claude·~/.gemini·~/.codex·~/.cursor), 6대 공개 정화 필터 계층, 마크다운 쇼케이스·궤적 분할 상한 400 KB, Chip Huyen 공식 링크 15종, 프롬프트·컨텍스트 핵심 논문 9종 + 읽기 노트, 보유 도서·논문 234건 ISBN-13/DOI/arXiv 서지 대장 동기화, AE-01/AE-09 표준 5키 JSON/NDJSON 출력 및 SIGPIPE POSIX 종료 코드 141
- **관측된 한계 및 미결 연구 질문**:
  - 플랫폼 및 테스트 환경 제약: macOS launchd 주기 실행·알림 옵션은 darwin 전용이며, chmod 000 읽기 거부 검증(test_resilience_quality.py·test_security_round5.py)은 비루트(non-root) 환경에서만 활성화됨; 차분 테스트 DF-1(HEAD 모놀리스 비교)은 Python 3.11+에서, DF-2는 /usr/bin/python3 존재 시 실행됨
  - 변이·정적 검증 범위 경계: test_mutation_quality.py는 실행 비용 통제를 위해 1차 단일 사이트 변이만 생성하고 고차(2-사이트 이상) 변이는 제외하며, 서브프로세스 섀도 격리는 외부 mut-audit.py와 교차 검증함
  - 저작권 및 데이터 비수정 경계: 원문 PDF·HTML·초록 전문 사본은 저작권 원칙상 수집·생성하지 않고 공식 URL·라이선스·BibTeX·자기 말 읽기 노트만 보관하며, 원본 워크스페이스·글로벌 AI 디렉터리는 단 1바이트도 수정하지 않음; 제3자 실명·기관 비공개 치환 규칙은 공개 저장소에 두지 않고 호스트 ~/.config/coralstay/central-docs-redaction.json(0600)에 외부 격리함
  - 단위 실행 경계: 실제 시스템 홈 디렉터리(~/.claude, ~/githubs)와 launchd 등록·외부 원격 git push는 테스트에서 직접 변형하지 않고 격리된 임시 디렉터리·로컬 bare 저장소·모킹으로 대체 검증함

### Cluster 9 - eBPF, RCA and Specialized Labs

#### `dev-tools/ebpf-wire-to-code-tracer` (실험 1·2 공통 · 실험 기구 (Instrument) + 근거 데이터 (Evidence Data) + 원시 데이터 (Raw Data) + 지식 코드화 코퍼스 (Knowledge-as-Code Corpus))

- **역할 및 목적**: 애플리케이션 로그와 성능 모니터링 도구가 놓치는 리눅스 커널 내부 지연을 네트워크 카드 수신(L2 XDP)부터 IP/TCP(L3~L4), 소켓·시스템 콜(L4.5~L5), 스케줄러·futex(L6), 유저 공간 함수(L7 Uprobe), 송신(Egress)까지 단일 64비트 req_id로 나노초 실측하는 커널 관측 도구(kray)이자, 5개 세션에 걸친 인공지능 코딩·독립 레드팀 감사(AI 모의 우회 함정 적발부터 실커널 4계층 테스트 피라미드 검증까지) 전 과정을 원본 로그와 벤치마크 데이터로 보존한 연구·관측 저장소다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 커널 정적 검증·컴파일러 강제 게이트: clang -O2 -g -target bpf -Wall -Werror -Wframe-larger-than=320(512B BPF 스택 상한 방어), Linux 커널 BPF Verifier 실커널 적재 검증, BTF/CO-RE 단일 정본(progs/*.bpf.c + progs/kray_common.h), 64바이트 고정 바이너리 ABI 계약 검증
  - 실커널 다계층 테스트 피라미드 및 프로퍼티 기반 테스트: D안(BPF_PROG_TEST_RUN 10,000패킷 퍼징), A안(ip netns+veth+tc netem 실제 패킷 손실·재전송), B안(무수정 OpenSSL/CPython E2E), C안(ABABAB 교차 오버헤드·외부 Oracle 대조), Hypothesis 프로퍼티 기반 테스트(tests/test_property_and_regression.py), 8대 실패 조건 테스트(FAIL-01~08), 5계층 테스트 피라미드 계약(ADR-02, 32건)
  - 독립 교차 감사 및 제로트러스트 레드팀 프로토콜: 구현 세션(146f4985)과 독립 감사 세션(acb4a18e) 분리, 40개 병렬 에이전트 감사 및 Round 1~4 실커널 적대적 검증, 시뮬레이션(OFFLINE_SIM)과 실커널(LIVE_REMOTE_KERNEL) 정직 배지 분리
  - 배포 전 다중 릴리스 게이트 및 공급망 검증: scripts/verify_release_gate.py(ELF 정적 musl·NX 비트·strip 검증, Alpine/Debian/Rocky 다중 배포판 설치·변조 차단 E2E, 실커널 Always-On·Uprobe·SIGINT 누수 0건·비권한 EX_NOPERM=77 검증), SHA-256 체크섬 및 SLSA GitHub Artifact Attestations 서명 릴리스(.github/workflows/release.yml)
  - 런타임 안전·보안 하드닝: cgroup v2 메모리 자동 축소(s_cgroup_low_headroom), AArch64 __ATOMIC_ACQUIRE/dmb ishld 및 .eh_frame 언와인드 안전 Uprobe, kretprobe r2048 풀 확보 및 종료 시 tracefs 정리, 10k/s Uprobe 레이트 리미터, CWE-59(O_NOFOLLOW)/CWE-117(제어문자 이스케이프) 방어, 127.0.0.1 + 192비트 난수 CSRF 토큰 및 화이트리스트 기반 playground 웹 UI, source-header 4절 헤더 규약(.source-header.json) 및 표준 6절 도움말/JSON·NDJSON 파이프(AE-01·AE-09·POSIX SIGPIPE 141)
- **보유 원시 데이터 및 근거 산출물**:
  - docs/audit_and_verification/bpf_sla_benchmark_report.json (Rocky Linux 9.8 aarch64 실커널 54개 BPF 프로그램별 Δrun_cnt·Δrun_time_ns·xlated·jited·memlock·ABABAB 6라운드 원시 텔레메트리 JSON, 3,856줄)
  - docs/audit_and_verification/01_live_ebpf_vs_harness_audit.md, 02_verification_history_and_postmortem.md, 03_bpf_profiling_and_zero_drop_sla_benchmark.md (실커널 25개 이벤트 vs 시뮬레이션 하네스 감사 및 DRAFT-2 SLA 성적표)
  - docs/experiment_archives/prompts/01_genesis_fe34d401.md ~ 05_cli_release_ref_c98dc3dd.md 및 sessions.tsv (2026-10-29~2026-12-13 전체 5개 세션 304건 사용자 프롬프트·762건 어시스턴트 출력 무생략 정제 아카이브)
  - docs/experiment_archives/raw_transcripts/session_*.jsonl (로컬 비공개 JSONL 원본 대화 백업 8종, .gitignore 대상)
  - docs/experiment_archives/00_EXPERIMENT_AND_INTERACTION_MASTER_ARCHIVE.md 및 04_zero_trust_redteam_and_test_pyramid_report.md (Phase 1~9 연대기, Round 1~4 레드팀 결함 P1~P8/S1~S3 및 4계층 테스트 피라미드 D·A·B·C 실측 보고서)
  - docs/COMPLETE_LEARNING_REFERENCE.md (10권 통합 학습·명세 아카이브 11,167줄) 및 docs/samples/ (ai_diagnosis_baseline.json, ai_diagnosis_patched.json, trace_baseline.dot/svg, trace_dashboard.html)
  - ref/sources.tsv, ref/EXCERPTS.md, ref/FASTER_AND_BETTER_EBPF.md, ref/ASYNC_STACK_AND_ELF_RESEARCH.md, ref/PRODUCTION_EBPF_POSTMORTEMS.md (116종 외부 원전 매니페스트, 42선 원문 발췌, 프로덕션 포스트모템 매핑)
  - playground/catalog_1000.py 및 kray/catalog_100.py (1,000시나리오 플레이그라운드 및 100시나리오 검증 카탈로그)
- **핵심 기계 실측 및 정량 지표**:
  - 커널 계측 구성: 54개 Extended Berkeley Packet Filter (확장 버클리 패킷 필터) 프로그램(6개 마이크로 모듈: 정적 부착 48개 + 동적 4개 + 폴백 스킵 2개), 24개 맵(기본 18개 + 상시 관측 6개), 64바이트 고정 이벤트 구조체(kray_event_t), 64-슬롯 락프리 핸드오프 링, 16-슬롯 Shadow Stack, 정적 musl 데몬 바이너리 약 1.9 MiB(공유 라이브러리 의존성 0개)
  - 실커널 SLA 벤치마크(Rocky Linux 9.8, Linux 5.14.0-687.10.1.el9_8.0.1.aarch64, 4 vCPU, 4.54 GiB RAM): 정격 1,000 RPS에서 BPF CPU 점유율 2.209%(4코어 기준, 목표 < 3.0% 통과; 1코어 환산 8.835%), 전체 7계층 mock_server(150.1 RPS)에서 0.886%
  - 메모리 및 검증기 실측: 커널 고정 메모리(bytes_memlock) 21.21 MiB(18개 맵 20.82 MiB + 54개 프로그램 0.39 MiB, 기본 4 MiB Ring Buffer로 기존 256 MiB 대비 대폭 축소), 데몬 유저 공간 VmRSS 11.82 MiB, 검증기 변환 명령어 33,560개(268,480 B), ARM64 JIT 기계어 179,984 B
  - kretprobe 인스턴스 풀 고갈 수정 실측: 64개 동시 블로킹 tcp_recvmsg 소켓에서 수정 전 54건 누락(maxactive=10) → tracefs r2048 적용 후 64·128 동시 소켓 모두 nmissed = 0 (entry == ret == 256) 및 종료 후 잔여 kprobe_events 0건
  - 개방 루프(Open-Loop, Coordinated Omission 교정) 부하 실측: 최대 무손실(Zero-Drop) 8,000 RPS(drop_cnt_map = 0), 1,000 RPS 6라운드 교차(ABABAB) 의도 지연 p99.9 OFF 3.957 ms → ON 6.856 ms(+2.899 ms, +73.25%), IETF RFC 5481 패킷 지연 변동(PDV) p99 1.923 ms → 2.489 ms
  - 상시 관측(DRAFT-3) 대역폭 억제 실측: 250 고속 요청(p50=0.28 ms) + 50 ms 지연 주입 5회 실험에서 Ring Buffer 제출 6,433건 → 310건(95.18% 감소, 커널 억제율 95.49%, 6,145/6,435), 50 ms 스파이크 5/5(100%) 포착, MemoryMax=96M cgroup v2 0 ENOMEM
  - 4계층 테스트 피라미드(D·A·B·C) 실측: BPF_PROG_TEST_RUN 결정론적 경계 7/7 통과·무작위 퍼징 10,000/10,000 통과·ARM64 JIT 평균 217 ns/pkt; ip netns + veth MTU 1500 + tc netem 64 KB 응답 4/4 완료·실제 커널 TCP 재전송 37건 포착; 무수정 OpenSSL 3.5 TLS 1.3 Uprobe 1,124/1,124(100%) 대칭; 0-sleep 순수 계측 비용 요청당 +0.257 ms, ~1.3 ms 서버 상대 p50 오버헤드 +2.7%; 외부 정답지 50요청 3,700 B 오차 0 B
  - 검증 스위트·카탈로그·프롬프트 아카이브 규모: 8대 실패 조건(FAIL-01~08) 160/160 통과, krayctl verify all-100 --live 100/100, 마스터 스위트 7종(304 실행 검사 / 356 논리 시나리오), CLI 단위 테스트 68메서드(111 시나리오), test_verification_suite 24/24, test_progs 7/7, test_live_packets 23/23, 플레이그라운드 1,000시나리오(10트랙×100, 30종 프로토콜 디섹터), ADR-02 Phase 1 계약 테스트 32건, 외부 원전 116종(스냅샷 96종+오픈소스 20종, 발췌 42선), 5개 AI 세션 아카이브(사용자 프롬프트 304건·어시스턴트 출력 762건·2,119.6 KiB, 원본 압축 JSONL 8.46 MB)
- **관측된 한계 및 미결 연구 질문**:
  - 단일 소켓 다중 스트림 인터리빙(HTTP/2 · gRPC Multiplexing)은 현행 sock_req_map이 1 struct sock * 당 1 active req_id만 매핑하므로 의도적 비목표(Explicit Non-Goal)로 제외됨
  - M:N 유저 공간 코루틴 스케줄러(Java Virtual Threads, Python asyncio, Node.js libuv, Go runtime.g)의 비소켓 커널 훅(futex·handle_mm_fault·block_rq·sched_switch) 1:1 귀속은 커널이 코루틴을 알지 못해 한계가 있으며, ADR-02 Phase 1은 MULTIPLEXED_TID 정직 표시와 꼬리 스택 캡처까지 명세(Proposed)하고 정확한 비소켓 귀속은 Phase 2(OTEP 4947 28B 컨텍스트 슬롯)로 이월됨(Go runtime.g는 3대 런타임 범위에서 제외)
  - rx_sk 백포트가 없는 바닐라 Linux 5.8~6.10 커널(Step 0 C-01~C-04 CO-RE 가드 적용 전) 및 비특권 컨테이너 환경에서는 적재 불가하며, macOS에서는 원격 SSH 제어·프로토콜 해부·시뮬레이션만 지원됨
  - 프레임 포인터가 생략된(-fomit-frame-pointer) 바이너리와 스왑으로 페이징 아웃된 유저 스택은 표준 bpf_get_stackid(BPF_F_USER_STACK)로 완전한 콜스택을 복원할 수 없어 Phase 3(4 KiB 원시 스택 스냅샷 + 유저 공간 .eh_frame/.sframe 언와인딩)로 이월됨; io_uring 커널 워커(io_wqe) 오프로드 및 BPF_MAP_TYPE_SK_STORAGE 전면 이관도 범위 외
  - 실운영 서비스 타겟(react-next-spring-postgresql-terraform-aws)과의 비침습 부착 및 런타임 장애·지연 빈도 3대 지표(R_net, R_tail, R_verdict) 집계는 DRAFT-4 상태로 아직 미연결(측정 불가) 상태임

#### `troubleshooting` (실험 1·2 공통 · 근거 데이터 (Evidence Data) + 지식 코드화 코퍼스 (Knowledge-as-Code Corpus))

- **역할 및 목적**: 실제 개발·테스트 환경에서 발생한 장애를 재현 코드와 1차 소스코드 증거로 끝까지 추적해 기록하는 근본 원인 분석(Root Cause Analysis) 저장소다. 1호 기록(troubleshooting-1)은 워크스페이스의 Secure Enclave SSH 커밋 서명(Secretive 4.0.0)에서 간헐적으로 발생하던 'communication with agent failed' 오류의 원인이 SOCK_STREAM 바이트 스트림의 short read(OpenSSH 2회 쓰기 대 Secretive 1회 읽기 파싱)임을 C 재조립 릴레이와 대조군 실험으로 증명하며, 사고 문서 목록·검색·정합성 검증·스캐폴딩 CLI(troubleshooting.py)를 함께 제공한다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 대조군 분리 재현 프로토콜: direct / split / split + reassemble / load / git commit -S / OpenSSH ssh-agent control 6단계 인과 분리 실험 및 테스트 스위트 git 설정 격리(GIT_CONFIG_GLOBAL 빈 파일, GIT_CONFIG_NOSYSTEM=1, GIT_CONFIG_COUNT 제거)
  - 구조화 CLI 정합성 검증기(troubleshooting.py verify --strict --json): 코드 펜스를 제외한 마크다운 섹션 파싱(4절 미만 WARN), 재현 디렉터리 누락 검사, README.md 색인 일치 강제(UNINDEXED_INCIDENT FAIL), 임시 파일 후 os.replace 원자적 스캐폴딩(--dry-run 지원), RFC 8259 6키 JSON/NDJSON 봉투 및 POSIX SIGPIPE(141)/SIGINT(130) 종료 코드 계약
  - 워크스페이스 거버넌스·소유권 제어: source-header YAML 헤더 및 [왜][동작][확인][한계] 4절 + 하단 노트 표식(---- N, .source-header.json), backlog/work-order.md 의존성 순서 관리, 담당 에이전트 분리 규칙(decision-25: 비담당 에이전트는 코드 수정 대신 backlog/drafts 초안만 생성)
- **보유 원시 데이터 및 근거 산출물**:
  - troubleshooting-1.md (Secretive 4.0.0 short read 근본 원인 분석 보고서: GIT_TRACE=1·디버그 로그 집계, OpenSSH/Secretive 소스 라인 인용, 통제 재현 결과표, 521줄)
  - troubleshooting-1/secretive_repro.py (실제 ssh-keygen·Secretive·OpenSSH ssh-agent 대조군을 연결하는 Python 분할 릴레이 + 내장 C 재조립 릴레이 재현 하네스)
  - troubleshooting-1/framing_demo.c (Secretive 없이 AF_UNIX SOCK_STREAM 위에서 buggy_serve 대 fixed_serve 4종 바이트 패턴을 비교하는 독립 C 데모)
  - troubleshooting.py 및 tests/test_troubleshooting_cli.py (사고 기록 탐색·검색·README/재현 폴더 정합성 검증·원자적 스캐폴딩 CLI 및 단위 테스트)
  - backlog/drafts/draft-1~draft-4 및 backlog/tasks/task-1~task-2 (미게시 초안 표시, Python 3.14.11 버전 고정, 재현 코드 멱등성·리소스 누수·C 메모리/동시성 P0 4건·P1 4건 감사 기록)
- **핵심 기계 실측 및 정량 지표**:
  - 등록 사고 분석 문서 1건(troubleshooting-1.md, 2026-11-06) + 실행 가능 재현 코드 2개(troubleshooting-1/secretive_repro.py, troubleshooting-1/framing_demo.c) + 관리 CLI 1개(troubleshooting.py v1.0.0)
  - 실제 관측 실패 빈도: 8개 병렬 테스트 워커 실행당 약 60회 Secure Enclave SSH 서명 중 매회 1~3건 실패; 64건 동시 서명 디버그 로그에서 accepted connection 64건, yielded data 128건, SSH_AGENTC_SIGN_REQUEST 60건, Session closed. 정확히 4건 확인(Secure Enclave 자체 오류 0건)
  - 통제 재현 실험 실측(Secretive 4.0.0, macOS 27.0.1 arm64, OpenSSH_10.3p1, 50 ms 분할 간격): 순차 서명 direct 5/5 ok, split 0/5 ok(100% 실패 재현), split + reassemble 5/5 ok; git commit -S에서 split exit 128 vs split + reassemble exit 0; OpenSSH ssh-agent 대조군 split -> ssh-agent 5/5 ok
  - 무지연 동시 부하(16 동시 × 3 라운드 = 48건): 본 실행 direct 48/48 · reassemble 48/48(이전 셸 스크립트 실행에서는 direct 3/48 실패 vs reassemble 0/48 실패)
  - 프레이밍 데모 및 상한 수치: 4종 바이트 스트림 패턴(SPLIT_HEADER, SPLIT_BODY, TWO_AT_ONCE, HUGE_LENGTH=0x7fffffff), 프레임 최대 길이 상한 MAX_LEN = 256 KiB(OpenSSH AGENT_MAX_LEN), macOS AF_UNIX sun_path 최대 104바이트
  - CLI 단위 테스트 및 백로그 감사 지표: tests/test_troubleshooting_cli.py 단위 테스트 2메서드(실저장소 4개 명령 + 격리 저장소 new --dry-run/실행), troubleshooting-1 재현 코드 자동 테스트 0건(DRAFT-3), Phase 1A 감사에서 재현 코드 C/Python 결함 P0 4건 + P1 4건 및 가독성 개명 10건 식별(DRAFT-4)
- **관측된 한계 및 미결 연구 질문**:
  - 신규 연결의 첫 번째 요청(REQUEST_IDENTITIES, ssh-add -L 등)을 분할 전송할 때 연결 직후 수십 밀리초 이내에 도착하면 실패하지 않는 현상의 정확한 원인은 미검증(세션 초기화 창으로 추정)
  - 잘린 SIGN_REQUEST 본문이 우연히 다른 유효 요청으로 오파싱될 가능성은 미검증이며, Secretive 자체 패치 빌드가 아닌 전단 C 재조립 릴레이로만 검증함(업스트림 이슈 maxgoedjen/secretive#577 댓글도 미게시 초안 상태, DRAFT-1)
  - troubleshooting-1 재현 코드 자체에 자동 테스트가 아직 0건이며 감사 결과 다수 결함 미수정(DRAFT-3·DRAFT-4): secretive_repro.py 반복 실행 시 .sig 파일 덮어쓰기 프롬프트 행(hang), 소켓 FD 누수·MAX_LEN 미검사·O(N^2) bytes 누적·SHUT_RDWR 조기 절단, framing_demo.c 고정 /tmp/framing_demo.sock 충돌·스택 버퍼 오버플로·미초기화 pthread_t UB·connect() 실패 시 agent FD 누수·macOS 512 KiB 보조 스레드 스택 압박
  - 실제 Secretive 재현 실행은 macOS·Xcode 명령줄 도구·실제 Secure Enclave notify-only 키를 요구하며 요청당 실제 알림/서명이 발생하므로 오프라인 지속적 통합 실행에는 OpenSSH ssh-agent 대체가 필요함

#### `canary-rollout-lab` (실험 1·2 공통 · 실험 기구 (Instrument) + 기반 환경·거버넌스 (Foundation/Governance) + 지식 코드화 코퍼스 (Knowledge-as-Code Corpus))

- **역할 및 목적**: 서비스 저장소(media-orchestrator, settlebook) 간 카나리·롤아웃 로직 중복 드리프트를 없애기 위해 구축한 Google Cloud Run v2용 순수 Python 3 카나리 제어 엔진·파괴적 SQL 마이그레이션 정적 차단기·14대 실전 배포 시나리오(S01~S14) 결정적 시뮬레이션 정본 저장소이자, 공개 저장소 에이전틱 프로그래밍을 위한 4경계 푸시·CI·CD 거버넌스(모델 C + SSH 클릭 잠금 + GitHub Environments 사람 승인)와 CNCF OpenFeature 2계층 객체지향 피처 플래그 표준 아키텍처의 기준 저장소다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 3겹 에이전틱 푸시·CI·CD 강제 장치(모델 C + 푸시 클릭 잠금): (1겹) .agents/hooks.json + scripts/guard_source_header_edit.py fail-closed PreToolUse 훅(헤더 4절 삭제, git commit/push --no-verify, core.hooksPath 변조, HTTPS 우회 푸시, main 직접 푸시, gh workflow run deploy_env=prod 및 advance/promote 차단), (2겹) .githooks/pre-commit + fail-closed .githooks/pre-push(SSH 전용 원격 강제 및 enclave-ssh-queue 클릭 승인, 금지 경로 references/books·*.bak·*.pem·.env·*.pdf·*.tfvars 차단, 발신 커밋 Gitleaks 스캔), (3겹) GitHub 브랜치 보호(enforce_admins: true, required_signatures: true, scripts/check_branch_protection.py) + GitHub Environments production 필수 사람 승인자(can_admins_bypass: false)
  - 카나리·데이터베이스 결정적 제어 메커니즘: 동일 시간창 stable 대 canary 상대 대조 및 INCONCLUSIVE 저표본 차단(S01~S02), 0% 태그 워밍업 분리(S03), BaseException 종료 자동 롤백(S11), 읽기 전용 GET/HEAD 합성 프로브 강제(S13), @sha256 불변 이미지 다이제스트 강제(S14), 파괴적 DDL 6규칙 정적 차단 및 Flyway *:future 설정 검사(engine/sql_migration_guard.py, S05~S06)
  - 지속적 통합 정적·보안 게이트(.github/workflows/ci.yml): 40자리 불변 커밋 SHA 액션 고정, 전체 이력 Gitleaks v3.0.0, SHA-256 검증 actionlint v1.7.12, source-header lint --strict(핀 고정 커밋), ruff==0.14.10, mypy==2.5.0 --strict, S01~S14 전체 시뮬레이션 단위 테스트
  - CNCF OpenFeature 2계층 객체지향 피처 플래그 거버넌스: SHA-256 결정론적 단조 버킷팅(PercentageRolloutRule), 4종 수명 분류 및 만료일 강제 감사기(FlagLifecycleAuditor), 횡단 감사 훅(AuditTelemetryHook), 다형성 전략 라우터(FeatureStrategyRouter)
- **보유 원시 데이터 및 근거 산출물**:
  - docs/scenarios/README.md, S01_S04_STATISTICAL_AND_SOAK.md, S05_S09_STATE_DATA_AND_TIERS.md, S10_S14_PIPELINE_INFRA_AND_RECOVERY.md (14대 배포·장애 시나리오 정본 명세 및 근거 매핑)
  - tests/scenarios/test_s01_s04_statistical_and_soak.py, test_s05_s09_state_data_and_tiers.py, test_s10_s14_pipeline_infra_recovery.py, fakes.py (S01~S14 1:1 장애 주입·자동 롤백 시뮬레이션 스위트)
  - tests/test_pre_push_and_agent_guard.py 및 tests/test_workflow_and_refs_contract.py (3겹 에이전트·Git 훅 차단 및 워크플로·참조 매니페스트 계약 테스트)
  - docs/AGENTIC_PUSH_CI_CD_GOVERNANCE.md 및 docs/OPENFEATURE_OOP_ARCHITECTURE.md (공개 저장소 4경계 거버넌스 및 CNCF OpenFeature 2계층 아키텍처 정본)
  - references/manifest.json, references/MANIFEST.md, references/sync_references.py 및 references/official-docs/ 30건 HTML 스냅샷·oss-src/ 4종 참조 엔진(argo-rollouts, flagger, kayenta, flyway)
- **핵심 기계 실측 및 정량 지표**:
  - 14대 실전 배포·장애 시나리오 정본(S01~S14) 및 1:1 결정적 시뮬레이션·계약 테스트 21개 메서드(S01~S04 4개, S05~S09 4개, S10~S14 5개, Pre-push/에이전트 가드 3개, 워크플로/참조 계약 5개)
  - 추가 클라우드 고정 비용 $0.00/월(월 $10 서버리스 예산 경계), 외부 Python 패키지 의존성 0개(Python 3 표준 라이브러리 전용), 제어 엔진 engine/canary_rollout.py 1,533줄 및 정적 SQL 차단기 engine/sql_migration_guard.py 204줄(파괴적 DDL 6대 규칙 + Flyway *:future 검사)
  - 기본 카나리 단계 1% → 5% → 25% → 50% → 100%, 기본 판정 임계치(최소 카나리 요청 15건, 최소 베이스라인 10건, 최대 에러율 2.0%, 에러율 격차 1.5%p, 즉시 중단 25%, 최대 p95 3,000 ms, 베이스라인 대비 p95 배수 2.0배, 최소 회귀 p95 250 ms, 크래시 0건, 합성 프로브 실패 0건, 최대 카나리 수명 24시간, 워치독 주기 30분, 비상 수동 롤백 10~20초)
  - 참조 근거 코퍼스(references/MANIFEST.md): freeride 보유 도서·논문 35종 + 공식 문서 40건(웹 스냅샷 30건 + 로컬 링크 10건) + 오픈소스 참조 저장소 17종(프로그레시브 딜리버리 4종 argo-rollouts·flagger·kayenta·flyway + 로컬 링크 13종)
  - 2계층 점진적 전달 적용 형제 서비스 2종: media-orchestrator(Python 3.14, openfeature-sdk==0.11.0) 및 settlebook(Java 25 / Spring Boot 4.2, dev.openfeature:sdk:1.23.0)
- **관측된 한계 및 미결 연구 질문**:
  - Google Cloud Run v2 네이티브 정수 트래픽 분할(1~100%) 및 월 $10 서버리스 예산 경계를 전제로 하며, HTTP 헤더/사용자 ID 단위 프록시 라우팅이나 Istio 서비스 메시는 범위 외 확장 경로로만 기술함
  - engine/sql_migration_guard.py는 정규식 기반 정적 검사이므로 동적 EXECUTE 문자열 내부의 파괴적 구문까지는 완전 해석하지 못하며, 축소(Contract) 단계에서는 명시적 주석 허용 마커(canary-rollout:allow-contract-ddl)와 코드 리뷰 병행이 필요함
  - CNCF OpenFeature 인프로세스 프로바이더($0.00/월)는 다중 컨테이너 인스턴스 간 초 단위 실시간 콘솔 토글을 제공하지 않으며, 실시간 핫리로드 필요 시 flagd·Unleash 등 외부 프로바이더 교체로 경계를 둠
  - 로컬 에이전트·Git 훅(.githooks)은 개발자 머신에서 make hooks로 활성화해야 작동하며 원격 GitHub 브랜치 보호와 Environments가 최후 방어선을 담당함; 저작권 도서 심볼릭 링크(books/)와 대용량 스냅샷(official-docs/, oss-src/)은 공개 저장소 보호를 위해 .gitignore로 제외됨

#### `infra-cost-radar` (결과물·검증 대상 · 실험 기구 (Instrument) + 검증 대상 워크로드 (Target Workload))

- **역할 및 목적**: 로컬 개발 환경과 클라우드 명령줄 도구를 바탕으로 16종 플랫폼의 배포 서비스 현황과 결제일 전 누적 비용·최근 12개월 비용 추세를 한 화면에 모아 보는 macOS 네이티브 SwiftUI 데스크톱 앱(Swift 6.0+, macOS 14+)이다. 앱 시작 시 무과금·무네트워크 1계층 감지, 수동 새로고침 시 2계층 내장 어댑터 병렬 조회, 3계층 외부 플러그인 확장을 통해 워크스페이스의 클라우드 과금 경계를 상시 확인하는 운영 관측 도구이자 검증 대상 산출물이다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 무과금 시작 보장 및 과금 가드: RadarCoordinator.scanLocalOnly()가 외부 프로세스 호출 0건(mockExec.calls.isEmpty)임을 단위 테스트로 강제하고, AWS 미인증(ExpiredToken) 시 유료 Cost Explorer 호출을 원천 차단하며, SystemCommandExecutor에서 명령 타임아웃 강제
  - 보안·개인정보·격리 가드: GCPParser.isValidBigQueryTableIdentifier() 엄격 식별자 검증으로 SQL 주입 차단, AWS ARN 12자리 계정 번호 *** 마스킹, 홈 설정 디렉터리 존재 여부만 확인(자격 증명 파일 내용 비열람), ~/Library/Application Support/InfraCostRadar 0600 권한 저장, EnvironmentScanner·PluginRunner·.source-header.json에서 *.bak 파일 자동 제외
  - 4계층 종단 간 검증 파이프라인(scripts/run_e2e.py): Swift 6 엄격 동시성(Sendable) 컴파일 + 16개 단위·가짜 바이너리 프로세스 통합 테스트 + .app 번들 구조·Info.plist·codesign --verify --deep --strict 검증 + Release 바이너리 --smoke-local JSON 계약 검증 + 선택적 GUI 기동(--gui-smoke) 및 실클라우드(--smoke-live) 검증, source-header lint --strict 및 gitleaks detect 연계
- **보유 원시 데이터 및 근거 산출물**:
  - Sources/InfraCostRadarCore/PlatformCatalog.swift 및 EnvironmentScanner.swift (16종 플랫폼 CLI·홈 설정 경로·작업 폴더 배포 파일 정적 카탈로그 및 깊이·시간 제한 스캐너)
  - Sources/InfraCostRadarCore/Providers/ (AWSProviderAdapter.swift, GCPProviderAdapter.swift, KubernetesProviderAdapter.swift, FootprintProviderAdapter.swift, PluginRunner.swift) 및 AnnualTrend.swift (결제 주기·12개월 추세 집계)
  - Tests/InfraCostRadarCoreTests/InfraCostRadarCoreTests.swift (16개 Swift Testing 단위 및 실제 프로세스 가짜 CLI 심 통합 테스트, 951줄)
  - scripts/run_tests.py, scripts/build_app.py, scripts/run_e2e.py 및 examples/plugins/sample_hosting_plugin.py (1~4계층 종단 간 자동 검증기, 무의존 PNG/ICNS 아이콘 및 .app 번들 패키저, 외부 플러그인 v1 샘플)
- **핵심 기계 실측 및 정량 지표**:
  - 자동 탐색 대상 플랫폼 카탈로그 16종(PlatformCatalog.all: AWS, GCP, Kubernetes, Cloudflare, Vercel, Fly.io, Supabase, Railway, Render, Netlify, DigitalOcean, Hetzner Cloud, Microsoft Azure, Oracle Cloud Infrastructure, Heroku, GitHub Hosting & Actions) 및 내장 실시간 어댑터 3종(AWS, GCP, Kubernetes) + Fly.io 조회 + 외부 플러그인 스키마 v1
  - Google Cloud Platform 활성 전체 프로젝트 8종 서비스 병렬 조회(Cloud Run services/jobs, Compute Engine, Cloud SQL, GKE, Cloud Functions, App Engine, Cloud Storage) + 결제 계정·예산·BigQuery 테이블 자동 탐색
  - 1계층 로컬 스캐너(EnvironmentScanner) 안전 상한: 기본 최대 탐색 깊이 3, 프로바이더당 최대 파일 12개, 최대 방문 디렉터리 500개, 최대 소요 시간 1.5초, 무시 디렉터리 28종 및 .bak 파일 제외
  - 과금·시각화·보안 수치: AWS Cost Explorer 요청당 $0.01 과금(앱 시작 시 외부 호출 0건 보장), 결제일 1~28일 설정 및 결제일 전 누적·예측 계산, 최근 12개월 비용 추세 차트, 로컬 설정·캐시 파일 권한 0600, AWS ARN 12자리 계정 번호 *** 마스킹
  - 테스트 및 종단 간 검증: Swift Testing 단위 및 실제 가짜 바이너리 통합 테스트 16건(Tests/InfraCostRadarCoreTests/InfraCostRadarCoreTests.swift), 4계층 종단 간 검증 스크립트(scripts/run_e2e.py: 단위·가짜 바이너리 통합·.app 번들 구조 및 codesign 검증·--smoke-local/--gui-smoke/--smoke-live)
- **관측된 한계 및 미결 연구 질문**:
  - 읽기 전용 조회 도구로 클라우드 리소스 생성·삭제·예산 변경은 수행하지 않으며, 서로 다른 통화(USD·KRW 등)는 환산하지 않고 통화별로 분리 합산함
  - AWS Cost Explorer API는 요청당 $0.01이 과금되므로 앱 시작 시 자동 호출하지 않고 수동 새로고침과 로컬 캐시를 사용하며, GCP 월 실비용 조회는 BigQuery 결제 내보내기(gcp_billing_export_*) 테이블 사전 활성화가 필요함
  - 로컬 명령줄 도구나 작업 폴더 배포 설정 파일이 없는 순수 웹 콘솔 전용 호스팅이나 카탈로그 외 국내·특수 호스팅은 자동 감지하지 못하며 외부 플러그인(schemaVersion: 1)으로 확장해야 함
  - 개별 어댑터 네트워크 실패 시 자동 재시도 없이 오류 카드로만 표시하고, 로컬 캐시는 암호화 키체인이 아닌 0600 권한의 평문 JSON으로 저장되며, .app 번들은 Apple Developer 공증(Notarization)이 아닌 개인 맥 전용 ad-hoc 서명(codesign)만 수행함

#### `pg-orm-boundary-lab` (결과물·검증 대상 · 검증 대상 워크로드 (Target Workload) + 실험 기구 (Instrument) + 근거 데이터 (Evidence Data))

- **역할 및 목적**: 모호한 이분법(JPA 우선 대 데이터베이스 스키마 우선)에 섞인 10중 교란 변수를 24개 에이전트 4라운드 적대적 재검증을 거쳐 6개 직교 영속성·데이터베이스 경계 축(EXP-01~EXP-06: 연산 배치, 데이터 접근 추상화, 대량 쓰기, 2×2 물리 저장소·인덱스, 복식부기 무결성, 강제 행 수준 보안)으로 재설계한 Java 25 + Spring Boot 4.2 + Hibernate 7 + PostgreSQL 18 실험실(V5)이다. 클라우드 비용 부담으로 1계층 실측을 중단·상시 자원 $0.00/월로 철거한 뒤, 9개 에이전트 포렌식 감사를 통해 0계층 실제 통과 범위와 10대 코드-설계 간극을 투명하게 공개한 중단 아카이브 저장소다.
- **적용된 소프트웨어 공학 통제 장치**:
  - 4계층 모델 C 공개 저장소 푸시 잠금 및 에이전트 통제: (1계층) .agents/hooks.json + scripts/guard_source_header_edit.py(헤더 삭제·--no-verify·HTTPS 푸시·main 직접 푸시 차단), (2계층) .githooks/pre-commit(source-header --staged --strict + SQLFluff), (3계층) .githooks/pre-push + enclave-ssh-queue(SSH 클릭 승인 강제, 금지 확장자 .bak/.pem/.key/.tfvars/.tfstate/.pdf 차단, Gitleaks), (4계층) GitHub 브랜치 보호 + SSH 서명 필수 + Squash and merge + .github/copilot-instructions.md(반-허수아비·부동소수점 금지·6축 규율)
  - 정적 아키텍처·금융·비용 가드레일: ArchUnit 1.5.1(common-contract의 Spring/Hibernate/Jakarta/JDBC 무의존성 강제), MoneyKrw long + Math.addExact/subtractExact(부동소수점 배제), SQLFluff 4.3.0 원시 SQL 8파일 0위반 게이트, infra/terraform/check_cost_guardrails.py(영구 Terraform 내 상시 과금 7종 리소스 금지, 90일 GCS 만료, startsWith('was-bench-') 조건부 자가 삭제 IAM, OIDC WIF refs/heads/main 고정, shutdown -P 좀비 디스크 방지, 7,200초 최대 실행 상한)
  - 지속적 통합 및 공급망 보안 파이프라인(.github/workflows/ci.yml, security.yml, dependabot.yml): 40자리 불변 커밋 SHA 액션 고정(setup-python@v5 예외 고지), 전체 이력 Gitleaks, Trivy Terraform IaC 및 컨테이너 HIGH/CRITICAL 차단, CycloneDX SBOM 30일 보관, PostgreSQL 18 Testcontainers 0계층 통합 테스트 및 JaCoCo 리포트, 매주 4개 생태계(gradle·github-actions·docker·terraform) Dependabot 점검
  - 다중 에이전트 적대적 재검증 및 포렌식 무결성 감사 체계: 24개 전문 에이전트 4라운드 교란 제거 설계 + 9개 독립 포렌식 감사 에이전트(6축별 + 통계/하네스 + 문서/비용 + 종합 심판)로 스텁·교란·미검증 가설을 숨김 없이 적발·공표하는 과학적 정직성 검증 프로세스
- **보유 원시 데이터 및 근거 산출물**:
  - docs/reports/VERIFICATION_REPORT.md (클라우드 비용 중단 고지, 9개 에이전트 포렌식 감사 종합 판정, 6축 목적·가설·방법·테스트 일치표, 커밋 1443ed2 0계층 실측 원시 결과 및 전체 코드-설계 간극)
  - docs/ops-reports/OPS_REPORT.md (기존 상시 GCP 자원 철거 내역, check_deploy_status.py 서울 리전 6종 0건 라이브 JSON 스냅샷, 공급망 보안 결과 및 테라폼·가드 잔여 결함 고지)
  - docs/adr/0001-six-axis-persistence-boundary-design.md 및 docs/operations/CICD_AND_EXPERIMENT_GUIDE.md (6축 직교 설계 결정 기록, 모델 C 푸시 잠금, CI/보안 파이프라인, 향후 1계층 재개 전 10대 선결 과제)
  - analysis/analyze_experiment.py 및 analysis/test_analyze_experiment.py (순수 Python V5 비모수 통계 추론 엔진: 윌리엄스 방격, 2원 분산 분석 파일럿 게이트, 전수 2^F 부호 반전 순열, 양측 단측 동등성 검정 TOST, 단계적 Holm-Bonferroni, Benjamini-Hochberg FDR, Cliff's delta 및 합성 단위 테스트 7건)
  - backend/common-contract/ 및 backend/benchmark-runner/ (Java 25 순수 금융 계약 MoneyKrw·UUIDv7·Zipf 생성기·8종 불일치 계약, EXP-01~06 서비스·8개 원시 SQL·Testcontainers PostgreSQL 18 통합 테스트 11건)
  - infra/terraform/*.tf, infra/terraform/check_cost_guardrails.py, infra/scripts/launch_ephemeral_bench_vm.py, scripts/check_deploy_status.py, scripts/run_tier1_campaign.py, scripts/test_pipeline_and_guards.py
- **핵심 기계 실측 및 정량 지표**:
  - 설계·포렌식 감사 규모: 24개 전문 에이전트 4라운드 적대적 재검증으로 6개 직교 축(EXP-01~EXP-06) 정의(ADR-0001), 9개 독립 에이전트 포렌식 감사로 목적 타당 6/6·가설 부분 존재 3/6(미비 3/6)·0계층 통과 5/6(EXP-06 미달)·1계층 실측 0/6 판정 및 재개 선결 과제 10건 도출(VERIFICATION_REPORT.md)
  - 0계층 로컬 실제 통과 수치(2026-12-19, 커밋 1443ed2 클린 재실행): 백엔드 Java 25 + PostgreSQL 18 Testcontainers + ArchUnit 1.5.1 총 11/11 통과(53초: CommonContractTest 4/4 0.207s, ArchitectureBoundaryTest 1/1 2.060s, Exp01AndExp02 2/2 19.180s N=400/T=8 8종 불일치 및 7처리군 동등성, Exp03AndExp05 2/2 8.329s N=300 6종 적재 및 7종 직접 우회 공격 T1 0/7 vs T2~T4 7/7 차단, Exp04AndExp06 2/2 6.289s 6개월 120행 4셀 W1~W4 및 단일 테이블 부분 스모크)
  - 독립 파이썬 검증·정적 보안 수치: 비모수 통계 엔진(analysis/analyze_experiment.py) 합성 입력 단위 테스트 7/7 통과(0.028s, F<=16 전수 2^F 최대 65,536 순열·F=12 4,096 전수·초과 시 100,000회 몬테카를로), 파이프라인·가드 단위 테스트 6/6 통과(0.002s), SQLFluff 4.3.0 원시 .sql 8개 파일 위반 0건, 원격 CI·보안 게이트 4/4 통과(Gitleaks v3.0.0 비밀 유출 0건, Trivy v0.36.0 테라폼·컨테이너 HIGH/CRITICAL 취약점 0건)
  - 클라우드 비용 중단 및 상시 자원 0건 실측: $0.00/월 상시 무과금 정책, 서울 리전(asia-northeast3) 6종 라이브 점검 전 항목 0건(Cloud SQL 0, Cloud Run 서비스 0, 잡 0, 임시 VM 0, Workflows 0, Scheduler 0), 유료 1계층 임시 VM(GCE c2-standard-16, 2×375 GiB Local SSD, 추정 ~$0.95/시간·~$2.50/캠페인) 실기동 0회, 경험적 성능 결론 0건(100% 미검증)
  - 소규모 0계층 반증 수치: EXP-04 N=120 소규모 스모크에서는 파티션 삭제 WAL(~137 KiB)이 평면 삭제 WAL(~47 KiB)보다 약 2.9배 커 대규모 4.0~5.5 GiB 코퍼스 기준 절감 효과 미실증
- **관측된 한계 및 미결 연구 질문**:
  - 클라우드 비용 부담($0.00/월 유지)으로 1계층 전용 리눅스 클라우드 성능 실측을 공식 중단·아카이브하여 EXP-01~EXP-06의 모든 지연·처리량·메모리·WAL·통계 추론 성능 가설이 100% 미검증 상태임(경험적 성능 결론 0건)
  - 9개 에이전트 포렌식 감사에서 확인된 10대 미완성·결함 차단 요인: BenchmarkRunnerApplication.java CLI 디스패처·.jsonl 출력·plain-jdbc 프로필 미구현, scripts/run_tier1_campaign.py F=12 루프·코어 격리 미구현 스텁, launch_ephemeral_bench_vm.py /mnt/nvme 마운트 덮어쓰기 및 Ubuntu 24.04 openjdk-25 설치 조용한 실패 버그, EXP-02 처리군 수(k=7, 홀수 윌리엄스 단위 14)와 F=12 블록 규칙 수학 충돌(ValueError)
  - 축별 구현 교란 및 가설 미비: EXP-01·EXP-03·EXP-05(성능) 공식 귀무/대립가설(H0/H1) 미비, EXP-02 A4 fetchSize=0 .list() 와이어 비대칭 교란, EXP-03 T5a 단일 StringBuilder 힙 버퍼링 및 T3-NO-REWRITE 콜드 커넥션 교란, EXP-04 24+2개월 4.0~5.5 GiB 코퍼스·XFS reflink·vmtouch 콜드 게이트 미구현, EXP-05 T0-NO-DB-CHECK·음성 대조군 미구현, EXP-06 1회 왕복 래퍼가 4자 대사 아닌 단일 테이블 delivery_orders 스텁이며 reconcile_4way_policy_only.sql 미실행
  - 운영·테라폼 감사 한계: check_deploy_status.py는 서울 리전 6종만 조회(중지 VM·고아 영구 디스크·타 리전·실제 Google Cloud Billing 원장 미커버), storage_and_budget.tf 서울 버킷 무료 등급 오기·비최신 버전 수명주기 누락·billing_account_id 공백 시 예산 미생성, check_cost_guardrails.py에 Workflows·Scheduler·단독 디스크·정적 IP 금지 누락, terraform validate/plan 미실행
  - Hibernate 7 / Spring Data JPA의 핵심 강점인 온라인 거래 처리(OLTP) 자동 변경 감지, @Version 낙관적 잠금, 2차 캐시, 정적 메타모델 타입 안전성은 의도적으로 실험 범위에서 제외함

