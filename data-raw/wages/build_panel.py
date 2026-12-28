"""Yearly panel of grid wages: one row per job (grade of a sector's scale) and calendar year.

    python3 -I data-raw/wages/build_panel.py            write csv/wage_panel.csv, csv/yearly_reference.csv; print the checks

Reads csv/wage_grids.csv, csv/jort_agreements.csv, csv/allowance_sources.csv, recent_minimum_wages.csv, panel_links.csv (rows followed
across a change of scale or of wording), smig_history.csv (decrees on the minimum wage) and cpi.csv (consumer prices). See README.md, "Yearly panel".
"""
import calendar
import csv
import datetime as dt
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "csv")
H48, H40 = 208.0, 520 / 3
# hourly scales paid for a week of 40 hours: stated by the agreement, or shown by the size of the 1981-82 supplement
# that the hourly wage absorbs in 1993 (0.173 to 0.211 at 40 hours, 0.146 to 0.192 at 48)
HOURS40 = {"alcoholic_beverages", "building_materials_trade", "cleaning_products", "flour_mills", "foundry_mechanical", "glass_mirrors",
           "leather", "mechanics_fuel_stations", "paint", "pasta_couscous", "press", "printing_paper", "soap_oil_refining",
           "soft_drinks", "vehicle_dealers", "wood_furniture"}
STATED40 = {"wood_furniture", "mechanics_fuel_stations", "paint", "press"}
STATED48 = {"dairy", "salt_works", "bakeries"}
# hourly scales that repeat a monthly one: left out
REPEATED = {"bakeries": "1990", "building_materials_trade": "1975", "paint": "1975", "salt_works": "1975"}
# scales whose raises are known to be missing from the grids
KNOWN_GAPS = {("press", 1983): "avenant 1 raises every wage by 10 dinars without printing a grid",
              ("bakeries", 1983): "avenant 1 raises every wage by 26.199 dinars without printing a grid",
              ("banks", 2007): "raises of 2008-2011 were not published"}
# the supplement in force from February 1982: decree 81-437 (by wage of March 1981) plus decree 82-501. Highest wage of each
# bracket and supplement: a month, and an hour for weeks of 48 and 40 hours
MONTHLY48 = [(54.704, 30.368), (82, 32.5), (110, 35), (140, 37.5), (1e9, 40)]
MONTHLY40 = [(54.704, 30), (82, 32.5), (110, 35), (140, 37.5), (1e9, 40)]
HOURLY48 = [(0.263, 0.146), (0.394, 0.156), (0.529, 0.168), (0.673, 0.180), (1e9, 0.192)]
HOURLY40 = [(0.315, 0.173), (0.473, 0.187), (0.635, 0.202), (0.808, 0.215), (1e9, 0.230)]
# the same brackets from April 1981 to January 1982: decree 81-437 alone
FIRST_MONTH, FIRST48, FIRST40 = [10, 12.5, 15, 17.5, 20], [0.048, 0.060, 0.072, 0.084, 0.096], [0.058, 0.072, 0.087, 0.100, 0.115]
# raise of the lowest grade from March 1981 to the grid of a later year, dinars a month; higher grades got 6 % of the difference more per 10 dinars
# (fitted on textile and knitwear, which print the May 1994 and 1995 wages with and without the supplement: right in 882 of 910 cells)
SINCE_1981 = {"1983": 10, "1984": 10, "1985": 10, "1987": 10, "1988": 25, "1989": 25, "1990": 35, "1991": 45, "1992": 55, "1993": 63}


def wage_1981(monthly, year):
    up = SINCE_1981[year]
    return monthly - up - 0.006 * up * max(0.0, monthly - 54.7 - up)


def day(s):
    return dt.date.fromisoformat(s)


def f(x):
    return float(x) if x not in ("", None) else None


def load_links():
    out = defaultdict(list)
    for r in csv.DictReader(open(os.path.join(HERE, "panel_links.csv"), encoding="utf-8")):
        out[r["sector"], r["pay_basis"], r["staff_group"], r["category"], r["subcategory"]].append(r)
    return out


def scale_name(sector, basis, group, n_rows):
    """Tables of one sector that share row labels but not staff."""
    if sector == "bakeries" and basis == "monthly" and not group:
        return "office" if n_rows == 8 else "technical"
    if sector == "toiletries_perfumery" and not group:
        return "grades_1_to_9" if n_rows == 9 else "production"
    return group


