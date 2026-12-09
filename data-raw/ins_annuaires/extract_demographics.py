"""Extract 'Principales caracteristiques demographiques' from INS Annuaires 2001-2021.

Fixes over v1:
 - Arabic label glyphs fused with the leading digit group of the oldest-year
   column (e.g. 'ﺍﻟﺰﻳﺠﺎﺕ63' + '902') are split, so 63 902 is no longer read as 902.
 - Footnote markers ('74.4*', '14.1**') are stripped instead of dropping the cell.
 - Values printed on a slightly different baseline than their label are
   attached to the nearest label line (<= 9 pt).
 - Registered deaths ('Enregistres'/'Observes') kept separate from corrected deaths.
 - Table page located by content + year header (fixes the 2015 edition).
Output: wide per-year table (latest edition wins) + long table with every edition.
"""
import fitz, glob, os, re, unicodedata
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
# Directory holding annuaire-YYYY.pdf files downloaded from the links in data-raw/SOURCES.md
PDF_DIR = os.environ.get("INS_ANNUAIRE_DIR", os.path.join(HERE, "pdf"))
ARABIC = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]")

def fold(s):
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()
    return re.sub(r"\s+", " ", s)

def norm_token(w):
    """Return (numeric_string or None, x_center, is_label_text)."""
    x0, y0, x1, y1, txt = w[0], w[1], w[2], w[3], w[4]
    t = re.sub(r"[\u200e\u200f\u202a-\u202e\ufeff\s]", "", txt)
    if ARABIC.search(t):
        m = re.search(r"([0-9][0-9.,]*)", t)
        if m:
            num = m.group(1)
            # digits of a fused RTL token are rendered at its left edge
            return num, x0 + 2.6 * len(num), False
        return None, (x0 + x1) / 2, False
    t2 = t.strip("()*").rstrip("*")
    if re.fullmatch(r"\.?[0-9][0-9.,]*", t2):
        # Fused RTL/footnote parentheses can inflate x1 toward the right margin
        xc = x0 + 2.6 * len(t2) if t.startswith(")") else (x0 + x1) / 2
        return t2, xc, False
    return None, (x0 + x1) / 2, True

def lines_of(words, tol=4.5):
    words = sorted(words, key=lambda w: (w[1], w[0]))
    out, cur, cy = [], [], None
    for w in words:
        if cy is None or abs(w[1] - cy) <= tol:
            cur.append(w); cy = cy if cy is not None else w[1]
        else:
            out.append((cy, cur)); cur, cy = [w], w[1]
    if cur: out.append((cy, cur))
    return out

def year_header(lines):
    for y, ws in lines:
        yrs = [(int(w[4].strip("()* ")), (w[0] + w[2]) / 2) for w in ws
               if re.fullmatch(r"(199\d|20[0-2]\d)", w[4].strip("()* ")) and 170 <= w[0] <= 570]
        if len(yrs) >= 4:
            return sorted(yrs, key=lambda t: t[1]), y
    return None, None

def classify(label, prev):
    l = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s]", " ", fold(label))).strip()
    if "population" in l and "juillet" in l: return "population_thousands", "pop"
    if "masculin" in l:
        return {"pop": ("pop_male_thousands", "pop"), "births": ("births_male", "births"),
                "deaths": ("deaths_male", "deaths")}.get(prev, (None, prev))
    if "feminin" in l:
        return {"pop": ("pop_female_thousands", "pop"), "births": ("births_female", "births"),
                "deaths": ("deaths_female", "deaths")}.get(prev, (None, prev))
    if "nombre de naissances" in l or (l == "naissances" and prev != "births"): return "births", "births"
    if "observ" in l and prev == "births": return "births", "births"
    if "nombre de deces" in l or "nombre de dec" in l:
        if "corrig" in l: return "deaths_corrected", "deaths"
        if "enregistr" in l or "observ" in l: return "deaths_registered", "deaths"
        return None, "deaths"
    if prev == "deaths" and "corrig" in l: return "deaths_corrected", "deaths"
    if prev == "deaths" and ("observ" in l or "enregistr" in l): return "deaths_registered", "deaths"
    if "mort nes" in l or "morts nes" in l: return "stillbirths", "other"
    if l.startswith("mariages") or l == "mariage": return "marriages", "other"
    if "divorce" in l: return "divorces", "other"
    if "mortanatalit" in l or "mortinatalit" in l or "mortinalit" in l: return "stillbirth_rate", "rates"
    if "natalit" in l: return "crude_birth_rate", "rates"
    if "mortalit" in l and "infantile" in l: return "infant_mortality_rate", "imr"
    if "mortalit" in l: return "crude_death_rate", "rates"
    if "nuptialit" in l: return "nuptiality_rate", "rates"
    if "accroissement" in l: return "natural_increase_pct", "rates"
    if "indice synthetique" in l or l.startswith("isf"): return "tfr", "tfr"
    if prev == "tfr" and "isf" in l: return "tfr", "tfr"
    if "esperance de vie" in l: return "life_expectancy_total", "le"
    if prev == "le" and "hommes" in l: return "life_expectancy_male", "le"
    if prev == "le" and "femmes" in l: return "life_expectancy_female", "le"
    return None, prev

