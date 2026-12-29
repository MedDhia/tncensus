"""The raise of 2011 copied that of 2008: two black-and-white plots in figures/bargaining_table/ (49 and 50).

Run from the repository root. Same cells of the wage grids every year (grid_cells.py); needs pandas and matplotlib.
The accord of 29 July 2011 is reported to apply the 2008 rate of each sector to the wages of 2010, shared out as in 2008-2010.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from grid_cells import P

OUT = "data-raw/wages/figures/bargaining_table/"
K = "black"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
r = P.pct_change(axis=1) * 100
s = r.groupby(level=0).median()
near = (s[2011] - s[2008]).abs() <= .1
print("sectors within 0.1 point:", int(near.sum()), "of", len(s), s.loc[~near, [2008, 2011]].round(2).to_dict("index"))
f, a = plt.subplots(figsize=(6, 6))
f.subplots_adjust(left=.12, right=.96, top=.91, bottom=.2)
q = s.drop(index="salt_works")
a.plot([3, 9], [3, 9], K, lw=1, ls="--", label="Same raise in both years")
a.plot(q[2008], q[2011], "o", mfc="none", mec=K, ms=7, label="One sector")
for k, dx in (("insurance", -8), ("hotels", 8)):
    a.annotate(k.capitalize(), (q[2008][k], q[2011][k]), xytext=(dx, 0), textcoords="offset points", va="center", ha="right" if dx < 0 else "left", fontsize=10)
a.set(xlim=(3, 9), ylim=(3, 9), xlabel="Typical raise in 2008 (%)", ylabel="Typical raise in 2011 (%)")
a.set_title("49. The 2011 raise copied the raise of 2008", loc="left", fontsize=12.5, fontweight="bold", x=-.1, pad=14)
a.legend(frameon=False, loc="lower right")
f.text(.02, .02, f"Median of each sector’s grid. {int(near.sum())} of {len(s)} sectors within 0.1 point. Salt works (5.9 and 17.8%)\nis off the scale. Source: tncensus wage_grids, from the Journal officiel.",
       fontsize=8.5, linespacing=1.35)
f.savefig(OUT + "49_copy_of_2008.png", dpi=200, facecolor="white")

past = list(range(2004, 2011))
v = [((r[2011] - r[y]).abs() <= .1).mean() * 100 for y in past]
print("cells whose 2011 raise equals that of:", dict(zip(past, np.round(v, 1))))
f, a = plt.subplots(figsize=(7.2, 4.8))
f.subplots_adjust(left=.11, right=.96, top=.88, bottom=.23)
a.bar(past, v, width=.6, color=["0.35" if y == 2008 else "white" for y in past], edgecolor=K, lw=1.2)
for i, u in zip(past, v):
    a.text(i, u + 1.5, f"{u:.0f}", ha="center")
a.set(ylim=(0, 80), ylabel="Grid wages with the same raise (%)")
a.set_xticks(past)
a.set_xlabel("Year compared with 2011")
a.tick_params(axis="x", length=0)
a.set_title("50. Two wages in three got in 2011 their raise of 2008 again", loc="left", fontsize=12.5, fontweight="bold", x=-.09, pad=14)
f.text(.02, .02, f"Share of the same {len(P):,} grid wages whose percentage raise of 2011 is within 0.1 point of that of the year shown.\nSource: tncensus wage_grids, from the Journal officiel.", fontsize=8.5, linespacing=1.35)
f.savefig(OUT + "50_same_raise.png", dpi=200, facecolor="white")
