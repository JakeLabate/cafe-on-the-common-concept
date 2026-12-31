"""Makes the favicons. Run: python3 src/icons.py"""
import pathlib
from PIL import Image, ImageDraw
O = pathlib.Path(__file__).resolve().parent.parent / "assets/img"
def icon(n):
    k = 8; i = Image.new("RGB", (n * k, n * k), "#17191c"); q = ImageDraw.Draw(i); u = n * k / 32
    q.rectangle((5*u, 5*u, 27*u, 27*u), "#8fd0f5"); q.ellipse((17*u, 8*u, 24*u, 15*u), "#ffd75e")
    q.rectangle((5*u, 20*u, 27*u, 27*u), "#5f9a4e"); q.rectangle((15*u, 5*u, 17*u, 27*u), "#17191c"); q.rectangle((5*u, 15*u, 27*u, 17*u), "#17191c")
    return i.resize((n, n), Image.LANCZOS)
icon(48).save(O / "favicon-48.png"); icon(180).save(O / "apple-touch-icon.png")
(O / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path fill="#17191c" d="M0 0h32v32H0z"/><path fill="#8fd0f5" d="M5 5h22v22H5z"/><circle cx="20.500" cy="11.500" r="3.500" fill="#ffd75e"/><path fill="#5f9a4e" d="M5 20h22v7H5z"/><path fill="#17191c" d="M15 5h2v22h-2zM5 15h22v2H5z"/></svg>'.replace("00\"", "\""))
