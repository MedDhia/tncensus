"""Patterns of inequality between agreed wages: eight black-and-white plots in figures/patterns/ (numbered after bargaining.py).

Run from the repository root. Reads data-raw/wages/tables/wage_panel.csv and figures/household_gini.csv; needs pandas and matplotlib.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = "data-raw/wages/figures/patterns/"
d = pd.read_csv("data-raw/wages/tables/wage_panel.csv", low_memory=False).dropna(subset="wage_entry")
sector = d.groupby("job_id").sector.first()
x = d[d.year.between(1976, 2024) & d.wage_step10.notna()]
n = x.groupby("job_id").year.nunique()
x = x[x.job_id.isin(n[n == 49].index)]
W = x.pivot(index="job_id", columns="year", values="wage_entry")


plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "black", "lines.color": "black", "lines.linewidth": 1.8, "hatch.linewidth": .8})
K = "black"


def new(title, ylabel):
    f, a = plt.subplots(figsize=(7.2, 4.8))
    f.subplots_adjust(left=.11, right=.96, top=.88, bottom=.17)
    a.set_title(title, loc="left", fontsize=12.5, fontweight="bold", x=-.09, pad=14)
    a.set_ylabel(ylabel)
    return f, a


def save(f, name, note):
    f.text(.02, .02, note, fontsize=8.5, linespacing=1.35)
    f.savefig(OUT + name + ".png", dpi=200, facecolor="white")
    plt.close(f)


SRC = "Source: tncensus wage_panel, from the Journal officiel."
SAME = "Same 399 jobs in 24 sectors every year. "
Q = W.quantile([.1, .5, .9])
YT = [1976, 1983, 1990, 2003, 2010, 2024]


def label(sectors):
    names = {"dyeing_laundries": "Dyeing and laundries", "toiletries_perfumery": "Toiletries and perfumery",
             "foundry_mechanical": "Foundry and mechanical", "building_materials_industry": "Building materials",
             "knitwear_clothing": "Knitwear and clothing", "printing_paper": "Printing and paper",
             "wholesale_retail_trade": "Wholesale and retail trade", "pasta_couscous": "Pasta and couscous"}
    return [names.get(s, s.replace("_", " ").capitalize()) for s in sectors]


# 7
rel = W / W.median()
f, a = new("7. Jobs crowded towards the middle of the pay scale", "Share of jobs (%)")
bins = np.arange(.4, 5.01, .2)
for y, kw in ((1976, dict(facecolor="white", hatch="////", edgecolor=K, lw=1)), (2024, dict(facecolor="none", edgecolor=K, lw=2.2))):
    a.hist(rel[y], bins=bins, weights=np.full(len(rel), 100 / len(rel)), histtype="stepfilled", label=str(y), **kw)
a.set(xlabel="Entry wage ÷ median entry wage of the year", xlim=(.4, 5), xticks=[.5, 1, 2, 3, 4, 5])
a.legend(frameon=False, loc="upper right")
f.subplots_adjust(bottom=.23)
save(f, "07_pay_scale", SAME + f"Paid over twice the median: {(rel[1976] > 2).mean() * 100:.0f}% of jobs in 1976, "
     f"{(rel[2024] > 2).mean() * 100:.0f}% in 2024.\n" + SRC)

# 8
f, a = new("8. The top came down to the middle; the bottom slipped back a little", "Ratio of agreed wages")
for z, ls, lab, dy in ((Q.loc[.9] / Q.loc[.5], "-", "Top to middle (90th ÷ 50th percentile)", 9),
                       (Q.loc[.5] / Q.loc[.1], "--", "Middle to bottom (50th ÷ 10th percentile)", -17)):
    a.plot(z.index, z, K, ls=ls, label=lab)
    for y, dx in ((1976, 14), (2024, -4)):
        a.annotate(f"{z[y]:.2f}", (y, z[y]), xytext=(dx, dy if y == 2024 else 6), textcoords="offset points", ha="center")
    print(lab, z.loc[YT].round(2).to_dict())
a.set(ylim=(1, 2.7), xticks=YT)
a.legend(frameon=False, loc="upper right")
save(f, "08_top_and_bottom_half", SAME + "1 would mean no gap.\n" + SRC)

# 9
R = x.pivot(index="job_id", columns="year", values="real_entry").quantile([.1, .5, .9])
f, a = new("9. High agreed wages lost buying power, low ones gained", "2025 dinars a month")
for q, ls, lab in ((.9, "-", "90th percentile job"), (.5, "--", "Median job"), (.1, ":", "10th percentile job")):
    a.plot(R.columns, R.loc[q], K, ls=ls, label=lab)
    a.annotate(f"{R.loc[q, 1976]:,.0f}", (1976, R.loc[q, 1976]), xytext=(0, 7 if q > .5 else -17), textcoords="offset points")
    a.annotate(f"{R.loc[q, 2024]:,.0f}", (2024, R.loc[q, 2024]), xytext=(6, 0), textcoords="offset points", va="center")
a.set(ylim=(0, 2300), xticks=YT)
a.yaxis.set_major_formatter("{x:,.0f}")
a.legend(frameon=False, loc="upper right")
f.subplots_adjust(left=.13, right=.92)
save(f, "09_buying_power", SAME + "Consumer prices.\n" + SRC)

# 10
z = ((x.wage_step10 / x.wage_entry - 1) * 100).groupby(x.year).median()
f, a = new("10. Seniority almost stopped paying", "Extra pay at step 10 over the entry wage (%)")
a.plot(z.index, z, K)
for y, dx in ((1976, 16), (1983, 12), (2024, -4)):
    a.plot(y, z[y], "o", color=K, ms=5)
    a.annotate(f"{z[y]:.0f}%", (y, z[y]), xytext=(dx, 7), textcoords="offset points", ha="center")
a.set(ylim=(0, 50), xticks=YT)
save(f, "10_seniority", SAME + "Median job.\n" + SRC)

# 11
z = d[d.year == 2024].groupby("sector").wage_entry.median().sort_values()
e = pd.concat([z.iloc[:6], z.iloc[-6:]])
f, a = new("11. The best-paid sector pays three times the worst-paid", "")
a.barh([i + (i > 5) * .8 for i in range(12)], e, color=["white"] * 6 + ["0.35"] * 6, edgecolor=K, lw=1.1, height=.7)
for i, v in enumerate(e):
    a.text(v + 25, i + (i > 5) * .8, f"{v:,.0f}", va="center", fontsize=10)
a.set_yticks([i + (i > 5) * .8 for i in range(12)], label(e.index), fontsize=9.5)
a.tick_params(axis="y", length=0)
a.set(xlim=(0, 2450), xlabel="Median entry wage in 2024, dinars a month")
a.set_title("11. The best-paid sector pays three times the worst-paid", loc="left", fontsize=12.5, fontweight="bold", x=-.42, pad=14)
a.xaxis.set_major_formatter("{x:,.0f}")
f.subplots_adjust(left=.33, bottom=.23)
print("sectors 2024", len(z), round(z.iloc[-1] / z.iloc[0], 2))
save(f, "11_sectors_2024", f"The six lowest and six highest of {len(z)} sectors with a wage in 2024. Banks and insurance have none after 2021.\n" + SRC)

# 12
g = W.groupby(sector.reindex(W.index))
t = (g.max() / g.min())[[1983, 2024]][g.size() >= 10].sort_values(2024)
f, a = plt.subplots(figsize=(7.2, 6.2))
a.hlines(range(len(t)), t.min(axis=1), t.max(axis=1), color=K, lw=.9)
a.plot(t[1983], range(len(t)), "o", mfc="white", mec=K, ms=7, label="1983")
a.plot(t[2024], range(len(t)), "o", color=K, ms=7, label="2024")
a.set_yticks(range(len(t)), label(t.index), fontsize=9.5)
a.tick_params(axis="y", length=0)
a.set(xlim=(1, 3.6), xlabel="Highest ÷ lowest entry wage of the sector")
a.set_title("12. The gap narrowed inside almost every sector", loc="left", fontsize=12.5, fontweight="bold", x=-.47, pad=14)
a.legend(frameon=False, loc="lower right")
f.subplots_adjust(left=.33, right=.96, top=.91, bottom=.17)
print("narrowed", int((t[2024] < t[1983]).sum()), "of", len(t), t[t[2024] >= t[1983]].round(2).to_dict())
save(f, "12_inside_each_sector", f"The {len(t)} sectors with at least ten jobs followed from 1976 to 2024.\n" + SRC)

# 13
k = W.rank(pct=True) * 100
f, a = plt.subplots(figsize=(6, 6))
a.plot(k[1976], k[2024], "o", mfc="none", mec=K, ms=4, mew=.8)
a.plot([0, 100], [0, 100], K, lw=1, ls="--")
a.set(xlim=(0, 101), ylim=(0, 101), xlabel="Rank in 1976 (100 = best paid)", ylabel="Rank in 2024")
a.set_title("13. The ranking of jobs mostly held for 48 years", loc="left", fontsize=12.5, fontweight="bold", x=-.1, pad=14)
f.subplots_adjust(left=.12, right=.96, top=.91, bottom=.18)
save(f, "13_ranking", f"Rank correlation {k[1976].corr(k[2024]):.2f}. Dashed line: same rank in both years.\n" + SAME + SRC)

# 14
h = pd.read_csv("data-raw/wages/figures/household_gini.csv").set_index("year").gini
f, a = new("14. Inequality between households fell slowly after 2005", "Gini index (0 = equality)")
a.plot(h.index, h, K, marker="o", ms=6)
for y, v in h.items():
    a.annotate(f"{v:.1f}", (y, v), xytext=(0, 9), textcoords="offset points", ha="center")
a.set(ylim=(0, 50), xticks=list(h.index))
save(f, "14_households", "All households, survey years only. Based on total spending, not on wages. World Bank figures mix definitions, so they\nare not used. Source: INS household surveys (2012 report for 2000–10, 2021 release for 2015–21).")
