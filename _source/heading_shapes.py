"""Draws the ebook page's main headings as SVG shapes, one per word.

    python3 _source/heading_shapes.py "<ML-KV Asif Bold.otf>"      (needs fonttools and uharfbuzz)

ML-KV Asif Bold is a licensed font and this repo is public, so the font file must not be added here.
Run this again whenever a heading in landing_ebook.py changes: it reads every hd("...") text there and
writes heading_shapes.json. Texts in STACKS (question cards set as a "justified stack": one word per line, every
line the same width) are drawn the same way in Anek Medium. landing_ebook.py also keeps each heading as real text for Google and screen readers.
"""
import io, json, os, re, sys

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

STACKS = ["ഇത് എനിക്ക് പറ്റിയ ബിസിനസ് ആണോ?"]

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "landing_ebook.py"), encoding="utf-8").read()
words = sorted({w for text in re.findall(r"""hd\(["'](.+?)["']\)""", src) for w in text.split()})



def outliner(path):
    """Returns draw(word) -> (advance, svg path, ink box), in units of 1/1000 em."""
    font = TTFont(path)
    font.flavor = None
    raw = io.BytesIO()
    font.save(raw)
    hbfont = hb.Font(hb.Face(raw.getvalue()))
    glyphs, order, k = font.getGlyphSet(), font.getGlyphOrder(), 1000 / font["head"].unitsPerEm

    def draw(word):
        buf = hb.Buffer()
        buf.add_str(word)
        buf.guess_segment_properties()
        hb.shape(hbfont, buf)
        pen, box, x = SVGPathPen(glyphs, ntos=lambda n: str(round(n))), BoundsPen(glyphs), 0
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            if info.codepoint == 0:
                sys.exit(f"The font has no letter for part of: {word}")
            move = (k, 0, 0, -k, (x + pos.x_offset) * k, -pos.y_offset * k)
            for p in (pen, box):
                glyphs[order[info.codepoint]].draw(TransformPen(p, move))
            x += pos.x_advance
        return round(x * k), pen.getCommands(), box.bounds

    return draw


heading = outliner(sys.argv[1])
shapes = {}
for word in words:
    advance, path, _ = heading(word)
    shapes[word] = [advance, path]

# Cards are 3:4, drawn on a 300 x 400 canvas. The stack is as wide as fits while leaving MARGIN free above and below.
W, H, MARGIN, MAX_WIDTH, GAP = 300, 400, 34, 216, 15
small = outliner(os.path.join(here, "../assets/fonts/anek-ml-500.woff2"))
stacks = {}
for text in STACKS:
    lines = [small(w)[1:] for w in text.split()]
    tall = sum((b[3] - b[1]) / (b[2] - b[0]) for _, b in lines)
    width = min(MAX_WIDTH, (H - 2 * MARGIN - GAP * (len(lines) - 1)) / tall)
    y, out = (H - width * tall - GAP * (len(lines) - 1)) / 2, []
    for path, b in lines:
        size = width / (b[2] - b[0])
        out.append([round((W - width) / 2 - b[0] * size, 2), round(y - b[1] * size, 2), round(size, 5), path])
        y += (b[3] - b[1]) * size + GAP
    stacks[text] = out
shapes["stacks"] = stacks

with open(os.path.join(here, "heading_shapes.json"), "w", encoding="utf-8") as f:
    json.dump(shapes, f, ensure_ascii=False, indent=0)
print(len(words), "words,", len(stacks), "cards")
