#!/usr/bin/env python3
# ---
# title: build_goodnotes_templates
# description: 직관 반증 훈련 5블록·코넬 논문 읽기 노트, 대립쌍 비교, 누적 읽기 트래커 GoodNotes 벡터 PDF 템플릿 3종 결정론적 생성기
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-21'
# updated_date: '2027-01-02'
# ---
# [왜] 72편·254편 문헌 아카이브를 GoodNotes(애플 펜슬 손글씨)로 읽고 직관 베팅·반전 감상·
#   핵심 원리·코넬 키워드 3개·대립쌍 비교·누적 로그를 기록할 자작 벡터 PDF 템플릿 3종이 필요하다.
# [동작] Python 3.9 표준 라이브러리로 A4 세로 단편 반전 노트(하단 코넬 3키워드 포함), A4 가로 대립쌍
#   비교 시트, A4 세로 대립쌍 9선 누적 읽기 트래커 SVG를 생성하고 rsvg-convert로 렌더링한다.
# [확인] 생성된 PDF의 %PDF- 헤더 검증, PNG 미리보기 시각 검수, source-header lint --strict로 확인한다.
# [한계] 로컬 환경에 rsvg-convert 및 Apple SD Gothic Neo(또는 산세리프 한글 글꼴)가 설치되어 있어야 한다.

"""Generate GoodNotes-ready A4 portrait and landscape vector PDF reading templates."""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

FONT_SANS = "Apple SD Gothic Neo, AppleGothic, sans-serif"
PAPER_BG = "#FAF8F4"
CARD_WHITE = "#FFFFFF"
CREAM_BG = "#F5F0E6"
SLATE_BG = "#F1F5F7"
BORDER = "#D6CEC0"
BORDER_DARK = "#B8AE9E"
INK_PRIMARY = "#1C252C"
INK_SECONDARY = "#52606D"
INK_MUTED = "#7B8794"
ACCENT_TEAL = "#264653"
ACCENT_TERRA = "#9C4A22"
DOT_COLOR = "#D2C9BA"

MM5_PT = 14.173  # 5mm in PostScript points (72 / 25.4 * 5)


def _dot_pattern_def(pattern_id: str, dot_color: str = DOT_COLOR) -> str:
    return (
        f'<pattern id="{pattern_id}" width="{MM5_PT:.3f}" height="{MM5_PT:.3f}" '
        f'patternUnits="userSpaceOnUse">'
        f'<circle cx="{MM5_PT / 2:.3f}" cy="{MM5_PT / 2:.3f}" r="0.78" fill="{dot_color}"/>'
        f"</pattern>"
    )


def _checkbox(x: float, y: float, label: str, font_size: float = 8.0) -> str:
    box_y = y - 6.8
    return (
        f'<rect x="{x:.1f}" y="{box_y:.1f}" width="8.0" height="8.0" rx="1.4" '
        f'fill="{CARD_WHITE}" stroke="{INK_SECONDARY}" stroke-width="0.85"/>'
        f'<text x="{x + 11.5:.1f}" y="{y:.1f}" font-family="{FONT_SANS}" '
        f'font-size="{font_size:.1f}" fill="{INK_PRIMARY}">{escape(label)}</text>'
    )


