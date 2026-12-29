"""Who bargains, and how often: two black-and-white plots in figures/bargaining_table/ (47 and 48).

Run from the repository root. Reads data-raw/wages/agreement_parties.csv; needs pandas and matplotlib.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = "data-raw/wages/figures/bargaining_table/"
K = "black"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "hatch.linewidth": .8})
R = pd.read_csv("data-raw/wages/agreement_parties.csv", dtype=str, keep_default_na=False)
q = R[R.block_read == "yes"]
after = q.approved >= "2011-01-14"
f, a = plt.subplots(figsize=(7.2, 4.8))
f.subplots_adjust(left=.11, right=.96, top=.88, bottom=.23)
names = {"ugtt": "UGTT\n(workers)", "utica": "UTICA\n(employers)", "conect": "CONECT\n(new employers)", "utt": "UTT\n(new union)", "cgtt": "CGTT\n(new union)"}
for i, (m, col, h, lab) in enumerate(((~after, "white", "///", "1989–2010"), (after, "0.35", "", "2011–2025"))):
    v = [(q.loc[m, k] == "yes").mean() * 100 for k in names]
    x = np.arange(5) + (i - .5) * .38
    a.bar(x, v, .36, color=col, hatch=h, edgecolor=K, lw=1.2, label=f"{lab} ({m.sum()} agreements)")
    for p, u in zip(x, v):
        a.text(p, u + 1.5, f"{u:.0f}", ha="center")
    print(lab, m.sum(), [round(u, 1) for u in v])
a.set(ylim=(0, 125), yticks=[0, 25, 50, 75, 100], ylabel="Agreements naming the organisation (%)")
a.set_xticks(range(5), names.values(), fontsize=10)
a.tick_params(axis="x", length=0)
a.set_title("47. The same organisations signed before and after 2011", loc="left", fontsize=12.5, fontweight="bold", x=-.09, pad=14)
a.legend(frameon=False, loc="upper right")
f.text(.02, .02, f"Parties named in {len(q)} of {len(R)} agreements; the others could not be read. Without UTICA: mostly\n"
       "hotels, travel agencies, banks, insurance, press and pharmacies, which have their own body. Source: Journal officiel.", fontsize=8.5, linespacing=1.35)
f.savefig(OUT + "47_who_signs.png", dpi=200, facecolor="white")

c = R[R.central_accord != ""].central_accord.value_counts().sort_index()
c = c[c >= 15]
d = pd.to_datetime(c.index)
x = d.year + (d.dayofyear - 1) / 365.25
new = x >= 2011.04
f, a = plt.subplots(figsize=(7.2, 4.8))
f.subplots_adjust(left=.11, right=.96, top=.88, bottom=.23)
a.bar(x[~new], c[~new], .55, color="white", hatch="///", edgecolor=K, lw=1.2, label="Accord on revising the agreements")
a.bar(x[new], c[new], .55, color="0.35", edgecolor=K, lw=1.2, label="Protocol on wage increases")
a.plot([2011.04] * 2, [0, 64], K, lw=.8, ls=(0, (2, 3)))
a.text(2010.85, 61, "Revolution", ha="right", fontsize=9.5)
a.set(ylim=(0, 78), xlim=(1994.8, 2023.2), xticks=[1996, 1999, 2002, 2005, 2008, 2011, 2014, 2016, 2018, 2022], ylabel="Sector agreements citing it")
a.set_title("48. A central UGTT–UTICA accord still opens every round", loc="left", fontsize=12.5, fontweight="bold", x=-.09, pad=14)
a.legend(frameon=False, loc="upper left", fontsize=9.5, ncol=2, borderaxespad=0)
print(c.to_dict(), "gaps", np.diff(x).round(1))
f.text(.02, .02, "Each bar is one central accord, at its date. Every three years until 2008, more often after 2011.\n"
       "Source: accords cited in the preambles of the sector agreements, Journal officiel (tncensus).", fontsize=8.5, linespacing=1.35)
f.savefig(OUT + "48_central_accords.png", dpi=200, facecolor="white")
