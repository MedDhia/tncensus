"""Download issues of the Journal officiel (JORT) from the Imprimerie officielle's public
archive, www.iort.gov.tn (free PDF downloads, issues since 1956).

    python3 -I data-raw/wages/fetch_jort.py fr:1983:57 ar:2009:16 ...

Files go to cache/jort/<lang>_<year>_<no>.pdf (git-ignored); existing files are skipped, so a
run can be resumed. jort_issues.csv records language, number, printed date, size and SHA-256.
The site is slow: at most two issues are fetched at a time.
"""
import csv
import hashlib
import html
import http.client
import http.cookiejar
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache", "jort")
LOG = os.path.join(HERE, "jort_issues.csv")
BASE = "http://www.iort.gov.tn"
FIELDS = ["lang", "year", "issue", "date", "bytes", "sha256", "file"]


class TunnelHTTP(urllib.request.HTTPHandler):
    """The site is HTTP only. Where HTTPS_PROXY is set and serves only CONNECT, tunnel to port 80 through it."""

    def http_open(self, req):
        proxy = urllib.parse.urlsplit(os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or "")
        if not proxy.hostname:
            return super().http_open(req)

        def connect(host, timeout=240, **kw):
            c = http.client.HTTPConnection(proxy.hostname, proxy.port, timeout=timeout)
            c.set_tunnel(host.split(":")[0], 80)
            return c
        return self.do_open(connect, req)


class Session:
    """One WebDev session: pages are reached by posting the current form with a button name."""

    def __init__(self):
        self.o = urllib.request.build_opener(
            TunnelHTTP(), urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
        self.o.addheaders = [("User-Agent", "Mozilla/5.0 (academic research)")]
        self._read(BASE + "/WD120AWP/WD120Awp.exe/CONNECT/SITEIORT")

    def _read(self, req):
        self.raw = b""
        with self.o.open(req, timeout=240) as r:
            while chunk := r.read1(65536):
                self.raw += chunk
            size = int(r.headers.get("Content-Length") or 0)
        if len(self.raw) < size:
            raise RuntimeError(f"cut off at {len(self.raw)} of {size} bytes")
        self.t = "" if self.raw[:4] == b"%PDF" else self.raw.decode("utf-8", "replace")

    def click(self, button, **values):
        m = re.search(r'(?i)<form[^>]*action="([^"]+)"', self.t)
        if not m:
            raise RuntimeError("no form on page (session lost)")
        d = {}
        for i in re.findall(r"(?i)<input[^>]*>", self.t):
            n = re.search(r"(?i)\bname=([^\s\"'>]+)", i)
            v = re.search(r'(?i)\bvalue="([^"]*)"', i)
            if n and not re.search(r"(?i)\bdisabled\b", i):
                d[n[1]] = html.unescape(v[1]) if v else ""
        d.update(WD_BUTTON_CLICK_=button, WD_ACTION_="", **values)
        self._read(urllib.request.Request(urllib.parse.urljoin(BASE, html.unescape(m[1])),
                                          urllib.parse.urlencode(d).encode()))


def fetch(lang, year, no):
    path = os.path.join(CACHE, f"{lang}_{year}_{no:03d}.pdf")
    s = Session()
    if lang == "fr":
        s.click("M32")
    s.click("A8")
    opt = re.search(rf"(?i)<option value=(\d+)[^>]*>{year}\b", s.t)
    if not opt:
        raise RuntimeError(f"year {year} not offered")
    s.click("A40", A11=opt[1], A13=f"{no:03d}")
    res = s.t[s.t.find("id=con-A3"):]
    hit = re.search(r"name=A8 [^>]*A3\.value=1;[^>]*>(.*?)</a>", res, re.S)
    if not hit:
        raise RuntimeError("issue not found")
    label = html.unescape(hit[1])
    date = re.search(r"(\d\d)/(\d\d)/(\d{4})", label)
    if not re.search(rf"\b0*{no}\b", label) or int(date[3]) not in (year, year + 1):
        raise RuntimeError(f"wrong issue returned: {label}")
    try:
        s.click("A15", A3="1")
    except Exception:
        # connections are cut after about 7 minutes; keep the longest piece for recover_partial.py
        part = path + ".partial"
        if s.raw[:4] == b"%PDF" and len(s.raw) > (os.path.getsize(part) if os.path.exists(part) else 0):
            os.makedirs(CACHE, exist_ok=True)
            with open(part, "wb") as f:
                f.write(s.raw)
        raise
    if s.raw[:4] != b"%PDF":
        raise RuntimeError("listed, but no PDF returned")
    os.makedirs(CACHE, exist_ok=True)
    with open(path + ".part", "wb") as f:
        f.write(s.raw)
    os.replace(path + ".part", path)
    return dict(lang=lang, year=year, issue=no, date=f"{date[3]}-{date[2]}-{date[1]}", bytes=len(s.raw),
                sha256=hashlib.sha256(s.raw).hexdigest(), file=os.path.basename(path))


def job(spec):
    lang, year, no = spec.split(":")
    if os.path.exists(os.path.join(CACHE, f"{lang}_{year}_{int(no):03d}.pdf")):
        return spec, "cached", None
    err = None
    for k in range(6):
        try:
            return spec, "ok", fetch(lang, int(year), int(no))
        except Exception as e:  # noqa: BLE001
            err = e
            print(spec, f"try {k + 1}: {e}", file=sys.stderr, flush=True)
            time.sleep(20 * 2 ** k)  # outages last minutes, and then even listed issues come back as "not found"
    return spec, f"FAILED {err}", None


def main():
    new = not os.path.exists(LOG)
    with open(LOG, "a", newline="", encoding="utf-8") as f, ThreadPoolExecutor(2) as ex:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        for done in as_completed([ex.submit(job, x) for x in sys.argv[1:]]):
            spec, status, row = done.result()
            if row:
                w.writerow(row)
                f.flush()
            print(spec, status, row["date"] if row else "", row["bytes"] if row else "", flush=True)


if __name__ == "__main__":
    main()
