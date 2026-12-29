"""Did the 2011 revolution change inequality? Seven black-and-white plots in figures/revolution/ (numbered after grids.py).

Run from the repository root. Needs pandas, scipy and matplotlib. The shock hit the whole country at once, so there is no
untreated group inside Tunisia. Plots 23-26: the same jobs before and after, against the trend of 2003-2010 (assumes the
trend would have gone on). Plots 27-28: synthetic control, Tunisia against a weighted mix of other countries (assumes the
mix would have moved like Tunisia); inference by giving the "treatment" to each other country in turn.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import nnls

F = "data-raw/wages/figures/"
OUT = F + "revolution/"
K = "black"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "black", "lines.color": "black", "lines.linewidth": 1.8, "hatch.linewidth": .8})
SRC = "Source: tncensus wage_panel, from the Journal officiel."


def new(title, ylabel, mark=True):
    f, a = plt.subplots(figsize=(7.2, 4.8))
    f.subplots_adjust(left=.11, right=.96, top=.88, bottom=.2)
    a.set_title(title, loc="left", fontsize=12.5, fontweight="bold", x=-.09, pad=14)
    a.set_ylabel(ylabel)
    if mark:
        a.axvline(2010.5, color=K, lw=.8, ls=(0, (2, 3)))
        a.text(2010.65, .985, "Revolution", transform=a.get_xaxis_transform(), fontsize=9.5, va="top")
    return f, a


def save(f, name, note):
    f.text(.02, .02, note, fontsize=8.5, linespacing=1.35)
    f.savefig(OUT + name + ".png", dpi=200, facecolor="white")
    plt.close(f)


d = pd.read_csv("data-raw/wages/tables/wage_panel.csv", low_memory=False).dropna(subset="wage_entry")
sector = d.groupby("job_id").sector.first()


def panel(first, last):
    q = d[d.year.between(first, last)]
    n = q.groupby("job_id").year.nunique()
    return q[q.job_id.isin(n[n == last - first + 1].index)].pivot(index="job_id", columns="year", values="wage_entry")


W = panel(2003, 2019)
s = sector.reindex(W.index)
SAME = f"Same {len(W)} jobs in {s.nunique()} sectors every year. "

# 23: the gap against its own trend
r = W.quantile(.9) / W.quantile(.1)
fit = np.polyfit(range(2003, 2011), np.log(r.loc[:2010]), 1)
trend = pd.Series(np.exp(np.polyval(fit, r.index)), r.index)
f, a = new("23. The wage gap stayed on its earlier path", "90th ÷ 10th percentile of agreed wages")
a.plot(r.index, r, K, marker="o", ms=5, label="Actual")
a.plot(trend.index, trend, K, ls="--", lw=1.3, label="Trend of 2003–10, continued")
a.set(ylim=(2, 2.6), xticks=range(2003, 2020, 2))
a.legend(frameon=False, loc="lower right")
print("gap vs trend, %:", ((r / trend - 1) * 100).round(1).loc[2011:].to_dict())
save(f, "23_gap_and_trend", SAME + "\n" + SRC)

# 24: the same exercise in years without a revolution
L = panel(1996, 2019)
q = np.log(L.quantile(.9) / L.quantile(.1)) * 100
e = {}
for t in range(2002, 2014):
    b = np.polyfit(range(t - 6, t + 1), q.loc[t - 6:t], 1)
    e[t + 1] = q[t + 5] - np.polyval(b, t + 5)
e = pd.Series(e)
others = e.drop(2011)
p24 = (1 + (others.abs() >= abs(e[2011])).sum()) / (len(others) + 1)
print("placebo years", e.round(1).to_dict(), "p", round(p24, 2))
f, a = new("24. 2011 does not stand out from other years", "Gap minus its forecast, five years on (%)", mark=False)
a.bar(e.index, e, color=["0.35" if y == 2011 else "white" for y in e.index], edgecolor=K, lw=1.2, width=.65)
a.axhline(0, color=K, lw=1)
a.spines["bottom"].set_visible(False)
a.set(xticks=list(e.index), ylim=(-2.2, 5.2), xlabel="Year when a break is supposed")
a.tick_params(axis="x", length=0, labelsize=9.5)
a.annotate("2011", (2011, max(e[2011], 0)), xytext=(0, 6), textcoords="offset points", ha="center", fontweight="bold")
f.subplots_adjust(bottom=.23)
save(f, "24_placebo_years", f"Forecast: trend of the seven years before each supposed break. Same {len(L)} jobs, 1996–2019.\n" + SRC)

# 25, 26: well-paid against low-paid jobs
lw = np.log(W) * 100
high = W[2010] >= W[2010].median()


def event(x, h):
    z = x.loc[h].mean() - x.loc[~h].mean()
    return z - z[2010]


def off_trend(z):
    return z - np.polyval(np.polyfit(range(2003, 2011), z.loc[:2010], 1), z.index)


rng = np.random.default_rng(1)
names = s.unique()
where = {k: np.where(s.values == k)[0] for k in names}


def interval(fn):
    out = []
    for _ in range(500):
        i = np.concatenate([where[k] for k in rng.choice(names, len(names))])
        out.append(fn(lw.iloc[i], high.iloc[i]))
    return pd.DataFrame(out).quantile([.05, .95])


z, ci = event(lw, high), interval(event)
f, a = new("25. Well-paid jobs were pulling ahead before 2011 too", "Well-paid minus low-paid jobs, 2010 = 0 (%)")
a.errorbar(z.index, z, yerr=[z - ci.loc[.05], ci.loc[.95] - z], fmt="o", color=K, ms=5, lw=1, capsize=3, label="Difference, with 90% interval")
b = np.polyfit(range(2003, 2011), z.loc[:2010], 1)
a.plot(z.index, np.polyval(b, z.index), K, ls="--", lw=1.3, label="Trend of 2003–10, continued")
a.axhline(0, color=K, lw=.6)
a.set(xticks=range(2003, 2020, 2), ylim=(-4, 8))
a.legend(frameon=False, loc="lower right")
save(f, "25_high_and_low_pay", SAME + "Well-paid: above the 2010 median. Intervals allow for\nshared changes within a sector. " + SRC)

non = (s != "insurance").values
z0, z1 = off_trend(event(lw, high)), off_trend(event(lw[non], high[non]))
c0 = interval(lambda x, h: off_trend(event(x, h)))
print("off trend", z0.loc[2011:].round(2).to_dict(), "\nwithout insurance", z1.loc[2011:].round(2).to_dict(), "\n90%", c0[[2012, 2015, 2019]].round(2).to_dict())
f, a = new("26. The lasting extra gap after 2011 comes from insurance", "Well-paid minus low-paid, off trend (%)")
a.plot(z0.index, z0, K, marker="o", ms=5, label="All sectors")
a.plot(z1.index, z1, K, ls="--", marker="s", ms=5, mfc="white", label="Without insurance")
a.axhline(0, color=K, lw=.6)
a.set(xticks=range(2003, 2020, 2), ylim=(-3, 3))
a.legend(frameon=False, loc="lower left")
save(f, "26_without_insurance", SAME + "Difference from the trend of 2003–10.\n" + SRC)

# 27, 28: synthetic control
C = pd.read_csv(F + "labour_share_by_country.csv").pivot(index="year", columns="iso3", values="labour_income_share")
donors = [c for c in C if c not in ("TUN", "JOR")]           # Jordan had protests in 2011 as well


def synthetic(unit, pool, last=2010):
    """Weights >= 0 that sum to 1 and best match the unit's changes up to `last` (levels are aligned)."""
    pre = C.loc[:last]
    y, X = pre[unit] - pre[unit].mean(), pre[pool] - pre[pool].mean()
    w, _ = nnls(np.vstack([X.values, 1e4 * np.ones(len(pool))]), np.r_[y.values, 1e4], maxiter=20000)
    v = C[pool].values @ (w / w.sum())
    v = pd.Series(v, C.index)
    return v - v.loc[:last].mean() + pre[unit].mean()


