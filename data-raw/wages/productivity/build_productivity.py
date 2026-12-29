"""Pay against output per worker: writes csv/pay_productivity.csv (country, yearly) and csv/sector_productivity.csv.

    python3 -I data-raw/wages/productivity/build_productivity.py      # after build_panel.py

Inputs, all in this folder: national_accounts.csv, wdi_tunisia.csv, ilo_employment.csv,
ilo_labour_share_tunisia.csv; and ../csv/wage_panel.csv, ../csv/yearly_reference.csv.
"""
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "..", "csv")
# group: (sectors of the accounts, ISIC rev. 4 divisions, sectors of the wage panel)
GROUPS = {
    "agriculture": (["Agriculture, forestry and fishing"], "A01 A02 A03", ""),
    "oil_gas_mining": (["Oil and gas extraction", "Mining"], "B05 B06 B07 B08 B09", ""),
    "food": (["Food industries"], "C10 C11 C12", "alcoholic_beverages bakeries coffee_roasting confectionery dairy "
             "flour_mills food_canning pasta_couscous soap_oil_refining soft_drinks"),
    "textiles_clothing_leather": (["Textiles, clothing and leather"], "C13 C14 C15",
                                  "footwear knitwear_clothing leather textile"),
    "chemicals": (["Chemicals"], "C20 C21", "cleaning_products explosives paint toiletries_perfumery"),
    "building_materials": (["Other non-metallic mineral products"], "C23", "building_materials_industry glass_mirrors"),
    "mechanical_electrical": (["Mechanical and electrical industries"], "C24 C25 C26 C27 C28 C29 C30 C33",
                              "electrical_electronics foundry_mechanical metal_construction"),
    "other_manufacturing": (["Other manufacturing"], "C16 C17 C18 C22 C31 C32", "plastics printing_paper wood_furniture"),
    "construction": (["Construction"], "F41 F42 F43", "construction"),
    "trade": (["Trade and repair"], "G45 G46 G47", "agricultural_equipment_dealers mechanics_fuel_stations "
              "petroleum_distribution pharmacies vehicle_dealers wholesale_retail_trade"),
    "transport": (["Transport and storage"], "H49 H50 H51 H52", "road_freight"),
    "hotels_restaurants": (["Hotels and restaurants"], "I55 I56", "hotels"),
    "finance": (["Finance and insurance"], "K64 K65 K66", "insurance"),
}


def check(acc):
    """The parts add up to the totals of the accounts."""
    a = acc[acc.table == "institutional"].pivot_table(index=["base", "year", "item"], columns="sector", values="value")
    a = a.dropna()
    assert len(a) and ((a.drop(columns="Total").sum(axis=1) - a.Total).abs() < .6).all()
    s = acc[acc.table == "sector"].groupby(["year", "item"]).value.sum()
    t = a.Total.xs("2015", level="base")
    pay = s.xs("compensation", level="item") - t.xs("compensation", level="item")
    assert len(pay) == 11 and (pay.abs() < 1.2).all()


