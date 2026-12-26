"""List and download every collective-agreement text of the Journal officiel, from the search page of www.iort.gov.tn.

    python3 -I data-raw/wages/index_jort_texts.py index                 titles found, by language and year -> csv/jort_text_index.csv
    python3 -I data-raw/wages/index_jort_texts.py fetch <file of keys>  PDFs of the listed keys (one per line) -> cache/jort/texts/

A key is lang-year-rank (rank = position in the search result, e.g. fr-1990-001). Both commands skip what is
already there, so they can be resumed. Two connections at a time. cache/jort/texts/log.csv logs each PDF: key, size, SHA-256, title.
"""
import csv
import hashlib
import html
import os
import re
import sys
import threading
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fetch_jort as F  # noqa: E402
import fetch_jort_text as T  # noqa: E402

INDEX = os.path.join(HERE, "csv", "jort_text_index.csv")
OUT = os.path.join(F.CACHE, "texts")
LOG = os.path.join(OUT, "log.csv")
# the titles vary: "convention collective [nationale|sectorielle]", "الاتفاقية المشتركة [القطاعية|القومية]"
WORDS = {"fr": ["convention collective"], "ar": ["المشتركة القطاعية", "المشتركة القومية"]}
YEARS = range(1973, 2027)
lock = threading.Lock()


def row_titles(page):
    """(row number, title) of each text on a result page: the title is the link that opens the text."""
    out = []
    for n, t in re.findall(r"<a name=A2 [^>]*A1\.value=(\d+);[^>]*>(.*?)</a>", page, re.S):
        out.append((int(n), re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()))
    return out


def search(lang, year, words):
    s = T.Session()
    if lang == "fr":
        s.click("M32")
    s.click("A8")
    s.click("A31")
    opt = re.search(rf"(?i)<option value=(\d+)[^>]*>\s*{year}\b", s.t)
    if not opt:
        raise RuntimeError(f"year {year} not offered")
    s.click("A40", A22=words, A11=opt[1], A25="1", A23="1")
    return s


def turn(s, offset):
    """Go to the result page that starts after `offset` texts; False if there is none."""
    m = re.search(rf'href="([^"]*SCROLLTABLE[^"]*=){offset}"', s.t)
    if not m:
        return False
    s._read(urllib.request.Request(urllib.parse.urljoin(F.BASE, html.unescape(m[1]) + str(offset))))
    return True


def retry(f, *a, n=5):
    for k in range(n):
        try:
            return f(*a)
        except Exception as e:  # noqa: BLE001
            print(a[:3], f"try {k + 1}: {e}", file=sys.stderr, flush=True)
            time.sleep(8 * 2 ** k)
    return None


def list_year(lang, year, w):
    s = search(lang, year, WORDS[lang][w])
    rows, off = [], 0
    while True:
        rows += [dict(key=f"{lang}-{year}-{w}{off + i:03d}", lang=lang, year=year, words=w, offset=off, row=n, title=t)
                 for i, (n, t) in enumerate(row_titles(s.t), 1)]
        off += 20
        if not turn(s, off):
            return rows


FIELDS = ["key", "lang", "year", "words", "offset", "row", "title"]


def index():
    done = set()
    if os.path.exists(INDEX):
        done = {(r["lang"], int(r["year"]), int(r["words"])) for r in csv.DictReader(open(INDEX, encoding="utf-8"))}
    todo = [(g, y, w) for y in YEARS for g in WORDS for w in range(len(WORDS[g])) if (g, y, w) not in done]
    with open(INDEX, "a", newline="", encoding="utf-8") as f, ThreadPoolExecutor(2) as ex:
        wr = csv.DictWriter(f, FIELDS, lineterminator="\n")
        if not done:
            wr.writeheader()

        def one(a):
            rows = retry(list_year, *a)
            with lock:
                wr.writerows(rows or [])
                f.flush()
                print(*a, "FAILED" if rows is None else len(rows), flush=True)
        list(ex.map(one, todo))


def fetch(keys):
    idx = {r["key"]: r for r in csv.DictReader(open(INDEX, encoding="utf-8"))}
    os.makedirs(OUT, exist_ok=True)
    groups = defaultdict(list)
    for k in keys:
        if not os.path.exists(os.path.join(OUT, k + ".pdf")):
            groups[tuple(idx[k][c] for c in ("lang", "year", "words", "offset"))].append(idx[k])

    def page(g):
        lang, year, w, off = g
        left = list(groups[g])

        def run(*_):
            s = search(lang, year, WORDS[lang][int(w)])
            for o in range(20, int(off) + 1, 20):
                if not turn(s, o):
                    raise RuntimeError(f"no page at {o}")
            keep, now = s.t, dict(row_titles(s.t))
            while left:
                r = left[0]
                if now.get(int(r["row"])) != r["title"]:
                    raise RuntimeError(f"{r['key']}: title changed")
                s.t = keep
                s.click("A18", A1=r["row"])
                if s.raw[:4] != b"%PDF":
                    raise RuntimeError(f"{r['key']}: no PDF returned")
                with open(os.path.join(OUT, r["key"] + ".pdf"), "wb") as f:
                    f.write(s.raw)
                with lock, open(LOG, "a", newline="", encoding="utf-8") as f:
                    csv.writer(f, lineterminator="\n").writerow([r["key"], len(s.raw), hashlib.sha256(s.raw).hexdigest(), r["title"]])
                print(r["key"], len(s.raw), flush=True)
                left.pop(0)
            return True
        while left:
            n = len(left)
            if not retry(run, *g, n=4) and len(left) == n:
                print("GIVE UP", left.pop(0)["key"], flush=True)

    with ThreadPoolExecutor(2) as ex:
        list(ex.map(page, groups))


if __name__ == "__main__":
    if sys.argv[1] == "index":
        index()
    else:
        fetch([k.strip() for k in open(sys.argv[2]) if k.strip()])
