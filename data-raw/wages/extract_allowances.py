"""Parse and check the allowance transcriptions in data-raw/wages/transcribed/allowances/.

    python3 -I data-raw/wages/extract_allowances.py check   # parse + checks, write nothing
    python3 -I data-raw/wages/extract_allowances.py build   # also write csv/allowances.csv and
                                                            # csv/allowance_sources.csv

Run extract_wages.py build first: it writes csv/jort_agreements.csv (the reference of each
instrument) and csv/wage_grids.csv (which gives the JORT page of each PDF page).

What is typed: the allowances and bonuses (primes, indemnités / منح) whose amount is printed in
the text of an agreement. Not typed: severance pay, percentages for overtime, night work and
public holidays, raises of base wages, insurance cover, and allowances named without an amount.

Transcription format
--------------------
    @source sector=<slug> pdf=<file>
            [page_id= instrument= avenant= signed= approved= jort_no= jort_date= lang= jort_offset=]
            the bracketed keys only for an instrument without wage grid, absent from
            jort_agreements.csv (- if not printed); jort_offset is the JORT page minus the PDF page
    @allowance type=<code> article=<as printed, - if none> page=<PDF page> unit=<unit>
    label: <name as printed>
    note: <conditions, in English>      (optional; "amount(s) are printed on PDF page <n>" says that
                                        some amounts are on a later page than the others)
    dates: YYYY-MM-DD | YYYY-MM-DD ...  dates each amount applies from
    <group>[; regime=<weekly hours>]: v1 | v2 ...     one amount per date; "all" = every employee;
                                        "15.636*": printed amount that fails A4, confirmed on the page
    @none sector=<slug> pdf=<file>      an instrument that was read and prints no amount
    reason: <text>

Checks
------
A1  every instrument in jort_agreements.csv has a @source or a @none, and nothing else does. The
    agreements since 1988 whose grids were machine-read (ocr/) may have neither: their
    allowances have not been read yet, and they are counted
A2  dates ascend, each row has one amount per date, no row is typed twice
A3  amounts do not fall over time within an instrument (types ending in _increase excepted)
A4  within an instrument, the amounts of one date are those of the previous date times one common
    factor, or plus one common amount, to the millime (types ending in _increase excepted). Only
    from 2011 on: earlier raises are round amounts set separately for each allowance
A5  on pages with a text layer, every amount in dinars is found in the page's text (needs pdftotext and the
    PDFs in cache/; pages without a usable text layer are counted, not checked)
"""
import csv
import glob
import os
import re
import statistics
import subprocess
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
TR = os.path.join(HERE, "transcribed", "allowances")
CSV = os.path.join(HERE, "csv")
META = ["page_id", "instrument", "avenant", "signed", "approved", "jort_no", "jort_date", "lang"]
FIELDS = ["sector"] + META + ["allowance", "article", "effective_date", "staff_group", "regime_hours", "value", "unit",
                              "flag", "label", "note", "pdf_file", "pdf_page", "jort_page", "in_text_layer"]
UNITS = {"TND/hour", "TND/half-day", "TND/day", "TND/night", "TND/week", "TND/month", "TND/half-year", "TND/year",
         "TND/meal", "TND/assignment", "TND/child/year", "TND/tonne", "TND",   # TND alone: paid once
         "months_of_wage", "months_of_wage_per_10_years", "days_of_wage", "days_of_wage/month_of_service",
         "percent_of_wage", "percent_of_monthly_wage", "percent_increase",
         "percent_of_1987_wage_bill"}
TYPED = {"textile", "construction", "banks"}   # sectors whose earlier agreements were typed, allowances included


def attrs(line):
    return {k: "" if v == "-" and k in META else v for k, v in re.findall(r"(\w+)=(\S+)", line)}


