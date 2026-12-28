"""Look every allowance up in the text of the digital PDFs; writes allowance_text_check.csv. Done once (2026-12-28).

    python3 -I data-raw/wages/from_pdf/allowance_text_check.py      # needs pdftotext and the PDFs in cache/

Not part of the build: extract_allowances.py reads the stored result.
"""
import csv
import os
import re
import subprocess
import sys

HERE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, HERE)
import extract_allowances as E  # noqa: E402


def page_text(cache, pdf, page):
    if (pdf, page) not in cache:
        path = next((p for d in ("pdf", "jort", "jort/texts") for p in [os.path.join(HERE, "cache", d, pdf)] if os.path.exists(p)), None)
        t = ""
        if path:
            t = subprocess.run(["pdftotext", "-layout", "-f", page, "-l", page, path, "-"],
                               capture_output=True).stdout.decode("utf-8", "replace")
        cache[pdf, page] = t if len(re.findall(r"\d", t)) >= 30 else ""
    return cache[pdf, page]


def in_text(t, v, unit):
    """True if the amount is printed in the text: 57.800 may be 57,800, 57.8, 57 or 57800 (millimes)."""
    whole, _, dec = v.partition(".")
    sep = r"(?:\s?[.,]\s?| )"          # 57,800 is also printed 57 800 or 57. 800
    forms = {f"{whole}{sep}{dec}", f"{dec}{sep}{whole}"} if dec else {whole}
    if dec:
        short = dec.rstrip("0")
        forms |= {f"{whole}{sep}{short}", f"{short}{sep}{whole}"} if short else {whole}
        if unit.startswith("TND"):
            mil = f"{float(v) * 1000:.3f}".rstrip("0").rstrip(".")
            forms |= {mil, mil.replace(".", "[.,]"), str(round(float(v) * 1000))}
    return any(re.search(rf"(?<![\d.,]){f}(?![\d]|[.,]\d)", t) for f in forms)


if __name__ == "__main__":
    import glob
    cache, out = {}, {}
    for p in sorted(glob.glob(os.path.join(E.TR, "*.txt"))):
        for s in E.parse(p):
            for r in s["rows"]:
                if not r["unit"].startswith("TND"):
                    continue
                later = re.search(r"printed on PDF page (\d+)", r.get("note", ""))
                for v in r["values"]:
                    v = v.rstrip("*w")
                    for page in [r["page"]] + ([later[1]] if later else []):
                        t = page_text(cache, s["pdf"], page)
                        if t:
                            out[s["pdf"], page, v, r["unit"]] = "yes" if in_text(t, v, r["unit"]) else "no"
    with open(os.path.join(HERE, "allowance_text_check.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["pdf_file", "pdf_page", "value", "unit", "in_text_layer"])
        w.writerows([*k, x] for k, x in sorted(out.items()))
    print(len(out), "amounts looked up")
