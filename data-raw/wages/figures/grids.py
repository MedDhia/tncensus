"""Inequality inside the bargained wage grids: eight black-and-white plots in figures/grids/ (numbered after patterns.py).

Run from the repository root. Reads data-raw/wages/tables/wage_grids.csv.gz and wage_panel.csv; needs pandas and matplotlib.
A grid is a printed table: job categories in rows, seniority steps in columns. The grids of 1983-1993 leave out the wage
supplement of 1981-82, which would distort ratios, so snapshots skip them: 1974-76 (before it existed), then 1996 on (included).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = "data-raw/wages/figures/grids/"
YEARS = [1976, 1996, 2003, 2010, 2017, 2024]
NAME = {1976: "1974–76"}
KEY = ["sector", "staff_group", "pay_basis", "regime_hours", "category", "subcategory", "echelon"]
g = pd.read_csv("data-raw/wages/tables/wage_grids.csv.gz", low_memory=False)
g = g[(g.sector != "civil_service") & g.value.notna() & g.effective_date.notna()].copy()
g["step"] = pd.to_numeric(g.echelon, errors="coerce")
g["approved"] = g.approved.fillna(g.jort_date)
g[KEY] = g[KEY].fillna("").astype(str)


def snapshot(y, back):
    """The grids in force at the end of year y: each sector's last date, from its last agreement."""
    x = g[(g.effective_date <= f"{y}-12-31") & (g.effective_date >= f"{y - back}-01-01")]
    x = x[x.effective_date == x.groupby("sector").effective_date.transform("max")]
    return x[x.approved == x.groupby("sector").approved.transform("max")]


snap = {y: snapshot(y, 1 if y == 2024 else 3) for y in YEARS}
common = set.intersection(*[set(s.sector) for s in snap.values()])


def tables(y):
    x = snap[y][snap[y].sector.isin(common) & snap[y].step.notna()]
    for (s, _), t in x.groupby(["sector", "table_no"]):
        p = t.pivot_table(index="row_order", columns="step", values="value", aggfunc="first")
        if p.shape[0] >= 4 and p.shape[1] >= 6:
            yield s, p


def by_sector(pairs):
    """Mean over sectors of the mean of each sector's tables."""
    d = pd.DataFrame(pairs, columns=["s", "v"]).dropna()
    return d.groupby("s").v.mean().mean()


plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "black", "lines.color": "black", "lines.linewidth": 1.8, "hatch.linewidth": .8})
K = "black"
N = f"Average of the same {len(common)} sectors. "
SRC = "Source: tncensus wage_grids, from the Journal officiel."
LAB = [NAME.get(y, str(y)) for y in YEARS]


def new(title, ylabel, bottom=.17):
    f, a = plt.subplots(figsize=(7.2, 4.8))
    f.subplots_adjust(left=.11, right=.96, top=.88, bottom=bottom)
    a.set_title(title, loc="left", fontsize=12.5, fontweight="bold", x=-.09, pad=14)
    a.set_ylabel(ylabel)
    return f, a


def save(f, name, note):
    f.text(.02, .02, note, fontsize=8.5, linespacing=1.35)
    f.savefig(OUT + name + ".png", dpi=200, facecolor="white")
    plt.close(f)


# 15, 16: one grid, then and now
for no, date, when, title in ((15, "1975-01-01", 1975, "15. A bargained grid in 1975: wide and rising with seniority"),
                              (16, "2024-01-01", 2024, "16. The same grid in 2024: narrow and nearly flat")):
    t = g[(g.sector == "foundry_mechanical") & (g.effective_date == date) & (g.pay_basis == "monthly") & g.step.notna()]
    p = t.pivot_table(index="row_order", columns="step", values="value", aggfunc="first")
    p = p.drop(columns=[0], errors="ignore")
    p = p / p.min().min()
    f, a = new(title, "Wage ÷ lowest wage of the grid", .22)
    for _, r in p.iterrows():
        a.plot(p.columns, r, K, lw=1)
    a.set(xlim=(1, 14), ylim=(0, 11), xticks=range(1, 15), xlabel="Seniority step")
    print(when, "highest/lowest", round(p.max().max(), 2), p.shape)
    a.text(.02, .95, f"Highest wage: {p.max().max():.1f} times the lowest", transform=a.transAxes, va="top")
    save(f, f"{no}_grid_{when}", f"Foundry and mechanical industry, monthly staff. Each line is one row of the grid ({len(p)} job categories).\n" + SRC)