def read_rows():
    """One record per printed row: the wages at step 1, step 10 and the last step."""
    rows = {}
    for r in csv.DictReader(open(os.path.join(CSV, "wage_grids.csv"), encoding="utf-8")):
        if r["sector"] == "civil_service":
            continue
        k = (r["sector"], r["effective_date"], r["approved"] or r["jort_date"], r["pdf_file"], r["table_no"], int(r["row_order"]))
        rows.setdefault(k, (r, []))[1].append(f(r["value"]))
    n = defaultdict(int)
    for k in rows:
        n[k[:5]] += 1
    out = []
    for k, (r, v) in rows.items():
        r = dict(r, date=r["effective_date"], approved=k[2], n_rows=n[k[:5]], v=v)
        if r["sector"] == "insurance" and r["date"] == "1990-06-01" and r["table_no"] == "2":
            continue  # second scale of that date, for the firms that had paid the raises of the public sector
        if r["pay_basis"] == "hourly" and r["date"][:4] >= REPEATED.get(r["sector"], "9999"):
            continue
        if r["sector"] == "mechanics_fuel_stations" and r["pay_basis"] == "hourly" and r["date"] < "1999":
            continue
        if r["sector"] == "press" and r["pay_basis"] == "monthly":
            continue
        out.append(r)
    return out


def follow(rows, links):
    used = set()
    for r in rows:
        g = scale_name(r["sector"], r["pay_basis"], r["staff_group"], r["n_rows"])
        key = (r["sector"], r["pay_basis"], g, r["category"], r["subcategory"])
        if r["sector"] == "electrical_electronics":
            key = key[:2] + ((g or "supervisors_managers") + "_" + r["regime_hours"] + "h",) + key[3:]
        r["linked"] = ""
        for ln in links.get(key, []):
            if ln["from"] <= r["date"] <= ln["to"]:
                key = (key[0], "monthly" if key[0] == "mechanics_fuel_stations" else key[1],
                       ln["to_staff_group"], ln["to_category"], ln["to_subcategory"])
                r["linked"] = ln["reason"]
                used.add(id(ln))
                break
        r["key"] = key
    left = [ln for v in links.values() for ln in v if id(ln) not in used]
    if left:
        sys.exit(f"{len(left)} links never used, e.g. {left[0]}")
    return rows


def hours(r):
    """Hours a month of an hourly wage, and where they come from."""
    if r["regime_hours"]:
        return float(r["regime_hours"]) * 52 / 12, "stated"
    s = r["sector"]
    if s in HOURS40:
        return H40, "stated" if s in STATED40 else "inferred"
    return H48, "stated" if s in STATED48 else "inferred"


def load_smig():
    """Minimum wage decrees of 1974-2028: smig_history.csv, then recent_minimum_wages.csv from May 2024."""
    out = [r for r in csv.DictReader(open(os.path.join(HERE, "smig_history.csv"), encoding="utf-8"))]
    new = defaultdict(dict)
    for r in csv.DictReader(open(os.path.join(HERE, "recent_minimum_wages.csv"), encoding="utf-8")):
        if r["measure"] == "smig" and r["effective_date"] > out[-1]["effective_date"]:
            k = ("smig_month_" if r["pay_basis"] == "monthly" else "smig_hour_") + r["regime_hours"] + "h"
            new[r["effective_date"]][k] = r["value"]
    return out + [dict(v, effective_date=d) for d, v in sorted(new.items())]


def load_cpi():
    """Consumer prices, 2025 = 100: the published series joined at the year each newer one starts (see cpi.csv)."""
    s = defaultdict(dict)
    for r in csv.DictReader(open(os.path.join(HERE, "cpi.csv"), encoding="utf-8")):
        s[r["series"], r["base"]][int(r["year"])] = float(r["value"])
    s["ins", "2015"][2015] = 100.0
    out = {}
    for k, join in ((("ins", "2015"), 2015), (("ins", "2010"), 2012), (("ins", "2005"), 2008), (("ins", "2000"), 2002),
                    (("ins", "1990"), 1996), (("wdi", "2010"), 1983), (("wdi_archive", "1987"), 1970)):
        last = min(out) if out else None
        link = out[last] / s[k][last] if out else 1.0
        out.update({y: v * link for y, v in s[k].items() if y >= join and y not in out})
    return {y: v / out[2025] * 100 for y, v in out.items()}


