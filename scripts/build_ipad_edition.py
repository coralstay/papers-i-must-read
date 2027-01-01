#!/usr/bin/env python3
# ---
# title: build_ipad_edition
# description: 아이패드 전체 인용 논문 배포본(254편 통합 로드맵, 심화 사전 PDF, 7개 Stage GoodNotes 필기 워크북, manifest.json) 결정론적 재현 생성기 및 무결성 검증기
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2027-01-01'
# updated_date: '2027-01-02'
# ---
# [왜] ~/githubs 자체 저장소에서 인용된 모든 학술 문헌(254편 고유 논문·카드 + 중복 제거 외부 DOI 원장 81건)을
#   중복 없이 아이패드 GoodNotes 배포본과 인공지능 투입용 정본 JSON으로 일치시켜 재현 생성하는
#   단일 파이프라인이 필요하다.
# [동작] catalog/ipad-full-catalog.json, catalog/external-doi-ledger.json과 docs/01~08 마크다운 정본을 입력으로 받아
#   pandoc과 Headless Chrome(--print-to-pdf)으로 통합 로드맵 PDF, 심화 사전·외부 DOI 원장 PDF 8권,
#   GoodNotes 템플릿 3종, 7권 Stage GoodNotes 필기 워크북(254쪽 개별 시트)을 결정론적으로 렌더링하고
#   manifest.json과 무결성을 검증한다.
# [확인] --check(및 --verify-hash) 모드로 중복 0건·구 폴더 번호 0건·Stage 순번 정합성·실물 PDF
#   SHA-256 일치를 확인하고, --build 후 pdfinfo 쪽수 일치와 source-header lint --strict로 검증한다.
# [한계] PDF 렌더링에는 로컬 macOS의 Google Chrome(또는 Chromium)과 pandoc, pdfinfo가 필요하며
#   외부 저작권 논문 원문 PDF는 Git 저장소에 포함하지 않고 지정된 로컬 배포 폴더에서만 대조한다.

"""Deterministic builder and integrity checker for the complete iPad GoodNotes paper edition."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG_PATH = REPOSITORY_ROOT / "catalog" / "ipad-full-catalog.json"
DEFAULT_EXTERNAL_LEDGER_PATH = REPOSITORY_ROOT / "catalog" / "external-doi-ledger.json"
DEFAULT_IPAD_DIRECTORY = Path(
    os.environ.get(
        "IPAD_OUTPUT_DIR",
        str(Path.home() / "Desktop" / "01_아이패드_전송용_PDF" / "01_논문_254편_및_필기워크북"),
    )
)
CHROME_CANDIDATES = (
    Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
    Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
)
PANDOC_BINARY = shutil.which("pandoc") or "/opt/homebrew/bin/pandoc"
PDFINFO_BINARY = shutil.which("pdfinfo") or "/opt/homebrew/bin/pdfinfo"

REFERENCE_PDF_SPECS = (
    ("docs/04-THEORY_HYPOTHESES_AND_OPEN_PROBLEMS.md", "01_이론_가설H1-H4_미해결과제.pdf", "01. 이론 · 반증 가설 H1~H4 · 미해결 과제"),
    ("docs/01-ESSENTIAL_CANON_TOP_TIER.md", "02_72편_상세사전_코드대조.pdf", "02. 핵심 문헌 72편 상세 사전 · 코드 대조"),
    ("docs/02-SE_METHODOLOGIES_AND_INDUSTRY_PLAYBOOK.md", "03_방법론19대_기업11곳_하네스비교.pdf", "03. 19대 개발 방법론 · 하네스 · 기업 11곳 사례"),
    ("docs/06-AI_NATIVE_SOFTWARE_ENGINEERING_EVIDENCE.md", "04_업무방식_이해검증근거_63건.pdf", "04. 이해 · 검증 중심 개발 1차 근거 63건"),
    ("docs/07-RESEARCH_DOMAINS_AND_SUBJECT_MAP.md", "05_연구분야_지적계보_지도.pdf", "05. 연구 분야 · 지적 계보 지도"),
    ("docs/03-ADVERSARIAL_AUDIT_AND_CLEANUP_LEDGER.md", "06_적대적감사원장.pdf", "06. 적대적 인용 · 방법론 감사 원장"),
    ("docs/08-CURATED_KNOWLEDGE_FOR_AI_EVIDENCE.md", "08_교안_AI투입_양측근거원장.pdf", "08. 정제 교안 인공지능 투입 양측 근거 원장"),
)

ROWS_PER_PREFACE_PAGE = 22


def format_page_badge(paper_entry: dict) -> str:
    """Distinguish 1-page official DOI cards from full-text PDF page counts."""
    if "[공식DOI카드]" in paper_entry.get("file", ""):
        return f"DOI카드({paper_entry['pages']}p)"
    return f"{paper_entry['pages']}p"


def build_external_doi_ledger_html(external_ledger: dict) -> str:
    """Build clean A4 HTML for the deduplicated external DOI, standards, and venue URL ledger."""
    academic_items = external_ledger["academic_dois"]
    standard_items = external_ledger["standard_dois"]
    venue_items = external_ledger["venue_urls"]
    total_count = len(academic_items) + len(standard_items) + len(venue_items)

    academic_rows = "".join(
        "<tr>"
        f"<td style='text-align:center;'>{index}</td>"
        f"<td style='text-align:center;white-space:nowrap;'>{html.escape(item['year'])}</td>"
        f"<td>{html.escape(item['title'])}</td>"
        f"<td><code>{html.escape(item['repos'])}</code></td>"
        f"<td><a href='https://doi.org/{html.escape(item['doi'])}'>{html.escape(item['doi'])}</a></td>"
        "</tr>"
        for index, item in enumerate(academic_items, 1)
    )
    standard_rows = "".join(
        "<tr>"
        f"<td style='text-align:center;'>{index}</td>"
        f"<td style='text-align:center;white-space:nowrap;'>{html.escape(item['year'])}</td>"
        f"<td>{html.escape(item['title'])}</td>"
        f"<td><code>{html.escape(item['repos'])}</code></td>"
        f"<td><a href='https://doi.org/{html.escape(item['doi'])}'>{html.escape(item['doi'])}</a></td>"
        "</tr>"
        for index, item in enumerate(standard_items, 1)
    )
    venue_rows = "".join(
        "<tr>"
        f"<td style='text-align:center;'>{index}</td>"
        f"<td><code>{html.escape(item['repos'])}</code></td>"
        f"<td><a href='{html.escape(item['url'])}'>{html.escape(item['url'])}</a></td>"
        "</tr>"
        for index, item in enumerate(venue_items, 1)
    )

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>07. 외부 인용 유료 논문 · 국제 표준 DOI {total_count}건 클릭 원장</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 13mm 12mm 14mm 12mm;
    @bottom-right {{
      content: counter(page) " / " counter(pages);
      font-family: "Apple SD Gothic Neo", sans-serif;
      font-size: 8pt;
      color: #627D98;
    }}
  }}
  body {{ font-family: "Apple SD Gothic Neo", "AppleGothic", sans-serif; font-size: 8.6pt; line-height: 1.45; color: #1C252C; margin: 0; }}
  .banner {{ background: #FAF8F4; border: 1px solid #D6CEC0; border-left: 5px solid #264653; border-radius: 6px; padding: 11px 14px; margin-bottom: 12px; }}
  .eyebrow {{ font-size: 7.5pt; font-weight: 700; color: #9C4A22; letter-spacing: 0.06em; }}
  .banner h1 {{ margin: 3px 0 4px; font-size: 13.5pt; color: #1C252C; border: none; }}
  .banner p {{ margin: 0; font-size: 8.4pt; color: #334E68; }}
  h2 {{ font-size: 10.5pt; color: #264653; border-bottom: 1.5px solid #264653; padding-bottom: 3px; margin: 13px 0 7px; page-break-after: avoid; }}
  table {{ width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 7.6pt; margin-bottom: 12px; }}
  thead {{ display: table-header-group; }}
  tr {{ page-break-inside: avoid; }}
  th {{ background: #264653; color: #FFFFFF; padding: 4.5px 5px; text-align: left; border: 1px solid #264653; }}
  td {{ padding: 4px 5px; border: 1px solid #D6CEC0; vertical-align: top; word-break: break-word; }}
  tbody tr:nth-child(even) {{ background: #FAF8F4; }}
  code {{ font-family: "SF Mono", Menlo, monospace; font-size: 6.9pt; background: #F1F5F7; padding: 1px 3px; border-radius: 2px; }}
  a {{ color: #1B4965; text-decoration: none; }}
</style>
</head>
<body>
  <div class="banner">
    <div class="eyebrow">PAPERS-I-MUST-READ · DEDUPLICATED EXTERNAL DOI LEDGER ({total_count})</div>
    <h1>07. 외부 인용 유료 논문 · 국제 표준 DOI {total_count}건 클릭 원장</h1>
    <p>254편 공개 PDF·공식 DOI 카드와 중복 0건으로 정제한 외부 문헌 {total_count}건(학술 논문 DOI {len(academic_items)}건 · 국제 표준/RFC {len(standard_items)}건 · 학회 원문 URL {len(venue_items)}건). 아이패드 GoodNotes에서 각 링크를 탭하면 공식 페이지로 열립니다.</p>
  </div>

  <h2>1. 학술 논문 DOI ({len(academic_items)}건)</h2>
  <table>
    <thead>
      <tr>
        <th style="width:5%;text-align:center;">번호</th>
        <th style="width:7%;text-align:center;">연도</th>
        <th style="width:39%;">제목</th>
        <th style="width:23%;">인용 저장소</th>
        <th style="width:26%;">공식 DOI 링크</th>
      </tr>
    </thead>
    <tbody>{academic_rows}</tbody>
  </table>

  <h2>2. 국제 표준 · RFC DOI ({len(standard_items)}건)</h2>
  <table>
    <thead>
      <tr>
        <th style="width:5%;text-align:center;">번호</th>
        <th style="width:7%;text-align:center;">연도</th>
        <th style="width:41%;">표준명</th>
        <th style="width:21%;">인용 저장소</th>
        <th style="width:26%;">공식 DOI 링크</th>
      </tr>
    </thead>
    <tbody>{standard_rows}</tbody>
  </table>

  <h2>3. 학회 · 저널 원문 URL ({len(venue_items)}건)</h2>
  <table>
    <thead>
      <tr>
        <th style="width:6%;text-align:center;">번호</th>
        <th style="width:30%;">인용 저장소</th>
        <th style="width:64%;">공식 URL</th>
      </tr>
    </thead>
    <tbody>{venue_rows}</tbody>
  </table>
</body>
</html>
"""


