#!/usr/bin/env python3
"""Generate the section icons used in the README headings.

Usage:
    python scripts/generate-icons.py
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "icons"

ICONS = {
    "about": """
    <circle cx="16" cy="12" r="3.6"/>
    <path d="M8.5 25.5c0-4.2 3.2-7.2 7.5-7.2s7.5 3 7.5 7.2"/>
""",
    "mods": """
    <path d="M9.5 12h13a4.5 4.5 0 0 1 4.3 5.8l-1.3 4a2.8 2.8 0 0 1-5 .9L19 21h-6l-1.5 1.7a2.8 2.8 0 0 1-5-.9l-1.3-4A4.5 4.5 0 0 1 9.5 12z"/>
    <path d="M11.5 15.5v3M10 17h3"/>
    <circle cx="21" cy="15.8" r="0.9" fill="url(#fg)" stroke="none"/>
    <circle cx="23" cy="17.8" r="0.9" fill="url(#fg)" stroke="none"/>
""",
    "skills": """
    <path d="M16 6l1.9 6.5c.2.8.8 1.4 1.6 1.6L26 16l-6.5 1.9c-.8.2-1.4.8-1.6 1.6L16 26l-1.9-6.5c-.2-.8-.8-1.4-1.6-1.6L6 16l6.5-1.9c.8-.2 1.4-.8 1.6-1.6L16 6z"/>
""",
    "techs": """
    <path d="M12 10.5L6.5 16l5.5 5.5"/>
    <path d="M20 10.5l5.5 5.5-5.5 5.5"/>
    <path d="M18 8.5l-4 15"/>
""",
    "streak": """
    <path d="M16.5 26.5c-4.2 0-7.5-3-7.5-7 0-2.9 1.7-5.5 4.4-7.3-.2 1.8.4 3.3 1.5 4.3.7-3.2 2.6-5.8 5.7-7.8-.3 2.4.2 4.3 1.7 6.3 1.5 2 2.2 3.7 2.2 5.4 0 3.6-3.1 6.1-8 6.1z"/>
    <path d="M16 23c-1.5 0-2.7-1.1-2.7-2.6 0-1.1.6-2.1 1.7-2.8.4 1.1 1.2 1.9 2.2 2.5.5.4.8.9.8 1.5 0 .9-.8 1.4-2 1.4z"/>
""",
}

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32" role="img" aria-hidden="true">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1220"/>
      <stop offset="1" stop-color="#0f172a"/>
    </linearGradient>
    <linearGradient id="fg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#2dd4bf"/>
      <stop offset="1" stop-color="#60a5fa"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="31" height="31" rx="8" fill="url(#bg)" stroke="#1e293b"/>
  <g fill="none" stroke="url(#fg)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
{icon}  </g>
</svg>
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, icon in ICONS.items():
        (OUT / f"{name}.svg").write_text(TEMPLATE.format(icon=icon.lstrip("\n")), encoding="utf-8")
        print(f"wrote assets/icons/{name}.svg")


if __name__ == "__main__":
    main()
