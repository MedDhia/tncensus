"""Read the national accounts tables from the INS volumes, which are only published as PDF.

    python3 -I data-raw/wages/from_pdf/national_accounts.py DIR      # DIR holds the PDFs under the names of accounts_sources.csv

Done once; not part of the build, which reads the stored result. Writes productivity/national_accounts.csv: value added and compensation of employees by sector (base 2015), and the same by
institutional sector with GDP (all bases). Each table is checked against its printed total. Needs pdftotext.
"""
import csv
import os
import re
import subprocess
import sys

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "productivity")
SECTORS = [
    "Agriculture, forestry and fishing", "Oil and gas extraction", "Mining", "Food industries",
    "Textiles, clothing and leather", "Oil refining", "Chemicals", "Other non-metallic mineral products",
    "Mechanical and electrical industries", "Other manufacturing", "Electricity and gas",
    "Water, sewerage and waste", "Construction", "Trade and repair", "Transport and storage",
    "Hotels and restaurants", "Information and communication", "Finance and insurance",
    "Public administration and defence", "Education", "Health and social work", "Other market services"]
# value added splits the last line of the compensation table in two
VA_ONLY = ["Other household activities", "Associations"]
COMP_ONLY = ["Other non-market activities"]
# In the 2018 column of the compensation table five values are printed on the wrong line (refining 662.7 between
# 31.5 in 2017 and 34.3 in 2019, and so on). The key is the line they are printed on, the value the line they belong to.
SHIFT_2018 = {"Oil refining": "Other manufacturing", "Chemicals": "Oil refining",
              "Other non-metallic mineral products": "Chemicals",
              "Mechanical and electrical industries": "Other non-metallic mineral products",
              "Other manufacturing": "Mechanical and electrical industries"}
INST = ["Non-financial corporations", "Financial institutions", "Public administration", "Households"]


def numbers(line):
    return [float(re.sub(r"\s", "", x).replace(",", ".")) for x in re.findall(r"-?\d[\d ]*[.,]\d", line)]


def page(pdf, n):
    t = subprocess.run(["pdftotext", "-layout", "-f", str(n), "-l", str(n), pdf, "-"], capture_output=True, text=True)
    return t.stdout.split("\n")


def years(lines):
    for x in lines:
        y = re.findall(r"\b(20\d\d)\*{0,2}(?=\s|$)", x)
        if len(y) >= 5 and not numbers(x):
            return [int(v) for v in y]
    raise ValueError("no header")


def rows(lines, n):
    return [(x, numbers(x)) for x in lines if len(numbers(x)) == n]


def main(folder):
    out = []
    for s in csv.DictReader(open(os.path.join(HERE, "accounts_sources.csv"), encoding="utf-8")):
        pdf = os.path.join(folder, s["file"])
        keep = {int(y) for y in s["years_used"].split()}

        def add(table, y, sector, item, value, pg, note=""):
            if y in keep:
                out.append(dict(base=s["base"], table=table, year=y, sector=sector, item=item, value=value,
                                pdf_file=s["file"], pdf_page=pg, note=note))
        # institutional sectors
        if s["base"] == "1983":
            pg = int(s["income_page"])
            L = page(pdf, pg)
            Y = years(L)
            for key, item in ((r"R.mun.ration des salari.s \(1\)", "compensation"), (r"\(aux c\.f\)", "value_added"),
                              (r"\(aux p\.m\)", "gdp")):
                v = [numbers(re.sub(r"\(1\)", "", x)) for x in L if re.search(key, x)]
                v = [x for x in v if len(x) == len(Y) and x[0] > 1000][0]
                for y, x in zip(Y, v):
                    add("institutional", y, "Total", item, x, pg)
            continue
        pg = int(s["income_page"])
        L = page(pdf, pg)
        L = L[:next(i for i, x in enumerate(L) if re.search(r"(?i)variation|volution", x) and i > 20)]
        Y = years(L)
        R = [v for _, v in rows(L, len(Y))]
        total = {}
        for i, name in enumerate(INST):
            va, comp, op = R[3 * i:3 * i + 3]
            for y, a, b, c in zip(Y, va, comp, op):
                assert abs(a - b - c) < .25, (s["file"], name, y)
                add("institutional", y, name, "value_added", a, pg)
                add("institutional", y, name, "compensation", b, pg)
                total[y] = total.get(y, 0) + a
        gdp, comp = R[12], R[13]
        for j, y in enumerate(Y):
            assert abs(sum(R[3 * i + 1][j] for i in range(4)) - comp[j]) < .6, (s["file"], y, "compensation")
            assert abs(gdp[j] - comp[j] - R[14][j] - R[15][j] - R[16][j]) < .6, (s["file"], y, "gdp")
            add("institutional", y, "Total", "gdp", gdp[j], pg)
            add("institutional", y, "Total", "compensation", comp[j], pg)
            add("institutional", y, "Total", "value_added", round(total[y], 1), pg)
        if s["base"] != "2015":
            continue
        for item, pg, names in (("value_added", int(s["va_page"]), SECTORS + VA_ONLY),
                                ("compensation", int(s["compensation_page"]), SECTORS + COMP_ONLY)):
            L = page(pdf, pg)
            Y = years(L)
            R = [v for _, v in rows(L, len(Y))]
            table, tot = R[:len(names)], R[len(names) + (2 if item == "value_added" else 0)]
            for j, y in enumerate(Y):
                gap = sum(v[j] for v in table) - tot[j]
                assert abs(gap) < 1.2, (s["file"], item, y, gap)
                for name, v in zip(names, table):
                    to = SHIFT_2018.get(name, name) if (item == "compensation" and y == 2018) else name
                    add("sector", y, to, item, v[j], pg, "" if to == name else "printed on the line of: " + name)
    out.sort(key=lambda r: (r["table"], r["year"], r["item"]))
    with open(os.path.join(HERE, "national_accounts.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(len(out), "values")


if __name__ == "__main__":
    main(sys.argv[1])
