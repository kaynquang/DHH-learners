"""The "sky" look of the lip lessons (/m/ /p/ /b/), from the user's second sky mockup (Bầu trời bản 2, 2026-10-31): a soft sky with a sun and clouds,
a strip of sea with far islands at the bottom, light see-through cards, a bigger word, a glow on the record button and on the progress bar.
It is only added to those pages; the other lessons keep the look of the first mockup. The background pictures are drawn here as SVG (nothing downloaded).
"""
from __future__ import annotations

import base64
import math


def _uri(svg: str) -> str:
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("ascii")


def _sky() -> str:
    sun_x, sun_y = 480, 6
    rays = "".join(
        f'<line x1="{sun_x + 66 * math.cos(math.radians(a)):.1f}" y1="{sun_y + 66 * math.sin(math.radians(a)):.1f}" '
        f'x2="{sun_x + 88 * math.cos(math.radians(a)):.1f}" y2="{sun_y + 88 * math.sin(math.radians(a)):.1f}" stroke="#FFD84A" stroke-width="5" stroke-linecap="round"/>'
        for a in (0, 30, 60, 90, 120, 150, 180))
    cloud = lambda x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="120" ry="38"/><ellipse cx="-40" cy="-30" rx="50" ry="42"/>'
                             '<ellipse cx="30" cy="-44" rx="62" ry="52"/><ellipse cx="80" cy="-14" rx="46" ry="34"/></g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1366 768" preserveAspectRatio="xMidYMin slice">'
            '<defs><radialGradient id="g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFEFA0" stop-opacity=".95"/><stop offset="1" stop-color="#FFEFA0" stop-opacity="0"/></radialGradient>'
            '<filter id="b" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7"/></filter></defs>'
            f'<circle cx="{sun_x}" cy="{sun_y}" r="230" fill="url(#g)"/>{rays}<circle cx="{sun_x}" cy="{sun_y}" r="48" fill="#FFD84A"/>'
            f'<g fill="#fff" opacity=".82" filter="url(#b)">{cloud(10, 440, 1.0)}{cloud(1370, 190, 1.15)}{cloud(1380, 760, 1.0)}</g></svg>')


def _sea() -> str:
    hill = lambda x, w, h: f'<ellipse cx="{x}" cy="84" rx="{w}" ry="{h}" fill="#CFE8BE"/>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1366 130" preserveAspectRatio="none">'
            f'{hill(190, 120, 22)}{hill(680, 80, 12)}{hill(1130, 130, 24)}'
            '<path d="M0 78 C 150 66 260 92 420 80 S 700 68 860 82 S 1160 94 1366 74 L1366 130 L0 130 Z" fill="#B9E0F2"/>'
            '<path d="M0 100 C 170 88 290 112 470 102 S 780 90 960 104 S 1210 112 1366 96 L1366 130 L0 130 Z" fill="#8FCDE8"/></svg>')


CARD = "background: rgba(255,255,255,.80); border: 1.5px solid rgba(255,255,255,.95); border-radius: 28px; box-shadow: 0 14px 34px rgba(70,120,200,.13);"