def smig_year(smig, y, regime):
    """Minimum wage a month: mean of the year by days, and in December; the special allowance of 1989-1992 is included."""
    h = H48 if regime == "48h" else H40
    val = []
    for r in smig:
        # the raise of the supplement (February 1982 on) is not proportional to hours at 40 h: use the monthly amount printed
        v = f(r.get("smig_month_" + regime)) or f(r["smig_hour_" + regime]) * h
        val.append((day(r["effective_date"]), v + (f(r.get("special_month")) or 0.0)))
    a, b = dt.date(y, 1, 1), dt.date(y + 1, 1, 1)
    if a < val[0][0]:
        return None, None
    tot = 0.0
    for (d, v), (nx, _) in zip(val, val[1:] + [(dt.date(9999, 1, 1), 0)]):
        n = (min(nx, b) - max(d, a)).days
        if n > 0:
            tot, dec = tot + v * n, v
    return tot / (b - a).days, dec


def decreed(ser, smig, w83):
    """Between the grids of 1974-77 and those of 1983 wages rose by decree, by the same amount for everybody: add a grid at the
    date of each decree. A step is kept only where these raises, plus the 10 dinars (48 millimes an hour) of January 1983, give
    the 1983 grid to within TOLERANCE; otherwise raises are missing and it stays unknown."""
    steps = [r for r in smig if "1975" < r["effective_date"] < "1983"]
    for k, v in ser.items():
        new = []
        for a, b in zip(v, v[1:]):
            due = [d for d in steps if a["date"] < d["effective_date"] < b["date"]]
            if not due:
                continue
            cur, base, made = list(a["v"]), None, []
            for d in due:
                e = d["effective_date"]
                if e < "1981":
                    h40 = (hours(a)[0] < 200) if a["pay_basis"] == "hourly" else (a["sector"] in HOURS40 or a["regime_hours"] == "40")
                    up = f(d["raise_hour" if a["pay_basis"] == "hourly" else "raise_month_40h" if h40 else "raise_month_48h"]) or 0.0
                    if not up:
                        continue
                    # nobody may be paid less than the minimum wage of the same decree
                    low = f(d["smig_hour_48h"]) if a["pay_basis"] == "hourly" else f(d["smig_month_40h" if h40 else "smig_month_48h"]) or \
                        f(d["smig_hour_48h"]) * (H40 if h40 else H48)
                    cur = [max(x + up, low) if x is not None else None for x in cur]
                made.append(dict(a, date=e, v=list(cur), decree=d["instrument"],
                                 supplement_1981="" if e < "1981" else "first" if e < "1982" else "excluded"))
            if b["date"] >= "1983":
                per = hours(a)[0] if a["pay_basis"] == "hourly" else 1.0
                ok = []
                for i, x in enumerate(cur):
                    y = month(b, b["v"][i]) if i < len(b["v"]) else None
                    full = None if y is None else y + supplement(b, i, w83)
                    due83 = 0.048 * per if a["pay_basis"] == "hourly" else 10.0
                    off = None if x is None or y is None else y - month(a, x) - due83
                    ok.append(off is not None and b["date"] < "1986" and abs(off) <= TOLERANCE * full)
                    if off is not None and b["date"] < "1986":
                        CHECK83.append((k, i, off, full))
                for m in made:
                    if m["date"] >= "1977":
                        m["v"] = [x if i < len(ok) and ok[i] else None for i, x in enumerate(m["v"])]
            new += made
        v += new
        v.sort(key=lambda r: (r["date"], r["approved"]))


TOLERANCE = 0.10
CHECK83 = []


def month(r, v):
    return None if v is None else v if r["pay_basis"] == "monthly" else v * hours(r)[0]