def short_folder_code(stage_folder_name: str) -> str:
    """Return clean prefix like 02_Stage1 or 04_Stage3A without trailing underscore."""
    segments = stage_folder_name.split("_")
    if len(segments) >= 2:
        return f"{segments[0]}_{segments[1]}"
    return stage_folder_name


def find_chrome_binary() -> Path:
    """Locate an installed Chrome or Chromium binary for headless PDF printing."""
    for candidate_path in CHROME_CANDIDATES:
        if candidate_path.is_file():
            return candidate_path
    playwright_cache = Path.home() / "Library" / "Caches" / "ms-playwright"
    if playwright_cache.is_dir():
        for found_binary in sorted(playwright_cache.rglob("chrome-headless-shell")):
            if found_binary.is_file():
                return found_binary
    raise FileNotFoundError("Google Chrome 또는 Chromium 실행 파일을 찾지 못했습니다.")


def render_html_to_pdf(chrome_binary: Path, html_document: str, output_pdf_path: Path) -> int:
    """Render an HTML string to a PDF via Headless Chrome and return its page count."""
    output_pdf_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ipadfull_") as temp_dir_str:
        temp_html_path = Path(temp_dir_str) / "document.html"
        temp_html_path.write_text(html_document, encoding="utf-8")
        command = [
            str(chrome_binary),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={output_pdf_path}",
            temp_html_path.as_uri(),
        ]
        completed = subprocess.run(command, capture_output=True, text=True, check=False)
        if completed.returncode != 0 or not output_pdf_path.is_file():
            raise RuntimeError(f"PDF 렌더링 실패 ({output_pdf_path.name}): {completed.stderr.strip()}")
    return inspect_pdf_page_count(output_pdf_path)


def inspect_pdf_page_count(pdf_path: Path) -> int:
    """Read exact page count from pdfinfo."""
    info_output = subprocess.check_output([PDFINFO_BINARY, str(pdf_path)], text=True, errors="ignore")
    page_match = re.search(r"Pages:\s+(\d+)", info_output)
    if not page_match:
        raise RuntimeError(f"pdfinfo 쪽수 판독 실패: {pdf_path}")
    return int(page_match.group(1))


