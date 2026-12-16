#!/usr/bin/env python3
"""Generate the Techs banner used in the README.

Add a new skill to TECHS and run this script again:
    python scripts/generate-techs-banner.py

Uses Simple Icons (https://simpleicons.org) for the logo paths.
"""

import re
from pathlib import Path
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets" / "techs-banner.svg"
SIMPLE_ICONS = "https://cdn.simpleicons.org/{slug}"

# (label, Simple Icons slug). A missing slug falls back to a text monogram.
TECHS = [
    ("HTML5", "html5"),
    ("CSS", "css"),
    ("JavaScript", "javascript"),
    ("React", "react"),
    ("Python", "python"),
    ("Rust", "rust"),
    ("C#", None),
    ("Dart", "dart"),
    ("Flutter", "flutter"),
    ("Slint", "slint"),
    ("Luau", "luau"),
    ("Lua", "lua"),
    ("Blender", "blender"),
    ("Ollama", "ollama"),
    ("Linux", "linux"),
]

COLS = 5
TILE_W, TILE_H = 208, 72
GAP_X, GAP_Y = 16, 18
LEFT = 48
TOP = 54


def fetch_logo(slug):
    req = Request(SIMPLE_ICONS.format(slug=slug), headers={"User-Agent": "Erogz-profile-assets/1.0"})
    with urlopen(req, timeout=30) as res:
        body = res.read().decode("utf-8")
    match = re.search(r'<path[^>]*\sd="([^"]+)"', body)
    if not match:
        raise RuntimeError(f"No path found for Simple Icons slug '{slug}'")
    return match.group(1)


CSS = """  <style>
    .tile-icon, .tile-halo, .bokeh { transform-box: fill-box; transform-origin: center; }
    .sheen, .mote-a, .mote-b, .spark-star, .bokeh { opacity: 0; }
    .tile-halo { opacity: 0.35; }
    @media (prefers-reduced-motion: no-preference) {
      .glow { animation: bloom 900ms ease-out both, drift 8.5s ease-in-out infinite alternate; }
      .glow-b { animation-name: bloom, drift-b; animation-duration: 900ms, 11s; }
      .tile-icon { animation: iconFloat 3.2s ease-in-out infinite; }
      .tile-halo { animation: halo 3.2s ease-in-out infinite; }
      .mote-a { animation: mote-a 6s ease-in-out infinite; }
      .mote-b { animation: mote-b 6s ease-in-out infinite; }
      .spark-star { animation: star-twinkle 3.6s ease-in-out infinite; }
      .bokeh-a { animation: bokeh-a 12s ease-in-out infinite alternate; }
      .bokeh-b { animation: bokeh-b 14s ease-in-out infinite alternate; }
      .sheen { animation: sheen 6s cubic-bezier(0.33, 1, 0.68, 1) 1.2s infinite; }
    }
    @keyframes bloom { from { opacity: 0; } to { opacity: 1; } }
    @keyframes drift { from { transform: translateX(-38px); } to { transform: translateX(38px); } }
    @keyframes drift-b { from { transform: translateX(32px); } to { transform: translateX(-32px); } }
    @keyframes iconFloat {
      0%, 100% { transform: translateY(2px) scale(0.97); }
      50% { transform: translateY(-3px) scale(1.04); }
    }
    @keyframes halo {
      0%, 100% { opacity: 0.25; transform: scale(0.85); }
      50% { opacity: 0.85; transform: scale(1.18); }
    }
    @keyframes mote-a {
      0% { opacity: 0; transform: translate(0, 8px) scale(0.6); }
      25% { opacity: 0.8; }
      70% { opacity: 0.45; }
      100% { opacity: 0; transform: translate(-5px, -30px) scale(1.15); }
    }
    @keyframes mote-b {
      0% { opacity: 0; transform: translate(0, 8px) scale(0.6); }
      25% { opacity: 0.8; }
      70% { opacity: 0.45; }
      100% { opacity: 0; transform: translate(5px, -36px) scale(1.15); }
    }
    @keyframes star-twinkle {
      0%, 100% { opacity: 0.1; transform: scale(0.65); }
      50% { opacity: 0.95; transform: scale(1.2); }
    }
    @keyframes bokeh-a {
      from { opacity: 0.2; transform: translate(-12px, 8px) scale(0.9); }
      to { opacity: 0.65; transform: translate(18px, -14px) scale(1.1); }
    }
    @keyframes bokeh-b {
      from { opacity: 0.18; transform: translate(14px, -10px) scale(0.95); }
      to { opacity: 0.6; transform: translate(-20px, 14px) scale(1.12); }
    }
    @keyframes sheen {
      0% { opacity: 0; transform: translateX(0) skewX(-18deg); }
      1.5% { opacity: 1; }
      16% { opacity: 1; transform: translateX(1660px) skewX(-18deg); }
      17%, 100% { opacity: 0; transform: translateX(1660px) skewX(-18deg); }
    }
  </style>"""


