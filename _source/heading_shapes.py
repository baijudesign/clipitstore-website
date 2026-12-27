"""Draws the ebook page's main headings as SVG shapes, one per word.

    python3 _source/heading_shapes.py "<ML-KV Asif Bold.otf>" "<AnekMalayalam.ttf>"
    (needs fonttools and uharfbuzz; Anek is the variable font from Google Fonts)

ML-KV Asif Bold is a licensed font and this repo is public, so the font file must not be added here.
Run this again whenever a heading or question in landing_ebook.py changes: it reads every hd("...") text and the
QUESTIONS there and writes heading_shapes.json. Questions are set as a "justified stack": every line the same width,
in Anek Medium, the highlighted line in Anek ExtraBold. landing_ebook.py also keeps all of it as real text for Google
and screen readers.
"""
import ast, io, json, os, re, sys

import uharfbuzz as hb
from fontTools.pens.basePen import BasePen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "landing_ebook.py"), encoding="utf-8").read()
words = sorted({w for text in re.findall(r"""hd\(["'](.+?)["']\)""", src) for w in text.split()})
questions = ast.literal_eval(re.search(r"^QUESTIONS = (\[.*?^\])", src, re.S | re.M)[1])



class PointsPen(BasePen):
    """Collects points close together along the outline, to measure the real space between two lines."""

    def __init__(self, glyphs):
        super().__init__(glyphs)
        self.points = []

    def _moveTo(self, p):
        self.start = p

    def _lineTo(self, p):
        a = self._getCurrentPoint()
        self.points += [(a[0] + (p[0] - a[0]) * i / 40, a[1] + (p[1] - a[1]) * i / 40) for i in range(41)]

    def _curveToOne(self, b, c, d):
        a = self._getCurrentPoint()
        for i in range(25):
            t = i / 24
            u = 1 - t
            self.points.append(tuple(u**3 * a[k] + 3 * u * u * t * b[k] + 3 * u * t * t * c[k] + t**3 * d[k] for k in (0, 1)))

    def _closePath(self):
        if self._getCurrentPoint() != self.start:
            self._lineTo(self.start)


def outliner(font):
    """Returns draw(word) -> (advance, svg path, outline points), in units of 1/1000 em."""
    raw = io.BytesIO()
    font.save(raw)
    hbfont = hb.Font(hb.Face(raw.getvalue()))
    glyphs, order, k = font.getGlyphSet(), font.getGlyphOrder(), 1000 / font["head"].unitsPerEm

    def draw(word):
        buf = hb.Buffer()
        buf.add_str(word)
        buf.guess_segment_properties()
        hb.shape(hbfont, buf)
        pen, box, x = SVGPathPen(glyphs, ntos=lambda n: str(round(n))), PointsPen(glyphs), 0
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            if info.codepoint == 0:
                sys.exit(f"The font has no letter for part of: {word}")
            move = (k, 0, 0, -k, (x + pos.x_offset) * k, -pos.y_offset * k)
            for p in (pen, box):
                glyphs[order[info.codepoint]].draw(TransformPen(p, move))
            x += pos.x_advance
        return round(x * k), pen.getCommands(), box.points

    return draw


heading = outliner(TTFont(sys.argv[1]))
shapes = {}
for word in words:
    advance, path, _ = heading(word)
    shapes[word] = [advance, path]

# Cards are 3:4, drawn on a 300 x 400 canvas. Every line is equally wide and sits as close under the line above as it
# can with GAP between the letters themselves (not between their boxes). The stack grows until MARGIN is left free.
W, H, MARGIN, MAX_WIDTH, GAP = 300, 400, 34, 230, 5
medium, bold = (outliner(instantiateVariableFont(TTFont(sys.argv[2]), {"wdth": 84, "wght": w})) for w in (500, 800))


def stack(lines, width):
    """Places the lines from y = 0 down. Returns ([x, y, scale, path] per line, total height)."""
    out, low, bottom = [], {}, 0
    for path, points in lines:
        x0, x1 = min(p[0] for p in points), max(p[0] for p in points)
        size = width / (x1 - x0)
        top, under = {}, {}
        for px, py in points:
            col, py = round((px - x0) * size), py * size
            top[col], under[col] = min(py, top.get(col, py)), max(py, under.get(col, py))
        if low:
            y = max(low[c + d] + (GAP * GAP - d * d) ** 0.5 - t
                    for c, t in top.items() for d in range(-GAP, GAP + 1) if c + d in low)
        else:
            y = -min(top.values())
        out.append([(W - width) / 2 - x0 * size, y, size, path])
        for c, u in under.items():
            low[c] = max(u + y, low.get(c, u + y))
        bottom = max(low.values())
    return out, bottom


stacks = {}
for text in questions:
    lines = [bold(t.strip("*"))[1:] if t[0] == "*" else medium(t)[1:] for t in text.split("|")]
    width = MAX_WIDTH
    while stack(lines, width)[1] > H - 2 * MARGIN:
        width -= 1
    out, tall = stack(lines, width)
    stacks[text] = [[round(x, 2), round(y + (H - tall) / 2, 2), round(k, 5), path] for x, y, k, path in out]
    print(text, "width", width, "height", round(tall))
shapes["stacks"] = stacks

with open(os.path.join(here, "heading_shapes.json"), "w", encoding="utf-8") as f:
    json.dump(shapes, f, ensure_ascii=False, indent=0)
print(len(words), "words,", len(stacks), "cards")
