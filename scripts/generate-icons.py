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

LINK_ICONS = {
    "browse": """
    <g fill="url(#fg)" stroke="none">
      <rect x="7" y="7" width="7.5" height="7.5" rx="2"/>
      <rect x="17.5" y="7" width="7.5" height="7.5" rx="2"/>
      <rect x="7" y="17.5" width="7.5" height="7.5" rx="2"/>
      <rect x="17.5" y="17.5" width="7.5" height="7.5" rx="2"/>
    </g>
""",
    "website": """
    <circle cx="16" cy="16" r="8.5"/>
    <ellipse cx="16" cy="16" rx="3.6" ry="8.5"/>
    <path d="M7.5 16h17"/>
""",
    "store": """
    <path d="M9 11h14l1.2 13.4a1.5 1.5 0 0 1-1.5 1.6H9.3a1.5 1.5 0 0 1-1.5-1.6L9 11z"/>
    <path d="M12 11V9.5a4 4 0 0 1 8 0V11"/>
""",
    "github": """
    <g transform="translate(4 4)" fill="url(#fg)" stroke="none">
      <path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/>
    </g>
""",
    "youtube": """
    <rect x="5.5" y="8" width="21" height="16" rx="4.5" fill="none"/>
    <path d="M13.5 12.2l6.3 3.8-6.3 3.8z" fill="url(#fg)" stroke="none"/>
""",
    "download": """
    <path d="M16 7v12"/>
    <path d="M11 14.5l5 5 5-5"/>
    <path d="M8 25h16"/>
""",
    "confirmation": """
    <path d="M16 6.5l8 3v6c0 4.5-3.2 8.3-8 9.8-4.8-1.5-8-5.3-8-9.8v-6l8-3z"/>
    <path d="M12.2 16.2l2.6 2.6 5-5.2"/>
""",
    "greasyfork": """
    <g transform="translate(4 4)" fill="url(#fg)" stroke="none">
      <path d="M5.89 2.227a.28.28 0 0 1 .266.076l5.063 5.062c.54.54.509 1.652-.031 2.192l8.771 8.77c1.356 1.355-.36 3.097-1.73 1.728l-8.772-8.77c-.54.54-1.651.571-2.191.031l-5.063-5.06c-.304-.304.304-.911.608-.608l3.714 3.713L7.59 8.297 3.875 4.582c-.304-.304.304-.911.607-.607l3.715 3.714 1.067-1.066L5.549 2.91c-.228-.228.057-.626.342-.683ZM12 0C5.374 0 0 5.375 0 12s5.374 12 12 12c6.625 0 12-5.375 12-12S18.625 0 12 0Z"/>
    </g>
""",
    "openuserjs": """
    <path d="M13 7.5c-2 0-2.2 1.5-2.2 3.1v2c0 1.4-.8 2.4-2 2.4 1.2 0 2 1 2 2.4v2c0 1.6.2 3.1 2.2 3.1"/>
    <path d="M19 7.5c2 0 2.2 1.5 2.2 3.1v2c0 1.4.8 2.4 2 2.4-1.2 0-2 1-2 2.4v2c0 1.6-.2 3.1-2.2 3.1"/>
""",
    "steam": """
    <g transform="translate(4 4)" fill="url(#fg)" stroke="none">
      <path d="M11.979 0C5.678 0 .511 4.86.022 11.037l6.432 2.658c.545-.371 1.203-.59 1.912-.59.063 0 .125.004.188.006l2.861-4.142V8.91c0-2.495 2.028-4.524 4.524-4.524 2.494 0 4.524 2.031 4.524 4.527s-2.03 4.525-4.524 4.525h-.105l-4.076 2.911c0 .052.004.105.004.159 0 1.875-1.515 3.396-3.39 3.396-1.635 0-3.016-1.173-3.331-2.727L.436 15.27C1.862 20.307 6.486 24 11.979 24c6.627 0 11.999-5.373 11.999-12S18.605 0 11.979 0zM7.54 18.21l-1.473-.61c.262.543.714.999 1.314 1.25 1.297.539 2.793-.076 3.332-1.375.263-.63.264-1.319.005-1.949s-.75-1.121-1.377-1.383c-.624-.26-1.29-.249-1.878-.03l1.523.63c.956.4 1.409 1.5 1.009 2.455-.397.957-1.497 1.41-2.454 1.012H7.54zm11.415-9.303c0-1.662-1.353-3.015-3.015-3.015-1.665 0-3.015 1.353-3.015 3.015 0 1.665 1.35 3.015 3.015 3.015 1.663 0 3.015-1.35 3.015-3.015zm-5.273-.005c0-1.252 1.013-2.266 2.265-2.266 1.249 0 2.266 1.014 2.266 2.266 0 1.251-1.017 2.265-2.266 2.265-1.253 0-2.265-1.014-2.265-2.265z"/>
    </g>
""",
    "mods-count": """
    <path d="M16 6.5l8.5 4.3L16 15 7.5 10.8 16 6.5z"/>
    <path d="M7.5 10.8v9.5L16 24.6v-9.6"/>
    <path d="M24.5 10.8v9.5L16 24.6"/>
""",
    "subscribers": """
    <circle cx="12.5" cy="12" r="3.2"/>
    <path d="M6.5 24.5c0-3.6 2.7-6.2 6-6.2s6 2.6 6 6.2"/>
    <path d="M19.5 9.2a3 3 0 0 1 0 5.9"/>
    <path d="M21.5 18.8c2.4.7 4 2.7 4 5.7"/>
""",
    "visits": """
    <path d="M5.5 16s3.9-6.5 10.5-6.5S26.5 16 26.5 16s-3.9 6.5-10.5 6.5S5.5 16 5.5 16z"/>
    <circle cx="16" cy="16" r="3.2"/>
""",
    "conversion": """
    <path d="M10.5 21.5l11-11"/>
    <circle cx="11.2" cy="11.2" r="2.6"/>
    <circle cx="20.8" cy="20.8" r="2.6"/>
""",
    "favorites": """
    <path d="M16 25.5l-1.2-1.1C10.2 20 7 17.2 7 13.7 7 10.9 9.2 8.7 12 8.7c1.5 0 3 .8 4 2 .9-1.2 2.4-2 4-2 2.8 0 5 2.2 5 5 0 3.5-3.2 6.3-7.8 10.7L16 25.5z"/>
""",
}

