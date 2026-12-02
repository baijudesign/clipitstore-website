"""One-time: pull photos and fonts out of the old single-file demo into website/assets."""
import re, base64, io, os, sys
from PIL import Image
from fontTools.ttLib import TTFont

SRC = "/mnt/project-files/clipit-store-demo.html"
OUT = "/mnt/project-files/website/assets"
s = open(SRC).read()
imgs = [base64.b64decode(b) for _, b in re.findall(r'data:image/([a-z+]+);base64,([A-Za-z0-9+/=]+)', s)]
fonts = [base64.b64decode(b) for _, b in re.findall(r'data:font/([a-z0-9-]+);base64,([A-Za-z0-9+/=]+)', s)]

# demo order -> product photos (cover first, same as the approved preview)
P = {
  "custom-photo-fridge-magnet":     [3, 2, 4, 5, 6],
  "round-button-badge":             [21, 20, 7, 8, 9, 10],
  "round-photo-keychain":           [18, 11, 12, 13, 14, 15, 16, 17, 19],
  "acrylic-polaroid-fridge-magnet": [23, 22, 24, 25],
  "magnet-photo-frame":             [26, 27, 28, 29, 30, 31, 32],
  "pearl-beads-keychain":           [33, 34, 35, 36, 37],
  "leather-acrylic-keychain":       [38, 39, 40, 41],
  "banner":                         [42, 43, 44],
}
os.makedirs(f"{OUT}/img/products", exist_ok=True)
os.makedirs(f"{OUT}/fonts", exist_ok=True)
for slug, idxs in P.items():
    for n, i in enumerate(idxs, 1):
        im = Image.open(io.BytesIO(imgs[i])).convert("RGB")
        base = f"{OUT}/img/products/{slug}-{n}"
        im.save(base + ".webp", "WEBP", quality=80, method=6)
        im.resize((300, 300), Image.LANCZOS).save(base + "-sm.webp", "WEBP", quality=78, method=6)
        if n == 1:  # jpg cover for social share previews
            im.save(base + ".jpg", "JPEG", quality=82, optimize=True, progressive=True)

logo = Image.open(io.BytesIO(imgs[0])).convert("RGBA")
logo.resize((360, 360), Image.LANCZOS).save(f"{OUT}/img/logo.webp", "WEBP", quality=90)
logo.resize((360, 360), Image.LANCZOS).save(f"{OUT}/img/logo.png", optimize=True)
for sz in (32, 180, 512):
    logo.resize((sz, sz), Image.LANCZOS).save(f"{OUT}/img/icon-{sz}.png", optimize=True)

names = ["anek-ml-cond-400", "anek-ml-cond-500", "anek-ml-cond-700", "anek-ml-cond-800",
         "anek-ml-semicond-250", "anek-ml-semicond-300", "manjari-400"]
for name, data in zip(names, fonts):
    f = TTFont(io.BytesIO(data)); f.flavor = "woff2"; f.save(f"{OUT}/fonts/{name}.woff2")
print("done")