def _section_card(
    *,
    x: float,
    y: float,
    w: float,
    h: float,
    tag: str,
    title: str,
    hint: str = "",
    fill: str = CARD_WHITE,
    accent: str = ACCENT_TEAL,
    dot_pattern: str = "dotgrid",
    header_h: float = 21.0,
) -> str:
    parts = [
        (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" '
        f'fill="{fill}" stroke="{BORDER}" stroke-width="1.0"/>'),
        (f'<rect x="{x + 0.5:.1f}" y="{y + 0.5:.1f}" width="{w - 1.0:.1f}" '
        f'height="{header_h:.1f}" rx="5.5" fill="{fill}"/>'),
        (f'<line x1="{x + 1:.1f}" y1="{y + header_h:.1f}" x2="{x + w - 1:.1f}" '
        f'y2="{y + header_h:.1f}" stroke="{BORDER}" stroke-width="0.75"/>'),
        (f'<rect x="{x + 8:.1f}" y="{y + 4.5:.1f}" width="{max(22, len(tag) * 6.2 + 8):.1f}" '
        f'height="12.5" rx="3" fill="{accent}"/>'),
        (f'<text x="{x + 8 + max(22, len(tag) * 6.2 + 8) / 2:.1f}" y="{y + 13.5:.1f}" '
        f'text-anchor="middle" font-family="{FONT_SANS}" font-size="7.5" font-weight="700" '
        f'fill="#FFFFFF">{escape(tag)}</text>'),
        (f'<text x="{x + 14 + max(22, len(tag) * 6.2 + 8):.1f}" y="{y + 14.0:.1f}" '
        f'font-family="{FONT_SANS}" font-size="9.5" font-weight="700" '
        f'fill="{INK_PRIMARY}">{escape(title)}</text>'),
    ]
    if hint:
        parts.append(
            f'<text x="{x + w - 9:.1f}" y="{y + 13.8:.1f}" text-anchor="end" '
            f'font-family="{FONT_SANS}" font-size="7.3" fill="{INK_MUTED}">'
            f"{escape(hint)}</text>"
        )
    grid_x = x + 6.0
    grid_y = y + header_h + 3.0
    grid_w = w - 12.0
    grid_h = h - header_h - 8.0
    if grid_h > 10:
        parts.append(
            f'<rect x="{grid_x:.1f}" y="{grid_y:.1f}" width="{grid_w:.1f}" '
            f'height="{grid_h:.1f}" fill="url(#{dot_pattern})"/>'
        )
    return "\n  ".join(parts)


