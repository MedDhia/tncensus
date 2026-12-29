"""List of past avenants from the sector pages of paie-tunisie.com, used only to find the JORT
issues to read (jort_targets.py). It is a secondary source with errors, and is not shipped.

    python3 -I data-raw/wages/extract_site_tables.py check|build

Writes csv/agreement_history.csv: one row per instrument listed in a sector page's
"Signature / Arrêté agrément / Publication au JORT" table.
"""
import csv
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache", "html")
OUT = os.path.join(HERE, "csv")
DATE = re.compile(r"(\d{1,2})\s*/\s*(\d{1,2})\s*/\s*(\d{4})")


def sources():
    return list(csv.DictReader(open(os.path.join(HERE, "sources.csv"), encoding="utf-8")))


def content(pid):
    p = os.path.join(CACHE, f"{pid}.html")
    if not os.path.exists(p):
        return ""
    t = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"MainContent_Container(.*?)(reglementations-list|main-footer)", t, re.S)
    return re.sub(r"<(script|style).*?</\1>", "", m.group(1), flags=re.S) if m else ""


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def iso(d):
    m = DATE.search(d or "")
    if not m:
        return ""
    dd, mm, yy = (int(x) for x in m.groups())
    if not (1 <= mm <= 12 and 1 <= dd <= 31):
        return ""
    return f"{yy:04d}-{mm:02d}-{dd:02d}"


def tables(c):
    out = []
    for tb in re.findall(r"<table.*?</table>", c, re.S | re.I):
        rows = []
        for tr in re.findall(r"<tr.*?</tr>", tb, re.S | re.I):
            rows.append(re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S | re.I))
        out.append(rows)
    return out


def agreement_history(src):
    out = []
    for s in src:
        if not s["page_id"].isdigit() or s["page_id"] == "129":
            continue
        for rows in tables(content(s["page_id"])):
            head = " ".join(clean(c) for c in (rows[0] if rows else []))
            if "Signature" not in head and "Arrêté" not in head:
                continue
            for r in rows[1:]:
                cells = [clean(c) for c in r]
                if len(cells) < 4 or not cells[0]:
                    continue
                label, signed, approved, jort = cells[:4]
                m = re.search(r"Avenant\s*n\s*°?\s*(\d+)", label, re.I)
                kind = "avenant" if m else ("convention" if label.lower().startswith("convention") else "other")
                jm = re.search(r"n\s*°\s*(\d+)", jort)
                out.append(dict(page_id=s["page_id"], sector_fr=s["title_fr"], instrument=kind,
                                instrument_label=label, avenant=m.group(1) if m else "",
                                signed=iso(signed), approved=iso(approved), jort_no=jm.group(1) if jm else "",
                                jort_date=iso(jort), jort_text=jort, signed_text=signed, approved_text=approved,
                                source="paie-tunisie.com"))
    return out


def write(name, rows):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("wrote", name, len(rows))


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    src = sources()
    hist = agreement_history(src)
    secs_h = len({r["page_id"] for r in hist})
    print(f"agreement history: {len(hist)} instruments, {secs_h} sectors; "
          f"latest signature {max(r['signed'] for r in hist if r['signed'])}")
    bad = [r for r in hist if r["signed_text"] and not r["signed"]]
    for r in bad:
        print("unparsed date:", r["page_id"], r["instrument_label"], r["signed_text"])
    if mode == "build":
        write("agreement_history.csv", hist)


if __name__ == "__main__":
    main()