RANGES = {
    "population_thousands": (7000, 15000), "pop_male_thousands": (3500, 7500),
    "pop_female_thousands": (3500, 7500), "births": (100000, 300000),
    "births_male": (50000, 160000), "births_female": (50000, 160000),
    "deaths_corrected": (30000, 150000), "deaths_registered": (30000, 150000),
    "deaths_male": (15000, 80000), "deaths_female": (10000, 70000),
    "stillbirths": (500, 6000), "marriages": (40000, 130000), "divorces": (5000, 25000),
    "crude_birth_rate": (10, 30), "crude_death_rate": (3, 12), "stillbirth_rate": (3, 20),
    "nuptiality_rate": (8, 25), "natural_increase_pct": (0.3, 2.5), "tfr": (1.2, 3.5),
    "infant_mortality_rate": (5, 40), "life_expectancy_total": (65, 82),
    "life_expectancy_male": (63, 80), "life_expectancy_female": (66, 84),
}

def parse(tokens):
    if not tokens: return None
    s = "".join(tokens).replace(",", ".")
    s = re.sub(r"[^0-9.]", "", s)
    try: return float(s)
    except ValueError: return None

def find_page(doc):
    for i in range(min(45, len(doc))):
        if "principales caract" in fold(doc[i].get_text()):
            yc, _ = year_header(lines_of(doc[i].get_text("words")))
            if yc: return i
    return None

long_rows = []
for pdf in sorted(glob.glob(os.path.join(PDF_DIR, "annuaire-*.pdf"))):
    ed = int(re.search(r"(\d{4})", os.path.basename(pdf)).group(1))
    doc = fitz.open(pdf)
    pg = find_page(doc)
    if pg is None:
        print("NOT FOUND", ed); continue
    lines = lines_of(doc[pg].get_text("words"))
    yc, hy = year_header(lines)
    lab_x = yc[0][1] - 30
    lo, hi = yc[0][1] - 32, yc[-1][1] + 32

    # label lines and value lines
    labels, values = [], []
    for y, ws in lines:
        if y <= hy + 3 or y > 720: continue
        lab = " ".join(ARABIC.sub("", w[4]) for w in ws if w[0] < lab_x).strip()
        lab = re.sub(r"\s+", " ", lab)
        if not re.search(r"[A-Za-z]", lab): lab = ""
        buckets = {yr: [] for yr, _ in yc}
        for w in ws:
            num, xc, _ = norm_token(w)
            if num is not None and lo <= xc <= hi:
                buckets[min(yc, key=lambda c: abs(c[1] - xc))[0]].append(num)
        vals = {yr: parse(t) for yr, t in buckets.items()}
        if lab: labels.append([y, lab, None])
        if sum(v is not None for v in vals.values()) >= 1:
            values.append((y, vals))

    prev = None
    for L in labels:
        L[2], prev = classify(L[1], prev)
    for y, vals in values:
        # attach to nearest label line within 9pt; prefer one with a metric
        near = [L for L in labels if abs(L[0] - y) <= 9]
        if not near: continue
        L = min(near, key=lambda L: abs(L[0] - y))
        if L[2] is None:
            # only genuine continuation lines inherit the metric above
            if not re.match(r"^\W*(en\s*milli|pour\s*1000|isf|1000\s*naiss)", fold(L[1])):
                continue
            above = [M for M in labels if M[2] and 0 < L[0] - M[0] <= 24]
            if not above: continue
            L = max(above, key=lambda M: M[0])
        metric = L[2]
        lo_r, hi_r = RANGES[metric]
        for yr, v in vals.items():
            if v is not None and lo_r <= v <= hi_r:
                long_rows.append((metric, yr, ed, v))
    print(f"edition {ed}: page {pg+1}, years {[c[0] for c in yc]}")

long = pd.DataFrame(long_rows, columns=["metric", "year", "edition", "value"]).drop_duplicates(["metric", "year", "edition"])
long.to_csv(os.path.join(HERE, "ins_demographics_long.csv"), index=False)

latest = long.sort_values("edition").groupby(["metric", "year"]).tail(1)
wide = latest.pivot(index="year", columns="metric", values="value").reset_index()
src = latest.groupby("year")["edition"].max().rename("source_edition").reset_index()
wide = src.merge(wide, on="year")
cols = ["year", "source_edition", "population_thousands", "pop_male_thousands", "pop_female_thousands",
        "births", "deaths_corrected", "deaths_registered", "stillbirths", "marriages", "divorces",
        "crude_birth_rate", "crude_death_rate", "stillbirth_rate", "nuptiality_rate",
        "natural_increase_pct", "tfr", "infant_mortality_rate",
        "life_expectancy_total", "life_expectancy_male", "life_expectancy_female"]
wide = wide[[c for c in cols if c in wide.columns]]
wide.to_csv(os.path.join(HERE, "ins_demographics_annual.csv"), index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
print(wide.to_string(index=False))