def build_single_portrait_svg() -> str:
    """Build A4 portrait (595 x 842 pt) 5-block reflection sheet SVG."""
    w, h = 595, 842
    elements: list[str] = [
        f'<rect width="{w}" height="{h}" fill="{PAPER_BG}"/>',
        # Header band
        f'<rect x="28" y="24" width="4.5" height="30" rx="2" fill="{ACCENT_TEAL}"/>',
        (f'<text x="40" y="38" font-family="{FONT_SANS}" font-size="15.5" font-weight="700" '
        f'fill="{INK_PRIMARY}">직관 반증 훈련 — 논문 읽기 반전 노트</text>'),
        (f'<text x="40" y="52" font-family="{FONT_SANS}" font-size="8.2" '
        f'fill="{INK_SECONDARY}">요약 대신 읽기 전 직관 · 감상과 반전 · 핵심 원리 1개 · 코넬 키워드 3개 자력 인출을 남긴다</text>'),
        (f'<rect x="434" y="25" width="133" height="17" rx="8.5" fill="{CREAM_BG}" '
        f'stroke="{BORDER_DARK}" stroke-width="0.75"/>'),
        (f'<text x="500.5" y="36.2" text-anchor="middle" font-family="{FONT_SANS}" '
        f'font-size="7.0" font-weight="700" fill="{ACCENT_TEAL}">5-BLOCK + CORNELL · A4</text>'),
        # Metadata bar
        (f'<rect x="28" y="62" width="539" height="31" rx="5" fill="{CARD_WHITE}" '
        f'stroke="{BORDER}" stroke-width="0.9"/>'),
        f'<line x1="120" y1="62" x2="120" y2="93" stroke="{BORDER}" stroke-width="0.75"/>',
        f'<line x1="224" y1="62" x2="224" y2="93" stroke="{BORDER}" stroke-width="0.75"/>',
        f'<line x1="406" y1="62" x2="406" y2="93" stroke="{BORDER}" stroke-width="0.75"/>',
        (f'<text x="35" y="72.5" font-family="{FONT_SANS}" font-size="6.8" font-weight="700" '
        f'fill="{INK_MUTED}">날짜</text>'),
        (f'<text x="127" y="72.5" font-family="{FONT_SANS}" font-size="6.8" font-weight="700" '
        f'fill="{INK_MUTED}">문헌 ID</text>'),
        (f'<text x="127" y="86.5" font-family="{FONT_SANS}" font-size="8.2" '
        f'fill="{INK_MUTED}">EC-</text>'),
        (f'<text x="231" y="72.5" font-family="{FONT_SANS}" font-size="6.8" font-weight="700" '
        f'fill="{INK_MUTED}">읽기 깊이</text>'),
        _checkbox(231, 86.2, "훑기", 7.6),
        _checkbox(267, 86.2, "대립쌍", 7.6),
        _checkbox(313, 86.2, "정독", 7.6),
        _checkbox(352, 86.2, "실험", 7.6),
        (f'<text x="413" y="72.5" font-family="{FONT_SANS}" font-size="6.8" font-weight="700" '
        f'fill="{INK_MUTED}">관련 가설 · 축</text>'),
        _checkbox(413, 86.2, "H1", 7.3),
        _checkbox(440, 86.2, "H2", 7.3),
        _checkbox(467, 86.2, "H3", 7.3),
        _checkbox(494, 86.2, "H4", 7.3),
        _checkbox(521, 86.2, "탐구", 7.3),
        # Title / one-line question strip
        (f'<rect x="28" y="100" width="539" height="28" rx="5" fill="{CARD_WHITE}" '
        f'stroke="{BORDER}" stroke-width="0.9"/>'),
        (f'<text x="36" y="117.5" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" '
        f'fill="{ACCENT_TEAL}">한 줄 질문 / 제목</text>'),
        (f'<line x1="114" y1="120.5" x2="558" y2="120.5" stroke="{BORDER_DARK}" '
        f'stroke-width="0.7" stroke-dasharray="2.5,2.5"/>'),
        # Block 1: Before
        _section_card(
            x=28,
            y=136,
            w=539,
            h=76,
            tag="01",
            title="읽기 전 내 직관 (Before · 3분 베팅)",
            hint="결과 보기 전 내가 맞을 거라 예상한 것과 이유 1~2문장",
            fill=CREAM_BG,
            accent=ACCENT_TEAL,
        ),
        # Block 2: Reflection & Surprise (largest area)
        _section_card(
            x=28,
            y=220,
            w=539,
            h=204,
            tag="02",
            title="감상과 걸린 지점 (Reflection & Surprise)",
            hint="요약 금지 · 1인칭 감상, 의외였던 지점, 불편·납득한 논지, 떠오른 개발 경험",
            fill=CARD_WHITE,
            accent=ACCENT_TERRA,
        ),
        # Block 3: Core Mechanism
        _section_card(
            x=28,
            y=432,
            w=539,
            h=142,
            tag="03",
            title="내 언어로 다시 쓴 핵심 원리 1개 (Core Mechanism)",
            hint="사고 모델을 바꾼 원리 딱 1개 · 도식 · 곡선 · 근거 수치 1줄",
            fill=CARD_WHITE,
            accent=ACCENT_TEAL,
        ),
        # Block 4: Connections (2 columns)
        _section_card(
            x=28,
            y=582,
            w=264,
            h=82,
            tag="04-A",
            title="내 저장소 · 코드 연결",
            hint="coralstay 파일·사건",
            fill=CARD_WHITE,
            accent=ACCENT_TEAL,
        ),
        _section_card(
            x=303,
            y=582,
            w=264,
            h=82,
            tag="04-B",
            title="충돌 · 합류하는 다른 문헌",
            hint="EC-xx 대비·통합",
            fill=CARD_WHITE,
            accent=ACCENT_TEAL,
        ),
        # Block 5: Next Hook
        _section_card(
            x=28,
            y=672,
            w=539,
            h=66,
            tag="05",
            title="남은 의문 · 30분 미니 프로브 (Next Hook)",
            hint='"조건 X에서도 성립할까?" · 직접 돌려볼 작은 반증 실험 1개',
            fill=SLATE_BG,
            accent=ACCENT_TERRA,
        ),
        # Cornell Recall Keywords Strip (3 self-explanation cue slots)
        (f'<rect x="28" y="746" width="539" height="52" rx="6" fill="{CREAM_BG}" '
        f'stroke="{BORDER}" stroke-width="1.0"/>'),
        (f'<text x="38" y="760" font-family="{FONT_SANS}" font-size="8.0" font-weight="700" '
        f'fill="{ACCENT_TEAL}">하단 코넬 키워드 3개 (Cornell Recall Cues — 가린 채 자력 설명 확인)</text>'),
        (f'<rect x="38" y="766" width="168" height="24" rx="4" fill="{CARD_WHITE}" '
        f'stroke="{BORDER_DARK}" stroke-width="0.8"/>'),
        (f'<text x="45" y="781" font-family="{FONT_SANS}" font-size="7.5" fill="{INK_MUTED}">1.</text>'),
        (f'<rect x="214" y="766" width="168" height="24" rx="4" fill="{CARD_WHITE}" '
        f'stroke="{BORDER_DARK}" stroke-width="0.8"/>'),
        (f'<text x="221" y="781" font-family="{FONT_SANS}" font-size="7.5" fill="{INK_MUTED}">2.</text>'),
        (f'<rect x="390" y="766" width="168" height="24" rx="4" fill="{CARD_WHITE}" '
        f'stroke="{BORDER_DARK}" stroke-width="0.8"/>'),
        (f'<text x="397" y="781" font-family="{FONT_SANS}" font-size="7.5" fill="{INK_MUTED}">3.</text>'),
        # Footer check strip
        f'<line x1="28" y1="807" x2="567" y2="807" stroke="{BORDER}" stroke-width="0.75"/>',
        (f'<text x="28" y="821" font-family="{FONT_SANS}" font-size="7.4" font-weight="700" '
        f'fill="{INK_SECONDARY}">인지 갱신:</text>'),
        _checkbox(73, 821, "예측 수정", 7.3),
        _checkbox(126, 821, "두 원리 합류", 7.3),
        _checkbox(190, 821, "30분 실험 의욕", 7.3),
        _checkbox(266, 821, "2연속 무감흥(주제 전환)", 7.3),
        (f'<text x="567" y="821" text-anchor="end" font-family="{FONT_SANS}" font-size="7.0" '
        f'fill="{INK_MUTED}">coralstay/papers-i-must-read · AGPL-3.0</text>'),
    ]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" '
        f'viewBox="0 0 {w} {h}">\n'
        f"  <defs>{_dot_pattern_def('dotgrid')}</defs>\n  "
        + "\n  ".join(elements)
        + "\n</svg>\n"
    )


