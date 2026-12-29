"""Raises of each followed grid cell, 2004 to 2011, with the UGTT federation that signed for its sector.

Run from the repository root:  python3 data-raw/wages/figures/cells_2008_2011.py OUTPUT.csv
"""
import sys
import pandas as pd
from grid_cells import P

d = ((P / P.shift(1, axis=1) - 1) * 100)[range(2004, 2012)].add_prefix("raise_").round(6)
d["wage_2007"], d["wage_2010"] = P[2007], P[2010]
d = d.reset_index()
f = pd.read_csv("data-raw/wages/ugtt_federations.csv")
assert set(d.sector) == set(f.sector)
d.insert(1, "federation", d.sector.map(f.set_index("sector").federation))
d.to_csv(sys.argv[1], index=False)
print(d.shape, "cells;", d.sector.nunique(), "sectors;", d.federation.nunique(), "federations")
