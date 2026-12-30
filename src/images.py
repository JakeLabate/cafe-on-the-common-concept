"""Makes the image files from src/counter.png (the cafe's own photo). Run once, or when the photo changes."""
import io, pathlib, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
from fontTools.ttLib import TTFont
R = pathlib.Path(__file__).resolve().parent.parent
O = R / "assets/img"
def font(name, size):
    f = TTFont(sys.argv[1] + "/" + name); f.flavor = None
    b = io.BytesIO(); f.save(b); b.seek(0)
    return ImageFont.truetype(b, size)
im = Image.open(R / "src/counter.jpg").convert("RGB")
im = ImageEnhance.Brightness(im).enhance(1.07)
for w in (1200, 1800, 2700):
    im.resize((w, round(w * im.height / im.width)), Image.LANCZOS).save(O / f"counter-{w}.webp", quality=74, method=6)
s = Image.new("RGB", (1200, 630), "#17191c"); d = ImageDraw.Draw(s)
sc = "alegreya-sc-latin-800-normal.woff2"; sa = "alegreya-sans-latin-700-normal.woff2"
c = im.crop((820, 0, 820 + round(973 * 1200 / 400), 973)) if im.width >= 820 + 2919 else im.crop((im.width - 2919, 0, im.width, 973))
s.paste(c.resize((1200, 400), Image.LANCZOS), (0, 230))
f = font(sc, 126); t = "Café on the Common"
while d.textlength(t, f) > 1110: f = font(sc, f.size - 2)
d.text((600, 92), t, "#ffd75e", f, anchor="mm")
d.text((600, 184), "677 Main St, Waltham. Open 7 AM to 4 PM, every day.", "#f5f4ef", font(sa, 38), anchor="mm")
d.rectangle((0, 224, 1200, 232), "#c3b8b2")
d.rectangle((958, 582, 1200, 630), "#ffd75e"); d.text((1079, 605), "Design concept", "#17191c", font(sa, 30), anchor="mm")
s.save(O / "share.jpg", quality=84, optimize=True)
def icon(n):
    k = 8; i = Image.new("RGB", (n * k, n * k), "#17191c"); q = ImageDraw.Draw(i); u = n * k / 32
    q.rectangle((5*u, 5*u, 27*u, 27*u), "#8fd0f5"); q.ellipse((17*u, 8*u, 24*u, 15*u), "#ffd75e")
    q.rectangle((5*u, 20*u, 27*u, 27*u), "#5f9a4e"); q.rectangle((15*u, 5*u, 17*u, 27*u), "#17191c"); q.rectangle((5*u, 15*u, 27*u, 17*u), "#17191c")
    return i.resize((n, n), Image.LANCZOS)
icon(48).save(O / "favicon-48.png"); icon(180).save(O / "apple-touch-icon.png")
(O / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path fill="#17191c" d="M0 0h32v32H0z"/><path fill="#8fd0f5" d="M5 5h22v22H5z"/><circle cx="20.500" cy="11.500" r="3.500" fill="#ffd75e"/><path fill="#5f9a4e" d="M5 20h22v7H5z"/><path fill="#17191c" d="M15 5h2v22h-2zM5 15h22v2H5z"/></svg>'.replace("00\"", "\""))
