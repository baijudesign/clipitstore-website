"""Draws the ebook page's main headings as SVG shapes, one per word.

    python3 _source/heading_shapes.py "<ML-KV Asif Bold.otf>"      (needs fonttools and uharfbuzz)

ML-KV Asif Bold is a licensed font and this repo is public, so the font file must not be added here.
Run this again whenever a heading in landing_ebook.py changes: it reads every hd("...") text there and
writes heading_shapes.json. landing_ebook.py also keeps each heading as real text for Google and screen readers.
"""
import json, os, re, sys

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "landing_ebook.py"), encoding="utf-8").read()
words = sorted({w for text in re.findall(r"""hd\(["'](.+?)["']\)""", src) for w in text.split()})

font = TTFont(sys.argv[1])
assert font["head"].unitsPerEm == 1000
glyphs, order = font.getGlyphSet(), font.getGlyphOrder()
with open(sys.argv[1], "rb") as f:
    hbfont = hb.Font(hb.Face(f.read()))

shapes = {}
for word in words:
    buf = hb.Buffer()
    buf.add_str(word)
    buf.guess_segment_properties()
    hb.shape(hbfont, buf)
    pen, x = SVGPathPen(glyphs, ntos=lambda n: str(round(n))), 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        if info.codepoint == 0:
            sys.exit(f"The font has no letter for part of: {word}")
        glyphs[order[info.codepoint]].draw(TransformPen(pen, (1, 0, 0, -1, x + pos.x_offset, -pos.y_offset)))
        x += pos.x_advance
    shapes[word] = [x, pen.getCommands()]

with open(os.path.join(here, "heading_shapes.json"), "w", encoding="utf-8") as f:
    json.dump(shapes, f, ensure_ascii=False, indent=0)
print(len(shapes), "words")
