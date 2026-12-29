"""Raises against inflation, and purchasing power since 2019: wages_vs_inflation.png and .csv.

Run from the repository root. Reads the CSV files of data-raw/wages/tables; needs pandas and matplotlib.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

T, OUT = "data-raw/wages/tables/", "data-raw/wages/figures/wages_vs_inflation"
ref = pd.read_csv(T + "yearly_reference.csv", index_col="year")
w = pd.read_csv(T + "wage_panel.csv", low_memory=False).dropna(subset="wage_entry")
cost = pd.read_csv(T + "pay_productivity.csv", index_col="year").labour_cost_per_employee_month_real
p = w.pivot_table(index="job_id", columns="year", values="wage_entry")
r = w.pivot_table(index="job_id", columns="year", values="real_entry")
Y = range(2015, 2025)
d = pd.DataFrame(index=pd.Index(range(2015, 2027), name="year"))
# typical raise and purchasing power: median over the jobs present in both years
d["agreed_raise_pct"] = pd.Series({y: ((p[y] / p[y - 1]).dropna().median() - 1) * 100 for y in Y})
d["inflation_pct"] = ref.cpi_2025.pct_change() * 100
d["agreed_wage_real_2019_100"] = pd.Series({y: (r[y] / r[2019]).dropna().median() * 100 for y in Y})
smig = ref.smig_month_48h / ref.cpi_2025
d["minimum_wage_real_2019_100"] = smig / smig[2019] * 100
d["labour_cost_real_2019_100"] = cost / cost[2019] * 100
d.round(2).to_csv(OUT + ".csv", lineterminator="\n")

INK, SEC, GRID, BL, OR, GR, PU = "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#00b894", "#6a4ce2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK})
F, (a, b) = plt.subplots(1, 2, figsize=(13, 6))
F.subplots_adjust(left=.045, right=.865, top=.735, bottom=.17, wspace=.16)
for x, t, s in ((a, "Raises were below inflation in most years", "Change from the year before"),
                (b, "Agreed and minimum wages have not recovered", "Purchasing power, 2019 = 100")):
    x.set_title(t, loc="left", fontsize=12, fontweight="bold", pad=24)
    x.text(0, 1.03, s, transform=x.transAxes, color=SEC, fontsize=9.5)
    for z in x.spines.values():
        z.set_visible(False)
    x.set_axisbelow(True)
    x.grid(axis="y", color=GRID)
    x.tick_params(length=0, colors=SEC)
q = d.loc[2015:2024]
a.bar(q.index, q.agreed_raise_pct, width=.62, color=OR, label="Typical agreed raise")
a.plot(q.index, q.inflation_pct, color=INK, lw=2, marker="o", ms=7, mec="white", mew=1.2, label="Consumer prices")
for y, v in q.agreed_raise_pct.items():
    a.text(y, .2, f"{v:.1f}", ha="center", color=INK, fontsize=9)
a.set_ylim(0, 11.4)
a.set_yticks([0, 2, 4, 6, 8, 10])
a.yaxis.set_major_formatter("{x:.0f}%")
a.set_xticks(range(2015, 2025))
a.legend(loc="upper left", frameon=False, ncol=2, borderaxespad=0, handlelength=1.4)
b.axhline(100, color="#a8a8a8", lw=1)
for c, col, n, dy in (("labour_cost_real_2019_100", PU, "Labour cost per employee", 0), ("minimum_wage_real_2019_100", GR, "Legal minimum wage", 0),
                      ("agreed_wage_real_2019_100", OR, "Agreed entry wage", -26)):
    s = d[c].dropna()
    b.plot(s.index, s.values, color=col, lw=2.2)
    y = s.index[-1]
    b.plot(y, s[y], "o", ms=9, color=col, mec="white", mew=1.5, zorder=5)
    b.annotate(f"{n}:\n{s[y]:.0f} in {y}", (y, s[y]), xytext=(-26 if dy else 11, dy), textcoords="offset points", va="center",
               ha="right" if dy else "left", linespacing=1.3, bbox=dict(fc="white", ec="none", pad=1), zorder=3)
b.set_xlim(2014.7, 2026.3)
b.set_ylim(82, 112)
b.set_xticks([2015, 2017, 2019, 2021, 2023, 2026])
F.text(.045, .945, "Tunisian raises are not catching up with past inflation", fontsize=16, fontweight="bold")
F.text(.045, .9, "Agreed wages: median job of the sectoral agreements, about 40 sectors a year, up to 2024", color=SEC, fontsize=10.5)
F.text(.045, .03, "Agreed wages are legal minimums before allowances. Labour cost includes employers’ social contributions and rests on estimated employment; 2024 and 2025 are not final.\n"
       "Labour cost jumps in 2020 partly because estimated employment falls by 8%. 2026: prices of February to October. Sources: Journal officiel (tncensus); INS; World Bank and ILO.",
       color=SEC, fontsize=8.8, linespacing=1.4)
F.savefig(OUT + ".png", dpi=200, facecolor="white")
print(d.round(1).to_string())