def parse(path):
    """Return the list of sources of a file: dicts with keys sector, pdf, rows (and reason for @none)."""
    out, block = [], None
    name = os.path.basename(path)
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.strip()
        where = f"{name}:{n}"
        if not line or line.startswith("#"):
            continue
        if line.startswith(("@source", "@none")):
            out.append(dict(attrs(line), rows=[], none=line.startswith("@none"), where=where))
            block = None
        elif line.startswith("@allowance"):
            block = dict(attrs(line), where=where)
            missing = {"type", "article", "page", "unit"} - set(block)
            if missing or block["unit"] not in UNITS or out[-1]["none"]:
                sys.exit(f"{where}: bad @allowance line")
        elif line.startswith("reason:"):
            out[-1]["reason"] = line[7:].strip()
        elif line.startswith(("label:", "note:")):
            k, v = line.split(":", 1)
            block[k] = v.strip()
        elif line.startswith("dates:"):
            block["dates"] = [d.strip() for d in line[6:].split("|")]
            if any(not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) for d in block["dates"]) or \
                    block["dates"] != sorted(set(block["dates"])):
                sys.exit(f"{where}: A2 dates malformed or not ascending")
        else:
            m = re.fullmatch(r"([^:;|]+?)(?:;\s*regime=(\d+))?\s*:\s*([\d.|* ]+)", line)
            if not m or not block or "dates" not in block:
                sys.exit(f"{where}: cannot parse: {line}")
            vals = [v.strip() for v in m[3].split("|")]
            if len(vals) != len(block["dates"]) or not all(re.fullmatch(r"\d+(\.\d+)?\*?", v) for v in vals):
                sys.exit(f"{where}: A2 {len(vals)} amounts for {len(block['dates'])} dates")
            out[-1]["rows"].append(dict(block, group=m[1], regime=m[2] or "", values=vals, where=where))
    return out


def page_text(cache, pdf, page):
    if (pdf, page) not in cache:
        path = next((p for d in ("pdf", "jort") for p in [os.path.join(HERE, "cache", d, pdf)] if os.path.exists(p)), None)
        t = ""
        if path:
            t = subprocess.run(["pdftotext", "-layout", "-f", page, "-l", page, path, "-"],
                               capture_output=True).stdout.decode("utf-8", "replace")
        cache[pdf, page] = t if len(re.findall(r"\d", t)) >= 30 else ""
    return cache[pdf, page]


def in_text(t, v, unit):
    """True if the amount is printed in the text: 57.800 may be 57,800, 57.8, 57 or 57800 (millimes)."""
    whole, _, dec = v.partition(".")
    forms = {f"{whole}[.,]{dec}", f"{dec}[.,]{whole}"} if dec else {whole}
    if dec:
        short = dec.rstrip("0")
        forms |= {f"{whole}[.,]{short}"} if short else {whole}
        if unit.startswith("TND"):
            forms.add(str(round(float(v) * 1000)))
    return any(re.search(rf"(?<![\d.,]){f}(?![\d]|[.,]\d)", t) for f in forms)