def build_clash_pair_landscape_svg() -> str:
    """Build A4 landscape (842 x 595 pt) side-by-side Clash Pair comparison SVG."""
    w, h = 842, 595
    elements: list[str] = [
        f'<rect width="{w}" height="{h}" fill="{PAPER_BG}"/>',
        # Header band
        f'<rect x="28" y="20" width="4.5" height="30" rx="2" fill="{ACCENT_TEAL}"/>',
        (f'<text x="40" y="34" font-family="{FONT_SANS}" font-size="15.0" font-weight="700" '
        f'fill="{INK_PRIMARY}">직관 반증 훈련 — 대립쌍(Clash Pair) 비교 · 감상 시트</text>'),
        (f'<text x="40" y="48" font-family="{FONT_SANS}" font-size="8.0" '
        f'fill="{INK_SECONDARY}">상충하는 2편을 나란히 놓고 직관 베팅 · 반전 · 교차 원리 · 30분 반증 실험을 기록한다</text>'),
        # Metadata strip on top-right
        (f'<rect x="442" y="20" width="372" height="32" rx="5" fill="{CARD_WHITE}" '
        f'stroke="{BORDER}" stroke-width="0.9"/>'),
        f'<line x1="526" y1="20" x2="526" y2="52" stroke="{BORDER}" stroke-width="0.75"/>',
        f'<line x1="658" y1="20" x2="658" y2="52" stroke="{BORDER}" stroke-width="0.75"/>',
        (f'<text x="449" y="30.5" font-family="{FONT_SANS}" font-size="6.7" font-weight="700" '
        f'fill="{INK_MUTED}">날짜</text>'),
        (f'<text x="533" y="30.5" font-family="{FONT_SANS}" font-size="6.7" font-weight="700" '
        f'fill="{INK_MUTED}">대립쌍 주제 / 번호</text>'),
        (f'<text x="665" y="30.5" font-family="{FONT_SANS}" font-size="6.7" font-weight="700" '
        f'fill="{INK_MUTED}">관련 가설 · 축</text>'),
        _checkbox(665, 45.2, "H1", 7.2),
        _checkbox(692, 45.2, "H2", 7.2),
        _checkbox(719, 45.2, "H3", 7.2),
        _checkbox(746, 45.2, "H4", 7.2),
        _checkbox(773, 45.2, "탐구", 7.2),
        # Band 1: Before (full width)
        _section_card(
            x=28,
            y=60,
            w=786,
            h=62,
            tag="01",
            title="읽기 전 내 직관 (Before · 3분 베팅)",
            hint="두 논문을 열기 전, 어느 쪽 주장이 더 맞을 것이라 예상했는가와 그 이유",
            fill=CREAM_BG,
            accent=ACCENT_TEAL,
        ),
        # Middle Band: Paper A vs Paper B
        _section_card(
            x=28,
            y=130,
            w=381,
            h=224,
            tag="02-A",
            title="논문 A  (EC-____)",
            hint="핵심 주장 · 근거 수치 · 성립 조건",
            fill=CARD_WHITE,
            accent=ACCENT_TEAL,
        ),
        _section_card(
            x=433,
            y=130,
            w=381,
            h=224,
            tag="02-B",
            title="논문 B  (EC-____)",
            hint="반론 · 상충 힘 · 근거 수치",
            fill=CARD_WHITE,
            accent=ACCENT_TEAL,
        ),
        # Center VS badge in the gutter
        (f'<circle cx="421" cy="242" r="13.5" fill="{ACCENT_TERRA}" '
        f'stroke="{PAPER_BG}" stroke-width="2.5"/>'),
        (f'<text x="421" y="245.5" text-anchor="middle" font-family="{FONT_SANS}" '
        f'font-size="8.5" font-weight="700" fill="#FFFFFF">VS</text>'),
        # Bottom Band: Reflection & Synthesis (left) + Connections / Next Hook (right stacked)
        _section_card(
            x=28,
            y=362,
            w=484,
            h=190,
            tag="03",
            title="감상 · 직관 반전 · 교차 원리 (Reflection & Synthesis)",
            hint="1인칭 감상 · 트레이드오프 스케치 · 통합 원리",
            fill=CARD_WHITE,
            accent=ACCENT_TERRA,
        ),
        _section_card(
            x=522,
            y=362,
            w=292,
            h=90,
            tag="04",
            title="내 저장소 연결 (coralstay)",
            hint="실제 파일 · 과거 사건 1건",
            fill=CARD_WHITE,
            accent=ACCENT_TEAL,
        ),
        _section_card(
            x=522,
            y=460,
            w=292,
            h=92,
            tag="05",
            title="남은 의문 · 30분 미니 프로브",
            hint="직접 돌려볼 반증 질문 1개",
            fill=SLATE_BG,
            accent=ACCENT_TERRA,
        ),
        # Footer check strip
        f'<line x1="28" y1="561" x2="814" y2="561" stroke="{BORDER}" stroke-width="0.75"/>',
        (f'<text x="28" y="576" font-family="{FONT_SANS}" font-size="7.4" font-weight="700" '
        f'fill="{INK_SECONDARY}">인지 갱신:</text>'),
        _checkbox(73, 576, "예측 수정", 7.4),
        _checkbox(127, 576, "두 원리 합류", 7.4),
        _checkbox(192, 576, "30분 실험 의욕", 7.4),
        _checkbox(268, 576, "2연속 무감흥(주제 전환)", 7.4),
        f'<line x1="366" y1="567" x2="366" y2="579" stroke="{BORDER_DARK}" stroke-width="0.8"/>',
        (f'<text x="376" y="576" font-family="{FONT_SANS}" font-size="7.4" font-weight="700" '
        f'fill="{INK_SECONDARY}">깊이:</text>'),
        _checkbox(404, 576, "훑기", 7.4),
        _checkbox(440, 576, "대립쌍", 7.4),
        _checkbox(485, 576, "정독", 7.4),
        _checkbox(522, 576, "프로브 완료", 7.4),
        (f'<text x="814" y="576" text-anchor="end" font-family="{FONT_SANS}" font-size="7.0" '
        f'fill="{INK_MUTED}">coralstay/papers-i-must-read · A4 LANDSCAPE · AGPL-3.0</text>'),
    ]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" '
        f'viewBox="0 0 {w} {h}">\n'
        f"  <defs>{_dot_pattern_def('dotgrid')}</defs>\n  "
        + "\n  ".join(elements)
        + "\n</svg>\n"
    )


