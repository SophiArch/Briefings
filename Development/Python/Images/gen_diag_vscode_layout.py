#!/usr/bin/env python3
"""VS Code window layout: a simplified wireframe showing the five main areas.

Run from anywhere: `python3 gen_diag_vscode_layout.py`
Regenerates diag_vscode_layout.svg in this same Images/ folder.
"""

import os

W, H = 1200, 620
BG = "#282a36"
FILL = "#44475a"
TXT = "#f8f8f2"
DIM = "#6272a4"

C_ACTIVITY = "#ffb86c"  # orange
C_SIDEBAR = "#8be9fd"  # cyan
C_EDITOR = "#50fa7b"  # green
C_PANEL = "#ff79c6"  # pink
C_STATUS = "#bd93f9"  # purple

FONT = 'font-family="Helvetica, Arial, sans-serif"'


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def area(x, y, w, h, stroke, title, sub=None, title_y=None):
    """A labelled box; title is centred unless title_y is given."""
    cx = x + w / 2
    ty = title_y if title_y is not None else y + h / 2 + (-6 if sub else 10)
    parts = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{FILL}" '
        f'stroke="{stroke}" stroke-width="3"/>',
        f'  <text x="{cx}" y="{ty}" fill="{stroke}" font-size="28" font-weight="bold" '
        f'{FONT} text-anchor="middle">{esc(title)}</text>',
    ]
    if sub:
        parts.append(
            f'  <text x="{cx}" y="{ty + 32}" fill="{TXT}" font-size="20" {FONT} '
            f'text-anchor="middle">{esc(sub)}</text>'
        )
    return "\n".join(parts)


def main():
    out = []
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
               f'viewBox="0 0 {W} {H}">')
    out.append(f'  <rect width="{W}" height="{H}" fill="{BG}"/>')

    # Window frame and title bar
    out.append(f'  <rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="12" '
               f'fill="none" stroke="{DIM}" stroke-width="2"/>')
    for i, c in enumerate(["#ff5555", "#f1fa8c", "#50fa7b"]):
        out.append(f'  <circle cx="{36 + i * 24}" cy="34" r="7" fill="{c}"/>')
    out.append(f'  <text x="{W / 2}" y="41" fill="{TXT}" font-size="20" {FONT} '
               f'text-anchor="middle" opacity="0.7">Command Palette: Ctrl/Cmd + Shift + P</text>')

    top, bottom = 60, 560  # content area between title bar and status bar

    # Activity Bar: narrow, vertical label
    out.append(f'  <rect x="20" y="{top}" width="70" height="{bottom - top}" rx="8" '
               f'fill="{FILL}" stroke="{C_ACTIVITY}" stroke-width="3"/>')
    icons = ["Files", "Find", "Git", "Debug", "Ext"]
    for i, label in enumerate(icons):
        y = top + 40 + i * 62
        out.append(f'  <text x="55" y="{y}" fill="{TXT}" font-size="15" {FONT} '
                   f'text-anchor="middle">{label}</text>')
    cy = 455  # centre of the empty space below the icons
    out.append(f'  <text x="55" y="{cy + 9}" fill="{C_ACTIVITY}" font-size="26" '
               f'font-weight="bold" {FONT} text-anchor="middle" '
               f'transform="rotate(-90 55 {cy})">Activity Bar</text>')

    # Side Bar
    out.append(area(100, top, 270, bottom - top, C_SIDEBAR, "Side Bar",
                    "your files and folders"))

    # Editor
    out.append(area(380, top, 800, 300, C_EDITOR, "Editor", "write code here, one tab per file"))

    # Panel
    out.append(area(380, top + 310, 800, bottom - top - 310, C_PANEL, "Panel",
                    "Terminal · Problems · Debug Console"))

    # Status Bar
    out.append(f'  <rect x="20" y="570" width="{W - 40}" height="34" rx="6" fill="{FILL}" '
               f'stroke="{C_STATUS}" stroke-width="3"/>')
    out.append(f'  <text x="40" y="594" fill="{C_STATUS}" font-size="20" font-weight="bold" '
               f'{FONT}>Status Bar</text>')
    out.append(f'  <text x="{W - 40}" y="594" fill="{TXT}" font-size="20" {FONT} '
               f'text-anchor="end">Python 3.14 (.venv) · errors · line/column</text>')

    out.append("</svg>")

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "diag_vscode_layout.svg")
    with open(path, "w") as f:
        f.write("\n".join(out) + "\n")
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