def main(mode):
    meta = {}
    for r in csv.DictReader(open(os.path.join(CSV, "jort_agreements.csv"), encoding="utf-8")):
        meta[r["sector"], r["pdf"]] = r
    offsets, ocr = defaultdict(set), set()
    for r in csv.DictReader(open(os.path.join(CSV, "wage_grids.csv"), encoding="utf-8")):
        whole = r["read_from"] == "text_layer" and r["pdf_file"][:3] in ("ar_", "fr_") and r["sector"] not in TYPED
        if (r["read_from"] == "ocr" and r["jort_date"] >= "1988") or whole:   # whole: text layer of a whole issue
            ocr.add((r["sector"], r["pdf_file"]))
        if r["jort_page"]:
            offsets[r["pdf_file"]].add(int(r["jort_page"]) - int(r["pdf_page"]))
    sources = [s for p in sorted(glob.glob(os.path.join(TR, "*.txt"))) for s in parse(p)]
    fails, cache, out, summary, seen, factors = [], {}, [], [], set(), 0
    text = Counter()

    keys = [(s["sector"], s["pdf"]) for s in sources]
    fails += [f"A1 {k}: listed twice" for k, n in Counter(keys).items() if n > 1]
    texts = {r["key"] + ".pdf" for r in csv.DictReader(open(os.path.join(HERE, "jort_texts.csv"), encoding="utf-8"))}
    # agreements of which only the wage grids were read, from a single text or from a whole issue: allowances not typed yet
    machine = {k for k in meta if k[1] in texts or k in ocr}
    unread = [k for k in meta if k not in keys and k in machine]
    fails += [f"A1 {k}: neither @source nor @none" for k in meta if k not in keys and k not in machine]
    for s in sources:
        k = (s["sector"], s["pdf"])
        m = {c: s[c] if c in s else meta.get(k, {}).get(c) for c in META}
        if k not in meta and not all(c in s for c in META):
            fails.append(f"A1 {k} ({s['where']}): not in jort_agreements.csv")
            continue
        if s["none"] == bool(s["rows"]) or (s["none"] and "reason" not in s):
            fails.append(f"A1 {s['where']}: empty @source, or @none without a reason")
        off = {int(s["jort_offset"])} if "jort_offset" in s else offsets[s["pdf"]]
        pairs = defaultdict(list)
        for r in s["rows"]:
            nums = [float(v.rstrip("*")) for v in r["values"]]
            later = re.search(r"printed on PDF page (\d+)", r.get("note", ""))
            inc = r["type"].endswith("_increase")
            if not inc and nums != sorted(nums):
                fails.append(f"A3 {r['where']}: amounts fall")
            if not inc and r["unit"].startswith("TND"):
                for i in range(1, len(nums)):
                    if r["dates"][i] < "2011" or any(v.endswith("*") for v in r["values"][i - 1:i + 1]):
                        continue
                    pairs[r["dates"][i - 1], r["dates"][i]].append((nums[i - 1], nums[i], r["where"]))
            for d, v in zip(r["dates"], r["values"]):
                flag = "misprint_confirmed" if v.endswith("*") else ""
                v, page = v.rstrip("*"), r["page"]
                key = (k, r["type"], r["article"], d, r["group"], r["regime"], r["unit"])
                if key in seen:
                    fails.append(f"A2 {r['where']}: typed twice")
                seen.add(key)
                t = page_text(cache, s["pdf"], page) if r["unit"].startswith("TND") else ""
                if t and later and not in_text(t, v, r["unit"]):
                    page = later[1]
                    t = page_text(cache, s["pdf"], page)
                found = "" if not t else ("yes" if in_text(t, v, r["unit"]) else "no")
                text[found] += 1
                if found == "no":
                    fails.append(f"A5 {r['where']}: {v} not in the text of {s['pdf']} p. {page}")
                out.append(dict(m, sector=s["sector"], allowance=r["type"], article=r["article"].replace("-", "", 1)
                                if r["article"] == "-" else r["article"], effective_date=d, staff_group=r["group"],
                                regime_hours=r["regime"], value=v, unit=r["unit"], flag=flag, label=r.get("label", ""),
                                note=r.get("note", ""), pdf_file=s["pdf"], pdf_page=page,
                                jort_page=int(page) + min(off) if len(off) == 1 else "", in_text_layer=found))
        for (d0, d1), v in pairs.items():
            f = statistics.median(b / a for a, b, _ in v)
            c = statistics.median(b - a for a, b, _ in v)
            f = min((round(f, 4), f), key=lambda x: sum(abs(b - a * x) > .0011 for a, b, _ in v))
            bad = [w for a, b, w in v if abs(b - a * f) > .0011]
            if bad and any(abs(b - a - c) > .0011 for a, b, _ in v):
                fails += [f"A4 {w}: {d1} is not {d0} x {f:.4f}" for w in bad]
            factors += len(v)
        summary.append(dict(m, sector=s["sector"], pdf_file=s["pdf"], n_allowances=len({(r['type'], r['article']) for r in s["rows"]}),
                            n_amounts=sum(len(r["values"]) for r in s["rows"]), reason=s.get("reason", "")))

    n = sum(1 for s in sources if not s["none"])
    print(f"{len(out)} amounts from {n} instruments; {len(sources) - n} instruments print none; "
          f"{len(unread)} not read yet; {len(fails)} failures")
    for f in fails:
        print("  " + f)
    print(f"A4 compared {factors} successive pairs; A5: {text['yes']} amounts found in a text layer, "
          f"{text['no']} not found, {text['']} not checked (scanned page, or not in dinars)")
    if mode == "build":
        for name, rows, cols in (("allowances.csv", out, FIELDS),
                                 ("allowance_sources.csv", summary, ["sector"] + META + ["pdf_file", "n_allowances", "n_amounts", "reason"])):
            with open(os.path.join(CSV, name), "w", encoding="utf-8", newline="") as fh:
                w = csv.DictWriter(fh, cols, lineterminator="\n")
                w.writeheader()
                w.writerows(rows)
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("check", "build"):
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
