#!/usr/bin/env python3
"""Extract post-1940 Tunisian yearbook and vital-statistics transcriptions.

Parses all `@section` / `cols:` / `label | vals` files under
`data-raw/yearbook_{demography,health_education,other_chapters}/transcribed/`
matching `annuaire_*.txt` and `etat_civil_*.txt`, evaluates `check:` rules,
and writes tidy long-format CSVs + `.md` docs into the corresponding
`yearbook_*/csv/` directories (and registers them in `tables.csv` on `build`).

Avoids duplicating `vital_tunisian_1956_governorate` and
`tunis_mortality_rates_1940_1956`, which are built by `transcribe_ann1956.py`.

Usage:
    python3 data-raw/colonial_census/extract_post1940.py check [--only-ready]
    python3 data-raw/colonial_census/extract_post1940.py build [--only-ready]
"""
import csv
import re
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE.parent
TABLES_CSV = HERE / "tables.csv"

READY_PREFIXES = (
    "annuaire_1940_1946_",
    "annuaire_1949_",
    "annuaire_1951_1952_",
    "annuaire_1953_",
    "annuaire_1954_",
    "annuaire_1955_",
    "annuaire_1956_",
    "etat_civil_1951_",
    "etat_civil_1952_",
    "etat_civil_1953_",
)

EDITIONS = {
    "annuaire_1940_1946": ("ann1940_1946", "bpt6k9105740z"),
    "annuaire_1947": ("ann1947", ""),
    "annuaire_1948": ("ann1948", ""),
    "annuaire_1949": ("ann1949", ""),
    "annuaire_1951_1952": ("ann1951_1952", ""),
    "annuaire_1953": ("ann1953", ""),
    "annuaire_1954": ("ann1954", ""),
    "annuaire_1955": ("ann1955", ""),
    "annuaire_1956": ("ann1956", ""),
    "annuaire_1955_1956": ("ann1955_1956", ""),
    "etat_civil_1951": ("ec1951", ""),
    "etat_civil_1952": ("ec1952", ""),
    "etat_civil_1953": ("ec1953", ""),
    "etat_civil_1951_1953": ("ec1951_1953", ""),
}

OUTPUTS = {
    "post1940_census": (
        RAW / "yearbook_demography" / "csv",
        "Recensements et démographie (1940–1956)",
        "Post-1940 population censuses and demographic breakdowns (1940–1956)",
    ),
    "post1940_vital": (
        RAW / "yearbook_demography" / "csv",
        "Mouvement de la population (1940–1956)",
        "Post-1940 vital statistics: births, deaths, marriages (1940–1956)",
    ),
    "post1940_health": (
        RAW / "yearbook_health_education" / "csv",
        "Santé publique et assistance (1940–1956)",
        "Post-1940 public health, hospitals, and social assistance (1940–1956)",
    ),
    "post1940_education": (
        RAW / "yearbook_health_education" / "csv",
        "Instruction publique (1940–1956)",
        "Post-1940 public and private education statistics (1940–1956)",
    ),
    "post1940_agriculture": (
        RAW / "yearbook_other_chapters" / "csv",
        "Agriculture, forêts et élevage (1940–1956)",
        "Post-1940 agriculture, crops, livestock, and forestry (1940–1956)",
    ),
    "post1940_finances_taxes": (
        RAW / "yearbook_other_chapters" / "csv",
        "Finances publiques et impôts (1940–1956)",
        "Post-1940 public finances, budgets, and taxation (1940–1956)",
    ),
    "post1940_industry_infra": (
        RAW / "yearbook_other_chapters" / "csv",
        "Industrie, mines et infrastructure (1940–1956)",
        "Post-1940 industry, mining, energy, and infrastructure (1940–1956)",
    ),
    "post1940_justice": (
        RAW / "yearbook_other_chapters" / "csv",
        "Justice (1940–1956)",
        "Post-1940 French and Tunisian courts statistics (1940–1956)",
    ),
    "post1940_meteo": (
        RAW / "yearbook_other_chapters" / "csv",
        "Météorologie (1940–1956)",
        "Post-1940 meteorological observations by station (1940–1956)",
    ),
    "post1940_property": (
        RAW / "yearbook_other_chapters" / "csv",
        "Propriété foncière (1940–1956)",
        "Post-1940 land registration and property statistics (1940–1956)",
    ),
}

