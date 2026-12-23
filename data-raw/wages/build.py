"""Build the shipped wage tables: inst/extdata/wages/<table>.parquet.

    python3 -I data-raw/wages/build.py

Runs the three extractors in build mode, then writes Zstandard Parquet files:

  sectors            one row per paie-tunisie sector page: sector code, French title, page and
                     PDF links, PDF SHA-256, and what was transcribed from it
  wage_grids         one row per printed cell of a wage grid (JORT scans)
  minimum_wages      SMIG, SMAG and the 2026 general increases (JORT text; 2024-2025 from the site)
  agreements         legal instruments: the avenants read from the JORT PDFs (source "JORT") and
                     the history lists of the sector pages (source "paie-tunisie.com")
  allowances         allowance texts of the sector pages, amounts parsed where unambiguous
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


def main():
    for s in ("extract_wages.py", "extract_minimum_wages.py", "extract_site_tables.py"):
        run(s)
    src = pd.read_csv(os.path.join(HERE, "sources.csv"), dtype=str, keep_default_na=False)
    grids = read("wage_grids.csv")
    for c in ("value",):
        grids[c] = pd.to_numeric(grids[c].replace("", None))
    for c in ("row_order",):
        grids[c] = pd.to_numeric(grids[c]).astype("Int64")
    grids["seniority_years"] = pd.to_numeric(grids["seniority_years"].replace("", None)).astype("Int64")
    grids["pdf_page"] = pd.to_numeric(grids["pdf_page"]).astype("Int64")
    grids["jort_page"] = pd.to_numeric(grids["jort_page"].replace("", None)).astype("Int64")

    # agreements: JORT instruments read during transcription + the site's history lists
    jort = read("jort_agreements.csv").rename(columns={"pdf": "pdf_file"}).assign(source="JORT")
    hist = read("agreement_history.csv")
    code = jort.drop_duplicates("page_id").set_index("page_id")["sector"]
    hist.insert(1, "sector", hist["page_id"].map(code).fillna(""))
    agreements = pd.concat([jort, hist], ignore_index=True, sort=False)
    cols = ["sector", "page_id", "sector_fr", "source", "instrument", "instrument_label", "avenant", "signed",
            "approved", "jort_no", "jort_date", "jort_text", "lang", "pdf_file", "n_grids"]
    agreements = agreements.reindex(columns=cols)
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

    mw = read("minimum_wages.csv")
    mw["value"] = pd.to_numeric(mw["value"])
    mw["jort_page"] = pd.to_numeric(mw["jort_page"].replace("", None)).astype("Int64")
    alw = read("allowances.csv")
    alw["amount"] = pd.to_numeric(alw["amount"].replace("", None))
    alw.insert(1, "sector", alw["page_id"].map(code).fillna(""))

    write(sectors, "sectors")
    write(grids, "wage_grids")
    write(mw, "minimum_wages")
    write(agreements, "agreements")
    write(alw, "allowances")


if __name__ == "__main__":
    main()
