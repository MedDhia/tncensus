"""Download one legal text of the Journal officiel (JORT) instead of the whole issue.

    python3 -I data-raw/wages/fetch_jort_text.py "ar:2017:66:2017-08-18:textile:المشتركة القطاعية للنسيج" ...

Each argument is lang:year:issue:date:name:words. The advanced search of www.iort.gov.tn looks for
the words in the titles of the texts of that year, and serves each text found as its own PDF with
the gazette's page layout. This is the way to read issues too large for fetch_jort.py (the site
cuts connections after about 7 minutes). The search must find exactly one text; its title is printed, to
be compared with the text wanted. Files go to cache/jort/<lang>_<year>_<issue>_<name>.pdf (git-ignored),
existing files are skipped, and jort_issues.csv records them. Issue and date are the caller's: read them off the pages.
"""
import csv
import hashlib
import html
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_jort as F  # noqa: E402


class Session(F.Session):
    """The search pages are in windows-1256, the others in UTF-8."""
    enc = "utf-8"

    def _read(self, req):
        super()._read(req)
        if self.raw[:4] != b"%PDF":
            m = re.search(rb"charset=[\"']?([\w-]+)", self.raw[:3000])
            self.enc = m[1].decode() if m else "utf-8"
            self.t = self.raw.decode(self.enc, "replace")

    def click(self, button, **values):
        enc = "cp1256" if self.enc.lower() != "utf-8" else "utf-8"
        super().click(button, **{k: v.encode(enc, "replace") if re.search("[\u0600-\u06ff]", v) else v
                                 for k, v in values.items()})


def titles(page):
    """Titles of the texts listed on a result page."""
    t = re.sub(r"(?is)<(script|style|select)\b.*?</\1>", "", page)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    return re.findall(r"PDF-\S+ (.*?)(?= لغتان| ثلاث لغات| PDF-|$)", t)


def fetch(lang, year, no, date, name, words):
    s = Session()
    if lang == "fr":
        s.click("M32")
    s.click("A8")
    s.click("A31")
    opt = re.search(rf"(?i)<option value=(\d+)[^>]*>\s*{year}\b", s.t)
    if not opt:
        raise RuntimeError(f"year {year} not offered")
    s.click("A40", A22=words, A11=opt[1], A25="1", A23="1")  # A25: search the titles; A23: containing the words
    found = titles(s.t)
    if len(found) != 1:
        raise RuntimeError(f"{len(found)} texts found, use more precise words: {found}")
    s.click("A18", A1="1")
    if s.raw[:4] != b"%PDF":
        raise RuntimeError("listed, but no PDF returned")
    path = os.path.join(F.CACHE, f"{lang}_{year}_{int(no):03d}_{name}.pdf")
    os.makedirs(F.CACHE, exist_ok=True)
    with open(path + ".part", "wb") as f:
        f.write(s.raw)
    os.replace(path + ".part", path)
    return found[0], dict(lang=lang, year=year, issue=int(no), date=date, bytes=len(s.raw),
                          sha256=hashlib.sha256(s.raw).hexdigest(), file=os.path.basename(path))


def job(spec):
    a = spec.split(":", 5)
    if os.path.exists(os.path.join(F.CACHE, f"{a[0]}_{a[1]}_{int(a[2]):03d}_{a[4]}.pdf")):
        return spec, "cached", None
    err = None
    for k in range(4):
        try:
            return (spec, *fetch(*a))
        except Exception as e:  # noqa: BLE001
            err = e
            print(spec, f"try {k + 1}: {e}", file=sys.stderr, flush=True)
            time.sleep(10 * 2 ** k)
    return spec, f"FAILED {err}", None


def main():
    with open(F.LOG, "a", newline="", encoding="utf-8") as f, ThreadPoolExecutor(2) as ex:
        w = csv.DictWriter(f, fieldnames=F.FIELDS)
        for spec, status, row in ex.map(job, sys.argv[1:]):
            if row:
                w.writerow(row)
                f.flush()
            print(spec, status, row["bytes"] if row else "", flush=True)


if __name__ == "__main__":
    main()