# 17: category or seniority
cat, over, adj = {}, {}, {}
for y in YEARS:
    c, o, d = [], [], []
    for s, p in tables(y):
        m = np.log(p).stack()
        r = m.groupby(level=0).transform("mean")
        c.append((s, ((r - m.mean()) ** 2).mean() / ((m - m.mean()) ** 2).mean() * 100))
        q = p.sort_values(p.columns[0])
        first, last = q.iloc[:, 0].values, q.ffill(axis=1).iloc[:, -1].values
        up = first[1:] > first[:-1] * 1.0005
        o.append((s, (last[:-1] > first[1:])[up].mean() * 100 if up.any() else np.nan))
        d.append((s, np.median((first[1:] / first[:-1] - 1)[up]) * 100 if up.any() else np.nan))
    cat[y], over[y], adj[y] = by_sector(c), by_sector(o), by_sector(d)
print("category share", cat, "\noverlap", over, "\nadjacent", adj)


def bars(a, v, fmt="{:.0f}%", **kw):
    a.bar(range(len(YEARS)), v, width=.6, edgecolor=K, lw=1.2, **kw)
    a.set_xticks(range(len(YEARS)), LAB)
    a.tick_params(axis="x", length=0)


v = [100 - cat[y] for y in YEARS]
f, a = new("17. Pay gaps now come from the job, hardly from seniority", "Share of the wage gaps inside a grid (%)")
bars(a, v, color="white", hatch="///", label="Seniority")
bars(a, [cat[y] for y in YEARS], bottom=v, color="0.35", label="Job category")
for i, z in enumerate(v):
    a.text(i, z + 1.5, f"{z:.0f}", ha="center", va="bottom", color="white", fontweight="bold")
a.set(ylim=(0, 118), yticks=[0, 25, 50, 75, 100])
a.legend(frameon=False, loc="upper center", ncol=2)
save(f, "17_job_or_seniority", N + "White figures: share due to seniority. Variance of log wages.\n" + SRC)

# 18: what each step adds
f, a = new("18. A career on the same job used to raise pay by half", "Pay above the first step (%)", .22)
for y, ls, mk in ((1976, "-", "o"), (1996, "--", "s"), (2024, ":", "^")):
    q = [(s, (p.div(p[1], axis=0) - 1).median() * 100) for s, p in tables(y) if 1 in p]
    z = pd.DataFrame([r for _, r in q], index=[s for s, _ in q]).groupby(level=0).mean().median().loc[1:11]
    a.plot(z.index, z, K, ls=ls, marker=mk, ms=5, mfc="white", label=NAME.get(y, str(y)))
    a.annotate(f"+{z[11]:.0f}%", (11, z[11]), xytext=(9, 0), textcoords="offset points", va="center")
    print("step 11", y, round(z[11], 1))
a.set(ylim=(0, 58), xlim=(.7, 12), xticks=range(1, 12), xlabel="Seniority step")
a.legend(frameon=False, loc="upper left")
save(f, "18_seniority_steps", f"Median of the same {len(common)} sectors.\n" + SRC)

# 19: overlap
f, a = new("19. Experience closes the gap with the next category less often", "Share of neighbouring categories (%)")
z = [over[y] for y in YEARS]
bars(a, z, color="0.35")
for i, u in enumerate(z):
    a.text(i, u + 1.5, f"{u:.0f}", ha="center")
a.set(ylim=(0, 112), yticks=[0, 25, 50, 75, 100])
save(f, "19_overlap", "Pairs where the last step of a category pays more than the first step of the one above. Same " + str(len(common)) + " sectors.\n" + SRC)

