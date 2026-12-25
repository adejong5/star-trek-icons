#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["skia-pathops==0.9.2", "svgelements==1.9.6"]
# ///
"""Rebuild dist/star-trek-icons.js, the icon pack for Home Assistant.

Run this after adding, renaming or changing an icon in StarTrek/:

    uv run pack/build.py

Home Assistant draws an icon as one path with the nonzero fill rule and no
transforms, so each svg is reduced to that here. Its creator and license are
copied into the comment at the top of the pack.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pathops
from svgelements import Arc, Close, CubicBezier, Line, Matrix, Move, QuadraticBezier
from svgelements import Path as SvgPath

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "StarTrek"
LOADER = ROOT / "pack" / "loader.js"
OUTPUT = ROOT / "dist" / "star-trek-icons.js"

SVG = "{http://www.w3.org/2000/svg}"
CC = "{http://creativecommons.org/ns#}"
DC = "{http://purl.org/dc/elements/1.1/}"
RDF = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}"
SKIPPED = {SVG + "title", SVG + "desc", SVG + "metadata", SVG + "defs"}


def shapes(element, matrix=Matrix(), rule="nonzero", fill=""):
    """Yield (path, fill rule) for every filled path, transforms applied."""
    if element.tag in SKIPPED:
        return
    if element.tag not in (SVG + "svg", SVG + "g", SVG + "switch", SVG + "path"):
        raise ValueError(f"cannot draw <{element.tag.split('}')[-1]}>, convert it to a path")
    if element.get("style") or element.get("stroke", "none") != "none":
        raise ValueError("cannot draw styles or strokes, convert them to a filled path")
    rule = element.get("fill-rule", rule)
    fill = element.get("fill", fill)
    if element.get("transform"):
        matrix = Matrix(element.get("transform")) * matrix
    if element.tag == SVG + "path" and fill != "none":
        path = SvgPath(element.get("d")) * matrix
        path.reify()
        yield path, rule
    for child in element:
        yield from shapes(child, matrix, rule, fill)


def to_skia(path, rule):
    fill = pathops.FillType.EVEN_ODD if rule == "evenodd" else pathops.FillType.WINDING
    out = pathops.Path(fillType=fill)
    for part in path:
        if isinstance(part, Move):
            out.moveTo(*part.end)
        elif isinstance(part, Close):
            out.close()
        elif isinstance(part, Line):
            out.lineTo(*part.end)
        elif isinstance(part, CubicBezier):
            out.cubicTo(*part.control1, *part.control2, *part.end)
        elif isinstance(part, QuadraticBezier):
            out.quadTo(*part.control, *part.end)
        elif isinstance(part, Arc):
            for curve in part.as_cubic_curves():
                out.cubicTo(*curve.control1, *curve.control2, *curve.end)
    return out


def number(value):
    return f"{value:.4f}".rstrip("0").rstrip(".").replace("-0.", "-.").removeprefix("0") or "0"


def path_data(path):
    commands = {"moveTo": "M", "lineTo": "L", "curveTo": "C", "closePath": "Z", "endPath": ""}
    out = []
    for verb, points in path.segments:
        if verb == "qCurveTo":
            if points[-1] is None:
                # An outline of curves only has no start point: use one halfway.
                start = tuple((a + b) / 2 for a, b in zip(points[-2], points[0]))
                points = (*points[:-1], start)
                out.append("M" + " ".join(number(n) for n in start))
            # Points between two control points are implied: halfway between them.
            for i, control in enumerate(points[:-1]):
                last = i == len(points) - 2
                end = points[-1] if last else [(a + b) / 2 for a, b in zip(control, points[i + 1])]
                out.append("Q" + " ".join(number(n) for n in (*control, *end)))
        else:
            out.append(commands[verb] + " ".join(number(n) for point in points for n in point))
    return "".join(out)


def read(file):
    svg = ET.parse(file).getroot()
    drawn = [to_skia(path, rule) for path, rule in shapes(svg)]
    if not drawn:
        raise ValueError("nothing to draw")
    result = drawn[0]
    # Join shapes as they look, so overlaps and even-odd holes come out right.
    if len(drawn) > 1 or result.fillType == pathops.FillType.EVEN_ODD:
        result = pathops.Path()
        pathops.union([simplified(path) for path in drawn], result.getPen())
    creator = svg.findtext(f".//{DC}creator/{CC}Agent/{DC}title")
    license_tag = svg.find(f".//{CC}Work/{CC}license")
    if not creator or license_tag is None:
        raise ValueError("no creator or license in the metadata")
    source = svg.findtext(f".//{CC}Work/{DC}source")
    credit = ", ".join(filter(None, [creator, license_tag.get(RDF + "resource"), source]))
    return {"path": path_data(result), "viewBox": svg.get("viewBox")}, credit


def simplified(path):
    path.simplify(fix_winding=True)
    return path


def main():
    icons, credits, problems = {}, [], []
    for file in sorted(ICONS.glob("*.svg")):
        try:
            icons[file.stem], credit = read(file)
            credits.append(f" * {file.stem}: {credit}".replace("*/", ""))
        except ValueError as err:
            problems.append(f"{file.name}: {err}")
        if not re.fullmatch(r"[a-z0-9-]+", file.stem):
            problems.append(f"{file.name}: use lower case letters, digits and hyphens")
    if problems:
        sys.exit("\n".join(problems))

    data = ",\n".join(f"  {json.dumps(name)}: {json.dumps(icon)}" for name, icon in icons.items())
    text = (
        "/*\n * Star Trek Icons: https://github.com/adejong5/star-trek-icons\n"
        " * Built by pack/build.py, do not edit. See NOTICE, CREDITS.md and the disclaimer in README.md.\n"
        " * Creator, license and source of each icon, converted to a single path here:\n *\n"
        + "\n".join(credits) + "\n */\n"
        + LOADER.read_text(encoding="utf-8").replace("/* ICONS */", "\n" + data + "\n")
    )
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"Built the pack with {len(icons)} icons")


if __name__ == "__main__":
    main()
