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
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#1e293b" stroke-width="1" opacity="0.35"/>
    </pattern>
  </defs>

  <rect width="1200" height="280" fill="url(#bg)"/>
  <rect width="1200" height="280" fill="url(#grid)"/>
  <ellipse cx="250" cy="140" rx="380" ry="180" fill="url(#glow)"/>
  <ellipse cx="960" cy="140" rx="320" ry="160" fill="url(#glow2)"/>
  <rect x="24" y="24" width="1152" height="232" rx="24" fill="none" stroke="#1e293b"/>

  <rect x="48" y="102" width="76" height="76" rx="18" fill="#0f1a2d" stroke="#1e2d47"/>
  <g transform="translate(52.5 104.8) scale(2)" fill="none" stroke="url(#fg)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON.strip()}</g>
  <text x="142" y="92" fill="#2dd4bf" font-family="{FONT}" font-size="11" font-weight="700" letter-spacing="1.7">CURRENT STREAK</text>
  <text x="142" y="164" fill="#e6edf3" font-family="{FONT}" font-size="72" font-weight="800"><tspan>{cur}</tspan><tspan dx="10" font-size="20" font-weight="600" fill="#94a3b8">{unit}</tspan></text>
  <text x="142" y="194" fill="#94a3b8" font-family="{FONT}" font-size="13.5">{escape(cur_sub)}</text>

  <line x1="420" y1="80" x2="420" y2="204" stroke="#1e293b"/>
  <text x="456" y="92" fill="#94a3b8" font-family="{FONT}" font-size="11" font-weight="600" letter-spacing="1.7">LONGEST STREAK</text>
  <text x="456" y="164" fill="#e6edf3" font-family="{FONT}" font-size="72" font-weight="800"><tspan>{best}</tspan><tspan dx="8" font-size="20" font-weight="600" fill="#94a3b8">{best_unit}</tspan></text>
  <text x="456" y="194" fill="#94a3b8" font-family="{FONT}" font-size="13.5">{escape(best_sub)}</text>

  <line x1="786" y1="80" x2="786" y2="204" stroke="#1e293b"/>
  <text x="822" y="92" fill="#94a3b8" font-family="{FONT}" font-size="11" font-weight="600" letter-spacing="1.7">TOTAL CONTRIBUTIONS</text>
  <text x="822" y="164" fill="#e6edf3" font-family="{FONT}" font-size="72" font-weight="800">{stats["total"]:,}</text>
  <text x="822" y="194" fill="#94a3b8" font-family="{FONT}" font-size="13.5">in the last 365 days</text>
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