syn = synthetic("TUN", donors)
gap = C.TUN - syn
place = pd.DataFrame({c: C[c] - synthetic(c, [k for k in donors if k != c]) for c in donors})
for lo, hi in ((2011, 2015), (2011, 2019)):
    m, o = gap.loc[lo:hi].mean(), place.loc[lo:hi].mean()
    print(lo, hi, "effect", round(m, 1), "p", round((1 + (o.abs() >= abs(m)).sum()) / (len(o) + 1), 2))
m = gap.loc[2011:].mean()
o = place.loc[2011:].mean()
p28 = (1 + (o.abs() >= abs(m)).sum()) / (len(o) + 1)
g07 = (C.TUN - synthetic("TUN", donors, 2007)).loc[2008:2010].mean()
print("fake revolution in 2008:", round(g07, 2))
f, a = new("27. Labour’s share of income rose above its synthetic twin", "Labour income, % of GDP")
a.plot(C.index, C.TUN, K, marker="o", ms=5, label="Tunisia")
a.plot(syn.index, syn, K, ls="--", label="Synthetic Tunisia (mix of other countries)")
a.set(ylim=(38, 50), xticks=range(2005, 2020, 2))
a.legend(frameon=False, loc="lower right")
save(f, "27_labour_share", f"Weights chosen to match Tunisia in 2004–10, out of {len(donors)} countries. Average gap in 2011–19: {m:.1f} points.\n"
     "A higher labour share means less inequality between pay and profits. Source: ILO.")

f, a = new("28. But gaps that large are common without a revolution", "Gap with the synthetic twin (points)")
for i, c in enumerate(place):
    a.plot(place.index, place[c], color="0.75", lw=.7, zorder=1, label=f"{len(donors)} other countries" if i == 0 else None)
a.plot(gap.index, gap, K, lw=2.4, zorder=3, label="Tunisia")
a.axhline(0, color=K, lw=.6)
a.set(ylim=(-15, 15), xticks=range(2005, 2020, 2))
a.legend(frameon=False, loc="lower left")
print("off scale", [c for c in place if place[c].abs().max() > 15])
save(f, "28_placebo_countries", f"Each grey line gives the “revolution” to a country that had none. {p28 * 100:.0f}% of cases show an average gap at least as\n"
     "large as Tunisia’s, so chance cannot be ruled out. Source: ILO.")

# 29: households
h = pd.read_csv(F + "household_gini.csv").set_index("year").gini
v = h.diff().dropna()
f, a = new("29. Inequality between households fell no faster after 2011", "Change in the Gini index (points)", mark=False)
a.bar(range(len(v)), v, width=.55, color=["white" if y <= 2010 else "0.35" for y in v.index], edgecolor=K, lw=1.2)
for i, u in enumerate(v):
    a.text(i, u - .12 if u < 0 else u + .08, f"{u:+.1f}".replace("-", "−"), ha="center", va="top" if u < 0 else "bottom")
a.axhline(0, color=K, lw=1)
a.spines["bottom"].set_visible(False)
a.set(ylim=(-3.2, 1.2))
a.set_xticks(range(len(v)), [f"{a0}–{str(b0)[2:]}" for a0, b0 in zip(h.index[:-1], h.index[1:])])
a.tick_params(axis="x", length=0)
save(f, "29_households", "White: before the revolution. Total household spending. Only five surveys, and the 2015 and 2021 figures come from a\n"
     "later release than the others. Source: INS.")
