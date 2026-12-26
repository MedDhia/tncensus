"""Read wage tables from the text layer of digital JORT issues (about 2011 onwards).

    python3 -I read_text_layer.py scan <pdf in cache/jort>          pages with at least 60 wage-like numbers
    python3 -I read_text_layer.py page <pdf in cache/jort> <page>   one table row per line, lowest echelon first

Arabic words are font-encoded and unreadable in these files, but digits are plain. The numbers are placed
by their coordinates: same height = one row, then right to left (the Arabic tables run that way).
Row labels, headings and dates are typed from the page image, and the rows are compared with it.
"""
import html
import os
import re
import subprocess
import sys

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache", "jort")
NUM = re.compile(r"^\d{1,4}(\s\d{3})?[.,]\d{3}$")


def words(pdf, first, last):
    out = subprocess.run(["pdftotext", "-bbox", "-f", str(first), "-l", str(last), os.path.join(CACHE, pdf), "-"],
                         capture_output=True, check=True).stdout.decode("utf-8", "replace")
    pages = []
    for block in out.split("<page ")[1:]:
        w = []
        for m in re.finditer(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>', block):
            t = re.sub(r"[\u200e\u200f\u202a-\u202e]", "", html.unescape(m[5])).strip()
            w.append((float(m[1]), float(m[2]), float(m[3]), float(m[4]), t))
        pages.append(w)
    return pages


def rows(ws):
    """Rows of (x, value), top to bottom; '1 019.410' split into two words is joined."""
    num = sorted((w for w in ws if NUM.match(w[4])), key=lambda w: (w[1] + w[3]) / 2)
    out = []
    for w in num:
        y = (w[1] + w[3]) / 2
        if out and y - out[-1][0] < 0.45 * (w[3] - w[1]):
            out[-1][1].append(w)
        else:
            out.append([y, [w]])
    res = []
    for y, r in out:
        cells = []
        for w in sorted(r, key=lambda w: -w[2]):
            v = w[4].replace(",", ".").replace(" ", "")
            for t in ws:
                if re.fullmatch(r"\d", t[4]) and abs((t[1] + t[3]) / 2 - y) < 2 and 0 <= w[0] - t[2] < 4:
                    v = t[4] + v
            cells.append(((w[0] + w[2]) / 2, v))
        res.append((y, cells))
    return res


if __name__ == "__main__":
    if sys.argv[1] == "scan":
        for i, ws in enumerate(words(sys.argv[2], 1, 9999), 1):
            r = rows(ws)
            if sum(len(c) for _, c in r) >= 60:
                print(i, sum(len(c) for _, c in r), "rows x cells:", " ".join(str(len(c)) for _, c in r), "| first", r[0][1][0][1])
    else:
        for y, c in rows(words(sys.argv[2], sys.argv[3], sys.argv[3])[0]):
            print(f"{y:6.1f} {len(c):3d} |", " ".join(v for _, v in c))