CSS = f"""
.stApp {{ background: linear-gradient(180deg, #D8EBFF 0%, #E7F1FE 55%, #F2F8FE 100%) !important; }}
.stApp::before {{ content: ""; position: fixed; inset: 0; z-index: 0; pointer-events: none; background: url({_uri(_sky())}) center top / 100% auto no-repeat; }}
.stApp::after {{ content: ""; position: fixed; left: 0; right: 0; bottom: 0; height: 15vh; min-height: 90px; z-index: 0; pointer-events: none;
  background: url({_uri(_sea())}) center bottom / 100% 100% no-repeat; }}
[data-testid="stAppViewContainer"], [data-testid="stMain"] {{ position: relative; z-index: 1; background: transparent !important; }}
.block-container {{ max-width: 1200px !important; padding-bottom: 200px !important; }}
[data-testid="stHorizontalBlock"] {{ gap: 22px; }}

.ln-pill {{ background: rgba(255,255,255,.88); border-color: rgba(255,255,255,.95); box-shadow: 0 8px 20px rgba(70,120,200,.13); }}
.ln-pills .ln-pill:nth-child(2) {{ background: #FFF1B8; border-color: #F2D676; }}
.ln-bar {{ background: rgba(255,255,255,.85); box-shadow: inset 0 1px 3px rgba(60,100,170,.18); }}
.ln-bar > div {{ background: linear-gradient(90deg, #FFD65A, #F5B400); box-shadow: 0 0 14px rgba(245,180,0,.6); }}
.ln-count {{ color: #5B6B8C; }}
.st-key-nav button {{ background: rgba(255,255,255,.88); border-color: rgba(255,255,255,.95); box-shadow: 0 8px 18px rgba(70,120,200,.13); }}
.st-key-nav button[kind="primary"] {{ box-shadow: 0 0 0 5px rgba(47,111,228,.2), 0 8px 18px rgba(47,111,228,.35); }}

.ln-wordcard {{ background: rgba(240,250,234,.84); border: 1.5px solid #CFE8BD; border-radius: 28px; box-shadow: 0 14px 34px rgba(80,140,70,.12);
  padding: 26px 30px; min-height: 354px; flex-wrap: nowrap; gap: 14px; }}
.ln-wordcard {{ container-type: inline-size; display: grid; grid-template-columns: 1fr 1fr; grid-template-areas: "w w" "a b"; justify-items: center; align-items: start;
  min-height: 0; padding: 22px 18px; gap: 16px 10px; }}
.ln-wordcard > .ln-center {{ grid-area: w; flex: none; max-width: 100%; }}
.ln-wordcard > .ln-fig:first-child {{ grid-area: a; }}
.ln-wordcard > .ln-fig:last-child {{ grid-area: b; }}
.ln-word {{ font-size: min(176px, 52cqw); letter-spacing: -4px; line-height: .9; }}
.ln-word[data-n="3"] {{ font-size: min(130px, 40cqw); letter-spacing: -3px; }}
.ln-word[data-n="4"], .ln-word[data-n="5"] {{ font-size: min(104px, 30cqw); letter-spacing: -2px; }}
.ln-word .hl {{ text-decoration-thickness: 9px; text-underline-offset: 14px; }}
.ln-circle {{ width: min(124px, 36cqw); height: min(124px, 36cqw); }}
.ln-circle img {{ width: 78%; height: 78%; }}
@media (max-width: 1100px) {{
  .st-key-toprow [data-testid="stHorizontalBlock"] {{ flex-wrap: wrap; }}
  .st-key-toprow [data-testid="stColumn"] {{ flex: 1 1 340px; min-width: 340px; }}
}}
.ln-circle.empty {{ border: 3px dashed #8F9BB5; background: rgba(255,255,255,.35) !important; }}
.ln-guest {{ margin: 0 auto 14px; max-width: 760px; padding: 10px 18px; border-radius: 999px; background: #FFF4C9; border: 2px solid #E8B93A; color: #1B2440; font-size: 16px; font-weight: 700; text-align: center; }}
.ln-guest a {{ color: #2F6FE4; }}
/* the three cards of the row end at the same line: the columns stretch and each column's first block (the recorder, the word card, the mouth guide) fills it */
.st-key-toprow > [data-testid="stLayoutWrapper"] > [data-testid="stHorizontalBlock"] {{ align-items: stretch; }}
.st-key-toprow [data-testid="stColumn"] > [data-testid="stVerticalBlock"] {{ height: 100%; }}
.st-key-toprow [data-testid="stColumn"] > [data-testid="stVerticalBlock"] > [data-testid="stLayoutWrapper"]:first-child {{ flex: 1 1 auto; display: flex; flex-direction: column; }}
.st-key-toprow [data-testid="stColumn"] > [data-testid="stVerticalBlock"] > [data-testid="stLayoutWrapper"]:first-child > * {{ flex: 1 1 auto; }}
.st-key-word_solo, .st-key-word_solo > [data-testid="stElementContainer"], .st-key-word_solo [data-testid="stHtml"] {{ display: flex; flex-direction: column; flex: 1 1 auto; }}
.st-key-word_solo .ln-wordcard {{ flex: 1 1 auto; align-content: center; }}
.st-key-toprow [data-testid="stElementContainer"][class*="st-key-mic_"], .st-key-toprow [class*="st-key-mic_"] > div {{ flex: 1 1 auto; display: flex; flex-direction: column; }}
.st-key-toprow [class*="st-key-mic_"] [data-testid="stBidiComponentIsolated"], .st-key-toprow [class*="st-key-mic_"] [data-testid="stBidiComponentIsolated"] > div, .st-key-toprow [class*="st-key-mic_"] [data-testid="stBidiComponentIsolated"] > div > div {{ height: 100%; }}
.st-key-liverow {{ margin: -4px 0 8px; }}
.st-key-liverow button {{ padding-left: 14px; padding-right: 14px; }}
.st-key-toprow [data-testid="stButtonGroup"] {{ flex-wrap: wrap; max-width: 100%; }}
.st-key-toprow [data-testid="stButtonGroup"] button {{ flex: 1 1 auto; padding-left: 8px; padding-right: 8px; }}
.ln-win {{ margin: 10px 0; padding: 14px 16px; border-radius: 18px; background: #FFF4C9; border: 2px solid #E8B93A; color: #1B2440; font-size: 18px; text-align: center; animation: ln-pop .5s ease-out; }}
@keyframes ln-pop {{ 0% {{ transform: scale(.85); opacity: 0; }} 70% {{ transform: scale(1.04); }} 100% {{ transform: scale(1); opacity: 1; }} }}
@media (prefers-reduced-motion: reduce) {{ .ln-win {{ animation: none; }} }}
.ln-sound {{ background: #E1ECFF; border-radius: 999px; padding: 7px 20px; margin-top: 14px; }}
.ln-cap {{ color: #4A5877 !important; }}
.ln-meaning {{ font-size: 24px; margin-top: 4px; }}

.st-key-mouth {{ {CARD} padding: 24px !important; min-height: 0; box-shadow: 0 14px 34px rgba(70,120,200,.13); border: 1.5px solid rgba(255,255,255,.95) !important; }}
.ln-checks li {{ background: rgba(255,255,255,.9); border-color: #D8E4F7; border-radius: 18px; }}

[data-baseweb="select"] > div {{ background: rgba(255,255,255,.92) !important; border-color: rgba(255,255,255,.95) !important; border-radius: 999px !important; }}
.st-key-lipbar {{ background: linear-gradient(180deg, #5C97F2, #2F6FE4); border: 2px solid #1B2440 !important; border-radius: 22px; padding: 12px 20px !important; gap: 12px 14px; flex-wrap: wrap;
  box-shadow: 0 5px 0 #1B3E8F, 0 14px 30px rgba(47,111,228,.3); margin-bottom: 12px; }}
.st-key-lipbar label p {{ font-size: 24px; font-weight: 900; color: #fff !important; }}
.st-key-lipbar label > div:first-of-type {{ background-color: rgba(255,255,255,.55) !important; transform: scale(1.35); transform-origin: left center; margin-right: 10px; }}
.st-key-lipbar label:has(input:checked) > div:first-of-type {{ background-color: #1FA45B !important; }}
.st-key-lipbar button {{ background: rgba(255,255,255,.92); border-color: #fff; color: #1B2440; font-weight: 800; border-radius: 999px; }}
.st-key-lipbar [data-testid="stWidgetLabel"] p {{ color: #fff !important; }}
/* mirror on: the left column holds a short recorder above a short mouth guide; neither stretches to the column's height */
.st-key-toprow [data-testid="stLayoutWrapper"]:has(> .st-key-rec_compact), .st-key-toprow [data-testid="stLayoutWrapper"]:has(> .st-key-guide_compact) {{ flex: 0 0 auto !important; }}
.st-key-rec_compact [class*="st-key-mic_"], .st-key-rec_compact [class*="st-key-mic_"] > div, .st-key-rec_compact [data-testid="stBidiComponentIsolated"],
.st-key-rec_compact [data-testid="stBidiComponentIsolated"] > div, .st-key-rec_compact [data-testid="stBidiComponentIsolated"] > div > div {{ height: auto !important; flex: 0 0 auto !important; }}
.st-key-guide_compact .st-key-mouth {{ padding: 14px !important; gap: 8px; }}
.st-key-guide_compact .st-key-mouth [data-testid="stBidiComponentIsolated"], .st-key-guide_compact .st-key-mouth [data-testid="stCustomComponentV1"] {{ max-width: 100% !important; }}
.ln-chip {{ background: rgba(255,255,255,.92); border: 2px solid #1B2440; border-radius: 999px; padding: 6px 16px; font-size: 18px; font-weight: 800; color: #1B2440; white-space: nowrap; }}
.ln-chip b {{ font-size: 22px; color: #2F6FE4; }}
/* the mirror is on: the recorder and the mirror side by side, a little smaller, so that the lesson fits one screen without scrolling */
.st-key-toprow [data-testid="stColumn"] {{ zoom: .7; }}
.block-container:has(.st-key-toprow) .st-key-lipbar [class*="st-key-live_mode"] [data-testid="stWidgetLabel"] {{ display: none; }}
.block-container:has(.st-key-toprow) {{ padding-top: 10px !important; padding-bottom: 0 !important; }}
.block-container:has(.st-key-toprow) [data-testid="stVerticalBlock"] {{ gap: 8px; }}
.block-container:has(.st-key-toprow) .ln-top {{ margin-bottom: 0; }}
.block-container:has(.st-key-toprow) .st-key-liverow {{ margin: 0; }}
.block-container:has(.st-key-toprow) .st-key-lipbar {{ padding: 8px 20px !important; margin-bottom: 0; }}
.block-container:has(.st-key-toprow) .st-key-lipbar label p {{ font-size: 20px; }}
.st-key-lipbar {{ align-items: center; }}
.st-key-toprow .ln-checks {{ display: grid !important; grid-template-columns: 1fr 1fr; gap: 6px; }}
.st-key-toprow .ln-checks li {{ padding: 6px 8px; }}
.st-key-toprow .ln-mouth img, .st-key-toprow .st-key-mouth img {{ max-height: 300px; width: auto; max-width: 100%; margin: 0 auto; }}
.st-key-toprow .st-key-mouth [data-testid="stCustomComponentV1"], .st-key-toprow .st-key-mouth [data-testid="stBidiComponentIsolated"], .st-key-toprow .st-key-mouth [data-testid="stElementContainer"]:has(iframe) {{ max-width: 48%; margin-left: auto; margin-right: auto; }}
.st-key-word_side .ln-wordcard {{ min-height: 0; padding: 14px 16px; gap: 6px 10px; grid-template-columns: auto 1fr auto; grid-template-areas: "a w b"; align-items: center; }}
.st-key-word_side .ln-word {{ font-size: min(84px, 22cqw); }} .st-key-word_side .ln-word[data-n="3"], .st-key-word_side .ln-word[data-n="4"], .st-key-word_side .ln-word[data-n="5"] {{ font-size: min(64px, 17cqw); }}
.st-key-word_side .ln-circle {{ width: 64px; height: 64px; }} .st-key-word_side .ln-cap {{ font-size: 11px; }} .st-key-word_side .ln-meaning {{ font-size: 18px; margin-top: 0; }}
.st-key-word_side .ln-sound {{ margin-top: 6px; padding: 4px 14px; font-size: 14px; }}
.st-key-lipbar [data-testid="stCaptionContainer"] {{ padding-left: 0; font-size: 12px; }}
"""
