#!/usr/bin/env python3
"""Publish a GitHub release if the icon pack changed since the last one.

.github/workflows/release.yml runs this on each push to main. To see what it
would publish, without publishing it:

    python3 pack/release.py --dry-run

The version number follows from the icons: removing or renaming one raises the
first number, adding one the second, and any other change to the pack the third.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = "dist/star-trek-icons.js"
FIRST = "1.0.0"
SITE = "https://adejong5.github.io/star-trek-icons/"


def run(*command):
    return subprocess.run(command, cwd=ROOT, check=True, stdout=subprocess.PIPE, encoding="utf-8").stdout


def icons(pack):
    """Return the icons in a pack, which has one on each line."""
    found = dict(re.findall(r'^  "([a-z0-9-]+)": (\{.*\}),?$', pack, re.MULTILINE))
    if not found:
        sys.exit(f"No icons found in {PACK}")
    return found


def next_release(last, old_pack, new_pack):
    """Return the version and notes of the next release, or None if nothing changed."""
    if old_pack == new_pack:
        return None
    old, new = icons(old_pack), icons(new_pack)
    added = sorted(new.keys() - old.keys())
    removed = sorted(old.keys() - new.keys())
    changed = sorted(name for name in new.keys() & old.keys() if new[name] != old[name])

    major, minor, patch = (int(number) for number in last.removeprefix("v").split("."))
    if removed:
        version = f"{major + 1}.0.0"
    elif added:
        version = f"{major}.{minor + 1}.0"
    else:
        version = f"{major}.{minor}.{patch + 1}"

    notes = [
        f"**{title}:** " + ", ".join(f"`{name}`" for name in names)
        for title, names in (("Added", added), ("Changed", changed), ("Removed", removed))
        if names
    ]
    return version, "\n\n".join(notes or ["Changes to the icon pack. The icons look the same."])


def main():
    new_pack = (ROOT / PACK).read_text(encoding="utf-8")
    releases = json.loads(run(
        "gh", "release", "list", "--exclude-drafts", "--exclude-pre-releases",
        "--limit", "1", "--json", "tagName",
    ))
    if releases:
        last = releases[0]["tagName"]
        release = next_release(last, run("git", "show", f"{last}:{PACK}"), new_pack)
        if not release:
            print(f"The icon pack is the same as in {last}, nothing to release")
            return
        version, notes = release
    else:
        version = FIRST
        notes = f"The first release of the icon pack, with {len(icons(new_pack))} icons."

    notes += f"\n\nSee every icon on the [Star Trek Icons site]({SITE})."
    print(f"Release {version}\n\n{notes}")
    if "--dry-run" not in sys.argv:
        commit = run("git", "rev-parse", "HEAD").strip()
        print(run("gh", "release", "create", version, "--target", commit, "--title", version, "--notes", notes))


if __name__ == "__main__":
    main()
