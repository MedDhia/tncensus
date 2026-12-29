"""The 2011 revolution inside the bargained wage grids: eight black-and-white plots in figures/revolution_grids/ (30 to 37).

Run from the repository root. Reads data-raw/wages/tables/; needs pandas and matplotlib.
Design. Every sector's grid of 2010 was signed in 2009 and every grid of 2011 after the revolution (nearly all apply from
May 2011), so no sector can serve as a late comparison group. Instead: (a) low against high rows, and early against late
seniority steps, of the same grid in the same year; (b) the last bargaining round before 2011 against the first one after,
sector by sector, with the other changes of round as placebos; (c) sectors with more or fewer low-paid jobs.
The same cells are followed from 2003 to 2018. 2013 had no agreed raise.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = "data-raw/wages/figures/revolution_grids/"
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


def by_sector(fn):
    """fn(table) -> one value per year; averaged over the tables of each sector."""
    o = [pd.Series(fn(z), Y, name=s) for (s, _), z in L.groupby(["s", "t"]) if z.r.nunique() >= 4 and z.k.nunique() >= 6]
    return pd.DataFrame(o).groupby(level=0).mean()


def first_step(z):
    return z[z.k == z.k.min()].set_index("r")[Y]


def halves(z, high):
    m = first_step(z)
    q = m.diff(axis=1)
    top = m[2010] > m[2010].median()
    return q[top].mean() if high else q[~top].mean()


def junior_minus_senior(z):
    q, late = z[Y].diff(axis=1), (z.k > z.k.median()).values
    return q[~late].mean() - q[late].mean()


def seniority(z):
    return (z[z.k == 10].set_index("r")[Y] - first_step(z)).dropna().median()


def categories(z):
    m = first_step(z)
    return m[m[2010] >= m[2010].quantile(.8)].mean() - m[m[2010] <= m[2010].quantile(.2)].mean()


def elasticity(z):
    v, o = np.exp(z[Y] / 100), [np.nan]
    for y in Y[1:]:
        w = v[y - 1].values
        u = v[y].values - w
        o.append(np.polyfit(w, u, 1)[0] * w.mean() / u.mean() if np.median(u / w) > .005 else np.nan)
    return o


rng = np.random.default_rng(1)


def interval(d):
    x = pd.DataFrame([d.iloc[rng.integers(0, len(d), len(d))].mean() for _ in range(1000)]).quantile([.05, .95])
    return d.mean() - x.loc[.05], x.loc[.95] - d.mean()


def sign_test(d, reps=5000):
    """Share of random sign flips of the sectors that give a mean at least as large."""
    f = rng.choice([-1, 1], (reps, len(d))) * d.values
    return (1 + (abs(f.mean(axis=1)) >= abs(d.mean()) - 1e-12).sum()) / (reps + 1)


ROUNDS = [(2004, 2007), (2007, 2010), (2010, 2012), (2012, 2015), (2015, 2018)]
LAB = [f"{a + 1}–{str(b)[2:]}" for a, b in ROUNDS]


def per_year(d):
    return pd.DataFrame({b: (d[b] - d[a]) / (b - a) for a, b in ROUNDS})


K = "black"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "black", "lines.color": "black", "lines.linewidth": 1.8, "hatch.linewidth": .8})
SRC = "Source: tncensus wage_grids, from the Journal officiel."


def new(title, ylabel, mark=True):
    f, a = plt.subplots(figsize=(7.2, 4.8))
    f.subplots_adjust(left=.12, right=.96, top=.88, bottom=.2)
    a.set_title(title, loc="left", fontsize=12.5, fontweight="bold", x=-.1, pad=14)
    a.set_ylabel(ylabel)
    if mark:
        a.axvline(2010.5, color=K, lw=.8, ls=(0, (2, 3)))
        a.text(2010.65, .985, "Revolution", transform=a.get_xaxis_transform(), fontsize=9.5, va="top")
    return f, a


def save(f, name, note):
    f.text(.02, .02, note, fontsize=8.5, linespacing=1.35)
    f.savefig(OUT + name + ".png", dpi=200, facecolor="white")
    plt.close(f)


low, high = by_sector(lambda z: halves(z, False)), by_sector(lambda z: halves(z, True))
YY = [y for y in Y[1:] if y != 2013]
XT = [2004, 2006, 2008, 2010, 2012, 2014, 2016, 2018]
SAME = f"Same {len(P):,} grid cells in {len(low)} sectors every year. "
print("cells", len(P), "sectors", len(low))

f, a = new("30. Raises grew after 2011, for low and high rows alike", "Average raise (%)")
a.plot(YY, low.mean()[YY], K, marker="o", ms=6, label="Lower half of the job categories")
a.plot(YY, high.mean()[YY], K, ls="--", marker="s", ms=5, mfc="white", label="Upper half")
a.set(ylim=(0, 8), xticks=XT)
a.legend(frameon=False, loc="lower right")
print("raises 2008-10 / 2011-12", low.mean()[[2008, 2009, 2010]].mean().round(2), high.mean()[[2008, 2009, 2010]].mean().round(2),
      low.mean()[[2011, 2012]].mean().round(2), high.mean()[[2011, 2012]].mean().round(2))
save(f, "30_raises_low_high", SAME + "Before inflation; no agreed raise in 2013.\n" + SRC)


def dots(no, name, title, ylabel, d, lim, note):
    f, a = new(title, ylabel)
    lo, hi = interval(d)
    a.errorbar(YY, d.mean()[YY], yerr=[lo[YY], hi[YY]], fmt="o", color=K, ms=5, lw=1, capsize=3)
    a.set(ylim=lim, xticks=XT)
    if lim[0] < 0:
        a.axhline(0, color=K, lw=.6)
    print(no, d.mean()[YY].round(2).to_dict())
    save(f, f"{no}_{name}", note + " Bars: 90% interval across sectors.\n" + SRC)


dots(31, "low_minus_high", "31. Low rows gained no more than high rows", "Raise of low rows minus high rows (points)", low - high, (-.5, .5),
     "Lower minus upper half of the categories of the same grid, first step.")
js = by_sector(junior_minus_senior)
dots(32, "junior_minus_senior", "32. Early steps kept gaining on late steps, as before", "Raise of early minus late steps (points)", js, (-.5, .5),
     "Early minus late seniority steps of the same grid.")
dots(33, "kind_of_raise", "33. Raises became equal percentages in 2008, not in 2011", "0 = same dinars, 1 = same percentage", by_sector(elasticity), (0, 1.1),
     "How a raise varies with the wage inside a grid.")


def rounds(no, name, title, ylabel, d, lim, note):
    c = per_year(d)
    v = c.mean()
    p = sign_test(c[2012] - c[2010])
    print(no, v.round(3).to_dict(), "2011 change", round(v[2012] - v[2010], 3), "p", round(p, 3), "median", round((c[2012] - c[2010]).median(), 3))
    f, a = new(title, ylabel, mark=False)
    a.bar(range(5), v, width=.6, color=["white", "white"] + ["0.35"] * 3, edgecolor=K, lw=1.2)
    for i, u in enumerate(v):
        a.text(i, u + (lim[0] * .02), f"{u:.2f}".replace("-", "−"), ha="center", va="top")
    a.axhline(0, color=K, lw=1)
    a.spines["bottom"].set_visible(False)
    a.set(ylim=lim)
    a.set_xticks(range(5), LAB)
    a.xaxis.tick_top()
    a.tick_params(axis="x", length=0)
    a.set_title(title, loc="left", fontsize=12.5, fontweight="bold", x=-.1, pad=24)
    f.subplots_adjust(top=.84, bottom=.14)
    save(f, f"{no}_{name}", "White: raises signed before the revolution. " + note + "\n" + SRC)


cat, sen = by_sector(categories), by_sector(seniority)
rounds(34, "categories_by_round", "34. Gaps between categories almost stopped narrowing before 2011", "Change per year (%)", cat, (-.45, 0),
       f"Best-paid minus lowest-paid fifth of the categories. {len(cat)} sectors.")
rounds(35, "seniority_by_round", "35. Seniority lost value a little faster in 2011–12", "Change per year (points)", sen, (-.45, 0),
       f"Extra pay at step 10. {len(sen)} sectors. 2013 had no raise.")

# 36: placebo changes of round, on the overall spread of each grid
sd = per_year(by_sector(lambda z: z[Y].std(ddof=0)))
ch = sd.diff(axis=1).iloc[:, 1:]
f, a = new("36. The narrowing inside grids did not change pace in 2011", "Change in the yearly narrowing (points)", mark=False)
lo, hi = interval(ch)
a.bar(range(4), ch.mean(), width=.55, color=["white", "0.35", "white", "white"], edgecolor=K, lw=1.2, yerr=[lo, hi], capsize=4, error_kw=dict(lw=1))
a.axhline(0, color=K, lw=1)
a.spines["bottom"].set_visible(False)
a.set(ylim=(-.12, .2))
a.set_xticks(range(4), ["2008", "2011", "2013", "2016"])
a.tick_params(axis="x", length=0)
a.set_xlabel("First year of the new round")
print(36, ch.mean().round(3).to_dict(), {b: round(sign_test(ch[b]), 2) for b in ch})
f.subplots_adjust(bottom=.23)
save(f, "36_placebo_rounds", "Spread of all wages in a grid: how much faster (below 0) or slower (above 0) it narrowed than in the round before.\n" + SRC)

# 37: more low-paid jobs, more effect?
w = pd.read_csv("data-raw/wages/tables/wage_panel.csv", usecols=["sector", "year", "entry_to_smig"])
share = w[w.year == 2010].dropna().groupby("sector").entry_to_smig.apply(lambda v: (v < 1.3).mean() * 100)
c = per_year(cat)
j = pd.concat([share, c[2012] - c[2010]], axis=1, keys=["x", "y"]).dropna()
b = np.polyfit(j.x, j.y, 1)
p = np.mean([abs(np.polyfit(rng.permutation(j.x.values), j.y, 1)[0]) >= abs(b[0]) for _ in range(3000)])
r = j.drop(index=j.y.nsmallest(2).index)
print("without", j.y.nsmallest(2).round(2).to_dict(), "correlation", round(r.x.corr(r.y), 2), "ranks", round(j.x.rank().corr(j.y.rank()), 2))
print(37, len(j), "slope", b[0].round(4), "p", round(p, 2), "corr", round(j.x.corr(j.y), 2), j.y.min(), j.y.max())
f, a = new("37. Sectors with more low pay did not react more", "Extra change in category gaps, per year (%)", mark=False)
a.plot(j.x, j.y, "o", mfc="none", mec=K, ms=6)
x = np.array([0, j.x.max()])
a.plot(x, np.polyval(b, x), K, ls="--", lw=1.3)
a.axhline(0, color=K, lw=.6)
a.set(xlabel="Share of jobs paid under 1.3 times the minimum wage in 2010 (%)")
f.subplots_adjust(bottom=.23)
save(f, "37_low_pay_exposure", f"One circle per sector ({len(j)}): 2011–12 against 2008–10. Below 0: gaps narrowed faster.\nSlope not different from zero (p = {p:.2f}). " + SRC)
