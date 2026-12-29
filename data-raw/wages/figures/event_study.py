"""Event studies of the 2011 revolution inside the bargained wage grids: nine black-and-white plots in figures/event_study/ (38-46).

Run from the repository root. Needs pandas and matplotlib; cells from grid_cells.py (same cells every year, 2003-2018).
Estimates. For each grid and year, the change since 2010 of log wages of one group of cells minus that of another group of the
same grid; then the mean over the grids of a sector and over sectors. This is the event-study regression with cell and
grid-by-year fixed effects, each sector weighing the same. Year 0 is 2011, the first grid signed after the revolution; the
reference is year -1 (2010), signed in 2009. 95% intervals: bootstrap over sectors (2,000 draws).
All sectors are treated in the same year: the effect is identified only if, without the revolution, the two groups would have
gone on as before. "Trend removed" takes out each sector's own yearly change over 2007-2010, the last round signed before.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from grid_cells import L, Y

OUT = "data-raw/wages/figures/event_study/"
K = "black"
rng = np.random.default_rng(1)
D = L.copy()
D["base"] = L[2010]
D["pay"] = [k[2] for k in D.index]


def estimate(fn, cells=D, base=2010, rows=4):
    """One line per sector, one column per year: fn(grid) relative to the base year."""
    o = [pd.Series(fn(z).values, Y, name=s) for (s, _), z in cells.groupby(["s", "t"]) if z.r.nunique() >= rows and z.k.nunique() >= 6]
    d = pd.DataFrame(o).groupby(level=0).mean().dropna()
    return d.sub(d[base], axis=0)


def low_high(z):
    """Lowest-paid third of the job categories minus the highest-paid third."""
    r = z.r.map(z.groupby("r").base.mean().rank(pct=True))
    return z.loc[r <= 1 / 3, Y].mean() - z.loc[r > 2 / 3, Y].mean()


def early_late(z):
    """First third of the seniority steps minus the last third."""
    k = z.k.rank(pct=True)
    return z.loc[k <= 1 / 3, Y].mean() - z.loc[k > 2 / 3, Y].mean()


def no_trend(d, a=2007, b=2010):
    return d.sub(pd.DataFrame({y: (d[b] - d[a]) / (b - a) * (y - b) for y in d}))


def interval(d):
    m = pd.DataFrame(d.values[rng.integers(0, len(d), (2000, len(d)))].mean(axis=1), columns=d.columns)
    return m.quantile(.025), m.quantile(.975)


plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "black", "lines.color": "black"})
SRC = "Source: tncensus wage_grids, from the Journal officiel."


def plot(name, title, ylabel, series, note, zero=2011, lim=None, trend=None, first=2003, last=2018,
         xlabel="Years from the first grids signed after the revolution (0 = 2011)", mark="Revolution"):
    f, a = plt.subplots(figsize=(7.2, 4.8))
    f.subplots_adjust(left=.12, right=.96, top=.88, bottom=.235)
    a.set_title(title, loc="left", fontsize=12.5, fontweight="bold", x=-.1, pad=14)
    ys = list(range(first, last + 1))
    t = [y - zero for y in ys]
    for i, (lab, d) in enumerate(series):
        m, (lo, hi) = d.mean()[ys], interval(d)
        x = np.array(t) + (0 if len(series) == 1 else (-.13, .13)[i])
        fill = K if i == 0 else "white"
        r = [y != zero - 1 for y in ys]
        a.errorbar(x[r], m[r], yerr=[(m - lo[ys])[r], (hi[ys] - m)[r]], fmt="os"[i], color=K, mfc=fill, ms=5.5, lw=1, capsize=3, label=lab)
        print(name, lab or "", len(d), {y - zero: f"{m[y]:.2f} [{lo[y]:.2f}, {hi[y]:.2f}]" for y in ys})
    a.plot(-1, 0, "D", color=K, mfc="white", ms=6.5, label="Reference year")
    if trend is not None:
        m = trend.mean()
        a.plot(t, [(m[zero - 1] - m[zero - 4]) / 3 * (y - zero + 1) for y in ys], K, ls="--", lw=1.2, label="Trend of the three years before, continued")
    a.axhline(0, color=K, lw=.7)
    a.axvline(-.5, color=K, lw=.8, ls=(0, (2, 3)))
    a.text(-.4, .985, mark, transform=a.get_xaxis_transform(), fontsize=9.5, va="top")
    a.set(xticks=t, ylabel=ylabel, xlabel=xlabel)
    a.tick_params(axis="x", labelsize=10)
    if lim:
        a.set_ylim(*lim)
    a.legend(frameon=True, facecolor="white", edgecolor="none", framealpha=1, loc="lower right", fontsize=10)
    f.text(.02, .02, note + " Bars: 95% interval.\n" + SRC, fontsize=8.5, linespacing=1.35)
    f.savefig(OUT + name + ".png", dpi=200, facecolor="white")
    plt.close(f)


lh, el = estimate(low_high), estimate(early_late)
N = f"{len(lh)} sectors."
NT = "Each sector’s 2007–10 trend is removed. "
plot("38_low_high", "38. Low-paid categories gained after 2011, but also before", "Low minus high categories (%)", [(None, lh)],
     f"Lowest-paid third of the categories minus the highest-paid third, same grid. {N}", trend=lh, lim=(-3.2, 2.2))
plot("39_low_high_no_trend", "39. Without the earlier trend, no gain for low-paid categories", "Low minus high categories (%)", [(None, no_trend(lh))],
     NT + "Before 2007 the trend was steeper.", lim=(-3.2, 2.2))
plot("40_early_late", "40. Early steps gained on late ones after 2011, but also before", "Early minus late steps (%)", [(None, el)],
     f"First third of the seniority steps minus the last third, same grid. {N}", trend=el, lim=(-3, 3.2))
plot("41_early_late_no_trend", "41. Without the trend, only a brief gain for early steps", "Early minus late steps (%)", [(None, no_trend(el))],
     NT + N, lim=(-3, 3.2))
sp = estimate(lambda z: z[Y].std(ddof=0))
plot("42_spread_no_trend", "42. The overall spread of a grid did not break in 2011", "Standard deviation of log wages (points)", [(None, no_trend(sp))],
     NT + N, lim=(-1, 1))
hr, mo = estimate(low_high, D[D.pay == "hourly"], rows=3), estimate(low_high, D[D.pay == "monthly"], rows=3)
plot("43_workers_and_staff", "43. The same holds for hourly workers and for monthly staff", "Low minus high categories (%)",
     [(f"Hourly workers ({len(hr)} sectors)", no_trend(hr)), (f"Monthly staff ({len(mo)} sectors)", no_trend(mo))],
     NT.strip(), lim=(-3.2, 2.2))
b8 = no_trend(estimate(low_high, base=2007), 2004, 2007)
plot("44_method_finds_2008", "44. The same method does find a break, in 2008", "Low minus high categories (%)", [(None, b8)],
     f"Each sector’s 2004–07 trend is removed. All grids shown predate the revolution.", zero=2008, lim=(-2.2, 1.2), last=2010,
     xlabel="Years from the first grids of the 2008 round (0 = 2008)", mark="New round")

q = lh.drop(index="construction")
plot("46_without_construction", "46. Without construction, low pay slips just behind its trend", "Low minus high categories (%)", [(None, no_trend(q))],
     f"Plot 39 without construction, whose effect is by far the largest. {NT}{len(q)} sectors.", lim=(-3.2, 2.2))

# 45: one estimate per sector
v = no_trend(lh)[2015].sort_values()
f, a = plt.subplots(figsize=(7.2, 4.8))
f.subplots_adjust(left=.12, right=.96, top=.88, bottom=.2)
a.set_title("45. Sector by sector: most effects are close to zero", loc="left", fontsize=12.5, fontweight="bold", x=-.1, pad=14)
a.vlines(range(1, len(v) + 1), 0, v, color=K, lw=1)
a.plot(range(1, len(v) + 1), v, "o", color=K, ms=5)
a.axhline(0, color=K, lw=.8)
a.set(xlabel="Sectors, from lowest to highest", ylabel="Low minus high categories (%)")
for i in (0, len(v) - 2, len(v) - 1):
    a.annotate(v.index[i].replace("_", " ").capitalize(), (i + 1, v.iloc[i]), xytext=(8 if i < 3 else -8, 0), textcoords="offset points",
               ha="left" if i < 3 else "right", va="center", fontsize=9.5)
print("45", v.round(2).to_dict(), "within 0.5:", int((v.abs() < .5).sum()), "of", len(v), "median", round(v.median(), 3))
f.text(.02, .02, f"Four years after (2015), {NT[0].lower() + NT[1:].strip()} {(v.abs() < .5).sum()} of {len(v)} sectors are within half a percent of zero.\n" + SRC,
       fontsize=8.5, linespacing=1.35)
f.savefig(OUT + "45_by_sector.png", dpi=200, facecolor="white")
