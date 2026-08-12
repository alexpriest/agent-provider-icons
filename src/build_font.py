#!/usr/bin/env python3
"""Build a compact provider-logo font for terminal window titles."""

from __future__ import annotations

import argparse
import xml.etree.ElementTree as ET
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path


ROOT = Path(__file__).resolve().parent.parent
UNITS_PER_EM = 1000
ADVANCE_WIDTH = 900
ICON_BOX = 680
ICON_BOTTOM = 10
REPRODUCIBLE_TIMESTAMP = 2082844800  # 1970-01-01 in OpenType's 1904 epoch.

GLYPHS = {
    "openai": {"codepoint": 0xE900, "source": "openai.svg"},
    "anthropic": {"codepoint": 0xE901, "source": "anthropic.svg"},
    "gemini": {"codepoint": 0xE902, "source": "gemini.svg"},
}


def empty_glyph():
    return TTGlyphPen(None).glyph()


def read_svg(source: Path) -> tuple[str, tuple[float, float, float, float]]:
    root = ET.parse(source).getroot()
    view_box = root.attrib.get("viewBox")
    if not view_box:
        raise ValueError(f"{source}: missing viewBox")

    values = tuple(float(value) for value in view_box.replace(",", " ").split())
    if len(values) != 4 or values[2] <= 0 or values[3] <= 0:
        raise ValueError(f"{source}: invalid viewBox {view_box!r}")

    paths = [element.attrib["d"] for element in root.iter() if element.tag.endswith("path") and element.attrib.get("d")]
    if len(paths) != 1:
        raise ValueError(f"{source}: expected exactly one path, found {len(paths)}")
    return paths[0], values


def logo_glyph(source: Path):
    path_data, (x, y, width, height) = read_svg(source)
    scale = ICON_BOX / max(width, height)
    rendered_width = width * scale
    rendered_height = height * scale

    translate_x = (ADVANCE_WIDTH - rendered_width) / 2 - x * scale
    translate_y = ICON_BOTTOM + (ICON_BOX - rendered_height) / 2 + (y + height) * scale

    glyph_pen = TTGlyphPen(None)
    quadratic_pen = Cu2QuPen(glyph_pen, max_err=1.0, reverse_direction=False)
    transform_pen = TransformPen(
        quadratic_pen,
        (scale, 0, 0, -scale, translate_x, translate_y),
    )
    parse_path(path_data, transform_pen)
    return glyph_pen.glyph()


def build(output: Path) -> None:
    glyph_order = [".notdef", "space", *GLYPHS]
    glyphs = {".notdef": empty_glyph(), "space": empty_glyph()}
    glyphs.update(
        {
            name: logo_glyph(ROOT / "src" / "icons" / data["source"])
            for name, data in GLYPHS.items()
        }
    )

    builder = FontBuilder(UNITS_PER_EM, isTTF=True)
    builder.setupGlyphOrder(glyph_order)
    builder.setupCharacterMap({data["codepoint"]: name for name, data in GLYPHS.items()})
    builder.setupGlyf(glyphs)
    builder.setupHorizontalMetrics({name: (ADVANCE_WIDTH, 0) for name in glyph_order})
    builder.setupHorizontalHeader(ascent=800, descent=-200)
    builder.setupNameTable(
        {
            "familyName": "Agent Provider Icons",
            "styleName": "Regular",
            "uniqueFontIdentifier": "Agent Provider Icons Regular 1.0",
            "fullName": "Agent Provider Icons Regular",
            "psName": "AgentProviderIcons-Regular",
            "version": "Version 1.000",
        }
    )
    builder.setupOS2(
        sTypoAscender=800,
        sTypoDescender=-200,
        sTypoLineGap=0,
        usWinAscent=800,
        usWinDescent=200,
        sxHeight=500,
        sCapHeight=700,
    )
    builder.setupPost()
    builder.setupMaxp()

    builder.font.recalcTimestamp = False
    builder.font["head"].created = REPRODUCIBLE_TIMESTAMP
    builder.font["head"].modified = REPRODUCIBLE_TIMESTAMP

    output.parent.mkdir(parents=True, exist_ok=True)
    builder.save(output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "dist" / "AgentProviderIcons-Regular.ttf",
    )
    args = parser.parse_args()
    build(args.output.resolve())
    print(args.output.resolve())


if __name__ == "__main__":
    main()