def build_reading_tracker_portrait_svg() -> str:
    """Build A4 portrait (595 x 842 pt) cumulative reading tracker SVG for 9 clash pairs and session logs."""
    w, h = 595, 842
    clash_labels = [
        ("쌍 1 (H1)", "산문 지침(EC-15) 대 구조 그래프(EC-23)"),
        ("쌍 2 (H2)", "문맥 초기화(EC-38) 대 프리픽스 캐시(EC-40)"),
        ("쌍 3 (H3)", "추론 형식 위축(EC-34) 대 도구 압축(EC-36)"),
        ("쌍 4 (H4)", "40년 고전(EC-47·48) 대 2025 실증(EC-43·18)"),
        ("쌍 5 (탐구)", "충돌 전용(EC-13) 대 불변 원장(EC-61)"),
        ("쌍 6 (H1)", "자율 자기수정(EC-17) 대 결정론 검증기(EC-14)"),
        ("쌍 7 (H3)", "추론-행동 루프(ARX-06) 대 인터페이스 설계(EC-32)"),
        ("쌍 8 (H1)", "다중 에이전트 협업(EC-01) 대 조정 비용(EC-02)"),
        ("쌍 9 (ML)", "교과서 학습(EX-15) 대 재귀 모델 붕괴(CL-14)"),
    ]
    elements: list[str] = [
        f'<rect width="{w}" height="{h}" fill="{PAPER_BG}"/>',
        f'<rect x="28" y="24" width="4.5" height="30" rx="2" fill="{ACCENT_TEAL}"/>',
        (f'<text x="40" y="38" font-family="{FONT_SANS}" font-size="15.0" font-weight="700" '
        f'fill="{INK_PRIMARY}">직관 반증 훈련 — 대립쌍 9선 · 누적 읽기 트래커</text>'),
        (f'<text x="40" y="52" font-family="{FONT_SANS}" font-size="8.0" '
        f'fill="{INK_SECONDARY}">2회 연속 인지 갱신(예측 수정 · 두 원리 합류 · 30분 실험 의욕)이 없으면 즉시 다른 주제로 전환한다</text>'),
        (f'<rect x="28" y="64" width="539" height="196" rx="6" fill="{CARD_WHITE}" '
        f'stroke="{BORDER}" stroke-width="1.0"/>'),
        (f'<rect x="28.5" y="64.5" width="538" height="21" rx="5.5" fill="{CREAM_BG}"/>'),
        f'<line x1="29" y1="85.5" x2="566" y2="85.5" stroke="{BORDER}" stroke-width="0.75"/>',
        (f'<text x="38" y="78.5" font-family="{FONT_SANS}" font-size="9.0" font-weight="700" '
        f'fill="{ACCENT_TEAL}">확장 대립쌍 9선 진행 체크리스트 (호기심 탐구 70% · 연구 선별 30%)</text>'),
    ]
    for idx, (pair_code, desc) in enumerate(clash_labels):
        row_y = 102 + idx * 18.2
        elements.append(_checkbox(38, row_y, f"{pair_code}  {desc}", 7.8))
        elements.append(
            f'<text x="470" y="{row_y:.1f}" font-family="{FONT_SANS}" font-size="7.2" fill="{INK_MUTED}">날짜: ________</text>'
        )
        if idx < len(clash_labels) - 1:
            elements.append(
                f'<line x1="36" y1="{row_y + 4.8:.1f}" x2="559" y2="{row_y + 4.8:.1f}" stroke="{BORDER}" stroke-width="0.45"/>'
            )

    # Cumulative reading log table
    table_top = 272
    row_height = 24.5
    num_rows = 20
    table_height = 24 + row_height * num_rows
    elements.extend([
        (f'<rect x="28" y="{table_top}" width="539" height="{table_height:.1f}" rx="6" fill="{CARD_WHITE}" '
        f'stroke="{BORDER}" stroke-width="1.0"/>'),
        (f'<rect x="28.5" y="{table_top + 0.5}" width="538" height="23.5" rx="5.5" fill="{ACCENT_TEAL}"/>'),
        (f'<text x="58" y="{table_top + 15.5}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" fill="#FFFFFF">날짜</text>'),
        (f'<text x="122" y="{table_top + 15.5}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" fill="#FFFFFF">순번 · 문헌</text>'),
        (f'<text x="190" y="{table_top + 15.5}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" fill="#FFFFFF">깊이</text>'),
        (f'<text x="366" y="{table_top + 15.5}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" fill="#FFFFFF">한 줄 반전 · 수정된 직관</text>'),
        (f'<text x="530" y="{table_top + 15.5}" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.8" font-weight="700" fill="#FFFFFF">인지 갱신</text>'),
    ])
    for col_x in (88, 158, 222, 492):
        elements.append(
            f'<line x1="{col_x}" y1="{table_top + 24}" x2="{col_x}" y2="{table_top + table_height:.1f}" stroke="{BORDER}" stroke-width="0.65"/>'
        )
    for row_index in range(1, num_rows):
        line_y = table_top + 24 + row_index * row_height
        elements.append(
            f'<line x1="29" y1="{line_y:.1f}" x2="566" y2="{line_y:.1f}" stroke="{BORDER}" stroke-width="0.55"/>'
        )
    elements.extend([
        f'<line x1="28" y1="807" x2="567" y2="807" stroke="{BORDER}" stroke-width="0.75"/>',
        (f'<text x="28" y="821" font-family="{FONT_SANS}" font-size="7.2" fill="{INK_SECONDARY}">'
        f'인지 갱신 기호: [P] 예측 수정 · [C] 두 원리 합류 · [E] 30분 실험 의욕 · [S] 주제 전환</text>'),
        (f'<text x="567" y="821" text-anchor="end" font-family="{FONT_SANS}" font-size="7.0" '
        f'fill="{INK_MUTED}">coralstay/papers-i-must-read · AGPL-3.0</text>'),
    ])
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" '
        f'viewBox="0 0 {w} {h}">\n  '
        + "\n  ".join(elements)
        + "\n</svg>\n"
    )


