#!/usr/bin/env python3
"""Rebuild the icon gallery in README.md.

Run this after adding, renaming or changing an icon in StarTrek/:

    python3 gallery/build.py

The icons have no color of their own, so they would be black on black in
GitHub's dark mode. Each preview puts the icon in white on a dark tile with a
glow, like the viewscreen on the documentation site.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "StarTrek"
PREVIEWS = ROOT / "gallery"
README = ROOT / "README.md"
START, END = "<!-- gallery:start -->", "<!-- gallery:end -->"
COLUMNS = 2  # Three do not fit on a phone, and GitHub then shrinks the tiles unevenly.

# A new icon must be added to one of these groups.
GROUPS = {
    "Starfleet and the Federation": [
        "starfleet-badge", "starfleet-badge-outline", "starfleet-delta",
        "starfleet-star", "starfleet-star-outline", "starfleet-command-star",
        "starfleet-star-badge", "starfleet-star-badge-outline",
        "federation-full", "federation-sparse", "daystrom-institute",
    ],
    "Ships and stations": [
        "uss-enterprise-nx-01-solid", "uss-enterprise-ncc-1701",
        "uss-enterprise-ncc-1701-solid", "uss-enterprise-ncc-1701-a",
        "uss-enterprise-ncc-1701-b", "uss-enterprise-ncc-1701-d",
        "uss-enterprise-ncc-1701-e",
        "uss-defiant-nx-74205", "uss-voyager-ncc-74656",
        "miranda-class",
        "delta-flyer", "shuttlecraft-galileo", "shuttlecraft-type-15",
        "deep-space-nine", "klingon-bird-of-prey", "klingon-d7", "romulan-warbird",
        "borg-cube", "borg-sphere",
    ],
    "Other powers": [
        "andorian-empire", "bajor", "borg-collective", "cardassian-union",
        "dominion", "ferengi-alliance", "klingon-empire",
    ],
    "Characters and species": [
        "andorian-face", "borg-drone", "data", "ferengi-face", "human-face",
        "klingon-face", "romulan-face", "trill-face", "vulcan-face",
    ],
    "Gestures and gear": [
        "live-long-and-prosper-outline", "live-long-and-prosper-solid",
        "phaser", "klingon-bat-leth",
    ],
}

# The glow behind an icon: the first pattern found in its name wins.
GLOWS = [
    ("klingon", "#8a1616"), ("borg", "#145235"), ("romulan", "#1f5f56"),
    ("vulcan|daystrom", "#83401a"), ("andorian", "#1d569a"), ("ferengi", "#8f4d0e"),
    ("cardassian|deep-space", "#654021"), ("bajor", "#8c3430"),
    ("dominion|trill", "#583484"), ("data|phaser|live-long", "#625114"),
    ("uss-|miranda|shuttlecraft|delta-flyer", "#2b4f70"), ("", "#1e449b"),
]


def glow(name):
    return next(color for pattern, color in GLOWS if re.search(pattern, name))


def preview(name, svg):
    """Return the icon, metadata included, in white on a glowing tile."""
    svg = svg[re.search(r"<svg\b", svg).start():].strip()
    tag = re.match(r"<svg\b[^>]*>", svg).group()
    inner = re.sub(r'\s(?:width|height|x|y)="[^"]*"', "", tag)
    inner = inner.replace("<svg", '<svg x="12" y="12" width="72" height="72"', 1)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">'
        '<radialGradient id="tile-glow" cx=".5" cy=".42" r=".85">'
        f'<stop stop-color="{glow(name)}"/><stop offset="1" stop-color="#07080a"/></radialGradient>'
        '<rect width="96" height="96" fill="url(#tile-glow)"/>'
        f'<g fill="#fff">{inner}{svg[len(tag):]}</g></svg>\n'
    )


def table(names):
    lines = ["<table>"]
    for i in range(0, len(names), COLUMNS):
        lines.append("<tr>")
        for name in names[i:i + COLUMNS]:
            lines.append(
                f'<td align="center" valign="top" width="420"><img src="gallery/{name}.svg" width="96" height="96" '
                f'alt="{name}"><br><code>{name}</code></td>'
            )
        lines.append("</tr>")
    lines.append("</table>")
    return "\n".join(lines)


def main():
    icons = {path.stem: path for path in ICONS.glob("*.svg")}
    grouped = [name for names in GROUPS.values() for name in names]
    problems = [f"{n}: not in a group in gallery/build.py" for n in sorted(icons.keys() - set(grouped))]
    problems += [f"{n}: listed in gallery/build.py but not in StarTrek/" for n in sorted(set(grouped) - icons.keys())]
    problems += [f"{n}: listed more than once" for n in sorted({n for n in grouped if grouped.count(n) > 1})]
    if problems:
        sys.exit("\n".join(problems))

    readme = README.read_text(encoding="utf-8")
    if START not in readme or END not in readme:
        sys.exit(f"README.md needs the {START} and {END} markers")

    for old in PREVIEWS.glob("*.svg"):
        if old.stem not in icons:
            old.unlink()
    for name, path in icons.items():
        (PREVIEWS / f"{name}.svg").write_text(preview(name, path.read_text(encoding="utf-8")), encoding="utf-8")

    body = "\n\n".join(f"### {title}\n\n{table(names)}" for title, names in GROUPS.items())
    before, rest = readme.split(START, 1)
    after = rest.split(END, 1)[1]
    README.write_text(f"{before}{START}\n{body}\n{END}{after}", encoding="utf-8")
    print(f"Built the gallery with {len(icons)} icons")


if __name__ == "__main__":
    main()
