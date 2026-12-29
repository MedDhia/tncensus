"""Download the paie-tunisie.com sectoral collective-agreement pages and the
official-gazette (JORT) PDFs they link to, and write sources.csv.

    python3 -I data-raw/wages/fetch.py          # download what is missing, write sources.csv

Files go to data-raw/wages/cache/ (git-ignored): html/<id>.html and
pdf/<id>__<file>.pdf. sources.csv records, for every sector page, the
latest-amendment PDF it links to, with size, page count and SHA-256, so that a
transcription can always be tied to the exact file it was read from.
"""
import csv
import hashlib
import html
import os
import re
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache")
BASE = "https://paie-tunisie.com"
INDEX = "/387/fr/362/publications/convention-collective-relative-aux-grandes-surfaces-moyennes-et-petites-surfaces"
EXTRA = [("smig", "/369/fr/smig-et-smag")]
UA = {"User-Agent": "Mozilla/5.0 (research data collection)"}


def get(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for k in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r, open(path + ".part", "wb") as f:
                f.write(r.read())
            os.replace(path + ".part", path)
            time.sleep(0.5)
            return path
        except Exception as e:  # noqa: BLE001
            print(f"retry {k+1} {url}: {e}", file=sys.stderr)
            time.sleep(2 ** k)
    raise RuntimeError(url)


def content(page_html):
    m = re.search(r"MainContent_Container(.*?)(reglementations-list|main-footer)", page_html, re.S)
    return m.group(1) if m else ""


def text(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def pdf_pages(path):
    out = subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout
    m = re.search(r"^Pages:\s+(\d+)", out, re.M)
    return int(m.group(1)) if m else None


def main():
    idx = open(get(BASE + INDEX, os.path.join(CACHE, "html", "index.html")), encoding="utf-8").read()
    links = sorted(set(re.findall(r'href="(/387/fr/(\d+)/publications/([^"]+))"', idx)), key=lambda x: int(x[1]))
    titles = {m[0]: text(m[1]) for m in re.findall(r'<a href="(/387/fr/\d+/publications/[^"]+)">(.*?)</a>', idx)}
    pages = [(pid, path, slug, titles.get(path, "")) for path, pid, slug in links]
    pages += [(pid, path, pid, "SMIG et SMAG") for pid, path in EXTRA]
    rows = []
    for pid, path, slug, title in pages:
        hp = get(BASE + path, os.path.join(CACHE, "html", f"{pid}.html"))
        c = content(open(hp, encoding="utf-8", errors="replace").read())
        pdfs = re.findall(r'href="(/docs/relatedInfo/[^"]+\.pdf)"', c, re.I)
        row = dict(page_id=pid, slug=slug, title_fr=title, page_url=BASE + path,
                   page_text_chars=len(text(c)), pdf_url="", pdf_file="", pdf_bytes="", pdf_pages="", pdf_sha256="")
        if pdfs:
            u = pdfs[-1]
            fn = f"{pid}__{os.path.basename(u)}"
            pp = get(BASE + u, os.path.join(CACHE, "pdf", fn))
            row.update(pdf_url=BASE + u, pdf_file=fn, pdf_bytes=os.path.getsize(pp), pdf_pages=pdf_pages(pp),
                       pdf_sha256=hashlib.sha256(open(pp, "rb").read()).hexdigest())
        rows.append(row)
        print(pid, slug[:50], row["pdf_file"] or "(no pdf)")
    with open(os.path.join(HERE, "sources.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