def supplement(r, step, w83):
    """The 1981-82 supplement a month, where the grid leaves it out. Its bracket is set by the wage of March 1981, taken as the
    January 1983 wage less the raises since then (the lowest grade then gets the minimum wage of the time, 0.263 an hour).
    Without a grid of 1983-1985, a later wage is brought back in the same way."""
    if r["supplement_1981"] not in ("excluded", "first"):
        return 0.0
    first = r["supplement_1981"] == "first"  # April 1981 to January 1982
    v, y = w83.get((r["key"], step)) or (r["v"][step], r["date"][:4])
    if r["pay_basis"] == "hourly":
        h = hours(r)[0]
        table, base = HOURLY48 if h > 200 else HOURLY40, wage_1981(v * 208, y) / 208
        return next((b if first else a) for (top, a), b in zip(table, FIRST48 if h > 200 else FIRST40) if base <= top + 0.0005) * h
    table = MONTHLY40 if r["sector"] in HOURS40 or r["regime_hours"] == "40" else MONTHLY48
    return next((b if first else a) for (top, a), b in zip(table, FIRST_MONTH) if wage_1981(v, y) <= top + 0.05)


def series(rows):
    """Grids of each job in date order, without those that a later agreement replaced."""
    s = defaultdict(list)
    for r in rows:
        s[r["key"]].append(r)
    out = {}
    for k, v in s.items():
        v.sort(key=lambda r: (r["date"], r["approved"]))
        keep = [r for r in v if not any(q["approved"] > r["approved"] and q["date"] <= r["date"] for q in v)]
        d = [r["date"] for r in keep]
        if len(set(d)) != len(d):
            sys.exit(f"two wages for one date: {k} {[x for x in d if d.count(x) > 1][:3]}")
        out[k] = keep
    return out


def gaps(ser):
    """Years between two grids for which an agreement is missing: the wage in force is unknown."""
    known = defaultdict(set)
    for name in ("jort_agreements.csv", "allowance_sources.csv"):
        for r in csv.DictReader(open(os.path.join(CSV, name), encoding="utf-8")):
            known[r["sector"]].add((r["approved"] or r["jort_date"], r["avenant"]))
    out = {}
    for k, v in ser.items():
        for a, b in zip(v, v[1:]):
            y0, y1 = int(a["date"][:4]), int(b["date"][:4])
            why = None
            if a["date"] < "1978" and b["date"] >= "1983":
                continue  # see decreed()
            if (k[0], y0) in KNOWN_GAPS and y1 - y0 > 1:
                why = KNOWN_GAPS[k[0], y0]
            elif y1 - y0 > 3 and a["avenant"] != b["avenant"]:
                between = {x[1] for x in known[k[0]] if a["approved"] < x[0] < b["approved"]}
                n0, n1 = int(a["avenant"] or 0), int(b["avenant"] or 0)
                need = {str(n) for n in range(n0 + 1, n1)} if b["instrument"] != "convention" else set()
                with_grid = {x for x in between if x in need and (k[0], x) in HAS_GRID}
                if need - between or with_grid:
                    why = "an agreement in between is missing or does not print this scale"
            if why:
                for y in range(y0 + 1, y1):
                    out[k, y] = why
    return out


HAS_GRID = set()


