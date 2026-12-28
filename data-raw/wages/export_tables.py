"""Write every shipped wage table as plain CSV, with a codebook: tables/<table>.csv and tables/codebook.csv.

    python3 -I data-raw/wages/export_tables.py      # after build.py

UTF-8 with a byte-order mark, so that Excel shows accents and Arabic. wage_grids is gzipped (over 100 MB otherwise);
R's read.csv() and pandas read it as it is; unzip it for Stata or Excel.
"""
import csv
import glob
import gzip
import io
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PARQUET = os.path.join(HERE, "..", "..", "inst", "extdata", "wages")
OUT = os.path.join(HERE, "tables")
COMMON = {
    "sector": "Sector code (see the table sectors)", "page_id": "Number of the sector's page on paie-tunisie.com (join to sectors)",
    "instrument": "Legal text: convention, avenant (amendment), decree, arbitration", "avenant": "Number of the amendment",
    "signed": "Date the agreement was signed", "approved": "Date of the ministerial order approving it",
    "jort_no": "Issue number of the Journal officiel", "jort_date": "Date of that issue (the last one where several are printed)",
    "jort_page": "Page of the Journal officiel", "pdf_file": "Name of the source document", "pdf_page": "Page in that document",
    "lang": "Edition read: ar (Arabic) or fr (French)", "effective_date": "Date the amount applies from",
    "staff_group": "Staff group the amount is printed for", "category": "Category as printed", "subcategory": "Sub-category as printed",
    "pay_basis": "Period the wage is paid for: hourly, daily, monthly, ...", "regime_hours": "Hours of the working week, where stated",
    "value": "Amount, in the unit given by unit", "unit": "Unit of value (TND: Tunisian dinar)", "note": "Remarks and conditions",
    "year": "Calendar year"}
