"""Build the shipped wage tables: inst/extdata/wages/<table>.parquet.

    python3 -I data-raw/wages/build.py

Runs the extractors in build mode, then writes Zstandard Parquet files:

  sectors            one row per paie-tunisie sector page: sector code, French title, page and
                     PDF links, PDF SHA-256, and what was transcribed from it
  wage_grids         one row per printed cell of a wage grid (JORT scans)
  minimum_wages      SMIG, SMAG and the 2026 general increases (JORT)
  allowances         one row per allowance amount printed in the agreements' text (JORT)
  wage_panel         one row per job (grade of a sector's scale) and year (build_panel.py)
  yearly_reference   minimum wage and consumer prices by year (build_panel.py)
  pay_productivity, sector_productivity   pay against output per worker (productivity/build_productivity.py)
  agreements         legal instruments: the conventions and avenants read from the JORT

It reads text and CSV files only: no PDF is opened, and none is needed. export_tables.py then writes the same tables as
plain CSV in tables/. Only the official texts supply data; the sector pages only say where to find them.
"""
import csv
import os
import subprocess
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CSV = os.path.join(HERE, "csv")
OUT = os.path.join(ROOT, "inst", "extdata", "wages")


def run(script):
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, script), "build"], capture_output=True, text=True)
    print(r.stdout.strip().splitlines()[0] if r.stdout.strip() else "", "...", r.stdout.strip().splitlines()[-1])
    if r.returncode:
        print(r.stdout, r.stderr)
        sys.exit(f"{script} failed")


def read(name):
    return pd.read_csv(os.path.join(CSV, name), dtype=str, keep_default_na=False)


def write(df, name):
    df = df.replace({"": None})
    os.makedirs(OUT, exist_ok=True)
    df.to_parquet(os.path.join(OUT, name + ".parquet"), compression="zstd", index=False)
    print(f"{name}: {len(df)} rows, {df.shape[1]} columns")


def minimum_wage_history():
    """The decrees of 1974-2022 (smig_history.csv), one row per amount as in minimum_wages.csv."""
    out = []
    for r in read(os.path.join("..", "smig_history.csv")).to_dict("records"):
        base = {k: r[k] for k in ("instrument", "instrument_date", "effective_date", "jort_no", "jort_date", "jort_page", "note")}
        amounts = [("smig", "monthly", h, r[f"smig_month_{h}h"]) for h in ("48", "40")]
        amounts += [("smig", "hourly", h, r[f"smig_hour_{h}h"]) for h in ("48", "40")]
        amounts += [("smig_special_allowance", "monthly", "", r["special_month"])]
        amounts += [("smig_special_allowance", "hourly", h, r[f"special_hour_{h}h"]) for h in ("48", "40")]
        amounts += [("general_raise", "monthly", h, r[f"raise_month_{h}h"]) for h in ("48", "40")]
        amounts += [("general_raise", "hourly", "48", r["raise_hour"]), ("general_raise", "hourly", "40", r["raise_hour_40h"])]
        for measure, basis, h, v in amounts:
            if v:
                out.append(dict(base, measure=measure, regime_hours=h, pay_basis=basis, value=v, source="JORT", staff_group="", bound="",
                                pdf_file="", unit="TND/month" if basis == "monthly" else "TND/hour"))
    return pd.DataFrame(out)


