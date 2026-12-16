#!/usr/bin/env python3
"""Generate the GitHub streak card used in the README.

Reads the public contribution calendar and rewrites assets/streak.svg.
Run daily by .github/workflows/update-streak.yml, or by hand:
    python scripts/update-streak.py
"""

import re
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path
from runpy import run_path
from urllib.request import Request, urlopen

USER = "Erogz"
START_YEAR = 2024  # account creation year
OUT = Path(__file__).resolve().parent.parent / "assets" / "streak.svg"
ICON = run_path(str(Path(__file__).with_name("generate-icons.py")))["ICONS"]["streak"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
FONT = "Inter,'Segoe UI',system-ui,-apple-system,sans-serif"

# Secondary stat icons drawn in the same 32-unit line style as generate-icons.py.
TROPHY_ICON = """<g transform="translate(4 4)">
        <path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/>
        <path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/>
        <path d="M4 22h16"/>
        <path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/>
        <path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/>
        <path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>
      </g>"""
CHART_ICON = """<path d="M6 25h20"/>
        <path d="M11 25v-8"/>
        <path d="M16 25V7"/>
        <path d="M21 25v-12"/>"""

# Load entrance plus ambient loops; plain <img> sandboxes SVG, so no JavaScript.
# Reduced motion gets the static card because animations only opt in via no-preference.
ANIMATION_CSS = """  <style>
    .flame, .flame > path:nth-child(2), .pulse-dot, .orbit, .tile-glow, .mini-halo, .tile-frame, .bokeh { transform-box: fill-box; }
    .flame { transform-origin: 50% 88%; }
    .flame > path:nth-child(2) { transform-origin: 50% 75%; }
    .pulse-dot, .orbit, .tile-glow, .mini-halo, .tile-frame, .bokeh { transform-origin: center; }
    .sheen, .ember, .twinkle-star, .bokeh { opacity: 0; }
    .orbit { opacity: 0.55; }
    .tile-glow { opacity: 0.75; }
    .mini-halo { opacity: 0.55; }
    @media (prefers-reduced-motion: no-preference) {
      .glow { animation: bloom 900ms ease-out both, drift 8.5s ease-in-out infinite alternate; }
      .glow-b { animation-name: bloom, drift-b; animation-duration: 900ms, 10.5s; }
      .enter { animation: rise 580ms cubic-bezier(0.23, 1, 0.32, 1) both; }
      .e1 { animation-delay: 0ms; }
      .e2 { animation-delay: 70ms; }
      .e3 { animation-delay: 140ms; }
      .tile-frame { animation: tile-pop 620ms cubic-bezier(0.23, 1, 0.32, 1) 140ms both; }
      .orbit { animation: spin 8s linear infinite; }
      .flame { animation: ignite 800ms cubic-bezier(0.23, 1, 0.32, 1) 220ms both, flame-burn 1.7s ease-in-out 1s infinite; }
      .flame > path:nth-child(2) { animation: flame-core 1.15s ease-in-out 1.2s infinite; }
      .tile-glow { animation: halo 2.6s ease-in-out infinite; }
      .mini-halo { animation: mini-pulse 3.8s ease-in-out infinite; }
      .mini-halo.h2 { animation-delay: -1.7s; }
      .pulse-dot { animation: dot-pulse 1.9s ease-in-out infinite; }
      .ember-a { animation: ember-a 3.6s ease-in-out infinite; }
      .ember-b { animation: ember-b 4.2s ease-in-out infinite; }
      .ember-c { animation: ember-c 4.4s ease-in-out infinite; }
      .twinkle-star { animation: star-twinkle 4s ease-in-out infinite; }
      .bokeh-a { animation: bokeh-a 12s ease-in-out infinite alternate; }
      .bokeh-b { animation: bokeh-b 14s ease-in-out infinite alternate; }
      .sheen { animation: sheen 5.5s cubic-bezier(0.33, 1, 0.68, 1) 360ms infinite; }
    }
    @keyframes bloom { from { opacity: 0; } to { opacity: 1; } }
    @keyframes drift { from { transform: translateX(-36px); } to { transform: translateX(36px); } }
    @keyframes drift-b { from { transform: translateX(28px); } to { transform: translateX(-28px); } }
    @keyframes spin { to { transform: rotate(360deg); } }
    @keyframes rise {
      from { opacity: 0; transform: translateY(14px); }
      to { opacity: 1; transform: translateY(0); }
    }
    @keyframes tile-pop {
      from { opacity: 0; transform: scale(0.82); }
      to { opacity: 1; transform: scale(1); }
    }
    @keyframes ignite {
      0% { opacity: 0; transform: scale(0.82); }
      55% { opacity: 1; transform: scale(1.12); }
      100% { opacity: 1; transform: scale(1); }
    }
    @keyframes flame-burn {
      0%, 100% { transform: scale(1, 1) rotate(0deg) translateY(0); }
      18% { transform: scale(0.97, 1.04) rotate(-2deg) translateY(-0.3px); }
      34% { transform: scale(1.05, 0.97) rotate(1.6deg) translateY(0); }
      50% { transform: scale(0.98, 1.05) rotate(-1.2deg) translateY(-0.5px); }
      66% { transform: scale(1.06, 0.98) rotate(1.8deg) translateY(0); }
      82% { transform: scale(0.98, 1.03) rotate(-1deg) translateY(-0.3px); }
    }
    @keyframes flame-core {
      0%, 100% { transform: scale(1) translateY(0); opacity: 1; }
      50% { transform: scale(0.88) translateY(0.5px); opacity: 0.75; }
    }
    @keyframes halo {
      0%, 100% { opacity: 0.35; transform: scale(0.9); }
      50% { opacity: 1; transform: scale(1.16); }
    }
    @keyframes mini-pulse {
      0%, 100% { opacity: 0.35; transform: scale(0.9); }
      50% { opacity: 0.95; transform: scale(1.12); }
    }
    @keyframes dot-pulse {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.2; transform: scale(2.1); }
    }
    @keyframes ember-a {
      0% { opacity: 0; transform: translate(0, 0) scale(0.6); }
      25% { opacity: 0.9; }
      70% { opacity: 0.5; }
      100% { opacity: 0; transform: translate(-5px, -24px) scale(1.15); }
    }
    @keyframes ember-b {
      0% { opacity: 0; transform: translate(0, 0) scale(0.6); }
      25% { opacity: 0.9; }
      70% { opacity: 0.5; }
      100% { opacity: 0; transform: translate(5px, -28px) scale(1.15); }
    }
    @keyframes ember-c {
      0% { opacity: 0; transform: translate(0, 0) scale(0.55); }
      25% { opacity: 0.95; }
      70% { opacity: 0.45; }
      100% { opacity: 0; transform: translate(-2px, -34px) scale(1.2); }
    }
    @keyframes star-twinkle {
      0%, 100% { opacity: 0.1; transform: scale(0.65); }
      50% { opacity: 0.95; transform: scale(1.2); }
    }
    @keyframes bokeh-a {
      from { opacity: 0.16; transform: translate(-10px, 6px) scale(0.9); }
      to { opacity: 0.5; transform: translate(16px, -12px) scale(1.1); }
    }
    @keyframes bokeh-b {
      from { opacity: 0.16; transform: translate(10px, -6px) scale(0.95); }
      to { opacity: 0.48; transform: translate(-16px, 12px) scale(1.12); }
    }
    @keyframes sheen {
      0% { opacity: 0; transform: translateX(0) skewX(-18deg); }
      1.5% { opacity: 1; }
      20% { opacity: 1; transform: translateX(1520px) skewX(-18deg); }
      21%, 100% { opacity: 0; transform: translateX(1520px) skewX(-18deg); }
    }
  </style>"""


def fetch_year(year):
    url = f"https://github.com/users/{USER}/contributions?from={year}-01-01&to={year}-12-31"
    req = Request(url, headers={"User-Agent": "Erogz-profile-assets/1.0 (+https://github.com/Erogz/Erogz)"})
    with urlopen(req, timeout=30) as res:
        body = res.read().decode("utf-8")

    tips = {
        m.group(1): m.group(2).strip()
        for m in re.finditer(r'<tool-tip\b[^>]*\bfor="([^"]+)"[^>]*>(.*?)</tool-tip>', body, re.S)
    }
    cells = {}
    for tag in re.findall(r"<td\b[^>]*\bdata-date=\"[^\"]+\"[^>]*>", body):
        day = re.search(r'data-date="([^"]+)"', tag)
        cid = re.search(r'id="([^"]+)"', tag)
        if not (day and cid):
            raise RuntimeError(f"Unexpected contribution cell in {year}")
        tip = tips.get(cid.group(1))
        if tip is None:
            raise RuntimeError(f"Missing tooltip for {day.group(1)}")
        if tip.startswith("No contributions"):
            count = 0
        else:
            match = re.match(r"([\d,]+) contribution", tip)
            if not match:
                raise RuntimeError(f"Unexpected tooltip: {tip!r}")
            count = int(match.group(1).replace(",", ""))
        cells[date.fromisoformat(day.group(1))] = count
    if len(cells) < 365:
        raise RuntimeError(f"Expected a full year of cells for {year}, got {len(cells)}")
    return cells


def fetch_calendar(today):
    days = {}
    for year in range(START_YEAR, today.year + 1):
        days.update(fetch_year(year))
    return days


def summarize(days, today):
    active = sorted(d for d, count in days.items() if count > 0 and d <= today)

    end = today if today in active else today - timedelta(days=1)
    current = 0
    while (end - timedelta(days=current)) in active:
        current += 1
    current_start = end - timedelta(days=current - 1) if current else None
    current_end = end if current else None

    best, best_start, best_end = 0, None, None
    run_start = prev = None
    for d in active:
        if prev is None or (d - prev).days != 1:
            run_start = d
        run = (d - run_start).days + 1
        if run > best:
            best, best_start, best_end = run, run_start, d
        prev = d

    total = sum(days.get(today - timedelta(days=i), 0) for i in range(365))
    return {
        "current": current,
        "current_start": current_start,
        "current_end": current_end,
        "best": best,
        "best_start": best_start,
        "best_end": best_end,
        "total": total,
    }


def _self_check():
    today = date(2026, 12, 16)
    days = {
        today - timedelta(days=i): (1 if i in {0, 1, 3, 4, 5} else 0)
        for i in range(7)
    }
    stats = summarize(days, today)
    assert stats["current"] == 2 and stats["best"] == 3 and stats["total"] == 5, stats
    # A zero today keeps the streak alive through yesterday.
    days[today] = 0
    assert summarize(days, today)["current"] == 1
    assert summarize({}, today)["best"] == 0


def fmt_day(d):
    return f"{MONTHS[d.month - 1]} {d.day}"


def fmt_range(start, end):
    if start == end:
        return f"{fmt_day(start)}, {end.year}"
    if start.year == end.year:
        return f"{fmt_day(start)} to {fmt_day(end)}, {end.year}"
    return f"{fmt_day(start)}, {start.year} to {fmt_day(end)}, {end.year}"


def render(stats):
    cur = stats["current"]
    unit = "day" if cur == 1 else "days"
    cur_sub = fmt_range(stats["current_start"], stats["current_end"]) if cur else "Start a new streak today"
    best = stats["best"]
    best_unit = "day" if best == 1 else "days"
    best_sub = fmt_range(stats["best_start"], stats["best_end"]) if best else "No contributions yet"

    aria = (
        f"GitHub streak: {cur} {unit} current streak, {best} {best_unit} longest streak, "
        f"{stats['total']:,} contributions in the last year."
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 280" width="1200" height="280" role="img" aria-label="{escape(aria)}">
  <title>{escape(aria)}</title>
{ANIMATION_CSS}
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1220"/>
      <stop offset="1" stop-color="#0f172a"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#2dd4bf" stop-opacity="0.14"/>
      <stop offset="1" stop-color="#2dd4bf" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#60a5fa" stop-opacity="0.10"/>
      <stop offset="1" stop-color="#60a5fa" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="fg" gradientUnits="userSpaceOnUse" x1="4" y1="4" x2="28" y2="28">
      <stop offset="0" stop-color="#2dd4bf"/>
      <stop offset="1" stop-color="#60a5fa"/>
    </linearGradient>
    <linearGradient id="flameGrad" gradientUnits="userSpaceOnUse" x1="9" y1="27" x2="23" y2="7">
      <stop offset="0" stop-color="#f97316"/>
      <stop offset="0.45" stop-color="#fb923c"/>
      <stop offset="0.78" stop-color="#fbbf24"/>
      <stop offset="1" stop-color="#fde047"/>
    </linearGradient>
    <radialGradient id="fireGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#fb923c" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#fb923c" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="miniGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#2dd4bf" stop-opacity="0.28"/>
      <stop offset="1" stop-color="#2dd4bf" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#1e293b" stroke-width="1" opacity="0.35"/>
    </pattern>
    <clipPath id="card"><rect x="24" y="24" width="1152" height="232" rx="24"/></clipPath>
    <linearGradient id="sheenGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#2dd4bf" stop-opacity="0"/>
      <stop offset="0.25" stop-color="#2dd4bf" stop-opacity="0.12"/>
      <stop offset="0.5" stop-color="#ffffff" stop-opacity="0.16"/>
      <stop offset="0.75" stop-color="#60a5fa" stop-opacity="0.12"/>
      <stop offset="1" stop-color="#60a5fa" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="orbitGrad" gradientUnits="userSpaceOnUse" x1="42" y1="96" x2="130" y2="184">
      <stop offset="0" stop-color="#fb923c"/>
      <stop offset="1" stop-color="#fde047"/>
    </linearGradient>
    <radialGradient id="bokehGrad" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#2dd4bf" stop-opacity="0.20"/>
      <stop offset="0.55" stop-color="#2dd4bf" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#2dd4bf" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bokehGradBlue" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#60a5fa" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#60a5fa" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#60a5fa" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect width="1200" height="280" fill="url(#bg)"/>
  <rect width="1200" height="280" fill="url(#grid)"/>
  <ellipse class="glow" cx="250" cy="140" rx="380" ry="180" fill="url(#glow)"/>
  <ellipse class="glow glow-b" cx="960" cy="140" rx="320" ry="160" fill="url(#glow2)"/>
  <rect x="24" y="24" width="1152" height="232" rx="24" fill="none" stroke="#1e293b"/>

  <circle class="bokeh bokeh-a" cx="1090" cy="78" r="60" fill="url(#bokehGradBlue)" style="animation-delay:-4s"/>
  <circle class="bokeh bokeh-b" cx="300" cy="220" r="56" fill="url(#bokehGrad)" style="animation-delay:-8s;animation-duration:15s"/>

  <circle class="twinkle-star" cx="60" cy="48" r="1" fill="#e0f2fe" style="animation-delay:-0.7s"/>
  <circle class="twinkle-star" cx="1132" cy="68" r="1.2" fill="#5eead4" style="animation-delay:-2.3s;animation-duration:4.6s"/>
  <circle class="twinkle-star" cx="930" cy="230" r="0.9" fill="#60a5fa" style="animation-delay:-1.4s"/>
  <circle class="twinkle-star" cx="360" cy="58" r="1.1" fill="#ffffff" style="animation-delay:-3.1s;animation-duration:3.6s"/>
  <circle class="twinkle-star" cx="680" cy="238" r="0.9" fill="#5eead4" style="animation-delay:-0.2s;animation-duration:4.8s"/>
  <circle class="twinkle-star" cx="520" cy="72" r="1" fill="#60a5fa" style="animation-delay:-2.9s"/>
  <circle class="twinkle-star" cx="840" cy="50" r="0.8" fill="#e0f2fe" style="animation-delay:-1.9s;animation-duration:3.4s"/>
  <circle class="twinkle-star" cx="250" cy="236" r="1.1" fill="#5eead4" style="animation-delay:-3.7s;animation-duration:4.4s"/>

  <g class="enter e1">
    <ellipse class="tile-glow" cx="86" cy="140" rx="62" ry="62" fill="url(#fireGlow)"/>
    <rect class="orbit" x="42" y="96" width="88" height="88" rx="26" fill="none" stroke="url(#orbitGrad)" stroke-width="1.6" stroke-dasharray="46 240" stroke-linecap="round"/>
    <rect class="tile-frame" x="48" y="102" width="76" height="76" rx="18" fill="#0f1a2d" stroke="#1e2d47"/>
    <g transform="translate(52.5 104.8) scale(2)" fill="none" stroke="url(#flameGrad)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><g class="flame">{ICON.strip()}</g></g>
    <circle class="ember ember-a" cx="128" cy="136" r="1.8" fill="#fb923c"/>
    <circle class="ember ember-b" cx="120" cy="120" r="1.4" fill="#fbbf24" style="animation-delay:-1.1s"/>
    <circle class="ember ember-a" cx="134" cy="116" r="1.2" fill="#fde047" style="animation-delay:-2.2s;animation-duration:4.4s"/>
    <circle class="ember ember-b" cx="114" cy="150" r="1.5" fill="#f97316" style="animation-delay:-2.9s"/>
    <circle class="ember ember-c" cx="70" cy="112" r="1.2" fill="#fbbf24" style="animation-delay:-0.7s;animation-duration:4.4s"/>
    <circle class="ember ember-a" cx="104" cy="100" r="1.4" fill="#fb923c" style="animation-delay:-1.8s"/>
    <circle class="ember ember-b" cx="132" cy="128" r="1.6" fill="#fde047" style="animation-delay:-3.4s;animation-duration:5s"/>
    <circle class="ember ember-c" cx="122" cy="152" r="1.1" fill="#fbbf24" style="animation-delay:-2.5s;animation-duration:4.1s"/>
    <circle class="ember ember-a" cx="92" cy="164" r="1.5" fill="#f97316" style="animation-delay:-4.3s;animation-duration:4.9s"/>
    <circle class="ember ember-b" cx="138" cy="110" r="1.2" fill="#fb923c" style="animation-delay:-0.9s;animation-duration:4.7s"/>
    <text x="142" y="92" fill="#fbbf24" font-family="{FONT}" font-size="11" font-weight="700" letter-spacing="1.7">CURRENT STREAK</text>
    <circle class="pulse-dot" cx="288" cy="88.2" r="3.2" fill="#fbbf24"/>
    <text x="142" y="164" fill="#e6edf3" font-family="{FONT}" font-size="72" font-weight="800"><tspan>{cur}</tspan><tspan dx="10" font-size="20" font-weight="600" fill="#94a3b8">{unit}</tspan></text>
    <text x="142" y="194" fill="#94a3b8" font-family="{FONT}" font-size="13.5">{escape(cur_sub)}</text>
  </g>

  <g class="enter e2">
    <line x1="420" y1="80" x2="420" y2="204" stroke="#1e293b"/>
    <ellipse class="mini-halo" cx="484" cy="140" rx="30" ry="30" fill="url(#miniGlow)"/>
    <rect x="456" y="112" width="56" height="56" rx="15" fill="#0f1a2d" stroke="#1e2d47"/>
    <g transform="translate(460 116) scale(1.5)" fill="none" stroke="url(#fg)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{TROPHY_ICON}</g>
    <text x="526" y="92" fill="#94a3b8" font-family="{FONT}" font-size="11" font-weight="600" letter-spacing="1.7">LONGEST STREAK</text>
    <text x="526" y="164" fill="#e6edf3" font-family="{FONT}" font-size="72" font-weight="800"><tspan>{best}</tspan><tspan dx="8" font-size="20" font-weight="600" fill="#94a3b8">{best_unit}</tspan></text>
    <text x="526" y="194" fill="#94a3b8" font-family="{FONT}" font-size="13.5">{escape(best_sub)}</text>
  </g>

  <g class="enter e3">
    <line x1="786" y1="80" x2="786" y2="204" stroke="#1e293b"/>
    <ellipse class="mini-halo h2" cx="850" cy="140" rx="30" ry="30" fill="url(#miniGlow)"/>
    <rect x="822" y="112" width="56" height="56" rx="15" fill="#0f1a2d" stroke="#1e2d47"/>
    <g transform="translate(826 116) scale(1.5)" fill="none" stroke="url(#fg)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{CHART_ICON}</g>
    <text x="892" y="92" fill="#94a3b8" font-family="{FONT}" font-size="11" font-weight="600" letter-spacing="1.7">TOTAL CONTRIBUTIONS</text>
    <text x="892" y="164" fill="#e6edf3" font-family="{FONT}" font-size="72" font-weight="800">{stats["total"]:,}</text>
    <text x="892" y="194" fill="#94a3b8" font-family="{FONT}" font-size="13.5">in the last 365 days</text>
  </g>

  <g clip-path="url(#card)">
    <rect class="sheen" x="-260" y="24" width="220" height="232" fill="url(#sheenGrad)"/>
  </g>
</svg>
'''


def main():
    _self_check()
    today = datetime.now(timezone.utc).date()
    days = fetch_calendar(today)
    stats = summarize(days, today)
    svg = render(stats)
    if OUT.exists() and OUT.read_text(encoding="utf-8") == svg:
        print("Streak unchanged.")
        return
    OUT.write_text(svg, encoding="utf-8")
    print(
        f"wrote assets/streak.svg (current {stats['current']}, "
        f"longest {stats['best']}, total {stats['total']})"
    )


if __name__ == "__main__":
    main()