OWN = {
    "agreements": {"sector_fr": "Sector, in French", "source": "Where the text was published", "n_grids": "Wage tables read from it",
                   "n_allowance_amounts": "Allowance amounts read from it",
                   "instrument": "Kind of text: convention, avenant (amendment), decree, arbitration, cnam_convention (health insurance)"},
    "allowances": {"allowance": "Type of allowance (transport, attendance, basket, ...)", "article": "Article of the agreement",
                   "flag": "misprint_confirmed: kept as printed although it breaks the pattern", "label": "Name of the allowance as printed",
                   "in_text_layer": "yes/no: amount found in the document's own text; empty: not checked (scan, or not in dinars)"},
    "early_wages": {"series": "Kind of amount (minimum_wage, wage_regulation, farm_occupation, ...)", "sector": "Trade or sector, in English",
                    "region": "Area the rate applies to", "job": "Job, in English", "job_fr": "Job as printed, in French",
                    "measure": "What the amount is: wage, minimum, average, allowance, raise, ...", "instrument": "Legal text and its number",
                    "instrument_date": "Date of the text", "rate_base": "1944: later raises must be added, NOT the wage paid; current: wage in force"},
    "minimum_wages": {"measure": "smig, smag, bonus or general raise", "instrument": "Decree", "instrument_date": "Date of the decree",
                      "bound": "min or max of a printed range", "source": "Where the text was published"},
    "pay_productivity": {
        "employed_thousand": "Employed people, thousands (ILO estimate)", "employees_pct": "Employees, % of employed people (ILO estimate)",
        "gdp_real_mTND": "GDP, million 2015 dinars", "gdp_mTND": "GDP, million current dinars (World Bank)",
        "output_per_worker_real": "GDP per employed person and year, 2015 dinars",
        "accounts_base": "Base of the INS accounts: 1983, 1997 or 2015; do not read a trend across bases",
        "compensation_mTND": "Pay of employees, employers' contributions included, million dinars",
        "value_added_mTND": "Value added, million dinars (factor cost before 2006)", "labour_share_pct": "Pay / value added, %",
        "labour_share_adjusted_pct": "The same, counting the self-employed at an employee's pay, %",
        "corporate_labour_share_pct": "Pay / value added in non-financial companies, %",
        "ilo_labour_income_share_pct": "Labour income share of GDP estimated by the ILO, %",
        "labour_cost_per_employee_month": "Labour cost per employee, dinars a month",
        "labour_cost_per_employee_month_real": "The same in 2025 dinars (consumer prices)",
        "agreed_entry_wage_real": "Median agreed entry wage of the 399 jobs seen every year 1976-2024, 2025 dinars a month",
        "smig_real": "Minimum wage, 48 hours a week, 2025 dinars a month"},
    "sector_productivity": {
        "sector": "Sector group (13 groups, broader than the other tables' codes)", "value_added_mTND": "Value added, million dinars",
        "compensation_mTND": "Pay of employees, employers' contributions included, million dinars", "labour_share_pct": "Pay / value added, %",
        "employed_thousand": "Employed people, thousands (surveys of 2019, 2022, 2023)", "employees_pct_2019": "Employees, % of employed people, 2019",
        "labour_share_adjusted_pct": "Labour share counting the self-employed at an employee's pay, %",
        "output_per_worker_month": "Value added per employed person, dinars a month", "labour_cost_per_employee_month": "Labour cost per employee, dinars a month",
        "agreed_entry_wage_index": "Agreed entry wage before inflation, 2019 = 100"},
    "sectors": {"title_fr": "Sector, in French", "page_slug": "Page name on paie-tunisie.com", "page_url": "Address of the page",
                "pdf_url": "Address of the document it links", "pdf_pages": "Pages of the document", "pdf_bytes": "Size of the document",
                "pdf_sha256": "SHA-256 of the document", "n_grids": "Wage tables of the sector", "n_cells": "Cells in wage_grids",
                "n_values": "Cells with an amount", "first_effective": "First date covered", "last_effective": "Last date covered",
                "pay_bases": "Pay bases found"},
    "wage_grids": {"table_no": "Number of the printed table", "row_order": "Position of the row in the table",
                   "echelon": "Seniority step as printed", "seniority_printed": "Seniority printed under the step",
                   "seniority_years": "Seniority in years, where a single number", "years_in_echelon_printed": "Years to spend in the step",
                   "flag": "misprint_confirmed, resolved_by_check, illegible or not_printed; empty: ordinary cell",
                   "read_from": "image (typed), text_layer (copied) or ocr (machine-read)",
                   "supplement_1981": "Whether the wage includes the 1981-82 supplement", "table_title": "Title of the printed table"},
    "wage_panel": {"job_id": "Job: a grade of a sector's wage scale", "week_hours": "Hours of the working week",
                   "hours_source": "stated in the agreement, or inferred", "status": "new, carried, decreed or gap (wage unknown)",
                   "gap_reason": "Why the wage is unknown", "grid_date": "Date of the wage table in force",
                   "avenant": "Amendment of that table", "months_covered": "Months of the year covered by the average",
                   "n_steps": "Number of seniority steps", "linked": "How the job was followed across a change of scale",
                   "wage_entry": "Entry wage, average of the year, dinars a month", "supplement_added": "Part added for the 1981-82 supplement",
                   "wage_step10": "Wage at step 10, dinars a month", "wage_top": "Wage at the last step, dinars a month",
                   "wage_entry_december": "Entry wage in December, dinars a month", "smig_month": "Minimum wage for the same week, dinars a month",
                   "entry_to_smig": "Entry wage / minimum wage", "real_entry": "Entry wage, 2025 dinars", "real_step10": "Step 10, 2025 dinars",
                   "real_top": "Last step, 2025 dinars", "below_smig": "1 if the December wage is under the minimum wage",
                   "pay_basis": "Basis the table is printed in; wages here are always monthly"},
    "yearly_reference": {"smig_month_48h": "Minimum wage, 48 hours, average of the year, dinars a month", "smig_month_40h": "The same, 40 hours",
                         "smig_month_48h_december": "Minimum wage, 48 hours, in December", "smig_month_40h_december": "The same, 40 hours",
                         "cpi_2025": "Consumer prices, 2025 = 100"}}


def main():
    os.makedirs(OUT, exist_ok=True)
    book = []
    for p in sorted(glob.glob(os.path.join(PARQUET, "*.parquet"))):
        name = os.path.basename(p)[:-8]
        d = pd.read_parquet(p)
        text = d.to_csv(index=False, lineterminator="\n")
        if name == "wage_grids":
            with open(os.path.join(OUT, name + ".csv.gz"), "wb") as f, gzip.GzipFile("", "wb", 9, f, mtime=0) as z:
                z.write(text.encode("utf-8"))
            back = pd.read_csv(os.path.join(OUT, name + ".csv.gz"), low_memory=False)
        else:
            with open(os.path.join(OUT, name + ".csv"), "w", encoding="utf-8-sig", newline="") as f:
                f.write(text)
            back = pd.read_csv(io.StringIO(text), low_memory=False)
        assert back.shape == d.shape and (back.notna().sum() == d.notna().sum()).all(), name
        for c in d:
            u = d[c].dropna()
            book.append(dict(table=name, column=c, type="number" if pd.api.types.is_numeric_dtype(d[c]) else "text",
                             description=OWN[name].get(c) or COMMON[c], filled=len(u), rows=len(d), example=str(u.iloc[0])[:60]))
        print(f"{name}: {len(d)} rows")
    with open(os.path.join(OUT, "codebook.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, list(book[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(book)
    print(len(book), "columns described")


if __name__ == "__main__":
    main()
