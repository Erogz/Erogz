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


def render():
    tiles = []
    for index, (label, slug) in enumerate(TECHS):
        row, col = divmod(index, COLS)
        x = LEFT + col * (TILE_W + GAP_X)
        y = TOP + row * (TILE_H + GAP_Y)
        tiles.append(f'  <rect x="{x}" y="{y}" width="{TILE_W}" height="{TILE_H}" rx="14" fill="#0f1a2d" stroke="#1e2d47"/>')
        if slug:
            path = fetch_logo(slug)
            tiles.append(f'  <path d="{path}" transform="translate({x + 24} {y + 21}) scale(1.25)" fill="url(#fg)"/>')
        else:
            tiles.append(
                f'  <text x="{x + 39}" y="{y + 44}" text-anchor="middle" fill="url(#fg)" '
                f'font-family="Inter,\'Segoe UI\',system-ui,-apple-system,sans-serif" '
                f'font-size="21" font-weight="800">{escape(label)}</text>'
            )
        tiles.append(
            f'  <text x="{x + 70}" y="{y + 42}" fill="#e6edf3" '
            f'font-family="Inter,\'Segoe UI\',system-ui,-apple-system,sans-serif" '
            f'font-size="16" font-weight="600">{escape(label)}</text>'
        )

    names = ", ".join(label for label, _ in TECHS)
    aria = f"Tech stack: {names}"
    grid = "\n".join(tiles)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 360" width="1200" height="360" role="img" aria-label="{escape(aria)}">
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
    <linearGradient id="fg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#2dd4bf"/>
      <stop offset="1" stop-color="#60a5fa"/>
    </linearGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#1e293b" stroke-width="1" opacity="0.35"/>
    </pattern>
  </defs>

  <rect width="1200" height="360" fill="url(#bg)"/>
  <rect width="1200" height="360" fill="url(#grid)"/>
  <ellipse cx="600" cy="180" rx="460" ry="210" fill="url(#glow)"/>
  <rect x="24" y="24" width="1152" height="312" rx="24" fill="none" stroke="#1e293b"/>
{grid}
</svg>
'''


def main():
    OUT.write_text(render(), encoding="utf-8")
    print(f"wrote assets/{OUT.name} ({len(TECHS)} skills)")


if __name__ == "__main__":
    main()
