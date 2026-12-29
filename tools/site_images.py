"""Derive every image the website needs from the masters.

python tools/site_images.py photos            real photos and renders in docs/assets/img -> docs/assets/img/r + site/images.json
python tools/site_images.py hero RENDER_DIR   blackout patches (off*.png, off*.json) -> docs/assets/img/r + site/hero.json
python tools/site_images.py sequence DIR      48 battery frames -> docs/assets/seq/{800,520}
python tools/site_images.py readme DIR        the same frames as a looping WebP for the README
python tools/site_images.py film DIR TARGET   the same frames for tools/video/film
"""
import base64
import io
import json
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
MASTERS, OUT, SEQ = ROOT / "docs/assets/img", ROOT / "docs/assets/img/r", ROOT / "docs/assets/seq"
PAGE = (232, 235, 236)
WIDTHS = {"room": (1100, 1920), "room-portrait": (600, 1000), "bms": (700, 1300), "pouch": (700, 1300)}
PHOTOS = ("pack-layout", "modules-welded", "copper-strip", "pouch-cells", "inverter-a", "inverter-b", "inverter-c", "panels")


def resized(im: Image.Image, width: int) -> Image.Image:
    return im if im.width == width else im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)


def lqip(im: Image.Image) -> str:
    small = im.resize((24, max(1, round(24 * im.height / im.width))), Image.LANCZOS)
    buffer = io.BytesIO()
    small.save(buffer, "WEBP", quality=40)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode()


def photos() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for name in (*WIDTHS, *PHOTOS):
        im = Image.open(MASTERS / f"{name}.jpg").convert("RGB")
        widths = [w for w in WIDTHS.get(name, (480, min(1100, im.width))) if w <= im.width]
        hero = name.startswith("room")
        for w in widths:
            r = resized(im, w)
            r.save(OUT / f"{name}-{w}.avif", quality=52 if hero else 54, speed=3)
            r.save(OUT / f"{name}-{w}.webp", quality=74, method=6)
        mean = im.resize((1, 1), Image.BOX).getpixel((0, 0))
        manifest[name] = {"width": im.width, "height": im.height, "widths": widths, "color": "#{:02x}{:02x}{:02x}".format(*mean)}
        if hero:
            manifest[name]["lqip"] = lqip(im)
    (ROOT / "site/images.json").write_text(json.dumps(manifest, indent=1) + "\n")


def hero(folder: Path) -> None:
    boxes = {}
    for view, stem in (("wide", "off"), ("tall", "off-portrait")):
        boxes[view] = json.loads((folder / f"{stem}.json").read_text())
        for part in boxes[view]:
            Image.open(folder / f"{stem}-{part}.png").convert("RGB").save(OUT / f"off-{view}-{part}.avif", quality=58, speed=3)
    (ROOT / "site/hero.json").write_text(json.dumps(boxes, indent=1) + "\n")


def on_page(frame: Image.Image) -> Image.Image:
    """Composite on the page colour, soften the floor shadow and fade it out before the frame ends."""
    r, g, b, a = frame.split()
    light = ImageChops.lighter(ImageChops.lighter(r, g), b)
    shadow = ImageChops.multiply(light.point(lambda v: 255 if v < 6 else 0), a.point(lambda v: 255 if v < 252 else 0))
    a = Image.composite(a.point(lambda v: round(v * 0.42)), a, shadow.filter(ImageFilter.GaussianBlur(1)))
    fade = Image.new("L", frame.size, 0)
    m = round(frame.width * 0.06)
    fade.paste(255, (m, m, frame.width - m, frame.height - m))
    a = Image.composite(ImageChops.multiply(a, fade.filter(ImageFilter.GaussianBlur(m / 2))), a, shadow)
    out = Image.new("RGB", frame.size, PAGE)
    out.paste(Image.merge("RGB", (r, g, b)), mask=a)
    return out


def sequence(folder: Path) -> None:
    for size, quality in ((800, 50), (520, 48)):
        target = SEQ / str(size)
        target.mkdir(parents=True, exist_ok=True)
        for path in sorted(folder.glob("[0-9][0-9][0-9].png")):
            resized(on_page(Image.open(path)), size).save(target / f"{path.stem}.avif", quality=quality, speed=4)
    shutil.copy(folder / "anchors.json", SEQ / "anchors.json")


def readme(folder: Path) -> None:
    """Looping animation for the README: open, pause, close, pause."""
    opening = [resized(on_page(Image.open(folder / f"{i:03d}.png")), 640) for i in (*range(0, 47, 2), 47)]
    steps = len(opening) - 2
    opening[0].save(MASTERS / "battery-exploded.webp", save_all=True, append_images=opening[1:] + opening[-2:0:-1],
                    duration=[1300, *[70] * steps, 2600, *[70] * steps], loop=0, quality=68, method=6)


def film(folder: Path, target: Path) -> None:
    """The same frames at full size for tools/video/film."""
    target.mkdir(parents=True, exist_ok=True)
    for path in sorted(folder.glob("[0-9][0-9][0-9].png")):
        on_page(Image.open(path)).save(target / path.name)


if __name__ == "__main__":
    command, *rest = sys.argv[1:]
    {"photos": photos, "hero": hero, "sequence": sequence, "readme": readme, "film": film}[command](*map(Path, rest))
