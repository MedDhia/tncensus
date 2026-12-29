"""Parse and check the wage-grid transcriptions in data-raw/wages/transcribed/.

    python3 -I data-raw/wages/extract_wages.py check [sector ...]   # parse + checks, write nothing
    python3 -I data-raw/wages/extract_wages.py build                # also write csv/wage_grids.csv

Transcription format (one file per sector: transcribed/<sector>.txt for the latest avenant,
transcribed/history/<sector>.txt for the convention and the earlier ones)
--------------------------------------------------------------------
    # comment                         kept in the file; explain doubts and failed checks here
    @agreement sector=<slug> page_id=<n> pdf=<file in sources.csv> avenant=<n> signed=YYYY-MM-DD
               approved=YYYY-MM-DD jort_no=<n> jort_date=YYYY-MM-DD lang=ar|fr   (one line)
    @grid table=<n> pdf_page=<n> jort_page=<n> basis=hourly|monthly|daily effective=YYYY-MM-DD|undated
          [regime=<weekly hours, e.g. 48|40|42>] [group=<staff group code>] [rot=<deg>] [part=<a,b..>]
          [printed=millimes]  the table prints whole millimes; values are divided by 1000
          [printed=millimes_decimals]  the table prints millimes and fractions of a millime (152.25)
          [supplement=included|excluded]  what the footnote says on the 1981-82 supplement, when the note
                              itself is not typed (ocr grids)
          [link=none]         the rise from the previous grid follows no common factor or amount: C3 is skipped
    title: <table heading as printed>
    note: <printed footnote>            (optional, repeatable)
    img: all                            every cell read on the scan, or
    text: all                           every cell copied from the PDF's own text layer (digital JORT),
                                        then compared with the page image, or
    ocr: all                            every cell read by two independent OCR readers and settled by the same
                                        cell in the agreements before and after (ocr/README.md); one of the three
                                        is required
    cols: 0 1 2 ...                     echelon (درجة) numbers as printed
    seniority: t0 | t1 | ...            optional; cumulative seniority (الأقدمية) printed under each echelon,
                                        '|'-separated
    stay: t0 | t1 | ...                 optional; years to spend in each echelon (مدة البقاء بالدرجة)
    <category>[;<subcategory>] | v0 v1 ...

A file may hold several @agreement blocks (e.g. a convention and a later avenant);
each @grid belongs to the @agreement above it.

Cell tokens: 2.850 (dinars, '.' before the millimes, no thousands separator),
'-' nothing printed in the cell, '?' illegible, '123.456*' printed value that fails a
check and is confirmed on the scan (misprint kept as printed; explain in a comment),
'123.456~' a cell whose glyph is incomplete or ambiguous on the scan (two independent readings could
not settle a digit) and whose value is the one reading the cross-year check C3 admits (explain in a
comment; such cells are excluded from C3, which they cannot confirm independently).

A table printed in several parts (columns split over two pages, or rows continued)
uses the same table=<n> with part=a, part=b ...; the parts are joined on the row label,
so each part repeats the labels for its own columns.

Checks
------
C1  every data line has as many cells as cols:
C2  within a row, values do not decrease with the echelon
C3  across two grids of the same sector, basis, regime and group with the same row labels
    and columns, but successive effective dates, each cell equals the earlier cell times a
    common factor (or plus a common amount per row), to the millime
C4  categories do not overlap: at each echelon, the value of a row is not below the row
    printed above it (reported as a warning only: some grids are not ordered)
"""
import csv
import glob
import os
import re
import statistics
import sys
from collections import OrderedDict, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
TR = os.path.join(HERE, "transcribed")
OUT = os.path.join(HERE, "csv")

AGREEMENT_KEYS = {"sector", "page_id", "pdf", "avenant", "signed", "approved", "jort_no", "jort_date", "lang",
                  "instrument"}
