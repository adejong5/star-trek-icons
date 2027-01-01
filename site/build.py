#!/usr/bin/env python3
"""Build the documentation site into _site/.

    python3 site/build.py

Everything comes from files that already exist: the icons from the pack in dist/,
the groups from gallery/build.py, the credits from CREDITS.md and the license and
disclaimer from README.md. GitHub runs this on each push to main.
"""
import html
import json
import random
import re
import shutil
import sys
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUTPUT = ROOT / "_site"
REPO = "https://github.com/adejong5/star-trek-icons"

sys.path.insert(0, str(ROOT / "gallery"))
sys.dont_write_bytecode = True
from build import GROUPS  # noqa: E402

# Shown on the filter buttons. A group that is not here uses its full name.
SHORT = {
    "Starfleet and the Federation": "Starfleet",
    "Ships and stations": "Ships",
    "Other powers": "Powers",
    "Characters and species": "Species",
    "Gestures and gear": "Gear",
}

# Names that cannot be worked out from the file name. New icons rarely need one.
TITLES = {
    "daystrom-institute": "Daystrom Institute",
    "deep-space-nine": "Deep Space Nine",
    "delta-flyer": "Delta Flyer",
    "klingon-bat-leth": "Klingon bat'leth",
    "klingon-bird-of-prey": "Klingon Bird-of-Prey",
    "klingon-d7": "Klingon D7",
    "romulan-warbird": "Romulan Warbird",
    "shuttlecraft-galileo": "Shuttlecraft Galileo",
    "shuttlecraft-type-15": "Shuttlecraft Type 15",
}

# The glow behind an icon: the first pattern found in its name wins.
GLOWS = [
    ("klingon", "#8a1616"), ("borg", "#145235"), ("romulan", "#1f5f56"),
    ("vulcan|daystrom", "#83401a"), ("andorian", "#1d569a"), ("ferengi", "#8f4d0e"),
    ("cardassian|deep-space", "#654021"), ("bajor", "#8c3430"),
    ("dominion|trill", "#583484"), ("data|phaser|live-long", "#625114"),
    ("uss-|shuttlecraft|delta-flyer", "#2b4f70"), ("", "#1e449b"),
]

# Spook allows 16 KB for an icon, measured after it has cleaned the svg.
TOO_DETAILED_FOR_SPOOK = {"delta-flyer", "federation-full", "human-face", "romulan-warbird"}


def title(name):
    if name in TITLES:
        return TITLES[name]
    words = re.sub(r"-(outline|solid)$", r", \1", name)
    ship = re.fullmatch(r"uss-([a-z]+)-(ncc|nx)-(\d+)(?:-([a-z]))?(, .*)?", words)
    if ship:
        letter = f"-{ship[4].upper()}" if ship[4] else ""
        return f"{ship[1].title()} {ship[2].upper()}-{ship[3]}{letter}{ship[5] or ''}"
    words = words.replace("-", " ")
    return words[0].upper() + words[1:]


def markdown(text):
    """Turn the little markdown that the credits and README paragraphs use into html."""
    def link(match):
        label, url = match.groups()
        if url.endswith("README.md#disclaimer"):
            url = "#disclaimer"
        elif not re.match(r"https?://|#", url):
            url = f"{REPO}/blob/main/{url}"
        return f'<a href="{url}">{label}</a>'

    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"`([^`]+)`", lambda m: title(m[1]) if m[1] in NAMES else f"<code>{m[1]}</code>", text)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)


def paragraph(text, start):
    """Return the paragraph that begins with the given words."""
    found = re.search(rf"^{re.escape(start)}.*$", text, re.M)
    if not found:
        raise ValueError(f'no paragraph starts with "{start}"')
    return found.group()


def section(text, heading):
    """Return the paragraphs under a top-level heading."""
    found = re.search(rf"^# {re.escape(heading)}\n(.*?)(?=^# |\Z)", text, re.M | re.S)
    if not found:
        raise ValueError(f'no "{heading}" section')
    return [p for p in found[1].strip().split("\n\n") if p]


def read_credits(text):
    """Return the creator, license and source of every icon in the credits table."""
    credits = {}
    for row in re.findall(r"^\| `([a-z0-9-]+)` \| (.+) \|$", text, re.M):
        name, (creator, license_, source) = row[0], row[1].split(" | ")
        creator, _, note = creator.partition(". ")
        creator, _, adapted = creator.partition(", adapted by ")
        place, _, person = creator.partition(" / ")
        notes = [f"Adapted by {adapted}."] if adapted else []
        credits[name] = {
            "place": place, "person": person, "license": license_, "source": source,
            "notes": notes + ([note] if note else []),
        }
    return credits


def read_icons():
    """Return the drawing of every icon in the pack."""
    pack = (ROOT / "dist" / "star-trek-icons.js").read_text(encoding="utf-8")
    start = re.search(r"const ICONS = ", pack).end()
    return json.JSONDecoder().raw_decode(pack, start)[0]


def drawing(name):
    icon = ICONS[name]
    return f'<svg viewBox="{icon["viewBox"]}" aria-hidden="true"><path d="{icon["path"]}"/></svg>'


def plain(text):
    return re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)


def short_license(name):
    return CREDITS[name]["license"].split(" (")[0] if name in CREDITS else "CC BY 4.0"


def tile(name, group):
    credit = CREDITS.get(name)
    by = f"{credit['place']} / {plain(credit['person'])}" if credit else "Andrew DeJong"
    glow = next(color for pattern, color in GLOWS if re.search(pattern, name))
    spook = " data-no-spook" if name in TOO_DETAILED_FOR_SPOOK else ""
    return (
        f'<li><a class="tile" href="#{name}" data-group="{group}" data-glow="{glow}"'
        f' data-by="{html.escape(by)}, {short_license(name)}"{spook}>'
        f"{drawing(name)}<span>{title(name)}</span></a></li>"
    )


