"""Crops the source photos and makes every image file. Run: python3 src/photos.py <raw photo folder> <woff2 folder>
Only cropping and resizing. No photo is retouched. Raw captures are not kept in this repo."""
import io, json, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
R = pathlib.Path(__file__).resolve().parent.parent
O = R / "assets/img"; RAW = pathlib.Path(sys.argv[1]); P = R / "src/photos.json"
cfg = json.loads(P.read_text())
for k, v in cfg.items():
    im = Image.open(RAW / v["raw"]).convert("RGB").crop(v["crop"])
    v["size"] = list(im.size)
    for w in v["widths"]:
        w = min(w, im.width)
        im.resize((w, round(w * im.height / im.width)), Image.LANCZOS).save(O / f"{k}-{w}.webp", quality=80, method=6)
s = json.dumps(cfg, ensure_ascii=False)
P.write_text("{\n" + ",\n".join(f' {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}' for k, v in cfg.items()) + "\n}\n")
c = Image.open(R / "src/counter.jpg").convert("RGB")
for w in (1200, 1800, 2700):
    c.resize((w, round(w * c.height / c.width)), Image.LANCZOS).save(O / f"counter-{w}.webp", quality=74, method=6)
def font(name, size):
    f = TTFont(sys.argv[2] + "/" + name); f.flavor = None
    b = io.BytesIO(); f.save(b); b.seek(0)
    return ImageFont.truetype(b, size)
w = Image.open(RAW / cfg["window"]["raw"]).convert("RGB").crop((0, 170, 2050, 170 + round(2050 * 550 / 1200))).resize((1200, 550), Image.LANCZOS)
s = Image.new("RGB", (1200, 630), "#17191c"); s.paste(w, (0, 0)); d = ImageDraw.Draw(s)
sa = font("alegreya-sans-latin-700-normal.woff2", 36)
d.text((40, 591), "677 Main St, Waltham. Open 7 AM to 4 PM, every day.", "#f5f4ef", sa, anchor="lm")
d.rectangle((968, 550, 1200, 630), "#ffd75e"); d.text((1084, 590), "Design concept", "#17191c", font("alegreya-sans-latin-700-normal.woff2", 30), anchor="mm")
s.save(O / "share.jpg", quality=86, optimize=True)