def compute_sha256_prefix(file_path: Path) -> str:
    """Return the first 12 hex characters of the file's SHA-256 digest."""
    hasher = hashlib.sha256()
    with file_path.open("rb") as binary_handle:
        for chunk in iter(lambda: binary_handle.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()[:12]


def strip_yaml_frontmatter(markdown_text: str) -> str:
    """Remove leading YAML frontmatter before converting markdown to HTML."""
    if markdown_text.startswith("---\n"):
        closing_index = markdown_text.find("\n---\n", 4)
        if closing_index != -1:
            return markdown_text[closing_index + 5 :].lstrip()
    return markdown_text


def convert_markdown_to_html_fragment(markdown_path: Path) -> str:
    """Convert a repository markdown document to clean HTML5 using pandoc."""
    raw_text = strip_yaml_frontmatter(markdown_path.read_text(encoding="utf-8"))
    completed = subprocess.run(
        [PANDOC_BINARY, "--from=gfm", "--to=html5", "--wrap=none"],
        input=raw_text,
        capture_output=True,
        text=True,
        check=True,
    )
    return completed.stdout


def build_reference_document_html(document_title: str, body_html: str) -> str:
    """Wrap converted markdown HTML in an iPad-friendly editorial stylesheet."""
    escaped_title = html.escape(document_title)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{escaped_title}</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 15mm 14mm 16mm 14mm;
    @bottom-right {{
      content: counter(page) " / " counter(pages);
      font-family: "Apple SD Gothic Neo", sans-serif;
      font-size: 8.5pt;
      color: #6B7280;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Apple SD Gothic Neo", "AppleGothic", -apple-system, sans-serif;
    font-size: 9.8pt;
    line-height: 1.62;
    color: #1F2933;
    background: #FFFFFF;
    margin: 0;
  }}
  .doc-banner {{
    background: #F7F4EE;
    border-left: 4px solid #264653;
    padding: 10px 14px;
    margin-bottom: 14px;
    border-radius: 4px;
  }}
  .doc-banner .eyebrow {{
    font-size: 7.8pt;
    letter-spacing: 0.08em;
    color: #9C4A22;
    font-weight: 700;
    text-transform: uppercase;
  }}
  .doc-banner .banner-title {{
    font-size: 13pt;
    font-weight: 700;
    color: #1C252C;
    margin-top: 2px;
  }}
  h1 {{ font-size: 15pt; color: #1C252C; border-bottom: 2px solid #264653; padding-bottom: 5px; margin: 14px 0 10px; }}
  h2 {{ font-size: 12pt; color: #264653; margin: 16px 0 7px; page-break-after: avoid; }}
  h3 {{ font-size: 10.5pt; color: #9C4A22; margin: 12px 0 5px; page-break-after: avoid; }}
  p {{ margin: 0 0 8px; orphans: 3; widows: 3; }}
  ul, ol {{ margin: 4px 0 10px; padding-left: 18px; }}
  li {{ margin-bottom: 4px; }}
  blockquote {{
    background: #F8F6F1;
    border-left: 3px solid #9C4A22;
    margin: 8px 0 10px;
    padding: 7px 11px;
    color: #334E68;
    font-size: 9.2pt;
  }}
  code {{
    font-family: "SF Mono", Menlo, monospace;
    font-size: 8.3pt;
    background: #F1F5F7;
    padding: 1px 4px;
    border-radius: 3px;
    word-break: break-word;
  }}
  pre {{
    background: #F4F6F8;
    border: 1px solid #D9E2EC;
    border-radius: 5px;
    padding: 8px 10px;
    font-size: 8pt;
    overflow-x: hidden;
    white-space: pre-wrap;
    word-break: break-word;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 12px;
    font-size: 8.2pt;
    line-height: 1.45;
    table-layout: fixed;
  }}
  thead {{ display: table-header-group; }}
  tr {{ page-break-inside: avoid; }}
  th {{
    background: #264653;
    color: #FFFFFF;
    text-align: left;
    padding: 5px 6px;
    border: 1px solid #264653;
    font-weight: 700;
    word-break: break-word;
  }}
  td {{
    padding: 5px 6px;
    border: 1px solid #D6CEC0;
    vertical-align: top;
    word-break: break-word;
    overflow-wrap: anywhere;
  }}
  tbody tr:nth-child(even) {{ background: #FAF8F4; }}
  a {{ color: #1D4E89; text-decoration: none; }}
  hr {{ border: none; border-top: 1px solid #D6CEC0; margin: 12px 0; }}
</style>
</head>
<body>
  <div class="doc-banner">
    <div class="eyebrow">PAPERS-I-MUST-READ IPAD EDITION · REFERENCE DICTIONARY</div>
    <div class="banner-title">{escaped_title}</div>
  </div>
  {body_html}
</body>
</html>
"""


def build_stage_workbook_html(
    stage_definition: dict,
    stage_papers: list[dict],
) -> tuple[str, int]:
    """Build complete HTML for one Stage GoodNotes workbook (preface + 1-page-per-paper sheets)."""
    total_stage_papers = len(stage_papers)
    preface_chunks: list[list[dict]] = []
    # First preface page has hero banner so cap at 19 rows; continuation pages hold 26 rows safely
    first_page_limit = 19
    continuation_limit = 26
    if total_stage_papers <= first_page_limit:
        preface_chunks.append(stage_papers)
    else:
        preface_chunks.append(stage_papers[:first_page_limit])
        cursor_index = first_page_limit
        while cursor_index < total_stage_papers:
            preface_chunks.append(stage_papers[cursor_index : cursor_index + continuation_limit])
            cursor_index += continuation_limit
    preface_page_count = len(preface_chunks)
    stage_code = stage_definition["stage_code"]
    stage_folder = stage_definition["folder"]

    preface_pages_html: list[str] = []
    running_index = 0
    for chunk_index, paper_chunk in enumerate(preface_chunks):
        rows_html: list[str] = []
        for paper_entry in paper_chunk:
            workbook_page_number = preface_page_count + running_index + 1
            running_index += 1
            rows_html.append(
                "<tr>"
                f"<td class='col-seq'>{html.escape(paper_entry['seq_code'])}</td>"
                f"<td class='col-orig'>{html.escape(paper_entry['orig_display_id'])}</td>"
                f"<td class='col-diff'>{html.escape(paper_entry['difficulty'])}</td>"
                f"<td class='col-time'>{paper_entry['reading_minutes']}분·{paper_entry['pages']}p</td>"
                f"<td class='col-sub'><strong>{html.escape(paper_entry['korean_subtitle'])}</strong>"
                f"<div class='sub-domain'>{html.escape(paper_entry['domain'])}</div></td>"
                f"<td class='col-page'>p.{workbook_page_number}</td>"
                "</tr>"
            )
        if chunk_index == 0:
            intro_banner = f"""
            <div class="preface-hero">
              <div class="eyebrow">IPAD GOODNOTES WORKBOOK · {html.escape(stage_code)} ({html.escape(stage_definition['seq_range'])})</div>
              <h1>{html.escape(stage_folder)} — 필기 워크북</h1>
              <p class="hero-goal">{html.escape(stage_definition['goal'])}</p>
              <div class="hero-meta">
                <span><strong>수록 편수:</strong> {total_stage_papers}편 ({html.escape(stage_definition['seq_range'])}, 중복 0건)</span>
                <span><strong>다음 단계 관문:</strong> {html.escape(stage_definition['checkpoint'])}</span>
              </div>
              <p class="hero-usage">아이패드 화면 분할로 왼쪽에 논문 PDF, 오른쪽에 해당 쪽 시트를 열어 <strong>01 직관 베팅(3분) → 3구간 집중 탐색(30분) → 02~05 1인칭 인출·코넬 잠금(12분)</strong> 순으로 진행합니다. 반증 습관이 있다면 결론·해설을 보며 각 단계 전제와 반례를 직접 캐물어도 유효합니다.</p>
            </div>
            """
        else:
            intro_banner = f"""
            <div class="preface-cont">
              <strong>{html.escape(stage_folder)} 목차 이어서 ({chunk_index + 1}/{preface_page_count})</strong>
              <span> · 전체 {total_stage_papers}편 ({html.escape(stage_definition['seq_range'])})</span>
            </div>
            """
        preface_pages_html.append(
            f"""
            <section class="preface-page">
              {intro_banner}
              <table class="index-table">
                <thead>
                  <tr>
                    <th class="col-seq">순번</th>
                    <th class="col-orig">원번</th>
                    <th class="col-diff">난이도</th>
                    <th class="col-time">분량</th>
                    <th class="col-sub">핵심 부제 · 영역</th>
                    <th class="col-page">쪽</th>
                  </tr>
                </thead>
                <tbody>
                  {''.join(rows_html)}
                </tbody>
              </table>
            </section>
            """
        )

    sheet_pages_html: list[str] = []
    for sheet_position, paper_entry in enumerate(stage_papers, start=1):
        keywords = paper_entry["cornell_keywords"] or ["핵심 원리", "성립 경계", "반례 조건"]
        keyword_pills = "".join(
            f"<span class='kw-pill'>{html.escape(keyword_text)}</span>" for keyword_text in keywords[:3]
        )
        layer_text = " · ".join(paper_entry["layer_links"])
        sheet_pages_html.append(
            f"""
            <section class="sheet-page">
              <header class="sheet-header">
                <div class="sheet-title-row">
                  <span class="seq-badge">{html.escape(paper_entry['seq_code'])}</span>
                  <div class="title-stack">
                    <div class="korean-title">{html.escape(paper_entry['korean_subtitle'])}</div>
                    <div class="english-title">{html.escape(paper_entry['title'])}</div>
                  </div>
                  <div class="stage-pill">{html.escape(stage_code)} · {html.escape(paper_entry['difficulty'])} · 약 {paper_entry['reading_minutes']}분 · {paper_entry['pages']}쪽</div>
                </div>
                <div class="meta-strip">
                  <span><strong>선수 개념:</strong> {html.escape(paper_entry['prereq'])}</span>
                  <span><strong>분류:</strong> {html.escape(paper_entry['orig_display_id'])} · {html.escape(paper_entry['domain'])}</span>
                </div>
                <div class="layer-strip">
                  <span><strong>4층위 연결:</strong> {html.escape(layer_text)}</span>
                  <span class="meta-fill">날짜: ____________ &nbsp; 깊이: □훑기 □대립쌍 □정독 □프로브</span>
                </div>
              </header>

              <div class="block block-1">
                <div class="block-head">
                  <span class="block-num">01</span>
                  <span class="block-title">읽기 전 내 직관 걸기 (3분 베팅)</span>
                  <span class="block-hint">본문 열기 전 예상과 이유 1~2문장 · 해설을 먼저 보더라도 반례 질문을 함께 기록</span>
                </div>
                <div class="prompt-line"><strong>베팅 질문:</strong> {html.escape(paper_entry['betting_question'])}</div>
                <div class="dot-zone"></div>
              </div>

              <div class="block block-2">
                <div class="block-head">
                  <span class="block-num">02</span>
                  <span class="block-title">깨진 지점과 반전 감상 (직관 반증 기록)</span>
                  <span class="block-hint">원문 요약 금지 · 어디서 내 가정이 깨졌는지 1인칭으로 기록</span>
                </div>
                <div class="dot-zone"></div>
              </div>

              <div class="block block-3">
                <div class="block-head">
                  <span class="block-num">03</span>
                  <span class="block-title">내 말로 다시 쓴 핵심 원리 1개</span>
                  <span class="block-hint">성립 조건 · 수식/도식 인과 번역 · 깨지는 경계 반례 1줄</span>
                </div>
                <div class="dot-zone"></div>
              </div>

              <div class="block block-4">
                <div class="block-head">
                  <span class="block-num">04</span>
                  <span class="block-title">문제풀이 · 설계 · 4층위 실무 연결</span>
                  <span class="block-hint">코드·런타임·배포 서비스 중 어디에 적용되거나 반증되는지 기록</span>
                </div>
                <div class="prompt-line"><strong>가치 포인트:</strong> {html.escape(paper_entry['value_point'])}</div>
                <div class="dot-zone"></div>
              </div>

              <div class="block block-5">
                <div class="block-head">
                  <span class="block-num">05</span>
                  <span class="block-title">30분 반증 질문 및 코넬 핵심 키워드 잠금</span>
                  <span class="block-hint">직접 검증할 질문 1줄 + 아래 3개 키워드 백지 자력 설명 확인</span>
                </div>
                <div class="dot-zone"></div>
                <div class="kw-row">
                  <span class="kw-label">코넬 키워드:</span>
                  {keyword_pills}
                </div>
              </div>

              <footer class="sheet-footer">
                <span><strong>인지 갱신:</strong> □ 예측 수정 &nbsp; □ 두 원리 합류 &nbsp; □ 30분 실험 의욕 &nbsp; □ 2연속 무감흥(주제 전환)</span>
                <span class="page-counter">{html.escape(stage_code)} ({total_stage_papers}편) · {html.escape(paper_entry['seq_code'])} ({sheet_position}/{total_stage_papers})</span>
              </footer>
            </section>
            """
        )

    dot_svg_data_uri = (
        "data:image/svg+xml;utf8,"
        "<svg xmlns='http://www.w3.org/2000/svg' width='14.17' height='14.17'>"
        "<circle cx='7.08' cy='7.08' r='0.75' fill='%23CFC6B6'/></svg>"
    )
    document_html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{html.escape(stage_folder)} GoodNotes 워크북</title>
<style>
  @page {{ size: A4 portrait; margin: 0; }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: "Apple SD Gothic Neo", "AppleGothic", -apple-system, sans-serif;
    color: #1C252C;
    background: #FAF8F4;
  }}
  .preface-page {{
    width: 210mm;
    height: 297mm;
    padding: 10mm 11mm;
    background: #FAF8F4;
    page-break-after: always;
    overflow: hidden;
  }}
  .preface-hero {{
    background: #FFFFFF;
    border: 1px solid #D6CEC0;
    border-left: 4px solid #264653;
    border-radius: 6px;
    padding: 8px 11px;
    margin-bottom: 7px;
  }}
  .eyebrow {{ font-size: 7.4pt; font-weight: 700; color: #9C4A22; letter-spacing: 0.06em; }}
  .preface-hero h1 {{ font-size: 12.6pt; margin: 2px 0 4px; color: #1C252C; }}
  .hero-goal {{ margin: 0 0 4px; font-size: 8.5pt; line-height: 1.42; color: #334E68; }}
  .hero-meta {{
    display: flex; flex-direction: column; gap: 2px; font-size: 7.8pt; color: #1C252C;
    background: #F5F0E6; padding: 4.5px 8px; border-radius: 4px; margin-bottom: 4px;
  }}
  .hero-usage {{ margin: 0; font-size: 7.7pt; line-height: 1.4; color: #52606D; }}
  .preface-cont {{
    font-size: 9.2pt; color: #264653; padding: 3px 2px 6px;
    border-bottom: 1.5px solid #264653; margin-bottom: 7px;
  }}
  .index-table {{
    width: 100%; border-collapse: collapse; font-size: 7.4pt; line-height: 1.28;
    background: #FFFFFF; table-layout: fixed;
  }}
  .index-table th {{
    background: #264653; color: #FFFFFF; padding: 4px 5px; text-align: left; border: 1px solid #264653;
  }}
  .index-table td {{
    padding: 3.2px 5px; border: 1px solid #DFD8CB; vertical-align: middle; word-break: break-word;
  }}
  .index-table tbody tr:nth-child(even) {{ background: #FAF8F4; }}
  .col-seq {{ width: 8%; text-align: center; font-weight: 700; color: #264653; }}
  .col-orig {{ width: 13%; font-family: "SF Mono", Menlo, monospace; font-size: 6.8pt; }}
  .col-diff {{ width: 12%; font-size: 6.8pt; }}
  .col-time {{ width: 11%; font-size: 6.8pt; text-align: center; }}
  .col-sub {{ width: 49%; }}
  .col-page {{ width: 7%; text-align: center; font-weight: 700; color: #9C4A22; }}
  .sub-domain {{ font-size: 6.4pt; color: #627D98; margin-top: 1px; }}

  .sheet-page {{
    width: 210mm; height: 297mm; padding: 8.5mm 10mm 8mm;
    background: #FAF8F4; display: flex; flex-direction: column; gap: 5.5px;
    page-break-after: always; overflow: hidden;
  }}
  .sheet-page:last-child {{ page-break-after: auto; }}
  .sheet-header {{
    background: #FFFFFF; border: 1px solid #D6CEC0; border-left: 4px solid #264653;
    border-radius: 6px; padding: 6.5px 9px;
  }}
  .sheet-title-row {{ display: flex; align-items: flex-start; gap: 7px; }}
  .seq-badge {{
    background: #264653; color: #FFFFFF; font-size: 10.5pt; font-weight: 700;
    padding: 3px 7px; border-radius: 4px; flex-shrink: 0;
  }}
  .title-stack {{ flex: 1; min-width: 0; }}
  .korean-title {{ font-size: 10pt; font-weight: 700; line-height: 1.25; color: #1C252C; }}
  .english-title {{
    font-size: 7.3pt; color: #52606D; line-height: 1.25; margin-top: 1px;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }}
  .stage-pill {{
    background: #F5F0E6; color: #9C4A22; font-size: 7.2pt; font-weight: 700;
    padding: 3px 7px; border-radius: 4px; border: 1px solid #E2D9C8; flex-shrink: 0;
  }}
  .meta-strip, .layer-strip {{
    display: flex; justify-content: space-between; gap: 8px; font-size: 7.1pt; color: #334E68;
    margin-top: 4px; padding-top: 3px; border-top: 0.7px dashed #E2D9C8;
  }}
  .meta-fill {{ color: #52606D; white-space: nowrap; }}
  .block {{
    background: #FFFFFF; border: 1px solid #D6CEC0; border-radius: 6px;
    display: flex; flex-direction: column; overflow: hidden;
  }}
  .block-1 {{ flex: 0 0 36mm; }}
  .block-2 {{ flex: 1 1 54mm; }}
  .block-3 {{ flex: 1 1 54mm; }}
  .block-4 {{ flex: 0 0 42mm; }}
  .block-5 {{ flex: 0 0 39mm; }}
  .block-head {{
    display: flex; align-items: center; gap: 6px; padding: 3.5px 8px;
    background: #F5F0E6; border-bottom: 0.8px solid #DFD8CB;
  }}
  .block-num {{
    background: #264653; color: #FFFFFF; font-size: 7.2pt; font-weight: 700;
    padding: 1px 5px; border-radius: 3px;
  }}
  .block-4 .block-num, .block-5 .block-num {{ background: #9C4A22; }}
  .block-title {{ font-size: 8.4pt; font-weight: 700; color: #1C252C; }}
  .block-hint {{ margin-left: auto; font-size: 6.7pt; color: #627D98; }}
  .prompt-line {{
    font-size: 7.6pt; line-height: 1.35; padding: 4px 8px 3px;
    color: #1F2933; background: #FCFBF8; border-bottom: 0.6px solid #ECE6DA;
  }}
  .dot-zone {{
    flex: 1; background-image: url("{dot_svg_data_uri}"); background-repeat: repeat; margin: 2px 5px 4px;
  }}
  .kw-row {{
    display: flex; align-items: center; gap: 6px; padding: 4px 8px;
    background: #F5F0E6; border-top: 0.8px solid #DFD8CB; font-size: 7.4pt;
  }}
  .kw-label {{ font-weight: 700; color: #264653; }}
  .kw-pill {{
    background: #FFFFFF; border: 1px solid #C8BFB0; border-radius: 999px;
    padding: 1.5px 8px; color: #1C252C; font-weight: 600; font-size: 7.2pt;
  }}
  .sheet-footer {{
    display: flex; justify-content: space-between; align-items: center; font-size: 7.3pt;
    color: #334E68; background: #FFFFFF; border: 1px solid #D6CEC0; border-radius: 5px; padding: 4.5px 9px;
  }}
  .page-counter {{ font-weight: 700; color: #9C4A22; }}
</style>
</head>
<body>
  {''.join(preface_pages_html)}
  {''.join(sheet_pages_html)}
</body>
</html>
"""
    return document_html, preface_page_count


def build_master_roadmap_html(
    catalog_payload: dict,
    workbook_preface_counts: dict[str, int],
) -> str:
    """Build the easy-Korean master roadmap HTML covering all papers dynamically."""
    stages = catalog_payload["stages"]
    clash_pairs = catalog_payload["clash_pairs"]
    papers = catalog_payload["papers"]
    total_papers = len(papers)
    oa_count = catalog_payload.get("open_access_full_pdfs", total_papers)
    card_count = catalog_payload.get("official_doi_cards", 0)
    ext_doi_total = sum(catalog_payload.get("external_doi_ledger_counts", {}).values())

    paper_by_orig_id: dict[str, dict] = {}
    for paper_entry in papers:
        paper_by_orig_id[paper_entry["orig_id"]] = paper_entry
        for token in re.split(r"[·,\s]+", paper_entry["orig_display_id"]):
            if token:
                paper_by_orig_id[token] = paper_entry

    def format_paper_ref(orig_id: str, short_label: str) -> str:
        entry = paper_by_orig_id[orig_id]
        return (
            f"<code>{html.escape(short_folder_code(entry['stage_folder']))}</code> "
            f"<strong>{html.escape(entry['seq_code'])}</strong> {html.escape(short_label)}({format_page_badge(entry)})"
        )

    bridge_rows_specs = (
        (("EC-53", "FoundationDB"), ("EC-59", "PostgreSQL 직렬화"), "분산 사건 순서 · 정족수", ("CL-03", "Lamport 논리 시계"), ("CL-01", "Dynamo")),
        (("EC-10", "CaMeL"), ("EC-11", "Sandlock"), "신뢰 경계 · 상태 격리", ("CL-02", "Ken Thompson"), ("EC-13", "Crash-Only")),
        (("STD-07", "Proof or Stop"), ("EC-18", "Meta 변이"), "테스트 오라클 · 속성 반증", ("STD-24", "QuickCheck"), ("EC-21", "Oracle Problem")),
        (("CL-06", "Mamba"), ("CL-07", "Transformers are SSMs"), "주파수 변환 · 선형 연산", ("CL-09", "Cooley-Tukey 고속 푸리에 변환"), ("CL-08", "AI-Music Fourier")),
        (("ARX-69", "Harness Engineering"), ("STD-08", "Harness of Harness"), "에이전트 행동 루프 · 산문 한계", ("ARX-03", "ReAct"), ("EC-15", "AGENTS.md")),
    )
    bridge_rows_html = "".join(
        "<tr>"
        f"<td>{format_paper_ref(blocked_a[0], blocked_a[1])}<br>{format_paper_ref(blocked_b[0], blocked_b[1])}</td>"
        f"<td>{html.escape(concept_gap)}</td>"
        f"<td>{format_paper_ref(bridge_a[0], bridge_a[1])}<br>{format_paper_ref(bridge_b[0], bridge_b[1])}</td>"
        "</tr>"
        for blocked_a, blocked_b, concept_gap, bridge_a, bridge_b in bridge_rows_specs
    )

    layer_rows_html = "".join(
        "<tr>"
        f"<td style='text-align:center;font-weight:700;'>{layer['layer']}층위</td>"
        f"<td><strong>{html.escape(layer['name'])}</strong></td>"
        f"<td><code>{html.escape(layer['repo'])}</code></td>"
        f"<td>{html.escape(layer['role'])}</td>"
        "</tr>"
        for layer in catalog_payload["four_layer_architecture"]
    )

    stage_by_code = {item["stage_code"]: item for item in stages}
    stage3_count = (
        stage_by_code["Stage 3A"]["count"]
        + stage_by_code["Stage 3B"]["count"]
        + stage_by_code["Stage 3C"]["count"]
    )
    stage3_start = stage_by_code["Stage 3A"]["seq_range"].split("~")[0]
    stage3_end = stage_by_code["Stage 3C"]["seq_range"].split("~")[1]
    stage0_folder = stage_by_code["Stage 0"]["folder"]
    stage0_wb = Path(stage_by_code["Stage 0"]["workbook_file"]).name

    stage_cards_html: list[str] = []
    for stage_definition in stages:
        stage_papers = [
            paper_entry for paper_entry in papers if paper_entry["stage_folder"] == stage_definition["folder"]
        ]
        starter_items = "".join(
            f"<li><strong>{html.escape(paper_entry['seq_code'])} ({html.escape(paper_entry['orig_display_id'])})</strong> "
            f"— {html.escape(paper_entry['korean_subtitle'])} "
            f"({format_page_badge(paper_entry)} · {html.escape(paper_entry['domain'])})</li>"
            for paper_entry in stage_papers[:5]
        )
        stage_cards_html.append(
            f"""
            <div class="stage-card">
              <div class="stage-card-head">
                <span class="stage-tag">{html.escape(stage_definition['stage_code'])}</span>
                <strong>{html.escape(stage_definition['title'])}</strong>
                <span class="stage-meta">{html.escape(stage_definition['folder'])} · {html.escape(stage_definition['seq_range'])} ({stage_definition['count']}편)</span>
              </div>
              <p>{html.escape(stage_definition['goal'])}</p>
              <div class="stage-starter-title">대표 시작 논문 5편 (물리 폴더: <code>{html.escape(stage_definition['folder'])}</code>)</div>
              <ul class="starter-list">{starter_items}</ul>
              <div class="checkpoint-line"><strong>다음 단계 진입 확인:</strong> {html.escape(stage_definition['checkpoint'])}</div>
            </div>
            """
        )

    clash_rows_html: list[str] = []
    for pair in clash_pairs:
        paper_refs = " + ".join(
            f"<strong>{html.escape(ref['seq_code'])}</strong> ({html.escape(ref['orig_id'])}, "
            f"<code>{html.escape(short_folder_code(ref['stage_folder']))}</code>, "
            f"{format_page_badge(paper_by_orig_id.get(ref['orig_id'], ref))})"
            for ref in pair["papers"]
        )
        clash_rows_html.append(
            "<tr>"
            f"<td style='font-weight:700;color:#264653;'>{html.escape(pair['pair_id'])}<br>{html.escape(pair['title'])}</td>"
            f"<td>{paper_refs}</td>"
            f"<td>{html.escape(pair['clash_summary'])}</td>"
            f"<td style='text-align:center;'><code>{html.escape(pair['hypothesis'])}</code></td>"
            "</tr>"
        )

    appendix_rows_html: list[str] = []
    stage_offset_counter: dict[str, int] = {}
    for paper_entry in papers:
        folder_name = paper_entry["stage_folder"]
        stage_offset_counter[folder_name] = stage_offset_counter.get(folder_name, 0) + 1
        wb_page = workbook_preface_counts[folder_name] + stage_offset_counter[folder_name]
        appendix_rows_html.append(
            "<tr>"
            f"<td style='text-align:center;font-weight:700;'>{html.escape(paper_entry['seq_code'])}</td>"
            f"<td><code>{html.escape(paper_entry['orig_display_id'])}</code></td>"
            f"<td><code>{html.escape(short_folder_code(folder_name))}</code></td>"
            f"<td><strong>{html.escape(paper_entry['korean_subtitle'])}</strong>"
            f"<div class='app-en'>{html.escape(paper_entry['title'])}</div></td>"
            f"<td>{html.escape(paper_entry['domain'])}</td>"
            f"<td style='text-align:center;'>{format_page_badge(paper_entry)}</td>"
            f"<td style='text-align:center;font-weight:700;color:#9C4A22;'>p.{wb_page}</td>"
            "</tr>"
        )

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>00. 통합 학습 · 재반증 로드맵 — ~/githubs 전체 인용 {total_papers}편 가이드</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 14mm 13mm 15mm 13mm;
    @bottom-right {{
      content: counter(page) " / " counter(pages);
      font-family: "Apple SD Gothic Neo", sans-serif;
      font-size: 8.5pt;
      color: #627D98;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: "Apple SD Gothic Neo", "AppleGothic", -apple-system, sans-serif;
    font-size: 9.7pt;
    line-height: 1.62;
    color: #1C252C;
    background: #FFFFFF;
  }}
  .cover-box {{
    background: #FAF8F4; border: 1.5px solid #D6CEC0; border-left: 6px solid #264653;
    border-radius: 8px; padding: 16px 18px; margin-bottom: 14px;
  }}
  .cover-eyebrow {{ font-size: 8pt; font-weight: 700; letter-spacing: 0.08em; color: #9C4A22; }}
  .cover-box h1 {{ font-size: 16.5pt; margin: 4px 0 6px; color: #1C252C; border: none; padding: 0; }}
  .cover-sub {{ font-size: 9.6pt; color: #334E68; margin: 0 0 10px; }}
  .stat-row {{ display: flex; gap: 7px; flex-wrap: wrap; }}
  .stat-chip {{
    background: #FFFFFF; border: 1px solid #D6CEC0; border-radius: 5px;
    padding: 4px 9px; font-size: 8.1pt; color: #264653; font-weight: 700;
  }}
  h1 {{ font-size: 14.5pt; color: #1C252C; border-bottom: 2px solid #264653; padding-bottom: 4px; margin: 16px 0 9px; page-break-after: avoid; }}
  h2 {{ font-size: 11.5pt; color: #264653; margin: 13px 0 6px; page-break-after: avoid; }}
  p {{ margin: 0 0 8px; orphans: 3; widows: 3; }}
  .callout {{
    background: #F5F0E6; border-left: 4px solid #9C4A22; padding: 9px 12px;
    border-radius: 4px; margin: 8px 0 11px; font-size: 9.2pt;
  }}
  .callout-teal {{
    background: #F1F5F7; border-left: 4px solid #264653; padding: 9px 12px;
    border-radius: 4px; margin: 8px 0 11px; font-size: 9.2pt;
  }}
  table {{
    width: 100%; border-collapse: collapse; margin: 8px 0 12px;
    font-size: 8.1pt; line-height: 1.42; table-layout: fixed;
  }}
  thead {{ display: table-header-group; }}
  tr {{ page-break-inside: avoid; }}
  th {{ background: #264653; color: #FFFFFF; padding: 5px 6px; text-align: left; border: 1px solid #264653; }}
  td {{ padding: 4.8px 6px; border: 1px solid #D6CEC0; vertical-align: top; word-break: break-word; }}
  tbody tr:nth-child(even) {{ background: #FAF8F4; }}
  code {{ font-family: "SF Mono", Menlo, monospace; font-size: 7.7pt; background: #F1F5F7; padding: 1px 4px; border-radius: 3px; }}
  .stage-card {{
    background: #FAF8F4; border: 1px solid #D6CEC0; border-radius: 6px;
    padding: 9px 11px; margin-bottom: 9px; page-break-inside: avoid;
  }}
  .stage-card-head {{ display: flex; align-items: center; gap: 7px; flex-wrap: wrap; margin-bottom: 5px; }}
  .stage-tag {{ background: #264653; color: #FFFFFF; font-size: 7.8pt; font-weight: 700; padding: 2px 7px; border-radius: 4px; }}
  .stage-meta {{ margin-left: auto; font-size: 7.6pt; color: #9C4A22; font-weight: 700; }}
  .stage-starter-title {{ font-size: 8.2pt; font-weight: 700; color: #264653; margin-bottom: 3px; }}
  .starter-list {{ margin: 0 0 6px; padding-left: 17px; font-size: 8.2pt; line-height: 1.42; }}
  .checkpoint-line {{ background: #FFFFFF; border: 1px dashed #C8BFB0; border-radius: 4px; padding: 4px 8px; font-size: 8pt; color: #334E68; }}
  .diagram-wrap {{ background: #FAF8F4; border: 1px solid #D6CEC0; border-radius: 6px; padding: 10px; margin: 9px 0 12px; page-break-inside: avoid; }}
  .app-en {{ font-size: 7pt; color: #627D98; margin-top: 1px; }}
  .page-break {{ page-break-before: always; }}
</style>
</head>
<body>

  <div class="cover-box">
    <div class="cover-eyebrow">PAPERS-I-MUST-READ IPAD EDITION V4 · COMPLETE ~/GITHUBS CITATIONS ({total_papers} + {ext_doi_total})</div>
    <h1>00. 통합 학습 · 재반증 로드맵 — ~/githubs 전체 인용 {total_papers}편 가이드</h1>
    <p class="cover-sub">직관 반증 훈련(Intuition Falsification Training)의 원리, 4개 공학 층위 연결, 45분 읽기 흐름, 01_Stage0~07_Stage4 전체 지도, 인공지능 투입용 양측 근거와 전수 대조표</p>
    <div class="stat-row">
      <span class="stat-chip">고유 논문·카드 {total_papers}편 (공개 PDF {oa_count} + DOI 카드 {card_count})</span>
      <span class="stat-chip">7권 GoodNotes 워크북 ({total_papers}쪽 개별 시트)</span>
      <span class="stat-chip">심화 사전 · 근거 원장 · 템플릿 11종</span>
      <span class="stat-chip">외부 DOI/표준 클릭 원장 {ext_doi_total}건 (총 {total_papers + ext_doi_total}건)</span>
    </div>
  </div>

  <div class="callout-teal">
    <strong>30초 시작 안내:</strong> 이 문서는 {total_papers}편을 1쪽부터 외우는 암기 시간표가 아닙니다. 아이패드 화면 분할로 왼쪽에 <code>{html.escape(stage0_folder)}</code>의 <code>001</code>번 논문 PDF, 오른쪽에 같은 폴더의 <code>{html.escape(stage0_wb)}</code> 3쪽을 띄우면 45분 안에 첫 회차를 끝낼 수 있습니다.
  </div>

  <h1>제1장. 제작 의도와 4개 공학 층위 — 왜 '직관 반증 훈련'인가</h1>

  <h2>1.1 입문 학습을 넘어선 다중 해상도 재반증 작업대</h2>
  <p>이 {total_papers}편 아카이브는 ~/githubs 전체 자체 저장소에서 인용한 학술 논문을 중복 없이 묶은 전수 기준선입니다. 핵심 원리를 이미 익힌 실무자라도 시간이 지나고 언어·런타임·인공지능 모델이 바뀌면 기억이 감쇠하고 직관이 낡으므로, 운영 장애 전에 안전한 환경에서 자기 가정을 먼저 깨뜨리는 '직관 반증 훈련'이 필요합니다.</p>
  <p>이 체계는 서로 다른 4개 공학 층위 가운데 첫 번째 층위(논문 원전)를 맡습니다. 각 층위는 다루는 해상도가 다르므로 중복이 아니라 서로의 빈틈을 검증하는 구조로 연결됩니다.</p>

  <table>
    <thead>
      <tr>
        <th style="width:11%;">층위</th>
        <th style="width:19%;">이름</th>
        <th style="width:24%;">연결 작업대</th>
        <th style="width:46%;">다루는 해상도와 역할</th>
      </tr>
    </thead>
    <tbody>
      {layer_rows_html}
    </tbody>
  </table>

  <h2>1.2 왜 이 방법이 실제로 동작하는가 — 과교정 효과와 기계 학습 원리</h2>
  <p>잘 쓰인 논문 초록에 형광펜을 긋고 베껴 적으면 글이 매끄럽게 읽혀 다 이해한 것처럼 느껴집니다. 그러나 읽기 익숙함을 장기 숙달로 오인하는 유능감의 착각(Illusion of Competence, Karpicke et al. 2009) 때문에 기존 사고 모형은 바뀌지 않고 일주일 안에 빠르게 잊힙니다.</p>
  <p>반대로 본문을 열기 전에 내 예상을 먼저 적어 두고 실패를 겪으면 후속 학습이 강화됩니다(Kornell, Hays, &amp; Bjork 2009). 특히 "나는 안다"고 확신한 가정이 논문의 실험 수치나 반례에 정면으로 깨질 때 강한 예측 오차가 발생해 기억이 더 깊게 수정되는 과교정 효과(Hypercorrection Effect, Butterfield &amp; Metcalfe 2001)가 작동합니다.</p>
  <p>기계 학습(Machine Learning)의 관점에서도 원리는 같습니다. 읽기 전 예측 베팅은 훈련·평가 데이터 누수(Data Leakage) 차단, 대립쌍 대비 읽기는 우연한 상관관계에 기대는 숏컷 학습(Shortcut Learning, Geirhos et al. 2020)을 끊고 성립 경계 조건을 분리하는 인과 개입(do(x), Pearl 2009)에 대응합니다.</p>

  <div class="callout">
    <strong>해설·결론을 보며 진행해도 되는 조건:</strong> 해설이나 결론을 먼저 보는 일 자체가 금기는 아닙니다. 각 단계의 전제와 경계 조건을 스스로 캐묻고 반례를 대입하는 반증 습관이 이미 몸에 배어 있다면 해설을 보며 진행해도 원거리 전이 효과가 유지됩니다(Chi et al. 1989 자기설명 효과; Chi &amp; Wylie 2014 구성적 참여; Kalyuga et al. 2003 숙련도 역전). 3분 직관 베팅은 수동 고개 끄덕임을 막는 구조적 안전장치입니다.
  </div>

  <h2>1.3 이 교안을 인공지능에 투입할 때의 양측 근거 (Map, Not a Manual)</h2>
  <p>이 {total_papers}편 아카이브와 심화 사전은 인간 독자뿐 아니라 인공지능 모델과 코딩 에이전트에 공급하는 정제 지식 자산이기도 합니다. 학술 논문과 빅테크 실무 사례를 양쪽 모두 대조하면 결과는 형식과 주입 방식에서 갈립니다(상세 원장: <code>00_전체지도_및_심화사전/08_교안_AI투입_양측근거원장.pdf</code>).</p>

  <table>
    <thead>
      <tr>
        <th style="width:18%;">구분</th>
        <th style="width:41%;">실패하는 방식 (역효과 근거)</th>
        <th style="width:41%;">성공하는 방식 (기계 학습 · 실무 근거)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>문맥 구조</strong></td>
        <td>장황한 산문 문맥 파일을 매 턴 일괄 투입하면 비용이 20% 넘게 오르고 정확도가 떨어집니다(ETH Zurich AGENTS.md 2026; Chroma Context Rot 2025; Lost in the Middle 2024).</td>
        <td>압축 지도(Map)와 정본 JSON 색인을 상시 두고 필요한 포인터만 조회합니다(OpenAI Harness Map 2026; Vercel Next.js 16 53% → 100%; Anthropic Context Engineering 2025).</td>
      </tr>
      <tr>
        <td><strong>데이터 원천</strong></td>
        <td>1차 원전 검증 없이 인공지능이 만든 산문을 다시 모델에 투입하면 꼬리 분포가 지워지는 모델 붕괴가 일어납니다(Shumailov et al. Nature 2024).</td>
        <td>잡음을 걷어낸 교과서급 데이터와 단계별 커리큘럼은 모델 크기 격차를 뒤집습니다(Microsoft Phi-1 2023; Meta LIMA 2023; Bengio Curriculum Learning 2009).</td>
      </tr>
      <tr>
        <td><strong>검증 결합</strong></td>
        <td>검증기 없이 산문 규칙만 주면 회귀가 악화되고(TDAD 9.94%), 상용 법률 검색 증강 생성도 17~33% 환각이 남습니다(Stanford RegLab 2025).</td>
        <td>정밀 검색·재사용 절차 기억과 결정론적 검증 보상(RLVR·변이 오라클·상태 머신)을 결합합니다(CodeRAG-Bench 2025; AWM 2025; Tülu 3 2024; Stripe Minions 2026).</td>
      </tr>
    </tbody>
  </table>

  <h1 class="page-break">제2장. 45분 1회차 흐름 제어와 막힘 탈출 4단계</h1>

  <h2>2.1 아이패드 화면 분할 45분 시간 잠금 공정</h2>
  <p>논문 한 편을 1쪽부터 끝까지 직독직해하면 20분 만에 흐름이 끊깁니다. 아이패드 화면을 좌우로 나누어 왼쪽에 논문 원문 PDF, 오른쪽에 같은 Stage 폴더의 필기 워크북 해당 쪽을 띄운 채 아래 6개 구간을 시간 잠금으로 통과합니다.</p>

  <div class="diagram-wrap">
    <svg viewBox="0 0 720 112" width="100%" height="112" xmlns="http://www.w3.org/2000/svg">
      <rect x="0" y="0" width="720" height="112" fill="#FAF8F4" rx="6"/>
      <rect x="10" y="16" width="84" height="76" rx="6" fill="#264653"/>
      <text x="52" y="36" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">0~3분 (3분)</text>
      <text x="52" y="54" text-anchor="middle" fill="#F5F0E6" font-size="10">직관 베팅</text>
      <text x="52" y="72" text-anchor="middle" fill="#D6CEC0" font-size="8.5">워크북 01칸</text>

      <rect x="102" y="16" width="100" height="76" rx="6" fill="#2F5D6B"/>
      <text x="152" y="36" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">3~8분 (5분)</text>
      <text x="152" y="54" text-anchor="middle" fill="#F5F0E6" font-size="10">1패스 뼈대</text>
      <text x="152" y="72" text-anchor="middle" fill="#D6CEC0" font-size="8.5">초록 · 결론</text>

      <rect x="210" y="16" width="144" height="76" rx="6" fill="#3B7280"/>
      <text x="282" y="36" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">8~23분 (15분)</text>
      <text x="282" y="54" text-anchor="middle" fill="#F5F0E6" font-size="10">핵심 그림 · 표 탐색</text>
      <text x="282" y="72" text-anchor="middle" fill="#D6CEC0" font-size="8.5">예측 충돌 수치 표시</text>

      <rect x="362" y="16" width="122" height="76" rx="6" fill="#9C4A22"/>
      <text x="423" y="36" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">23~33분 (10분)</text>
      <text x="423" y="54" text-anchor="middle" fill="#FAF8F4" font-size="10">원인 절 해독</text>
      <text x="423" y="72" text-anchor="middle" fill="#F5DFD3" font-size="8.5">수식 인과 번역 · 반례</text>

      <rect x="492" y="16" width="126" height="76" rx="6" fill="#B5653B"/>
      <text x="555" y="36" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">33~43분 (10분)</text>
      <text x="555" y="54" text-anchor="middle" fill="#FAF8F4" font-size="10">1인칭 백지 인출</text>
      <text x="555" y="72" text-anchor="middle" fill="#F5DFD3" font-size="8.5">02~04칸 · 코넬 잠금</text>

      <rect x="626" y="16" width="84" height="76" rx="6" fill="#1C252C"/>
      <text x="668" y="36" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">43~45분</text>
      <text x="668" y="54" text-anchor="middle" fill="#FAF8F4" font-size="10">판정 · 종료</text>
      <text x="668" y="72" text-anchor="middle" fill="#D6CEC0" font-size="8.5">05칸 반증 1줄</text>
    </svg>
  </div>

  <h2>2.2 영어 · 수식 · 배경지식 막힘 탈출 4규칙</h2>
  <p><strong>탈출 1 — 3패스 축약(Keshav 2007):</strong> 전체 {total_papers}편 중 80%는 1패스(5분 뼈대)와 2패스(그림·표·원인 절 25분)로 충분합니다. 50쪽이 넘는 표준서나 서베이는 통독하지 않고 목차에서 필요한 1개 절만 사전처럼 꺼내 읽습니다.</p>
  <p><strong>탈출 2 — 수식 한국어 번역 3규칙:</strong> 그리스 문자를 외우기 전에 ① 입력·연산·목표 3덩어리로 네모 상자를 치고, ② 기호를 인과 동사로 직역하며(<code>P(Y|X)</code>는 조건 X일 때 Y 비율, <code>|-</code>는 논리 보장), ③ 0·1·100 같은 극단값을 대입해 깨지는 반례를 확인합니다. 예를 들어 정족수 <code>R + W &gt; N</code>에서 <code>N=3, R=1, W=1</code>을 넣으면 최신값 보장이 즉시 깨집니다.</p>
  <p><strong>탈출 3 — 용어 2분 경계:</strong> 모르는 영어 단어를 매번 검색하면 작업 기억이 끊깁니다. 처음 본 용어는 동그라미만 치고 넘어가되, 핵심 도표나 결론에 3번 이상 반복될 때만 2분 이내로 한 줄 비유를 적어 복귀합니다.</p>
  <p><strong>탈출 4 — 징검다리 우회 규칙:</strong> 같은 절을 15분 넘게 읽어도 문제의식이 잡히지 않으면 독해력 문제가 아니라 선행 배경이 빠진 상태입니다. 아래 표에 따라 부족한 선행 개념을 다루는 기준 논문 1편을 먼저 읽고 돌아옵니다.</p>

  <table>
    <thead>
      <tr>
        <th style="width:34%;">막힌 심화 논문</th>
        <th style="width:24%;">부족한 선행 배경</th>
        <th style="width:42%;">먼저 읽고 돌아올 징검다리 (물리 폴더 · 순번)</th>
      </tr>
    </thead>
    <tbody>
      {bridge_rows_html}
    </tbody>
  </table>

  <h1 class="page-break">제3장. 전체 {total_papers}편 5단계 로드맵 (01_Stage0 ~ 07_Stage4)과 확장 대립쌍 {len(clash_pairs)}선</h1>

  <p>전체 고유 {total_papers}편은 선행 개념 의존성과 분량 난이도에 따라 7개 물리 폴더(<code>01_Stage0</code> ~ <code>07_Stage4</code>)로 중복 없이 정렬되어 있습니다. 아래 지도와 모든 순번·폴더 표기는 <code>catalog/ipad-full-catalog.json</code>에서 자동 생성되어 불일치가 없습니다.</p>

  <div class="diagram-wrap">
    <svg viewBox="0 0 720 116" width="100%" height="116" xmlns="http://www.w3.org/2000/svg">
      <rect x="0" y="0" width="720" height="116" fill="#FAF8F4" rx="6"/>
      <rect x="8" y="14" width="132" height="88" rx="6" fill="#264653"/>
      <text x="74" y="34" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">Stage 0 (1~2주)</text>
      <text x="74" y="51" text-anchor="middle" fill="#F5F0E6" font-size="9.2">01_Stage0 · {stage_by_code['Stage 0']['count']}편</text>
      <text x="74" y="67" text-anchor="middle" fill="#E2D9C8" font-size="8.8">순번 {stage_by_code['Stage 0']['seq_range']}</text>
      <text x="74" y="85" text-anchor="middle" fill="#B8D0D9" font-size="8">입문 · 인지과학 · 리듬</text>

      <rect x="150" y="14" width="132" height="88" rx="6" fill="#2F5D6B"/>
      <text x="216" y="34" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">Stage 1 (3~5주)</text>
      <text x="216" y="51" text-anchor="middle" fill="#F5F0E6" font-size="9.2">02_Stage1 · {stage_by_code['Stage 1']['count']}편</text>
      <text x="216" y="67" text-anchor="middle" fill="#E2D9C8" font-size="8.8">순번 {stage_by_code['Stage 1']['seq_range']}</text>
      <text x="216" y="85" text-anchor="middle" fill="#B8D0D9" font-size="8">분산 · 커널 · ML 원리</text>

      <rect x="292" y="14" width="132" height="88" rx="6" fill="#3B7280"/>
      <text x="358" y="34" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">Stage 2 (6~8주)</text>
      <text x="358" y="51" text-anchor="middle" fill="#F5F0E6" font-size="9.2">03_Stage2 · {stage_by_code['Stage 2']['count']}편</text>
      <text x="358" y="67" text-anchor="middle" fill="#E2D9C8" font-size="8.8">순번 {stage_by_code['Stage 2']['seq_range']}</text>
      <text x="358" y="85" text-anchor="middle" fill="#D2E4E9" font-size="8">이해 · 요구 · 테스팅</text>

      <rect x="434" y="14" width="138" height="88" rx="6" fill="#9C4A22"/>
      <text x="503" y="34" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">Stage 3A~3C (9~14주)</text>
      <text x="503" y="51" text-anchor="middle" fill="#FAF8F4" font-size="9.2">04~06_Stage3 · {stage3_count}편</text>
      <text x="503" y="67" text-anchor="middle" fill="#F5DFD3" font-size="8.8">순번 {stage3_start}~{stage3_end}</text>
      <text x="503" y="85" text-anchor="middle" fill="#F5DFD3" font-size="8">문맥 · 하네스 · 코드 · 검증</text>

      <rect x="582" y="14" width="130" height="88" rx="6" fill="#1C252C"/>
      <text x="647" y="34" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">Stage 4 (선택 심화)</text>
      <text x="647" y="51" text-anchor="middle" fill="#FAF8F4" font-size="9.2">07_Stage4 · {stage_by_code['Stage 4']['count']}편</text>
      <text x="647" y="67" text-anchor="middle" fill="#E2D9C8" font-size="8.8">순번 {stage_by_code['Stage 4']['seq_range']}</text>
      <text x="647" y="85" text-anchor="middle" fill="#C6D1D8" font-size="8">신호 · 세계모델 · 법률금융</text>
    </svg>
  </div>

  {''.join(stage_cards_html)}

  <h2>3.2 확장 대립쌍 {len(clash_pairs)}선 (물리 폴더 · 순번 확정표)</h2>
  <p>한 편씩 차례로 읽기보다 반대 결론이 부딪히는 대립쌍을 먼저 꺼내 읽으면 성립 경계 조건이 빠르게 분리됩니다. 아래 {len(clash_pairs)}쌍은 모두 실제 물리 폴더와 순번으로 바로 찾을 수 있습니다.</p>

  <table>
    <thead>
      <tr>
        <th style="width:20%;">대립쌍</th>
        <th style="width:31%;">묶어 읽는 논문 (순번 · 원번 · 폴더)</th>
        <th style="width:40%;">확인하는 핵심 반전</th>
        <th style="width:9%;">축</th>
      </tr>
    </thead>
    <tbody>
      {''.join(clash_rows_html)}
    </tbody>
  </table>

  <h1>제4장. 심화 사전 11종과 7권 GoodNotes 워크북 운용법</h1>

  <p><code>00_전체지도_및_심화사전</code> 폴더에는 필요할 때 발췌하는 심화 사전·근거 원장 8권과 빈 GoodNotes 템플릿 3종이 들어 있습니다. 처음부터 통독하지 말고, 특정 논문을 읽다가 전체 계보나 코드 대조 근거가 필요할 때만 열어 확인합니다.</p>

  <table>
    <thead>
      <tr>
        <th style="width:37%;">파일명 (00_전체지도_및_심화사전/)</th>
        <th style="width:63%;">용도 및 발췌 시점</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><code>01_이론_가설H1-H4_미해결과제.pdf</code></td><td>5대 건전 수식(직관 해설 포함), 가설 H1~H4, 미해결 과제 6선 확인</td></tr>
      <tr><td><code>02_72편_상세사전_코드대조.pdf</code></td><td>핵심 72편의 상세 요약과 48개 저장소 origin/main 코드 대조 역추적</td></tr>
      <tr><td><code>03_방법론19대_기업11곳_하네스비교.pdf</code></td><td>19대 소프트웨어 공학 방법론과 글로벌 기업 11곳 프로덕션 사례 대조</td></tr>
      <tr><td><code>04_업무방식_이해검증근거_63건.pdf</code></td><td>1972~2026 이해·검증 중심 개발 1차 근거 63건 식별자 조회</td></tr>
      <tr><td><code>05_연구분야_지적계보_지도.pdf</code></td><td>신뢰 가능한 AI 시스템 엔지니어링 4대 연구 영토와 방향 지도</td></tr>
      <tr><td><code>06_적대적감사원장.pdf</code></td><td>과거 문서 감사 42건 판정과 허위 식별자 격리 기록 확인</td></tr>
      <tr><td><code>07_외부인용_유료표준DOI_{ext_doi_total}건_클릭원장.pdf</code></td><td>공개 PDF 미제공 유료 논문·표준·RFC {ext_doi_total}건(중복 제거)의 공식 DOI 클릭 링크 모음</td></tr>
      <tr><td><code>08_교안_AI투입_양측근거원장.pdf</code></td><td>정제 교안·문서를 기계 학습과 에이전트에 투입할 때의 실패·성공 양측 근거</td></tr>
      <tr><td><code>09~11_goodnotes-*.pdf</code></td><td>단편 5블록(세로 A4) · 대립쌍 비교(가로 A4) · 누적 읽기 트래커(세로 A4)</td></tr>
    </tbody>
  </table>

  <h1 class="page-break">부록. 전체 {total_papers}편 (001~{total_papers:03d}) 물리 폴더 · 워크북 쪽번호 전수 대조표</h1>
  <p>모든 {total_papers}편은 중복 0건으로 7개 Stage 폴더에 배치되어 있으며, 각 폴더 최상단의 <code>00_Stage..._굿노트_필기워크북.pdf</code> 해당 쪽번호와 1:1로 대응합니다.</p>

  <table>
    <thead>
      <tr>
        <th style="width:6%;">순번</th>
        <th style="width:11%;">원번</th>
        <th style="width:12%;">폴더</th>
        <th style="width:41%;">한국어 핵심 부제 · 원제</th>
        <th style="width:18%;">영역</th>
        <th style="width:6%;">원문</th>
        <th style="width:6%;">워크북</th>
      </tr>
    </thead>
    <tbody>
      {''.join(appendix_rows_html)}
    </tbody>
  </table>

</body>
</html>
"""


def validate_catalog_and_disk(
    catalog_payload: dict,
    ipad_directory: Path | None,
    verify_hash: bool,
) -> list[str]:
    """Validate full paper catalog integrity and optional on-disk iPad PDF checksums."""
    findings: list[str] = []
    papers = catalog_payload.get("papers", [])
    expected_total = catalog_payload.get("unique_papers_total")
    if len(papers) != expected_total:
        findings.append(f"Expected {expected_total} papers in catalog, found {len(papers)}")

    seen_seq_codes: set[str] = set()
    seen_files: set[str] = set()
    stage_counts: dict[str, int] = {}
    for index_position, paper_entry in enumerate(papers, start=1):
        seq_code = paper_entry["seq_code"]
        expected_seq = f"{index_position:03d}"
        if seq_code != expected_seq:
            findings.append(f"Non-sequential seq_code at index {index_position}: {seq_code}")
        if seq_code in seen_seq_codes:
            findings.append(f"Duplicate seq_code: {seq_code}")
        seen_seq_codes.add(seq_code)
        relative_file = paper_entry["file"]
        if relative_file in seen_files:
            findings.append(f"Duplicate file path: {relative_file}")
        seen_files.add(relative_file)
        stage_counts[paper_entry["stage_folder"]] = stage_counts.get(paper_entry["stage_folder"], 0) + 1
        if re.search(r"0[0-7]_|Downloads|gardenning|…", paper_entry["domain"]):
            findings.append(f"Dirty domain label in {seq_code}: {paper_entry['domain']}")
        if not paper_entry["betting_question"] or not paper_entry["value_point"] or not paper_entry["cornell_keywords"]:
            findings.append(f"Missing workbook prompt fields in {seq_code}")
        if ipad_directory is not None:
            pdf_file = ipad_directory / relative_file
            if not pdf_file.is_file():
                findings.append(f"Missing on-disk PDF: {pdf_file}")
            elif verify_hash:
                actual_hash = compute_sha256_prefix(pdf_file)
                if actual_hash != paper_entry["sha256_12"]:
                    findings.append(f"SHA-256 mismatch for {seq_code}: expected {paper_entry['sha256_12']}, got {actual_hash}")

    for stage_definition in catalog_payload.get("stages", []):
        actual_count = stage_counts.get(stage_definition["folder"], 0)
        if actual_count != stage_definition["count"]:
            findings.append(
                f"Stage count mismatch for {stage_definition['folder']}: expected {stage_definition['count']}, got {actual_count}"
            )
    return findings


def normalize_goodnotes_templates_in_reference_dir(reference_directory: Path) -> dict[str, int]:
    """Copy all 3 reproducible GoodNotes templates as 09..11 and return their page counts."""
    single_src = REPOSITORY_ROOT / "journal" / "templates" / "goodnotes-single-note-a4.pdf"
    clash_src = REPOSITORY_ROOT / "journal" / "templates" / "goodnotes-clash-pair-a4-landscape.pdf"
    tracker_src = REPOSITORY_ROOT / "journal" / "templates" / "goodnotes-reading-tracker-a4.pdf"
    for obsolete_name in (
        "08_goodnotes-단편필기_5블록코넬_세로A4.pdf",
        "09_goodnotes-대립쌍비교_가로A4.pdf",
        "10_goodnotes-누적읽기트래커_세로A4.pdf",
    ):
        obsolete_path = reference_directory / obsolete_name
        if obsolete_path.is_file():
            obsolete_path.unlink()

    copied_pages: dict[str, int] = {}
    for source_path, target_name in (
        (single_src, "09_goodnotes-단편필기_5블록코넬_세로A4.pdf"),
        (clash_src, "10_goodnotes-대립쌍비교_가로A4.pdf"),
        (tracker_src, "11_goodnotes-누적읽기트래커_세로A4.pdf"),
    ):
        destination_path = reference_directory / target_name
        shutil.copy2(source_path, destination_path)
        copied_pages[target_name] = inspect_pdf_page_count(destination_path)
    return copied_pages


def build_ipad_edition(catalog_payload: dict, ipad_directory: Path) -> dict:
    """Regenerate all reference PDFs, 7 Stage workbooks, master roadmap, and manifest.json."""
    chrome_binary = find_chrome_binary()
    reference_directory = ipad_directory / "00_전체지도_및_심화사전"
    reference_directory.mkdir(parents=True, exist_ok=True)
    template_page_summary = normalize_goodnotes_templates_in_reference_dir(reference_directory)

    reference_page_summary: dict[str, int] = {}
    for relative_markdown_path, output_pdf_name, banner_title in REFERENCE_PDF_SPECS:
        markdown_path = REPOSITORY_ROOT / relative_markdown_path
        fragment_html = convert_markdown_to_html_fragment(markdown_path)
        full_html = build_reference_document_html(banner_title, fragment_html)
        output_pdf_path = reference_directory / output_pdf_name
        page_count = render_html_to_pdf(chrome_binary, full_html, output_pdf_path)
        reference_page_summary[output_pdf_name] = page_count

    if DEFAULT_EXTERNAL_LEDGER_PATH.is_file():
        for old_ext_pdf in reference_directory.glob("07_외부인용_유료표준DOI_*건_클릭원장.pdf"):
            old_ext_pdf.unlink()
        external_ledger = json.loads(DEFAULT_EXTERNAL_LEDGER_PATH.read_text(encoding="utf-8"))
        external_total = (
            len(external_ledger["academic_dois"])
            + len(external_ledger["standard_dois"])
            + len(external_ledger["venue_urls"])
        )
        external_pdf_name = f"07_외부인용_유료표준DOI_{external_total}건_클릭원장.pdf"
        external_pdf_path = reference_directory / external_pdf_name
        external_pages = render_html_to_pdf(
            chrome_binary,
            build_external_doi_ledger_html(external_ledger),
            external_pdf_path,
        )
        reference_page_summary[external_pdf_name] = external_pages

    reference_page_summary.update(template_page_summary)
    reference_page_summary = dict(sorted(reference_page_summary.items()))

    stage_workbooks_manifest: dict[str, dict] = {}
    workbook_preface_counts: dict[str, int] = {}
    for stage_definition in catalog_payload["stages"]:
        folder_name = stage_definition["folder"]
        stage_papers = [
            paper_entry for paper_entry in catalog_payload["papers"] if paper_entry["stage_folder"] == folder_name
        ]
        workbook_html, preface_pages = build_stage_workbook_html(stage_definition, stage_papers)
        workbook_pdf_path = ipad_directory / stage_definition["workbook_file"]
        total_pages = render_html_to_pdf(chrome_binary, workbook_html, workbook_pdf_path)
        expected_pages = preface_pages + len(stage_papers)
        if total_pages != expected_pages:
            raise RuntimeError(
                f"워크북 쪽수 불일치 ({workbook_pdf_path.name}): 예상 {expected_pages}쪽, 실제 {total_pages}쪽"
            )
        workbook_preface_counts[folder_name] = preface_pages
        stage_workbooks_manifest[folder_name] = {
            "file": stage_definition["workbook_file"],
            "preface_pages": preface_pages,
            "paper_note_pages": len(stage_papers),
            "total_pages": total_pages,
        }

    total_papers = len(catalog_payload["papers"])
    master_roadmap_path = ipad_directory / f"00_통합_학습로드맵_{total_papers}편_완독가이드.pdf"
    roadmap_html = build_master_roadmap_html(catalog_payload, workbook_preface_counts)
    roadmap_pages = render_html_to_pdf(chrome_binary, roadmap_html, master_roadmap_path)

    total_pdfs_on_disk = sum(1 for _ in ipad_directory.rglob("*.pdf"))
    updated_manifest = {
        "schema": "papers-i-must-read-ipad-zero-dup-v4",
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S KST"),
        "source_catalog": "papers-i-must-read/catalog/ipad-full-catalog.json",
        "unique_papers_total": total_papers,
        "open_access_full_pdfs": catalog_payload["open_access_full_pdfs"],
        "official_doi_cards": catalog_payload["official_doi_cards"],
        "merged_source_duplicates": catalog_payload["merged_source_duplicates"],
        "duplicate_copies_count": 0,
        "total_pdfs_on_disk": total_pdfs_on_disk,
        "master_guide": master_roadmap_path.name,
        "master_guide_pages": roadmap_pages,
        "reference_pdfs": reference_page_summary,
        "stage_workbooks": stage_workbooks_manifest,
        "external_doi_ledger_counts": catalog_payload["external_doi_ledger_counts"],
        "papers": [
            {
                "seq": paper_entry["seq"],
                "seq_code": paper_entry["seq_code"],
                "orig_id": paper_entry["orig_id"],
                "orig_display_id": paper_entry["orig_display_id"],
                "stage_folder": paper_entry["stage_folder"],
                "title": paper_entry["title"],
                "korean_subtitle": paper_entry["korean_subtitle"],
                "domain": paper_entry["domain"],
                "pages": paper_entry["pages"],
                "difficulty": paper_entry["difficulty"],
                "file": paper_entry["file"],
                "sha256_12": paper_entry["sha256_12"],
            }
            for paper_entry in catalog_payload["papers"]
        ],
    }
    manifest_path = ipad_directory / "manifest.json"
    manifest_path.write_text(json.dumps(updated_manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {
        "unique_papers_total": total_papers,
        "roadmap_pages": roadmap_pages,
        "reference_pdfs": reference_page_summary,
        "stage_workbooks": stage_workbooks_manifest,
        "total_pdfs_on_disk": total_pdfs_on_disk,
    }


def parse_arguments(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments for checking or building the complete iPad edition."""
    parser = argparse.ArgumentParser(description="Build or validate the complete iPad GoodNotes edition.")
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG_PATH, help="Path to ipad-full-catalog.json")
    parser.add_argument("--ipad-dir", type=Path, default=DEFAULT_IPAD_DIRECTORY, help="Local iPad PDF output directory")
    parser.add_argument("--check", action="store_true", help="Validate catalog integrity (and on-disk PDF paths if directory exists)")
    parser.add_argument("--verify-hash", action="store_true", help="Also verify SHA-256 of every PDF on disk during --check")
    parser.add_argument("--build", action="store_true", help="Regenerate roadmap, reference PDFs, 7 workbooks, and manifest.json")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Run validation and/or deterministic build of the complete iPad edition."""
    parsed_args = parse_arguments(argv)
    catalog_payload = json.loads(parsed_args.catalog.read_text(encoding="utf-8"))
    if parsed_args.check or not parsed_args.build:
        disk_target = parsed_args.ipad_dir if parsed_args.ipad_dir.is_dir() else None
        findings = validate_catalog_and_disk(catalog_payload, disk_target, verify_hash=parsed_args.verify_hash)
        if findings:
            for finding_message in findings:
                print(f"FAIL: {finding_message}", file=sys.stderr)
            return 1
        print(
            f"CHECK_OK: papers={len(catalog_payload['papers'])} "
            f"stages={len(catalog_payload['stages'])} "
            f"disk_checked={disk_target is not None} hash_checked={parsed_args.verify_hash}"
        )
    if parsed_args.build:
        summary = build_ipad_edition(catalog_payload, parsed_args.ipad_dir)
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