# Per-icon idle motion; None leaves the icon still and lets its parts move.
MOTION = {
    "about": "float",
    "mods": "swing",
    "skills": "twinkle",
    "techs": "float",
    "streak": "breathe",
    "browse": None,
    "website": "breathe",
    "store": "swing",
    "github": "breathe",
    "youtube": "breathe",
    "download": None,
    "confirmation": "breathe",
    "greasyfork": "swing",
    "openuserjs": "float",
    "steam": "swing",
    "mods-count": "cube",
    "subscribers": "float",
    "visits": "blink",
    "conversion": "tilt",
    "favorites": "heartbeat",
}


def icon_extra(name, dur, delay):
    if name == "about":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon > circle {{ animation: about-nod {dur:.2f}s ease-in-out {delay}s infinite; }}
      .icon > path {{ animation: about-body {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes about-nod {{ 0%, 100% {{ transform: translateY(0.6px); }} 50% {{ transform: translateY(-1px); }} }}
    @keyframes about-body {{ 0%, 100% {{ opacity: 0.8; }} 50% {{ opacity: 1; }} }}
"""
    if name == "mods":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon > circle {{ transform-box: fill-box; transform-origin: center; animation: mods-dot {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes mods-dot {{ 0%, 100% {{ opacity: 0.45; transform: scale(0.8); }} 50% {{ opacity: 1; transform: scale(1.15); }} }}
"""
    if name == "techs":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon > path:nth-child(1) {{ animation: bracket-l {dur:.2f}s ease-in-out {delay}s infinite; }}
      .icon > path:nth-child(2) {{ animation: bracket-r {dur:.2f}s ease-in-out {delay}s infinite; }}
      .icon > path:nth-child(3) {{ animation: slash-glow {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes bracket-l {{ 0%, 100% {{ transform: translateX(0); }} 50% {{ transform: translateX(-1.5px); }} }}
    @keyframes bracket-r {{ 0%, 100% {{ transform: translateX(0); }} 50% {{ transform: translateX(1.5px); }} }}
    @keyframes slash-glow {{ 0%, 100% {{ opacity: 0.55; }} 50% {{ opacity: 1; }} }}
"""
    if name == "browse":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon g > rect {{ transform-box: fill-box; transform-origin: center; animation: tile-pulse {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes tile-pulse {{ 0%, 100% {{ transform: scale(1); opacity: 0.78; }} 50% {{ transform: scale(1.14); opacity: 1; }} }}
"""
    if name == "website":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon > ellipse, .icon > path {{ transform-box: fill-box; transform-origin: center; }}
      .icon > ellipse {{ animation: meridian {dur:.2f}s ease-in-out {delay}s infinite; }}
      .icon > path {{ animation: equator {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes meridian {{ 0%, 100% {{ transform: scaleX(0.55); opacity: 0.65; }} 50% {{ transform: scaleX(1.15); opacity: 1; }} }}
    @keyframes equator {{ 0%, 100% {{ transform: scaleX(0.82); opacity: 0.65; }} 50% {{ transform: scaleX(1); opacity: 1; }} }}
"""
    if name == "youtube":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon > path {{ transform-box: fill-box; transform-origin: center; animation: play-pulse {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes play-pulse {{ 0%, 100% {{ transform: scale(0.88); opacity: 0.72; }} 50% {{ transform: scale(1.12); opacity: 1; }} }}
"""
    if name == "download":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon > path:nth-child(1), .icon > path:nth-child(2) {{ animation: arrow-drop {dur:.2f}s ease-in-out {delay}s infinite; }}
      .icon > path:nth-child(3) {{ animation: tray-glow {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes arrow-drop {{ 0%, 100% {{ transform: translateY(-1.6px); }} 50% {{ transform: translateY(1.8px); }} }}
    @keyframes tray-glow {{ 0%, 100% {{ opacity: 0.7; }} 50% {{ opacity: 1; }} }}
"""
    if name == "confirmation":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon > path:nth-child(2) {{ transform-box: fill-box; transform-origin: center; animation: check-pop {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes check-pop {{ 0%, 100% {{ transform: scale(1); opacity: 1; }} 35% {{ transform: scale(0.5); opacity: 0.3; }} 52% {{ transform: scale(1.1); opacity: 1; }} 64% {{ transform: scale(1); }} }}
"""
    if name == "openuserjs":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon > path:nth-child(1) {{ animation: brace-l {dur:.2f}s ease-in-out {delay}s infinite; }}
      .icon > path:nth-child(2) {{ animation: brace-r {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes brace-l {{ 0%, 100% {{ transform: translateX(0); }} 50% {{ transform: translateX(-1.3px); }} }}
    @keyframes brace-r {{ 0%, 100% {{ transform: translateX(0); }} 50% {{ transform: translateX(1.3px); }} }}
"""
    if name == "subscribers":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon > path:nth-of-type(2), .icon > path:nth-of-type(3) {{ animation: neighbor-pulse {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes neighbor-pulse {{ 0%, 100% {{ opacity: 0.55; }} 50% {{ opacity: 1; }} }}
"""
    if name == "visits":
        return f"""    @media (prefers-reduced-motion: no-preference) {{
      .icon > circle {{ transform-box: fill-box; transform-origin: center; animation: pupil-look {dur:.2f}s ease-in-out {delay}s infinite; }}
    }}
    @keyframes pupil-look {{ 0%, 100% {{ transform: translateX(0); }} 25% {{ transform: translateX(1.6px); }} 50% {{ transform: translateX(0); }} 75% {{ transform: translateX(-1.6px); }} }}
"""
    return ""


ICON_DURATION = 4.0
GLINT_DURATION = 5.2


def icon_css(name):
    dur = ICON_DURATION
    delay = 0.0
    glint_dur = GLINT_DURATION
    glint_delay = 0.0
    motion = MOTION.get(name, "float")
    motion_rule = (
        f"      .icon {{ animation: {motion} {dur:.2f}s ease-in-out {delay}s infinite; }}\n"
        if motion
        else ""
    )
    extra = icon_extra(name, dur, delay)
    return f"""  <style>
    .halo, .icon {{ transform-box: fill-box; transform-origin: center; }}
    .halo {{ opacity: .55; }}
    .glint {{ opacity: 0; }}
    @media (prefers-reduced-motion: no-preference) {{
      .halo {{ animation: halo {dur:.2f}s ease-in-out {delay}s infinite; }}
{motion_rule}      .glint {{ animation: glint {glint_dur:.2f}s cubic-bezier(0.33, 1, 0.68, 1) {glint_delay}s infinite; }}
    }}
    @keyframes halo {{ 0%, 100% {{ opacity: .25; transform: scale(.82); }} 50% {{ opacity: .95; transform: scale(1.16); }} }}
    @keyframes float {{ 0%, 100% {{ transform: translateY(1.3px) scale(.98); }} 50% {{ transform: translateY(-1.6px) scale(1.03); }} }}
    @keyframes breathe {{ 0%, 100% {{ transform: scale(.94); opacity: 1; }} 50% {{ transform: scale(1.12); opacity: .86; }} }}
    @keyframes twinkle {{ 0%, 100% {{ transform: rotate(-12deg) scale(.9); opacity: .85; }} 50% {{ transform: rotate(12deg) scale(1.18); opacity: 1; }} }}
    @keyframes swing {{ 0%, 100% {{ transform: rotate(-6deg); }} 50% {{ transform: rotate(6deg); }} }}
    @keyframes tilt {{ 0%, 100% {{ transform: rotate(-5deg); }} 50% {{ transform: rotate(5deg); }} }}
    @keyframes cube {{ 0%, 100% {{ transform: translateY(1.2px) rotate(-4deg); }} 50% {{ transform: translateY(-1.6px) rotate(4deg); }} }}
    @keyframes heartbeat {{ 0%, 100% {{ transform: scale(1); }} 14% {{ transform: scale(1.16); }} 28% {{ transform: scale(1); }} 42% {{ transform: scale(1.1); }} 56% {{ transform: scale(1); }} }}
    @keyframes blink {{ 0%, 40%, 52%, 100% {{ transform: scaleY(1); }} 46% {{ transform: scaleY(.18); }} }}
    @keyframes glint {{
      0% {{ opacity: 0; transform: translateX(0) skewX(-20deg); }}
      2% {{ opacity: 1; }}
      14% {{ opacity: 1; transform: translateX(64px) skewX(-20deg); }}
      15%, 100% {{ opacity: 0; transform: translateX(64px) skewX(-20deg); }}
    }}
{extra}  </style>"""


TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32" role="img" aria-hidden="true">
{style}
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1220"/>
      <stop offset="1" stop-color="#0f172a"/>
    </linearGradient>
    <linearGradient id="fg" gradientUnits="userSpaceOnUse" x1="4" y1="4" x2="28" y2="28">
      <stop offset="0" stop-color="#2dd4bf"/>
      <stop offset="1" stop-color="#60a5fa"/>
    </linearGradient>
    <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#2dd4bf" stop-opacity="0.38"/>
      <stop offset="1" stop-color="#2dd4bf" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="glint" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#2dd4bf" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#ffffff" stop-opacity="0.38"/>
      <stop offset="1" stop-color="#60a5fa" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="tile"><rect x="0.5" y="0.5" width="31" height="31" rx="8"/></clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="31" height="31" rx="8" fill="url(#bg)" stroke="#1e293b"/>
  <ellipse class="halo" cx="16" cy="16" rx="11" ry="11" fill="url(#halo)"/>
  <g class="icon" fill="none" stroke="url(#fg)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
{icon}  </g>
  <g clip-path="url(#tile)">
    <rect class="glint" x="-16" y="0" width="12" height="32" fill="url(#glint)"/>
  </g>
</svg>
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, icon in ICONS.items():
        (OUT / f"{name}.svg").write_text(
            TEMPLATE.format(style=icon_css(name), icon=icon.lstrip("\n")), encoding="utf-8"
        )
        print(f"wrote assets/icons/{name}.svg")
    link_template = TEMPLATE.replace('stroke-width="1.8"', 'stroke-width="2.2"')
    for name, icon in LINK_ICONS.items():
        (OUT / f"{name}.svg").write_text(
            link_template.format(style=icon_css(name), icon=icon.lstrip("\n")), encoding="utf-8"
        )
        print(f"wrote assets/icons/{name}.svg")


if __name__ == "__main__":
    main()