SKIP_SECTIONS = {"vital_tunisian_1956_governorate", "tunis_mortality_rates_1940_1956"}


def edition_of(fname):
    for prefix, meta in sorted(EDITIONS.items(), key=lambda kv: -len(kv[0])):
        if fname.startswith(prefix):
            return meta
    return fname.split(".")[0], ""


def route_table(fname, sec_name):
    if "census" in fname:
        return "post1940_census"
    if "vital" in fname or "etat_civil_" in fname:
        return "post1940_vital"
    if "demography" in fname:
        return "post1940_census" if any(k in sec_name for k in ("census", "pop", "age", "nationality", "town")) else "post1940_vital"
    if "_health.txt" in fname:
        return "post1940_health"
    if "_education.txt" in fname:
        return "post1940_education"
    if "_health_education.txt" in fname:
        return "post1940_education" if any(k in sec_name for k in ("educ", "school", "pupil", "exam", "lycee", "college", "primary", "secondary")) else "post1940_health"
    if "agriculture" in fname:
        return "post1940_agriculture"
    if "finances" in fname:
        return "post1940_finances_taxes"
    if "industry" in fname:
        return "post1940_industry_infra"
    if "justice" in fname:
        return "post1940_justice"
    if "meteo" in fname:
        return "post1940_meteo"
    if "property" in fname:
        return "post1940_property"
    raise ValueError(f"Cannot route {fname} / {sec_name}")


def parse_cell(tok):
    if tok in ("-", "NA"):
        return None, "not_applicable"
    if "?" in tok:
        return None, "illegible"
    if tok == "g":
        return Decimal(0), ""
    if tok.endswith("!") and len(tok) > 1:
        return Decimal(tok[:-1]), "ocr_corrected"
    return Decimal(tok), ""


def parse_file(path):
    ed_code, default_ark = edition_of(path.name)
    secs, cur = [], None
    group_heading, station = "", ""
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("img:") or s.startswith("notes:"):
            continue
        if s.startswith("@"):
            parts = s[1:].split()
            sec_name = parts[0]
            kv = dict(re.findall(r"(\w+)=([^\s]+)", " ".join(parts[1:])))
            cur = {
                "file": path.name,
                "edition": ed_code,
                "ark": kv.get("ark", default_ark),
                "section": sec_name,
                "page": int(kv["page"]) if "page" in kv and kv["page"].isdigit() else 0,
                "view": int(kv["view"]) if "view" in kv and kv["view"].isdigit() else 0,
                "year": kv.get("year", ""),
                "cols": [],
                "checks": [],
                "rows": [],
            }
            secs.append(cur)
            group_heading, station = "", ""
        elif s.startswith("cols:"):
            cur["cols"] = s[5:].split()
        elif s.startswith("="):
            group_heading = s[1:].strip()
        elif s.startswith("station:"):
            station = s[8:].strip()
        elif s.startswith("check:"):
            cur["checks"].append(s[6:].strip())
        elif "|" in s:
            label, vals = s.rsplit("|", 1)
            toks = vals.split()
            if len(toks) != len(cur["cols"]):
                raise ValueError(f"{path.name} [{cur['section']}] {label!r}: {len(toks)} != {len(cur['cols'])}")
            cells = {}
            row_cat = ""
            for c, t in zip(cur["cols"], toks):
                if c == "cat":
                    row_cat = t
                else:
                    cells[c] = parse_cell(t)
            cur["rows"].append({
                "label": label.strip(),
                "group_heading": row_cat or group_heading,
                "station": station,
                "cells": cells,
            })
    return secs


