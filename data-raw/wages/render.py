"""Render a page of a cached JORT PDF for reading, optionally rotated and cropped.

    python3 -I data-raw/wages/render.py <pdf_file> <page> [--rot 90] [--box x0 y0 x1 y1]
                                         [--dpi 300] [--width 1600] [--out path.png]

<pdf_file> is a name from sources.csv (looked up in cache/pdf/)
or a historical issue downloaded by fetch_jort.py (cache/jort/, e.g. fr_1983_057.pdf). --rot turns the
page counter-clockwise by that many degrees (90 or 270 for landscape tables).
--box crops the rotated page with fractions of its width and height (0-1).
--width rescales the crop to that width (default 1600 px, enough to read 3-decimal
cells when the box holds about 8-10 table columns). Prints the output path.
"""
import argparse
import os
import subprocess
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache")


def page_image(pdf_file, page, dpi):
    out_dir = os.path.join(CACHE, "png")
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.join(out_dir, f"{os.path.splitext(pdf_file)[0]}_p{page:02d}_{dpi}")
    if not os.path.exists(stem + ".png"):
        src = next((p for d in ("pdf", "jort") for p in [os.path.join(CACHE, d, pdf_file)] if os.path.exists(p)), None)
        if src is None:
            raise SystemExit(f"{pdf_file} is in neither cache/pdf/ nor cache/jort/")
        with tempfile.TemporaryDirectory() as td:
            subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(page), "-l", str(page), "-png",
                            "-singlefile", src, os.path.join(td, "p")], check=True)
            os.replace(os.path.join(td, "p.png"), stem + ".png")
    return stem + ".png"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf_file")
    ap.add_argument("page", type=int)
    ap.add_argument("--rot", type=int, default=0)
    ap.add_argument("--box", type=float, nargs=4)
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--width", type=int, default=1600)
    ap.add_argument("--out")
    a = ap.parse_args()
    im = Image.open(page_image(a.pdf_file, a.page, a.dpi))
    if a.rot:
        im = im.rotate(a.rot, expand=True)
    if a.box:
        x0, y0, x1, y1 = a.box
        im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
    if a.width and im.width != a.width:
        im = im.resize((a.width, max(1, round(im.height * a.width / im.width))), Image.LANCZOS)
    out = a.out or os.path.join(CACHE, "view", f"{os.path.splitext(a.pdf_file)[0]}_p{a.page:02d}_r{a.rot}"
                                + ("_" + "_".join(f"{v:.2f}" for v in a.box) if a.box else "") + ".png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out)
    print(out)


if __name__ == "__main__":
    main()