def render_svg_to_file(svg_text: str, output_path: Path, fmt: str, zoom: float = 1.0) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", suffix=".svg", encoding="utf-8", delete=False) as tf:
        tf.write(svg_text)
        svg_path = Path(tf.name)
    try:
        cmd = ["rsvg-convert", "-f", fmt, "-o", str(output_path)]
        if fmt == "png" and zoom != 1.0:
            cmd.extend(["-z", f"{zoom:.2f}"])
        cmd.append(str(svg_path))
        subprocess.run(cmd, check=True)
    finally:
        svg_path.unlink(missing_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate GoodNotes PDF reading note templates.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "journal" / "templates",
        help="Destination directory for GoodNotes PDF templates.",
    )
    parser.add_argument(
        "--preview-png-dir",
        type=Path,
        default=None,
        help="Optional directory to also emit high-DPI PNG previews for visual inspection.",
    )
    args = parser.parse_args(argv)

    specs = [
        ("goodnotes-single-note-a4", build_single_portrait_svg()),
        ("goodnotes-clash-pair-a4-landscape", build_clash_pair_landscape_svg()),
        ("goodnotes-reading-tracker-a4", build_reading_tracker_portrait_svg()),
    ]
    for stem, svg_text in specs:
        pdf_path = args.out_dir / f"{stem}.pdf"
        render_svg_to_file(svg_text, pdf_path, fmt="pdf")
        header = pdf_path.read_bytes()[:5]
        if header != b"%PDF-":
            raise RuntimeError(f"Generated file does not start with %PDF-: {pdf_path}")
        print(f"WROTE {pdf_path} ({pdf_path.stat().st_size} bytes)")
        if args.preview_png_dir is not None:
            png_path = args.preview_png_dir / f"{stem}.png"
            render_svg_to_file(svg_text, png_path, fmt="png", zoom=2.0)
            print(f"PREVIEW {png_path} ({png_path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