GRID_REQUIRED = {"table", "pdf_page", "basis", "effective"}
GRID_KEYS = GRID_REQUIRED | {"jort_page", "regime", "group", "rot", "part", "unit", "printed", "link", "supplement"}
BASES = {"hourly", "monthly", "daily"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NUM = re.compile(r"^\d+(\.(\d{1,3}|\d{3}5))?[*~]?$")   # a few hourly wages are printed to half a millime: 0,6575
NUM_MILLIMES = re.compile(r"^\d+(\.\d{1,2})?[*~]?$")     # printed=millimes_decimals


class ParseError(Exception):
    pass


def kv(s, where):
    out = OrderedDict()
    for m in re.finditer(r'(\w+)=("([^"]*)"|\S+)', s):
        out[m.group(1)] = m.group(3) if m.group(3) is not None else m.group(2)
    rest = re.sub(r'(\w+)=("([^"]*)"|\S+)', "", s).strip()
    if rest:
        raise ParseError(f"{where}: cannot parse '{rest}'")
    return out


def grid_supplement(g):
    return g["attrs"].get("supplement") or supplement(g["notes"])


def supplement(notes):
    """Whether the printed wages include the 1981-82 supplement (indemnité complémentaire provisoire,
    decrees 81-437 and 82-501), as the table's own footnote says; '' if it says nothing."""
    t = " ".join(notes)
    if "437" not in t:
        return ""
    if re.search(r"non comprise|غير داخلة", t, re.I):
        return "excluded"
    return "included" if re.search(r"comprennent|تتضمن", t) else ""


def parse_cell(tok, where, num=NUM):
    if tok in ("-", "?"):
        return None, {"-": "not_printed", "?": "illegible"}[tok]
    if not num.match(tok):
        raise ParseError(f"{where}: bad cell '{tok}'")
    if tok.endswith("*"):
        return float(tok[:-1]), "misprint_confirmed"
    if tok.endswith("~"):
        return float(tok[:-1]), "resolved_by_check"
    return float(tok), ""


def parse_file(path):
    sector_file = os.path.splitext(os.path.basename(path))[0]
    agreements, grids = [], []
    agr = grid = None
    for ln, raw in enumerate(open(path, encoding="utf-8"), 1):
        line = raw.rstrip("\n")
        where = f"{os.path.basename(path)}:{ln}"
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("@agreement"):
            agr = kv(s[len("@agreement"):], where)
            bad = set(agr) - AGREEMENT_KEYS
            if bad:
                raise ParseError(f"{where}: unknown agreement keys {bad}")
            for k in ("sector", "page_id", "pdf"):
                if k not in agr:
                    raise ParseError(f"{where}: @agreement needs {k}=")
            if agr["sector"] != sector_file:
                raise ParseError(f"{where}: sector={agr['sector']} but file is {sector_file}.txt")
            for k in ("signed", "approved", "jort_date"):
                if k in agr and not DATE.match(agr[k]):
                    raise ParseError(f"{where}: {k} must be YYYY-MM-DD")
            agr["_line"] = ln
            agreements.append(agr)
            grid = None
            continue
        if s.startswith("@grid"):
            if agr is None:
                raise ParseError(f"{where}: @grid before @agreement")
            g = kv(s[len("@grid"):], where)
            bad = set(g) - GRID_KEYS
            if bad:
                raise ParseError(f"{where}: unknown grid keys {bad}")
            miss = GRID_REQUIRED - set(g)
            if miss:
                raise ParseError(f"{where}: @grid needs {miss}")
            if g["basis"] not in BASES:
                raise ParseError(f"{where}: basis must be one of {BASES}")
            if not DATE.match(g["effective"]) and g["effective"] != "undated":
                raise ParseError(f"{where}: effective must be YYYY-MM-DD or 'undated'")
            if "regime" in g and not re.fullmatch(r"\d{2}", g["regime"]):
                raise ParseError(f"{where}: regime must be the weekly hours, e.g. 48 or 40")
            grid = dict(attrs=g, agreement=agr, title="", notes=[], img=False, cols=None, seniority=None, stay=None,
                        rows=OrderedDict(), line=ln, file=os.path.relpath(path, TR))
            grids.append(grid)
            continue
        if grid is None:
            raise ParseError(f"{where}: line outside a @grid: {s[:40]}")
        if s.startswith("title:"):
            grid["title"] = s[6:].strip()
        elif s.startswith("note:"):
            grid["notes"].append(s[5:].strip())
        elif s.startswith(("img:", "text:", "ocr:")):
            mode, _, rest = s.partition(":")
            if rest.strip() != "all":
                raise ParseError(f"{where}: only '{mode}: all' is accepted")
            grid["img"] = {"img": "image", "text": "text_layer", "ocr": "ocr"}[mode]
        elif s.startswith("cols:"):
            grid["cols"] = s[5:].split()
        elif s.startswith("seniority:"):
            grid["seniority"] = [t.strip() for t in s[10:].split("|")]
        elif s.startswith("stay:"):
            grid["stay"] = [t.strip() for t in s[5:].split("|")]
        elif "|" in s:
            if grid["cols"] is None:
                raise ParseError(f"{where}: data line before cols:")
            label, vals = s.split("|", 1)
            label = label.strip()
            toks = vals.split()
            if label in grid["rows"]:
                raise ParseError(f"{where}: duplicate row label '{label}'")
            printed = grid["attrs"].get("printed")
            cells = [parse_cell(t, where, NUM_MILLIMES if printed == "millimes_decimals" else NUM) for t in toks]
            if printed == "millimes_decimals":
                cells = [(None if v is None else round(v / 1000, 5), f) for v, f in cells]
            if printed == "millimes":
                if any("." in t for t in toks):
                    raise ParseError(f"{where}: decimal point in a table printed in millimes")
                cells = [(None if v is None else round(v / 1000, 3), f) for v, f in cells]
            grid["rows"][label] = dict(cells=cells, line=ln)
        else:
            raise ParseError(f"{where}: cannot parse line: {s[:60]}")
    for g in grids:
        where = f"{g['file']}:{g['line']}"
        if not g["img"]:
            raise ParseError(f"{where}: grid lacks 'img: all', 'text: all' or 'ocr: all'")
        if not g["rows"]:
            raise ParseError(f"{where}: grid has no rows")
        for key in ("seniority", "stay"):
            if g[key] is not None and len(g[key]) != len(g["cols"]):
                raise ParseError(f"{where}: {key} has {len(g[key])} entries for {len(g['cols'])} cols")
    return agreements, grids


def merge_parts(grids):
    """Join part=a,b,... of one table into a single grid (columns concatenated per row)."""
    out, byk = [], OrderedDict()
    for g in grids:
        k = (g["file"], id(g["agreement"]), g["attrs"]["table"])
        byk.setdefault(k, []).append(g)
    for k, parts in byk.items():
        if len(parts) == 1:
            out.append(parts[0])
            continue
        parts = sorted(parts, key=lambda g: g["attrs"].get("part", ""))
        base = dict(parts[0])
        base["attrs"] = dict(parts[0]["attrs"])
        base["pdf_pages"] = [p["attrs"]["pdf_page"] for p in parts]
        base["jort_pages"] = {p["attrs"]["pdf_page"]: p["attrs"].get("jort_page", "") for p in parts}
        cols, sen, stay, rows = [], [], [], OrderedDict()
        for p in parts:
            for key in ("basis", "effective", "regime", "group"):
                if p["attrs"].get(key) != base["attrs"].get(key):
                    raise ParseError(f"{p['file']}:{p['line']}: part differs from part a in {key}")
            cols += p["cols"]
            sen += p["seniority"] or ["-"] * len(p["cols"])
            stay += p.get("stay") or ["-"] * len(p["cols"])
        labels = list(OrderedDict.fromkeys(lab for p in parts for lab in p["rows"]))
        for lab in labels:
            cells, cell_pages = [], []
            for p in parts:
                r = p["rows"].get(lab)
                n = len(p["cols"])
                cells += r["cells"] if r else [(None, "not_printed")] * n
                cell_pages += [p["attrs"]["pdf_page"]] * n
            rows[lab] = dict(cells=cells, line=(parts[0]["rows"].get(lab) or {}).get("line"), pages=cell_pages)
        base.update(cols=cols, seniority=sen if any(t != "-" for t in sen) else None,
                    stay=stay if any(t != "-" for t in stay) else None, rows=rows)
        out.append(base)
    return out


def check(grids, verbose=True):
    fails, warns = [], []
    n_cells = 0
    for g in grids:
        where = f"{g['file']} table {g['attrs']['table']}"
        ncol = len(g["cols"])
        prev = None
        for lab, r in g["rows"].items():
            mis = {i for i, (_, f) in enumerate(r["cells"]) if f == "misprint_confirmed"}
            vals = [v for v, _ in r["cells"]]
            n_cells += len(vals)
            if len(vals) != ncol:
                fails.append(f"C1 {where} row '{lab}' (line {r['line']}): {len(vals)} cells for {ncol} cols")
                continue
            for i in range(1, ncol):
                a, b = vals[i - 1], vals[i]
                if a is not None and b is not None and b < a and "misprint_confirmed" not in (r["cells"][i][1], r["cells"][i - 1][1]):
                    fails.append(f"C2 {where} row '{lab}' (line {r['line']}): echelon {g['cols'][i]} {b:.3f} < {a:.3f}")
            if prev is not None:
                for i in range(ncol):
                    a, b = prev[1][i] if i < len(prev[1]) else None, vals[i]
                    if a is not None and b is not None and b < a and i not in mis and i not in prev[2]:
                        warns.append(f"C4 {where} row '{lab}' below row '{prev[0]}' at echelon {g['cols'][i]}")
                        break
            prev = (lab, vals, mis)
    # C3: successive grids with the same rows (echelons added at the end by an avenant are ignored)
    fam = defaultdict(list)
    for g in grids:
        a = g["attrs"]
        # the supplement dates from 1981: earlier grids are a family of their own
        sup = "before" if a["effective"] < "1981" else grid_supplement(g) or ("included" if g["img"] == "ocr" else "")
        key = (g["file"], a["basis"], a.get("regime", ""), a.get("group", ""), sup, tuple(g["rows"]))
        fam[key].append(g)
    n_c3 = 0
    for key, gs in fam.items():
        gs = sorted(gs, key=lambda g: g["attrs"]["effective"])
        for g1, g2 in zip(gs, gs[1:]):
            if g1["attrs"]["effective"] == g2["attrs"]["effective"] or "undated" in (g1["attrs"]["effective"], g2["attrs"]["effective"]):
                continue
            n = min(len(g1["cols"]), len(g2["cols"]))
            if g2["attrs"].get("link") == "none" or g1["cols"][:n] != g2["cols"][:n]:
                continue
            where = f"{g2['file']} {g1['attrs']['effective']} table {g1['attrs']['table']}->{g2['attrs']['effective']} table {g2['attrs']['table']}"
            pairs = [(lab, i, c1[0], c2[0]) for lab in g1["rows"]
                     for i, (c1, c2) in enumerate(zip(g1["rows"][lab]["cells"], g2["rows"][lab]["cells"]))
                     if c1[0] and c2[0]]
            if not pairs:
                continue
            ratios = sorted(b / a for _, _, a, b in pairs)
            r = statistics.median(ratios)
            # refine the common factor on the largest values (least rounding noise)
            big = sorted(pairs, key=lambda p: -p[2])[: max(5, len(pairs) // 4)]
            r = statistics.median(b / a for _, _, a, b in big)
            # the factor itself is only known to the rounding: machine-read tables get half a millime more
            tol = 0.0016 if "ocr" in (g1["img"], g2["img"]) else 0.0011
            bad_rows = defaultdict(list)
            for lab, i, a, b in pairs:
                n_c3 += 1
                if abs(b - a * r) > tol + 2e-6 * b:
                    bad_rows[lab].append((i, a, b))
            for lab, bad in bad_rows.items():
                cells = g2["rows"][lab]["cells"]
                diffs = [round(c2[0] - c1[0], 3) for c1, c2 in zip(g1["rows"][lab]["cells"], cells)
                         if c1[0] and c2[0] and not {c1[1], c2[1]} & {"misprint_confirmed", "resolved_by_check"}]
                if diffs and max(abs(d - statistics.median(diffs)) for d in diffs) <= 0.0011 + 1e-9:
                    continue  # constant amount added to the row
                for i, a, b in bad:
                    if {cells[i][1], g1["rows"][lab]["cells"][i][1]} & {"misprint_confirmed", "resolved_by_check"}:
                        continue
                    fails.append(f"C3 {where} row '{lab}' echelon {g2['cols'][i]}: {a:.3f} x {r:.5f} = {a*r:.3f}"
                                 f" but {b:.3f} (diff {b-a*r:+.3f})")
    if verbose:
        print(f"grids {len(grids)}  cells {n_cells}  C3 comparisons {n_c3}  failures {len(fails)}  warnings {len(warns)}")
        for f in fails:
            print("FAIL", f)
        for w in warns:
            print("warn", w)
    return fails, warns, n_cells


def seniority_years(tok):
    return int(tok) if tok and re.fullmatch(r"\d+", tok) else None


def wage_text(v):
    """Three decimals (whole millimes), more only where the table prints fractions of a millime."""
    if v is None:
        return ""
    return next(f"{v:.{n}f}" for n in (3, 4, 5) if n == 5 or abs(round(v, n) - v) < 1e-7)


def records(grids):
    for g in grids:
        a, ag = g["attrs"], g["agreement"]
        unit = a.get("unit") or {"hourly": "TND/hour", "monthly": "TND/month", "daily": "TND/day"}[a["basis"]]
        for lab, r in g["rows"].items():
            cat, _, sub = lab.partition(";")
            for i, (v, flag) in enumerate(r["cells"]):
                sen = g["seniority"][i] if g["seniority"] else ""
                stay = g["stay"][i] if g.get("stay") else ""
                yield OrderedDict(
                    sector=ag["sector"], page_id=ag["page_id"], instrument=ag.get("instrument", "avenant"),
                    avenant=ag.get("avenant", ""), signed=ag.get("signed", ""), approved=ag.get("approved", ""),
                    jort_no=ag.get("jort_no", ""), jort_date=ag.get("jort_date", ""), lang=ag.get("lang", ""),
                    table_no=a["table"], effective_date="" if a["effective"] == "undated" else a["effective"], pay_basis=a["basis"],
                    regime_hours=a.get("regime", ""), staff_group=a.get("group", ""),
                    category=cat.strip(), subcategory=sub.strip(), row_order=list(g["rows"]).index(lab) + 1,
                    echelon=g["cols"][i], seniority_printed="" if sen == "-" else sen,
                    seniority_years=seniority_years(sen) if sen else None,
                    years_in_echelon_printed="" if stay == "-" else stay,
                    value=wage_text(v), unit=unit, flag=flag, read_from=g["img"],
                    supplement_1981=grid_supplement(g),
                    pdf_file=ag["pdf"], pdf_page=(page := (r.get("pages") or [a["pdf_page"]] * len(r["cells"]))[i]),
                    jort_page=g["jort_pages"][page] if "jort_pages" in g else a.get("jort_page", ""), table_title=g["title"],
                )


def load(sectors=None):
    files = sorted(glob.glob(os.path.join(TR, "*.txt"))) + sorted(glob.glob(os.path.join(TR, "history", "*.txt")))
    if sectors:
        files = [f for f in files if os.path.splitext(os.path.basename(f))[0] in sectors]
    allg, alla = [], []
    for f in files:
        a, g = parse_file(f)
        alla += a
        allg += merge_parts(g)
    return alla, allg


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    sectors = sys.argv[2:]
    agreements, grids = load(sectors)
    fails, warns, n = check(grids)
    if mode == "build":
        if sectors:
            sys.exit("build takes no sector list")
        os.makedirs(OUT, exist_ok=True)
        recs = list(records(grids))
        with open(os.path.join(OUT, "wage_grids.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(recs[0]))
            w.writeheader()
            w.writerows(recs)
        with open(os.path.join(OUT, "wage_grids_checks.txt"), "w", encoding="utf-8") as f:
            f.write(f"grids {len(grids)} cells {n} failures {len(fails)} warnings {len(warns)}\n")
            f.writelines(f"FAIL {x}\n" for x in fails)
            f.writelines(f"warn {x}\n" for x in warns)
        keys = ["sector", "page_id", "instrument", "avenant", "signed", "approved", "jort_no", "jort_date", "lang", "pdf"]
        with open(os.path.join(OUT, "jort_agreements.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=keys + ["n_grids"])
            w.writeheader()
            for a in agreements:
                row = {k: a.get(k, "") for k in keys}
                row["instrument"] = row["instrument"] or "avenant"
                row["n_grids"] = sum(1 for g in grids if g["agreement"] is a)
                w.writerow(row)
        print(f"wrote {len(recs)} rows")
    sys.exit(1 if fails and mode == "check" else 0)


if __name__ == "__main__":
    main()