def national(acc, panel, ref):
    w = pd.read_csv(os.path.join(HERE, "wdi_tunisia.csv")).pivot(index="year", columns="indicator", values="value")
    emp = w["SL.TLF.TOTL.IN"] * (1 - w["SL.UEM.TOTL.ZS"] / 100)
    d = pd.DataFrame({"employed_thousand": emp / 1e3, "employees_pct": w["SL.EMP.WORK.ZS"],
                      "gdp_real_mTND": w["NY.GDP.MKTP.KN"] / 1e6, "gdp_mTND": w["NY.GDP.MKTP.CN"] / 1e6})
    d = d[d.employed_thousand.notna()]
    d["output_per_worker_real"] = d.gdp_real_mTND / d.employed_thousand * 1e3
    # 2015-2017 are published in two bases: keep the newer one
    a = acc[acc.table == "institutional"].sort_values("base").drop_duplicates(["year", "sector", "item"], keep="last")
    t = a[a.sector == "Total"].pivot(index="year", columns="item", values="value")
    c = a[a.sector == "Non-financial corporations"].pivot(index="year", columns="item", values="value")
    d["accounts_base"] = a.groupby("year").base.first()
    d["compensation_mTND"], d["value_added_mTND"] = t.compensation, t.value_added
    d["labour_share_pct"] = t.compensation / t.value_added * 100
    d["labour_share_adjusted_pct"] = d.labour_share_pct / d.employees_pct * 100
    d["corporate_labour_share_pct"] = c.compensation / c.value_added * 100
    d["ilo_labour_income_share_pct"] = pd.read_csv(os.path.join(HERE, "ilo_labour_share_tunisia.csv")).set_index("year").labour_income_share
    d["labour_cost_per_employee_month"] = d.compensation_mTND / (d.employed_thousand * d.employees_pct / 100) / 12 * 1e3
    d["labour_cost_per_employee_month_real"] = d.labour_cost_per_employee_month / (ref.cpi_2025 / 100)
    # the same jobs in every year 1976-2024
    p = panel[panel.year.between(1976, 2024) & panel.wage_step10.notna()]
    k = p.groupby("job_id").year.nunique()
    p = p[p.job_id.isin(k[k == 49].index)]
    print("jobs followed:", p.job_id.nunique(), "sectors:", p.sector.nunique())
    d["agreed_entry_wage_real"] = p.groupby("year").real_entry.median()
    d["smig_real"] = (ref.smig_month_48h / (ref.cpi_2025 / 100))[lambda s: s.index <= 2025]
    return d.round(3).reset_index()


def sectors(acc, panel):
    a = acc[acc.table == "sector"].pivot_table(index="year", columns=["item", "sector"], values="value")
    e = pd.read_csv(os.path.join(HERE, "ilo_employment.csv"))
    out = []
    for g, (names, isic, wages) in GROUPS.items():
        va, comp = a["value_added"][names].sum(axis=1), a["compensation"][names].sum(axis=1)
        x = e[e.isic.isin(isic.split())]
        n = x[x.measure == "employed"].groupby("year").thousand.sum()
        ees = x[x.measure == "employees"].thousand.sum() / n[2019] * 100
        d = pd.DataFrame({"sector": g, "value_added_mTND": va, "compensation_mTND": comp,
                          "labour_share_pct": comp / va * 100})
        d["employed_thousand"], d["employees_pct_2019"] = n, ees
        d["labour_share_adjusted_pct"] = d.labour_share_pct / ees * 100
        d["output_per_worker_month"] = va / n / 12 * 1e3
        d["labour_cost_per_employee_month"] = comp / (n * ees / 100) / 12 * 1e3
        # agreed entry wage, 2019 = 100: median raise of the jobs present in both years, median of the wage-panel sectors
        idx = {}
        p = panel[panel.sector.isin(wages.split())].pivot_table(index=["sector", "job_id"], columns="year", values="wage_entry")
        for y in d.index:
            if 2019 in p and y in p:
                r = (p[y] / p[2019]).dropna()
                if len(r):
                    idx[y] = r.groupby(level=0).median().median() * 100
        d["agreed_entry_wage_index"] = pd.Series(idx, dtype=float)
        out.append(d.reset_index())
    d = pd.concat(out)
    return d[["sector", "year"] + [c for c in d if c not in ("sector", "year")]].round(3)


if __name__ == "__main__":
    acc = pd.read_csv(os.path.join(HERE, "national_accounts.csv"))
    acc["base"] = acc.base.astype(str)
    check(acc)
    panel = pd.read_csv(os.path.join(CSV, "wage_panel.csv"), low_memory=False)
    panel = panel[panel.wage_entry.notna()]
    ref = pd.read_csv(os.path.join(CSV, "yearly_reference.csv")).set_index("year")
    national(acc, panel, ref).to_csv(os.path.join(CSV, "pay_productivity.csv"), index=False, lineterminator="\n")
    sectors(acc, panel).to_csv(os.path.join(CSV, "sector_productivity.csv"), index=False, lineterminator="\n")
