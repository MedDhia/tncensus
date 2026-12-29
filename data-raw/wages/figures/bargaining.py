"""How collective bargaining changed inequality between agreed wages: six black-and-white plots in figures/bargaining/.

Run from the repository root. Reads data-raw/wages/tables/wage_panel.csv; needs pandas and matplotlib.
Plots 1-5 follow the same 399 jobs of 24 sectors, 1976-2024; plot 6 the 787 jobs seen in both 1996 and 2021.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = "data-raw/wages/figures/bargaining/"
d = pd.read_csv("data-raw/wages/tables/wage_panel.csv", low_memory=False).dropna(subset="wage_entry")
sector = d.groupby("job_id").sector.first()
x = d[d.year.between(1976, 2024) & d.wage_step10.notna()]
n = x.groupby("job_id").year.nunique()
x = x[x.job_id.isin(n[n == 49].index)]
W = x.pivot(index="job_id", columns="year", values="wage_entry")
smig = x.groupby("year").smig_month.median()


def gap(w):
    return w.quantile(.9) / w.quantile(.1)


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
r = gap(W)
YT = [1976, 1983, 1990, 2003, 2010, 2024]

f, a = new("1. The gap fell most before bargaining resumed", "90th ÷ 10th percentile of agreed wages")
a.plot(r.loc[:1982].index, r.loc[:1982], K, ls="--", label="Raises set by decree")
a.plot(r.loc[1982:].index, r.loc[1982:], K, label="Raises set by agreements")
for y, dx, dy in ((1976, 10, 0), (1982, 8, 9), (2003, 0, -17), (2024, -6, 9)):
    a.plot(y, r[y], "o", color=K, ms=5)
    a.annotate(f"{r[y]:.2f}", (y, r[y]), xytext=(dx, dy), textcoords="offset points", ha="left" if y < 2000 else "center")
a.set(ylim=(1, 4.5), xticks=YT)
a.legend(frameon=False, loc="upper right")
save(f, "1_wage_gap", SAME + "No raise was agreed between 1983 and 1988.\n" + SRC)

P = [(1976, 1982, "1976–82\ndecrees"), (1982, 1983, "1983\nnew agreements"), (1983, 1990, "1983–90\nfreeze, first\nraises"),
     (1990, 2003, "1990–2003\nbargaining\nrounds"), (2003, 2024, "2003–24\nbargaining\nrounds")]
v = [(r[b] / r[s] - 1) * 100 for s, b, _ in P]
f, a = new("2. Decrees narrowed the gap far more than bargaining", "Change in the 90/10 wage gap (%)")
B = a.bar(range(5), v, width=.6, color=["white"] + ["0.35"] * 4, edgecolor=K, lw=1.2)
B[0].set_hatch("///")
for i, z in enumerate(v):
    a.text(i, z - 1.2 if z < 0 else z + 1, f"{z:+.0f}%".replace("-", "−"), ha="center", va="top" if z < 0 else "bottom")
a.axhline(0, color=K, lw=1)
a.spines["bottom"].set_visible(False)
a.set(ylim=(-54, 7))
a.set_xticks(range(5), [p[2] for p in P], fontsize=9.5)
a.tick_params(axis="x", length=0)
f.subplots_adjust(bottom=.23)
save(f, "2_change_by_period", SAME + SRC)

f, a = new("3. Bargained raises went from favouring low pay to equal for all", "Average raise per year (%)")
for (s, b), ls, mk, lab in (((1976, 1982), "--", "o", "1976–82, decrees"), ((1990, 2003), "-", "s", "1990–2003, bargaining"),
                            ((2003, 2024), ":", "^", "2003–24, bargaining")):
    q = pd.qcut(W[s].rank(method="first"), 10, labels=range(1, 11))
    g = (((W[b] / W[s]) ** (1 / (b - s)) - 1) * 100).groupby(q, observed=True).mean()
    a.plot(range(1, 11), g.values, K, ls=ls, marker=mk, ms=6, mfc="white" if mk != "s" else K, label=lab)
a.set(ylim=(0, 21), yticks=[0, 5, 10, 15, 20], xticks=range(1, 11), xlabel="Jobs by pay at the start of the period (1 = lowest-paid tenth, 10 = highest)")
a.legend(frameon=False, loc="upper right")
f.subplots_adjust(bottom=.23)
save(f, "3_raises_by_pay", SAME + "Raises before inflation.\n" + SRC)

lw = np.log(W)
m = lw.groupby(sector.reindex(W.index)).transform("mean")
within, between = ((lw - m) ** 2).mean(), ((m - lw.mean()) ** 2).mean()
f, a = new("4. Gaps inside sectors narrowed; gaps between sectors came back", "Variance of log wages, 1983 = 100")
for z, ls, lab, dy in ((within, "-", "Inside sectors", -14), (between, "--", "Between sectors", 9)):
    z = (z / z[1983] * 100).loc[1983:]
    a.plot(z.index, z, K, ls=ls, label=lab)
    a.annotate(f"{z[2024]:.0f}", (2024, z[2024]), xytext=(0, dy), textcoords="offset points", ha="center")
print("within/between share of variance", {y: round(within[y] / (within[y] + between[y]), 2) for y in (1983, 1996, 2024)})
a.set(ylim=(0, 130), xticks=[1983, 1990, 1996, 2003, 2010, 2024])
a.legend(frameon=False, loc="lower left")
save(f, "4_inside_and_between_sectors", SAME + f"Gaps inside sectors make up {within[2024] / (within[2024] + between[2024]) * 100:.0f}% of the total in 2024.\n" + SRC)

f, a = new("5. Low agreed wages rose above the legal minimum wage", "Agreed wage ÷ legal minimum wage")
for q, ls, lab, dy in ((.5, "-", "Median job", 9), (.1, "--", "10th percentile job", 9)):
    z = W.quantile(q) / smig
    a.plot(z.index, z, K, ls=ls, label=lab)
    a.annotate(f"{z[2024]:.2f}", (2024, z[2024]), xytext=(-4, dy), textcoords="offset points", ha="center")
    print(lab, z.loc[[1983, 1990, 2003, 2024]].round(2).to_dict())
a.axhline(1, color=K, lw=.8, ls=":")
a.text(2024.4, .985, "legal minimum wage", ha="right", va="top", fontsize=9.5)
a.set(ylim=(.8, 2), xticks=YT)
a.legend(frameon=False, loc="upper center")
save(f, "5_above_minimum_wage", SAME + "Below 1, the legal minimum is what is due.\n" + SRC)

V = d.pivot(index="job_id", columns="year", values="wage_entry")[[1996, 2021]].dropna()
no = V[~V.index.map(sector).isin(["banks", "insurance"])]
f, a = new("6. Separate deals in finance widened the gap again", "90th ÷ 10th percentile of agreed wages")
for i, (w, col, h, lab) in enumerate(((V, "0.35", "", "All sectors"), (no, "white", "///", "Without banks and insurance"))):
    z = gap(w)
    b = a.bar(np.arange(2) + (i - .5) * .36, z, .34, color=col, edgecolor=K, lw=1.2, hatch=h, label=lab)
    for j, u in enumerate(z):
        a.text(j + (i - .5) * .36, u + .04, f"{u:.2f}", ha="center")
a.set(ylim=(0, 3.4), xlim=(-.6, 1.6))
a.set_xticks([0, 1], ["1996", "2021"])
a.legend(frameon=False, loc="upper left", ncol=2)
save(f, "6_finance", f"{len(V)} jobs in {V.index.map(sector).nunique()} sectors with a wage in both years, {len(V) - len(no)} of them in banks and insurance.\n" + SRC)
print("changes", [round(z, 1) for z in v])