def render():
    tiles = []
    for index, (label, slug) in enumerate(TECHS):
        row, col = divmod(index, COLS)
        x = LEFT + col * (TILE_W + GAP_X)
        y = TOP + row * (TILE_H + GAP_Y)
        phase = round(index * 0.19 + (sum(map(ord, label)) % 9) * 0.04, 2)
        tiles.append('  <g class="tile">')
        tiles.append(f'    <rect x="{x}" y="{y}" width="{TILE_W}" height="{TILE_H}" rx="14" fill="#0f1a2d" stroke="#1e2d47"/>')
        tiles.append(
            f'    <ellipse class="tile-halo" cx="{x + 39}" cy="{y + 36}" rx="32" ry="28" '
            f'fill="url(#tileGlow)" style="animation-delay:-{phase:.2f}s"/>'
        )
        tiles.append(f'    <g class="tile-icon" style="animation-delay:-{phase:.2f}s">')
        if slug:
            path = fetch_logo(slug)
            tiles.append(f'      <path d="{path}" transform="translate({x + 24} {y + 21}) scale(1.25)" fill="url(#fg)"/>')
        else:
            tiles.append(
                f'      <text x="{x + 39}" y="{y + 44}" text-anchor="middle" fill="url(#fg)" '
                f'font-family="Inter,\'Segoe UI\',system-ui,-apple-system,sans-serif" '
                f'font-size="21" font-weight="800">{escape(label)}</text>'
            )
        tiles.append('    </g>')
        tiles.append(
            f'    <text x="{x + 70}" y="{y + 42}" fill="#e6edf3" '
            f'font-family="Inter,\'Segoe UI\',system-ui,-apple-system,sans-serif" '
            f'font-size="16" font-weight="600">{escape(label)}</text>'
        )
        tiles.append('  </g>')

    names = ", ".join(label for label, _ in TECHS)
    aria = f"Tech stack: {names}"
    grid = "\n".join(tiles)

    ambient = []
    for cx, cy, r, grad, cls, delay in [
        (34, 180, 70, "bokehGrad", "bokeh-a", -3.0),
        (1166, 180, 72, "bokehGradBlue", "bokeh-b", -7.0),
        (264, 300, 62, "bokehGrad", "bokeh-a", -9.0),
        (488, 40, 58, "bokehGradBlue", "bokeh-b", -5.0),
        (712, 318, 62, "bokehGrad", "bokeh-a", -1.5),
        (936, 44, 58, "bokehGradBlue", "bokeh-b", -11.0),
    ]:
        ambient.append(
            f'  <circle class="bokeh {cls}" cx="{cx}" cy="{cy}" r="{r}" '
            f'fill="url(#{grad})" style="animation-delay:{delay}s"/>'
        )

    colors = ["#2dd4bf", "#60a5fa", "#5eead4", "#93c5fd"]
    for i, x in enumerate([34, 264, 488, 712, 936, 1166]):
        for j in range(4):
            y = 54 + ((j * 73 + i * 41) % 264)
            r = round(1.0 + ((i + j * 2) % 4) * 0.35, 2)
            delay = -round(0.4 + ((i * 7 + j * 13) % 54) / 10, 1)
            dur = 4.6 + ((i * 3 + j * 5) % 5) * 0.55
            cls = "mote-a" if (i + j) % 2 == 0 else "mote-b"
            ambient.append(
                f'  <circle class="{cls}" cx="{x}" cy="{y}" r="{r}" fill="{colors[(i + j) % 4]}" '
                f'style="animation-delay:{delay}s;animation-duration:{dur:.2f}s"/>'
            )

    for cx, cy, r, color, delay, dur in [
        (264, 96, 1.1, "#e0f2fe", -0.6, 3.8),
        (488, 220, 1.3, "#5eead4", -2.1, 4.4),
        (712, 120, 0.9, "#ffffff", -1.3, 3.4),
        (936, 260, 1.2, "#60a5fa", -3.2, 4.2),
        (36, 80, 1.0, "#5eead4", -0.9, 4.6),
        (36, 280, 1.2, "#60a5fa", -2.7, 3.6),
        (1164, 120, 1.1, "#e0f2fe", -1.8, 4.8),
        (1164, 270, 0.9, "#5eead4", -3.7, 3.2),
        (360, 36, 1.0, "#60a5fa", -2.4, 4.1),
        (600, 322, 1.2, "#5eead4", -0.3, 3.9),
        (820, 34, 1.1, "#e0f2fe", -3.5, 4.7),
        (600, 134, 0.9, "#93c5fd", -1.1, 3.5),
        (600, 210, 1.0, "#5eead4", -2.9, 4.3),
        (140, 324, 1.0, "#60a5fa", -4.2, 4.0),
    ]:
        ambient.append(
            f'  <circle class="spark-star" cx="{cx}" cy="{cy}" r="{r}" fill="{color}" '
            f'style="animation-delay:{delay}s;animation-duration:{dur}s"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 360" width="1200" height="360" role="img" aria-label="{escape(aria)}">
  <title>{escape(aria)}</title>
{CSS}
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
    <radialGradient id="tileGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#2dd4bf" stop-opacity="0.38"/>
      <stop offset="1" stop-color="#2dd4bf" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bokehGrad" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#2dd4bf" stop-opacity="0.24"/>
      <stop offset="0.55" stop-color="#2dd4bf" stop-opacity="0.08"/>
      <stop offset="1" stop-color="#2dd4bf" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bokehGradBlue" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#60a5fa" stop-opacity="0.22"/>
      <stop offset="0.55" stop-color="#60a5fa" stop-opacity="0.07"/>
      <stop offset="1" stop-color="#60a5fa" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="fg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#2dd4bf"/>
      <stop offset="1" stop-color="#60a5fa"/>
    </linearGradient>
    <linearGradient id="sheenGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#2dd4bf" stop-opacity="0"/>
      <stop offset="0.25" stop-color="#2dd4bf" stop-opacity="0.12"/>
      <stop offset="0.5" stop-color="#ffffff" stop-opacity="0.14"/>
      <stop offset="0.75" stop-color="#60a5fa" stop-opacity="0.12"/>
      <stop offset="1" stop-color="#60a5fa" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#1e293b" stroke-width="1" opacity="0.35"/>
    </pattern>
    <clipPath id="card"><rect x="24" y="24" width="1152" height="312" rx="24"/></clipPath>
  </defs>

  <rect width="1200" height="360" fill="url(#bg)"/>
  <rect width="1200" height="360" fill="url(#grid)"/>
  <ellipse class="glow" cx="600" cy="180" rx="480" ry="220" fill="url(#glow)"/>
  <ellipse class="glow glow-b" cx="960" cy="210" rx="320" ry="180" fill="url(#glow2)"/>
  <rect x="24" y="24" width="1152" height="312" rx="24" fill="none" stroke="#1e293b"/>
{chr(10).join(ambient)}
{grid}
  <g clip-path="url(#card)">
    <rect class="sheen" x="-340" y="24" width="280" height="312" fill="url(#sheenGrad)"/>
  </g>
</svg>
'''


def main():
    OUT.write_text(render(), encoding="utf-8")
    print(f"wrote assets/{OUT.name} ({len(TECHS)} skills)")


if __name__ == "__main__":
    main()
