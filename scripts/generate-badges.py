#!/usr/bin/env python3
"""Generate the custom badges used in the README.

Usage:
    python scripts/generate-badges.py
"""

from html import escape
from pathlib import Path
from runpy import run_path

OUT = Path(__file__).resolve().parent.parent / "assets"

STEAM_LOGO = "M11.979 0C5.678 0 .511 4.86.022 11.037l6.432 2.658c.545-.371 1.203-.59 1.912-.59.063 0 .125.004.188.006l2.861-4.142V8.91c0-2.495 2.028-4.524 4.524-4.524 2.494 0 4.524 2.031 4.524 4.527s-2.03 4.525-4.524 4.525h-.105l-4.076 2.911c0 .052.004.105.004.159 0 1.875-1.515 3.396-3.39 3.396-1.635 0-3.016-1.173-3.331-2.727L.436 15.27C1.862 20.307 6.486 24 11.979 24c6.627 0 11.999-5.373 11.999-12S18.605 0 11.979 0zM7.54 18.21l-1.473-.61c.262.543.714.999 1.314 1.25 1.297.539 2.793-.076 3.332-1.375.263-.63.264-1.319.005-1.949s-.75-1.121-1.377-1.383c-.624-.26-1.29-.249-1.878-.03l1.523.63c.956.4 1.409 1.5 1.009 2.455-.397.957-1.497 1.41-2.454 1.012H7.54zm11.415-9.303c0-1.662-1.353-3.015-3.015-3.015-1.665 0-3.015 1.353-3.015 3.015 0 1.665 1.35 3.015 3.015 3.015 1.663 0 3.015-1.35 3.015-3.015zm-5.273-.005c0-1.252 1.013-2.266 2.265-2.266 1.249 0 2.266 1.014 2.266 2.266 0 1.251-1.017 2.265-2.266 2.265-1.253 0-2.265-1.014-2.265-2.265z"

ICONS = {
    "steam": f'<path d="{STEAM_LOGO}" transform="translate(22 18) scale(1.1666667)" fill="url(#fg)"/>',
    "workshop": (
        '<g transform="translate(22 18) scale(1.1666667)" fill="none" stroke="url(#fg)" '
        'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M12 3.5l8 4-8 4-8-4 8-4z"/>'
        '<path d="M4 11.5l8 4 8-4"/>'
        '<path d="M4 15.5l8 4 8-4"/>'
        "</g>"
    ),
}

BADGES = [
    ("steam-badge.svg", "steam", "STEAM PROFILE", "ER0GZ"),
    ("workshop-badge.svg", "workshop", "STEAM WORKSHOP", "Mods"),
]

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 64" width="280" height="64" role="img" aria-label="{aria}">
  <defs>
    <linearGradient id="fg" gradientUnits="userSpaceOnUse" x1="22" y1="18" x2="50" y2="46">
      <stop offset="0" stop-color="#2dd4bf"/>
      <stop offset="1" stop-color="#60a5fa"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="279" height="63" rx="14" fill="#0f1a2d" stroke="#1e2d47"/>
  {icon}
  <text x="60" y="26" fill="#94a3b8" font-family="Inter,'Segoe UI',system-ui,-apple-system,sans-serif" font-size="10.5" font-weight="600" letter-spacing="1.6">{label}</text>
  <text x="60" y="46" fill="#e6edf3" font-family="Inter,'Segoe UI',system-ui,-apple-system,sans-serif" font-size="20" font-weight="700">{value}</text>
  <path d="M252 26l6 6-6 6" fill="none" stroke="#60a5fa" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""

ACTION_BADGES = [
    ("website-badge.svg", "website", "Website"),
    ("microsoft-store-badge.svg", "store", "Microsoft Store"),
    ("github-badge.svg", "github", "GitHub"),
    ("download-badge.svg", "download", "Download"),
    ("greasyfork-badge.svg", "greasyfork", "GreasyFork"),
    ("openuserjs-badge.svg", "openuserjs", "OpenUserJS"),
    ("confirmation-badge.svg", "confirmation", "Confirmation"),
]

ACTION_TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 48" width="{width}" height="48" role="img" aria-label="{label}">
  <defs>
    <linearGradient id="fg" gradientUnits="userSpaceOnUse" x1="4" y1="4" x2="28" y2="28">
      <stop offset="0" stop-color="#2dd4bf"/>
      <stop offset="1" stop-color="#60a5fa"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{inner}" height="47" rx="12" fill="#0f1a2d" stroke="#1e2d47"/>
  <g transform="translate(14 14) scale(0.625)" fill="none" stroke="url(#fg)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
  <text x="44" y="29.5" fill="#e6edf3" font-family="Inter,'Segoe UI',system-ui,-apple-system,sans-serif" font-size="15.5" font-weight="600">{label}</text>
  <path d="M{chevron} 18l5 6-5 6" fill="none" stroke="#60a5fa" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""


def main() -> None:
    for filename, icon, label, value in BADGES:
        svg = TEMPLATE.format(
            aria=escape(f"{label.title()}: {value}"),
            icon=ICONS[icon],
            label=escape(label),
            value=escape(value),
        )
        (OUT / filename).write_text(svg, encoding="utf-8")
        print(f"wrote assets/{filename}")

    link_icons = run_path(str(Path(__file__).with_name("generate-icons.py")))["LINK_ICONS"]
    for filename, icon, label in ACTION_BADGES:
        width = max(136, 86 + round(len(label) * 8.4))
        svg = ACTION_TEMPLATE.format(
            width=width,
            inner=width - 1,
            label=escape(label),
            icon=link_icons[icon].strip(),
            chevron=width - 23,
        )
        (OUT / filename).write_text(svg, encoding="utf-8")
        print(f"wrote assets/{filename}")


if __name__ == "__main__":
    main()