def eval_checks(secs):
    n, fails = 0, []
    for sec in secs:
        for expr in sec["checks"]:
            if "=" not in expr:
                continue
            lhs, rhs = [x.strip() for x in expr.split("=", 1)]
            parts = [p.strip() for p in rhs.split("+")]
            for r in sec["rows"]:
                if lhs not in r["cells"] or any(p not in r["cells"] for p in parts):
                    continue
                lval, lflag = r["cells"][lhs]
                pvals = [r["cells"][p][0] for p in parts]
                if lval is None or any(v is None for v in pvals):
                    continue
                n += 1
                got = sum(pvals)
                if got != lval:
                    fails.append(f"{sec['file']} [{sec['section']}] {r['label']}: {lhs}={lval} != sum({rhs})={got}")
    return n, fails


def discover_files(only_ready=False):
    files = []
    for sub in ("yearbook_demography", "yearbook_health_education", "yearbook_other_chapters"):
        tr = RAW / sub / "transcribed"
        if not tr.exists():
            continue
        for p in sorted(list(tr.glob("annuaire_*.txt")) + list(tr.glob("etat_civil_*.txt"))):
            if only_ready and not p.name.startswith(READY_PREFIXES):
                continue
            files.append(p)
    return files


def build(write=False, only_ready=False):
    files = discover_files(only_ready=only_ready)
    all_secs = []
    for f in files:
        all_secs.extend(parse_file(f))
    n_chk, fails = eval_checks(all_secs)
    by_out = defaultdict(list)
    for sec in all_secs:
        if sec["section"] in SKIP_SECTIONS:
            continue
        out_name = route_table(sec["file"], sec["section"])
        yr = sec["year"] if str(sec["year"]).isdigit() else ""
        for r in sec["rows"]:
            for col, (val, flag) in r["cells"].items():
                by_out[out_name].append({
                    "census": sec["edition"],
                    "table_id": sec["section"],
                    "source_page": sec["page"],
                    "gallica_view": sec["view"],
                    "gallica_ark": sec["ark"],
                    "year": yr,
                    "group_heading": r["group_heading"],
                    "station": r["station"],
                    "row_label": r["label"],
                    "measure": col,
                    "value": "" if val is None else str(val),
                    "flag": flag,
                })
    for name, rows in sorted(by_out.items()):
        print(f"{name}: {len(rows)} rows")
    print(f"Files: {len(files)}, Sections: {len(all_secs)}, Checks: {n_chk}, Failed: {len(fails)}")
    for msg in fails[:20]:
        print("  FAIL:", msg)
    if write:
        cols = ["census", "table_id", "source_page", "gallica_view", "gallica_ark",
                "year", "group_heading", "station", "row_label", "measure", "value", "flag"]
        for name, (out_dir, tfr, ten) in OUTPUTS.items():
            rows = by_out.get(name, [])
            if not rows:
                continue
            out_dir.mkdir(parents=True, exist_ok=True)
            with open(out_dir / f"{name}.csv", "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=cols)
                w.writeheader()
                w.writerows(rows)
            eds = sorted({r["census"] for r in rows})
            md = [
                f"# {tfr}", "", f"*{ten}.*", "",
                f"Editions: {', '.join(eds)}. Rows: {len(rows)}.", "",
                "Built by `python3 data-raw/colonial_census/extract_post1940.py build`.",
            ]
            (out_dir / f"{name}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        update_tables_csv(by_out)


def update_tables_csv(by_out):
    with open(TABLES_CSV, newline="", encoding="utf-8") as fh:
        existing = list(csv.DictReader(fh))
        fieldnames = fh.seek(0) or list(csv.DictReader(fh).fieldnames)
    by_name = {r["table"]: r for r in existing}
    for name, (_, tfr, ten) in OUTPUTS.items():
        if name not in by_out:
            continue
        row = {
            "table": name,
            "census": "sgt",
            "table_id": name,
            "title_fr": tfr,
            "title_en": ten,
            "pages": "by edition",
            "value_type": "mixed",
        }
        if name in by_name:
            by_name[name].update(row)
        else:
            existing.append(row)
    with open(TABLES_CSV, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(existing)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    only_ready = "--only-ready" in sys.argv[2:]
    if cmd not in ("check", "build"):
        print(__doc__)
        sys.exit(1)
    build(write=(cmd == "build"), only_ready=only_ready)


if __name__ == "__main__":
    main()