def main():
    for s in ("extract_wages.py", "extract_allowances.py"):
        run(s)
    run("build_panel.py")
    run("productivity/build_productivity.py")
    src = pd.read_csv(os.path.join(HERE, "sources.csv"), dtype=str, keep_default_na=False)
    grids = read("wage_grids.csv")
    for c in ("value",):
        grids[c] = pd.to_numeric(grids[c].replace("", None))
    for c in ("row_order",):
        grids[c] = pd.to_numeric(grids[c]).astype("Int64")
    grids["seniority_years"] = pd.to_numeric(grids["seniority_years"].replace("", None)).astype("Int64")
    grids["pdf_page"] = pd.to_numeric(grids["pdf_page"]).astype("Int64")
    grids["jort_page"] = pd.to_numeric(grids["jort_page"].replace("", None)).astype("Int64")

    # agreements: JORT instruments read during transcription
    jort = read("jort_agreements.csv").rename(columns={"pdf": "pdf_file"}).assign(source="JORT")
    # those without a wage grid (banks avenants 1 and 2), read for their allowances only
    asrc = read("allowance_sources.csv").assign(source="JORT", n_grids="0")
    grid_only = set(zip(jort["sector"], jort["pdf_file"]))
    extra = asrc[[k not in grid_only for k in zip(asrc["sector"], asrc["pdf_file"])]]
    jort = pd.concat([jort, extra[[c for c in extra.columns if c in jort.columns]]], ignore_index=True)
    jort = jort.merge(asrc[["sector", "pdf_file", "avenant", "n_amounts"]].rename(columns={"n_amounts": "n_allowance_amounts"}),
                      on=["sector", "pdf_file", "avenant"], how="left", validate="one_to_one")
    jort["n_allowance_amounts"] = pd.to_numeric(jort["n_allowance_amounts"]).astype("Int64")
    jort = jort.sort_values(["sector", "approved"], kind="stable").reset_index(drop=True)
    code = jort.drop_duplicates("page_id").set_index("page_id")["sector"]
    cols = ["sector", "page_id", "sector_fr", "source", "instrument", "avenant", "signed",
            "approved", "jort_no", "jort_date", "lang", "pdf_file", "n_grids", "n_allowance_amounts"]
    agreements = jort.reindex(columns=cols)
    agreements["sector_fr"] = agreements["page_id"].map(src.set_index("page_id")["title_fr"])

    # sectors registry
    grids["_grid"] = grids["pdf_file"] + "|" + grids["table_no"]
    g = grids.groupby(["page_id", "sector"]).agg(
        n_grids=("_grid", lambda s: s.nunique()), n_cells=("value", "size"),
        n_values=("value", lambda s: s.notna().sum()),
        first_effective=("effective_date", "min"), last_effective=("effective_date", "max"),
        pay_bases=("pay_basis", lambda s: ",".join(sorted(set(s))))).reset_index()
    grids = grids.drop(columns="_grid")
    sectors = src.merge(g, on="page_id", how="left")
    sectors["sector"] = sectors["sector"].fillna(sectors["page_id"].map(code))
    sectors = sectors.rename(columns={"slug": "page_slug"})
    sectors = sectors[["sector", "page_id", "title_fr", "page_slug", "page_url", "pdf_url", "pdf_file", "pdf_pages",
                       "pdf_bytes", "pdf_sha256", "n_grids", "n_cells", "n_values", "first_effective",
                       "last_effective", "pay_bases"]]
    for c in ("n_grids", "n_cells", "n_values", "pdf_pages", "pdf_bytes"):
        sectors[c] = pd.to_numeric(sectors[c].replace("", None)).astype("Int64")

    mw = read("../recent_minimum_wages.csv")
    mw = pd.concat([minimum_wage_history()[mw.columns], mw], ignore_index=True)
    mw["value"] = pd.to_numeric(mw["value"])
    mw["jort_page"] = pd.to_numeric(mw["jort_page"].replace("", None)).astype("Int64")

    allow = read("allowances.csv")
    allow["value"] = pd.to_numeric(allow["value"])
    for c in ("pdf_page", "jort_page"):
        allow[c] = pd.to_numeric(allow[c]).astype("Int64")

    write(sectors, "sectors")
    write(grids, "wage_grids")
    write(mw, "minimum_wages")
    write(allow, "allowances")
    write(agreements, "agreements")

    panel = read("wage_panel.csv")
    text = {"job_id", "sector", "staff_group", "category", "subcategory", "pay_basis", "hours_source", "status", "gap_reason",
            "grid_date", "avenant", "linked"}
    for c in panel.columns:
        if c not in text:
            panel[c] = pd.to_numeric(panel[c].replace("", None))
    for c in ("year", "week_hours", "n_steps", "below_smig"):
        panel[c] = panel[c].astype("Int64")
    write(panel, "wage_panel")
    write(read("yearly_reference.csv").apply(lambda c: pd.to_numeric(c.replace("", None))), "yearly_reference")

    early = read("../early_wages.csv").replace("", None)
    early["value"] = pd.to_numeric(early["value"])
    for c in ("jort_no", "jort_page"):
        early[c] = pd.to_numeric(early[c]).astype("Int64")
    write(early, "early_wages")

    # pay against output per worker
    nat, sec = read("pay_productivity.csv"), read("sector_productivity.csv")
    nat = nat.apply(lambda c: pd.to_numeric(c.replace("", None)))
    sec[sec.columns[1:]] = sec[sec.columns[1:]].apply(lambda c: pd.to_numeric(c.replace("", None)))
    nat["accounts_base"] = nat["accounts_base"].astype("Int64")
    write(nat, "pay_productivity")
    write(sec, "sector_productivity")

    run("export_tables.py")


if __name__ == "__main__":
    main()
