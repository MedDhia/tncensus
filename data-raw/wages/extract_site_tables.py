"""Tables taken from the sector pages of paie-tunisie.com (a secondary source: the
site's own summaries of the agreements, not the JORT texts).

    python3 -I data-raw/wages/extract_site_tables.py check|build

Writes
  csv/agreement_history.csv  one row per instrument listed in a sector page's
                             "Signature / Arrêté agrément / Publication au JORT" table
                             (convention and avenants; the site's lists mostly stop in 2009-2011)
  csv/allowances.csv         one row per text segment of a sector page's allowances table
                             (primes et indemnités), with the amount and start date parsed
                             only where the segment holds exactly one amount and one date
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
# an amount: 3 decimals (dinars.millimes), or any number followed by a currency word
AMOUNT = re.compile(r"(?<![\d/.,])(\d{1,4}[.,]\d{3}(?![\d/])|\d{1,4}(?:[.,]\d{1,2})?\s*(?=D\b|DT\b|dinars?\b|D/|millimes?\b|M/|M\b))", re.I)
SECTION_WORDS = ("Primes et indemnités", "Primes servies", "Frais à la charge", "Avantages", "Primes et indemnité")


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


def segments(cell_html):
    """Split a cell on line breaks, paragraphs and list items into text segments."""
    parts = re.split(r"<br\s*/?>|</p>|</li>|</div>|\n\s*-\s", cell_html, flags=re.I)
    out = []
    for p in parts:
        t = clean(p).strip(" -–")
        if t:
            out.append(t)
    return out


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


def allowances(src):
    out = []
    for s in src:
        if not s["page_id"].isdigit() or s["page_id"] == "129":
            continue
        tabs = tables(content(s["page_id"]))
        for ti, rows in enumerate(tabs):
            flat = " ".join(clean(c) for r in rows[:3] for c in r)
            if "Signature" in flat or not any(w.lower() in flat.lower() for w in ("prime", "indemnit", "frais")):
                continue
            section, header = "", []
            for r in rows:
                cells = [clean(c) for c in r]
                if not any(cells):
                    continue
                if len([c for c in cells if c]) == 1 and len(cells) <= 2:
                    section = next(c for c in cells if c)
                    header = []
                    continue
                if cells[0].lower().startswith("catégorie") or cells[0].lower().startswith("categorie") \
                        or cells[0].lower().startswith("note"):
                    header = cells[1:]
                    continue
                item, vals = cells[0], r[1:]
                cats = header if len(header) == len(vals) and len(vals) > 1 else [""] * len(vals)
                for cat, cell in zip(cats, vals):
                    for k, seg in enumerate(segments(cell)):
                        dates = DATE.findall(seg)
                        amts = [a.strip() for a in AMOUNT.findall(seg)]
                        per = ("month" if re.search(r"mois", seg, re.I) else
                               "day" if re.search(r"jour", seg, re.I) else
                               "year" if re.search(r"\ban\b|année", seg, re.I) else "")
                        pairs = list(zip(amts, dates)) if amts and len(amts) == len(dates) else [("", None)]
                        for j, (a, d) in enumerate(pairs):
                            val = ""
                            if a:
                                v = float(a.replace(",", "."))
                                # whole numbers followed by M are millimes (250M); "2,408M" is a dinar amount
                                if re.fullmatch(r"\d+", a) and re.search(re.escape(a) + r"\s*(millimes?|M\b|M/)", seg, re.I):
                                    v /= 1000
                                val = f"{v:.3f}"
                            out.append(dict(page_id=s["page_id"], sector_fr=s["title_fr"], table=ti + 1,
                                            section=section, item=item, staff_category=cat, segment=k + 1,
                                            pair=j + 1 if a else "", text=seg, amount=val,
                                            unit=("TND/" + per if per else "TND") if val else "",
                                            from_date=iso("/".join(d)) if d else "", source="paie-tunisie.com"))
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
    allw = allowances(src)
    secs_h = len({r["page_id"] for r in hist})
    secs_a = len({r["page_id"] for r in allw})
    parsed = sum(1 for r in allw if r["amount"])
    print(f"agreement history: {len(hist)} instruments, {secs_h} sectors; "
          f"latest signature {max(r['signed'] for r in hist if r['signed'])}")
    print(f"allowances: {len(allw)} segments, {secs_a} sectors, {parsed} with amount and date")
    bad = [r for r in hist if r["signed_text"] and not r["signed"]]
    for r in bad:
        print("unparsed date:", r["page_id"], r["instrument_label"], r["signed_text"])
    if mode == "build":
        write("agreement_history.csv", hist)
        write("allowances.csv", allw)


if __name__ == "__main__":
    main()