# 20: neighbouring categories
f, a = new("20. A promotion is worth less than half of what it was", "Pay gap between neighbouring categories (%)")
z = [adj[y] for y in YEARS]
bars(a, z, color="0.35")
for i, u in enumerate(z):
    a.text(i, u + .25, f"{u:.1f}", ha="center")
a.set(ylim=(0, 17))
save(f, "20_promotion", N + "Median gap at the first step.\n" + SRC)

# 21: equal dinars or equal percentages
h = g.sort_values("approved")
h = h[~h.duplicated(KEY + ["effective_date", "approved"], keep=False)].drop_duplicates(KEY + ["effective_date"], keep="last")
sup = h.fillna({"supplement_1981": ""}).drop_duplicates(["sector", "effective_date"]).set_index(["sector", "effective_date"]).supplement_1981
P = h.pivot_table(index=KEY, columns="effective_date", values="value", aggfunc="first")
R = []
for (s, b), z in P.groupby(level=["sector", "pay_basis"]):
    z = z.dropna(axis=1, how="all")
    D = list(z.columns)
    for i, new_date in enumerate(D[1:], 1):
        for old in D[i - 1::-1]:
            q = z[[old, new_date]].dropna()
            if len(q) >= 30:
                break
        else:
            continue
        if int(new_date[:4]) - int(old[:4]) > 4 or sup[s, old] != sup[s, new_date]:
            continue
        w0, up = q[old].values, q[new_date].values - q[old].values
        if np.median(up / w0) >= .005:
            # elasticity of the raise to the wage: 0 = same dinars for every cell, 1 = same percentage
            R.append((s, int(new_date[:4]), np.polyfit(w0, up, 1)[0] * w0.mean() / up.mean()))
R = pd.DataFrame(R, columns=["s", "y", "k"])
z = R.groupby("y").k.agg(["median", "size"])
z = z[z["size"] >= 20]["median"]
print("raises", len(R), "grids;", z.round(2).to_dict())
f, a = new("21. Raises became nearly the same percentage for everyone", "0 = same dinars, 1 = same percentage")
a.plot(z.index, z, K, marker="o", ms=5)
a.axhline(1, color=K, lw=.8, ls=":")
a.set(ylim=(0, 1.1), xticks=[1989, 1996, 2003, 2010, 2017, 2024])
save(f, "21_kind_of_raise", f"Median of the grids revised in the year, {R.s.nunique()} sectors. Equal dinars narrow gaps; equal percentages keep them.\n" + SRC)

# 22: Lorenz curve of all cells
w = pd.read_csv("data-raw/wages/tables/wage_panel.csv", usecols=["sector", "pay_basis", "week_hours"])
week = w[w.pay_basis == "hourly"].groupby("sector").week_hours.median()
f, a = plt.subplots(figsize=(6, 6))
for y, ls in ((1976, "--"), (2024, "-")):
    x = snap[y][snap[y].sector.isin(common)]
    hours = pd.to_numeric(x.regime_hours.str[:2], errors="coerce").fillna(x.sector.map(week)).fillna(48)
    v = np.sort(np.where(x.pay_basis == "hourly", x.value * hours * 52 / 12, x.value))
    n = len(v)
    G = (2 * np.arange(1, n + 1) - n - 1).dot(v) / (n * v.sum())
    a.plot(np.r_[0, np.arange(1, n + 1) / n * 100], np.r_[0, v.cumsum() / v.sum() * 100], K, ls=ls,
           label=f"{NAME.get(y, y)}: Gini {G * 100:.0f}")
    print("gini", y, round(G, 3), n)
a.plot([0, 100], [0, 100], K, lw=.8, ls=":", label="Equality")
a.set(xlim=(0, 100), ylim=(0, 100), xlabel="Share of grid wages, lowest first (%)", ylabel="Share of their total value (%)")
a.set_title("22. All bargained wages together: much less unequal", loc="left", fontsize=12.5, fontweight="bold", x=-.1, pad=14)
a.legend(frameon=False, loc="upper left")
f.subplots_adjust(left=.12, right=.96, top=.91, bottom=.18)
save(f, "22_lorenz", f"Every printed wage of {len(common)} sectors, per month, each counted once whatever the number of workers.\n" + SRC)