def credited(name, links):
    credit = CREDITS[name]
    license_ = short_license(name)
    rest = credit["license"][len(license_):]
    source, link, more = re.match(r"(\[[^\]]+\]\()([^)]+\))(.*)", credit["source"]).groups()
    notes = credit["notes"]
    if more.startswith(". "):  # A new sentence goes on its own line.
        notes, more = [*notes, more[2:]], ""
    notes = "".join(f"<span>{markdown(note)}</span>" for note in notes)
    return (
        f'<li class="{"wide" if notes else ""}">{drawing(name)}<strong>{title(name)}</strong>'
        f'<span><a href="{links[license_]}">{license_}</a>{rest}</span>'
        f"<span>{markdown(source + link + more)}</span>{notes}</li>"
    )


def creators(links):
    """Return the credits by creator, the one with the most icons first."""
    people = {}
    for name in CREDITS:
        people.setdefault((CREDITS[name]["place"], CREDITS[name]["person"]), []).append(name)
    out = []
    for (place, person), names in sorted(people.items(), key=lambda item: -len(item[1])):
        names.sort(key=lambda name: bool(CREDITS[name]["notes"]))
        out.append(
            f'<section class="{"few" if len(names) < 3 else ""}"><h3>{markdown(person)}</h3><p>{place}</p>'
            f'<ul class="credited">{"".join(credited(name, links) for name in names)}</ul></section>'
        )
    return "\n".join(out)


def totals():
    """Return a sentence with the number of icons under each license."""
    licenses = [short_license(name) for name in NAMES]
    parts = []
    for license_ in sorted(set(licenses), key=lambda value: -licenses.count(value)):
        count = licenses.count(license_)
        where = "in the public domain" if license_ == "Public domain" else license_
        parts.append(f"{count} {'is' if count == 1 else 'are'} {where}")
    parts[0] = parts[0].replace(" ", " icons ", 1)
    return ", ".join(parts[:-1]) + f" and {parts[-1]}."


def stars():
    rng = random.Random(11)
    return "".join(
        f'<circle cx="{rng.randrange(1280)}" cy="{rng.randrange(70, 560)}" r="{rng.choice([.7, .9, 1.1, 1.7])}"/>'
        for _ in range(120)
    )


def check():
    problems = [f"{n}: in StarTrek/ but not in the pack, run `uv run pack/build.py`" for n in sorted(FILES - ICONS.keys())]
    problems += [f"{n}: in the pack but not in StarTrek/, run `uv run pack/build.py`" for n in sorted(ICONS.keys() - FILES)]
    problems += [f"{n}: not in a group in gallery/build.py" for n in sorted(FILES - set(NAMES))]
    problems += [f"{n}: listed in gallery/build.py but not in StarTrek/" for n in sorted(set(NAMES) - FILES)]
    problems += [f"{n}: in CREDITS.md but not in StarTrek/" for n in sorted(CREDITS.keys() - FILES)]
    if problems:
        sys.exit("\n".join(problems))


def main():
    check()
    links = dict(re.findall(r"\[([^\]]+)\]\(([^)]+)\)", paragraph(CREDITS_MD, "License texts:")))
    links["Public domain"] = links["Public Domain Mark 1.0"]
    groups = list(GROUPS.items())
    filters = [("All icons", len(NAMES), "")]
    filters += [(SHORT.get(name, name), len(icons), name) for name, icons in groups]
    own = [name for name in NAMES if name not in CREDITS]
    rights = paragraph(CREDITS_MD, "These licenses cover only").replace(" See the [disclaimer](README.md#disclaimer).", "")

    values = {
        "repo": REPO,
        "total": len(NAMES),
        "stars": stars(),
        "filters": "".join(
            f'<button type="button" data-filter="{group}" aria-pressed="{str(not group).lower()}">{name} <span>{count}</span></button>'
            for name, count, group in filters
        ),
        "tiles": "\n".join(tile(name, group) for group, names in groups for name in names),
        "totals": totals(),
        "badge": drawing("starfleet-star-badge"),
        "own_text": markdown(paragraph(CREDITS_MD, "Star Trek Icons ©")),
        "own_icons": "\n".join(f"<li>{drawing(name)}<span>{title(name)}</span></li>" for name in own),
        "others_text": markdown(paragraph(CREDITS_MD, "These were scaled")),
        "creators": creators(links),
        "code_text": markdown(section(README, "License")[0]),
        "disclaimer": "\n".join(f"<p>{markdown(p)}</p>" for p in [*section(README, "Disclaimer"), rights]),
    }

    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    shutil.copytree(SITE / "assets", OUTPUT)
    for page in ("index.html", "credits.html"):
        text = Template((SITE / page).read_text(encoding="utf-8")).substitute(values)
        (OUTPUT / page).write_text(text, encoding="utf-8")
    icon = ICONS["starfleet-star-badge"]
    (OUTPUT / "favicon.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 32 32"><rect x="-4" y="-4" width="32" height="32" rx="7" '
        f'fill="#1e449b"/><path fill="#fff" d="{icon["path"]}"/></svg>\n', encoding="utf-8")
    print(f"Built the site with {len(NAMES)} icons in {OUTPUT.name}/")


README = (ROOT / "README.md").read_text(encoding="utf-8")
CREDITS_MD = (ROOT / "CREDITS.md").read_text(encoding="utf-8")
FILES = {path.stem for path in (ROOT / "StarTrek").glob("*.svg")}
NAMES = [name for names in GROUPS.values() for name in names]
ICONS = read_icons()
CREDITS = read_credits(CREDITS_MD)

if __name__ == "__main__":
    main()