def build():
    rows = follow(read_rows(), load_links())
    HAS_GRID.update((r["sector"], r["avenant"]) for r in rows)
    ser = series(rows)
    w83 = {}
    for k, v in ser.items():
        for r in v:
            if r["date"][:4] in ("1983", "1984", "1985") and r["supplement_1981"] == "excluded":
                for i, x in enumerate(r["v"]):
                    if x:
                        w83.setdefault((k, i), (x, r["date"][:4]))
    gap = gaps(ser)
    smig = load_smig()
    decreed(ser, smig, w83)
    # identifiers: sector and rank, in the order of the scales as last printed
    order = defaultdict(list)
    for k, v in ser.items():
        order[k[0]].append((v[-1]["date"][:4] < "1999", k[1] != "hourly", k[2], v[-1]["date"][:4] < "2008", v[-1]["row_order"].zfill(3), k))
    ident = {}
    for s, v in order.items():
        for i, x in enumerate(sorted(v), 1):
            ident[x[-1]] = f"{s}_{i:03d}"
    out = []
    for k, v in ser.items():
        first, last = int(v[0]["date"][:4]), int(v[-1]["date"][:4])
        for y in range(first, last + 1):
            days = 366 if calendar.isleap(y) else 365
            spans = []
            for r, nx in zip(v, v[1:] + [None]):
                a = max(day(r["date"]), dt.date(y, 1, 1))
                b = min(day(nx["date"]) if nx else dt.date(y + 1, 1, 1), dt.date(y + 1, 1, 1))
                if (b - a).days > 0:
                    spans.append((r, a, (b - a).days))
            cur = spans[-1][0]
            why = gap.get((k, y), "")
            if cur.get("decree") and cur["date"] >= "1977" and cur["v"][0] is None:
                why = "raises were agreed between 1974 and 1983 that the grids do not show"
            # a year in which the unknown agreements end: only the grid printed that year counts
            if (k, y - 1) in gap and not why:
                spans = [s for s in spans if s[0]["date"][:4] == str(y)]
            hb, src = hours(cur) if cur["pay_basis"] == "hourly" else (None, "")
            wk = cur["regime_hours"] or ("40" if (hb and hb < 200) or (not hb and k[0] in HOURS40) else "48")
            rec = dict(job_id=ident[k], sector=k[0], year=y, staff_group=k[2], category=k[3], subcategory=k[4], pay_basis=cur["pay_basis"],
                       week_hours=wk, hours_source=src or
                       ("stated" if cur["regime_hours"] or k[0] in STATED40 | STATED48 else "inferred"), status="gap" if why else
                       "decreed" if cur.get("decree") else "new" if any(s[0]["date"][:4] == str(y) for s in spans) else "carried", gap_reason=why,
                       grid_date=cur["date"], avenant=cur["avenant"], months_covered=round(sum(s[2] for s in spans) / days * 12, 1),
                       n_steps=len(cur["v"]), linked=cur["linked"])
            for name, step in (("entry", 0), ("step10", 9), ("top", -1)):
                tot = grid = n = 0
                sup = 0.0
                for r, a, d in spans:
                    x = r["v"]
                    i = len(x) - 1 if step == -1 else step
                    if i >= len(x) or x[i] is None:
                        n = 0
                        break
                    g = month(r, x[i])
                    s = supplement(r, i, w83)
                    if s and k[0] == "banks" and a.year >= 1989:
                        s += 15.0
                    grid += g * d
                    sup += s * d
                    n += d
                ok = n and not why and len(spans)
                rec[f"wage_{name}"] = f"{(grid + sup) / n:.3f}" if ok else ""
                if name == "entry":
                    rec["supplement_added"] = f"{sup / n:.3f}" if ok else ""
            x = cur["v"][0]
            rec["wage_entry_december"] = "" if why or x is None else f"{month(cur, x) + supplement(cur, 0, w83) + (15.0 if k[0] == 'banks' and cur['supplement_1981'] == 'excluded' and y >= 1989 else 0):.3f}"
            out.append(rec)
    out.sort(key=lambda r: (r["job_id"], r["year"]))
    cpi = load_cpi()
    ref = {}
    for y in range(min(r["year"] for r in out), max(r["year"] for r in out) + 1):
        a48, d48 = smig_year(smig, y, "48h")
        a40, d40 = smig_year(smig, y, "40h")
        ref[y] = dict(year=y, smig_month_48h=f"{a48:.3f}", smig_month_40h=f"{a40:.3f}", smig_month_48h_december=f"{d48:.3f}",
                      smig_month_40h_december=f"{d40:.3f}", cpi_2025=f"{cpi[y]:.3f}" if y in cpi else "")
    for r in out:
        x = ref[r["year"]]
        # the minimum wage is set for 48 and 40 hours: weeks in between get a point on the line
        t = (float(r["week_hours"]) - 40) / 8
        low, low_dec = (t * float(x["smig_month_48h" + e]) + (1 - t) * float(x["smig_month_40h" + e]) for e in ("", "_december"))
        r["smig_month"] = f"{low:.3f}"
        e = f(r["wage_entry"])
        r["entry_to_smig"] = f"{e / float(r['smig_month']):.4f}" if e else ""
        c = f(x["cpi_2025"])
        for n in ("entry", "step10", "top"):
            v = f(r["wage_" + n])
            r["real_" + n] = f"{v * 100 / c:.3f}" if v and c else ""
        dec = f(r["wage_entry_december"])
        r["below_smig"] = "" if dec is None else str(int(dec < low_dec - 0.1))
    return out, ser, w83, ref


if __name__ == "__main__":
    out, ser, w83, ref = build()
    for name, rows in (("wage_panel.csv", out), ("yearly_reference.csv", list(ref.values()))):
        with open(os.path.join(CSV, name), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print(f"{len(out)} job-years, {len(ser)} jobs, {len({r['sector'] for r in out})} sectors")
