"""
Makes the ebook pictures for the /ebook/ sales page from the newest ebook PDF.
Run from the repo root when the ebook changes:
    python3 _source/ebook_shots.py <ebook.pdf> <ebook source folder>
The cover is drawn from the source folder (ebook.html + modern.css) without its draft label,
contact lines and date. Needs pdftoppm (poppler), Pillow and Node Playwright. Writes assets/img/ebook/.

SAMPLES: PDF page numbers to show as teaser pages. Only the chapter heading stays readable;
everything below CLEAR is blurred in the picture itself, so the book's content is not given away.
FOOT is the part cut off the bottom (the draft footer line).
"""
import os, pathlib, subprocess, sys, tempfile
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "ebook")
SAMPLES = {"cost": 15, "ways": 26, "plan": 28}
FOOT = 0.045
CLEAR = 0.165


def page(pdf, n, width):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-f", str(n), "-l", str(n), "-scale-to-x", str(width), "-scale-to-y", "-1",
                        "-png", pdf, os.path.join(d, "p")], check=True)
        return Image.open(os.path.join(d, os.listdir(d)[0])).convert("RGB")


def cover(src):
    """Draw the cover on its own, 1200 px wide."""
    sys.path.insert(0, src)
    sys.dont_write_bytecode = True
    import build as book
    page_html = open(os.path.join(src, "ebook.html"), encoding="utf-8").read()
    for k in ("MAG_FAMILY", "MAG_FRIENDS", "MAG_LOGO"):
        page_html = page_html.replace("{{" + k + "}}", getattr(book, k))
    css = ('<link rel="stylesheet" href="modern.css"><style>body>*:not(.cover){display:none!important}'
           'html,body{margin:0;padding:0}.cover .pill,.cover .contact{display:none!important}</style></head>')
    base = "<base href='" + pathlib.Path(src).resolve().as_uri() + "/'>"
    page_html = page_html.replace("<head>", "<head>" + base, 1).replace("</head>", css, 1)
    with tempfile.TemporaryDirectory() as d:
        inp, png = os.path.join(d, "c.html"), os.path.join(d, "c.png")
        open(inp, "w", encoding="utf-8").write(page_html)
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              "const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:1.6});"
              "await p.goto(process.argv[1],{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);"
              "await p.locator('.cover').screenshot({path:process.argv[2]});await b.close()})()")
        subprocess.run(["node", "-e", js, pathlib.Path(inp).as_uri(), png], check=True)
        im = Image.open(png).convert("RGB")
    im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS).save(os.path.join(OUT, "cover.webp"), quality=86, method=6)


if __name__ == "__main__":
    pdf = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    for name, n in SAMPLES.items():
        im = page(pdf, n, 1000)
        im = im.crop((0, 0, im.width, round(im.height * (1 - FOOT))))
        im = im.resize((600, round(im.height * 600 / im.width)), Image.LANCZOS)
        cut = round(im.height * CLEAR)
        low = im.crop((0, cut, im.width, im.height)).filter(ImageFilter.GaussianBlur(7))
        im.paste(low, (0, cut))
        im.save(os.path.join(OUT, f"page-{name}.webp"), quality=80, method=6)
    cover(sys.argv[2])
    print("wrote cover and teaser pages from", pdf)
