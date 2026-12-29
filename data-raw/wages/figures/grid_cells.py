"""The same cells of the wage grids followed every year from 2003 to 2018; used by revolution_grids.py and event_study.py."""
import numpy as np
import pandas as pd

A, B = 2003, 2018
Y = list(range(A, B + 1))
ROW = ["sector", "staff_group", "pay_basis", "regime_hours", "category", "subcategory"]
KEY = ROW + ["step"]
g = pd.read_csv("data-raw/wages/tables/wage_grids.csv.gz", low_memory=False)
g = g[(g.sector != "civil_service") & g.value.notna() & g.effective_date.notna()].copy()
g["step"] = pd.to_numeric(g.echelon, errors="coerce")
g["approved"] = g.approved.fillna(g.jort_date)
g["year"] = g.effective_date.str[:4].astype(int)
g[ROW] = g[ROW].fillna("").astype(str)
g = g[g.step.notna() & g.year.between(A, B)].sort_values(["effective_date", "approved"])
# the last grid of each year, from its last agreement; labels printed twice in one grid cannot be followed
g = g[~g.duplicated(KEY + ["effective_date", "approved"], keep=False)].drop_duplicates(KEY + ["year"], keep="last")
P = g.pivot(index=KEY, columns="year", values="value").reindex(columns=Y).ffill(axis=1, limit=1).dropna()
n = P.groupby(level=0).size()
P = P[P.index.get_level_values(0).isin(n[n >= 20].index)]
L = np.log(P) * 100
L["s"] = [k[0] for k in L.index]
L["t"] = ["|".join(k[:4]) for k in L.index]
L["r"] = ["|".join(k[:-1]) for k in L.index]
L["k"] = L.index.get_level_values("step")
