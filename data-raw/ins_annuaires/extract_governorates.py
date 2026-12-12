"""Extract governorate-level annual demographic & vital-statistics series
from INS Annuaire Statistique de la Tunisie PDFs (2001-2021).

Extracts 6 indicators across all 24 governorates (1994-2021):
  - population_thousands (2001-2021): Table 1.5 (2011-2021 eds) & Table 2.4 Ensemble Total (2001-2008 eds)
  - births_thousands, crude_birth_rate (1997-2021): Table 2.7 / 1.6
  - deaths_thousands, crude_death_rate (1997-2021): Table 2.14 / 1.15 / 1.12
  - marriages (1994-2021): Table 2.18 / 1.17 / 1.14
"""
import fitz, glob, os, re, unicodedata
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PDF_DIR = os.environ.get("INS_ANNUAIRE_DIR", os.path.join(HERE, "pdf"))
OUT_DIR = os.environ.get("INS_OUT_DIR", HERE)
ARABIC = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]")

# Canonical 24 governorates mapped to INS 2-digit code
GOV_MAP = {
    "tunis": (11, "Tunis"),
    "ariana": (12, "Ariana"),
    "ben arous": (13, "Ben Arous"),
    "benarous": (13, "Ben Arous"),
    "manouba": (14, "Manouba"),
    "manubah": (14, "Manouba"),
    "la manouba": (14, "Manouba"),
    "nabeul": (15, "Nabeul"),
    "zaghouan": (16, "Zaghouan"),
    "bizerte": (17, "Bizerte"),
    "beja": (21, "Béja"),
    "jendouba": (22, "Jendouba"),
    "le kef": (23, "Le Kef"),
    "kef": (23, "Le Kef"),
    "siliana": (24, "Siliana"),
    "sousse": (31, "Sousse"),
    "monastir": (32, "Monastir"),
    "mahdia": (33, "Mahdia"),
    "sfax": (34, "Sfax"),
    "kairouan": (41, "Kairouan"),
    "kasserine": (42, "Kasserine"),
    "sidi bouzid": (43, "Sidi Bouzid"),
    "sidibouzid": (43, "Sidi Bouzid"),
    "gabes": (51, "Gabès"),
    "medenine": (52, "Médenine"),
    "mednine": (52, "Médenine"),
    "tataouine": (53, "Tataouine"),
    "gafsa": (61, "Gafsa"),
    "tozeur": (62, "Tozeur"),
    "kebili": (63, "Kébili"),
}


def fold(s):
    s = "".join(
        c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)
    ).lower()
    return re.sub(r"\s+", " ", s).strip()


def match_gov(label):
    l = re.sub(r"[^a-z\s]", " ", fold(label))
    l = re.sub(r"\s+", " ", l).strip()
    if (
        not l
        or "district" in l
        or "total" in l
        or "nord" in l
        or "centre" in l
        or "sud" in l
        or "ensemble" in l
        or "etranger" in l
        or "non declar" in l
    ):
        return None
    if l in GOV_MAP:
        return GOV_MAP[l]
    for k, v in GOV_MAP.items():
        if l.startswith(k) and len(l) <= len(k) + 3:
            return v
    return None


def lines_of(words, tol=4.5):
    words = sorted(words, key=lambda w: (w[1], w[0]))
    out, cur, cy = [], [], None
    for w in words:
        if cy is None or abs(w[1] - cy) <= tol:
            cur.append(w)
            cy = cy if cy is not None else w[1]
        else:
            out.append((cy, sorted(cur, key=lambda x: x[0])))
            cur, cy = [w], w[1]
    if cur:
        out.append((cy, sorted(cur, key=lambda x: x[0])))
    return out


def norm_token(w):
    x0, y0, x1, y1, txt = w[0], w[1], w[2], w[3], w[4]
    t = re.sub(r"[\u200e\u200f\u202a-\u202e\ufeff\s\u00a0\u202f]", "", txt)
    if ARABIC.search(t):
        m = re.search(r"([0-9][0-9.,]*)", t)
        if m:
            num = m.group(1)
            return num, x0 + 2.6 * len(num)
        return None, (x0 + x1) / 2
    t2 = t.strip("()*").rstrip("*")
    if re.fullmatch(r"\.?[0-9][0-9.,]*", t2):
        xc = x0 + 2.6 * len(t2) if t.startswith(")") else (x0 + x1) / 2
        return t2, xc
    return None, (x0 + x1) / 2


def parse_num(tokens):
    if not tokens:
        return None
    s = "".join(tokens).replace(",", ".")
    s = re.sub(r"[^0-9.]", "", s)
    try:
        return float(s)
    except ValueError:
        return None


def find_year_header(lines):
    for y, ws in lines:
        yrs = [
            (int(w[4].strip("()* ")), (w[0] + w[2]) / 2)
            for w in ws
            if re.fullmatch(r"(199\d|20[0-2]\d)", w[4].strip("()* "))
            and 115 <= w[0] <= 570
        ]
        if len(yrs) >= 4:
            return sorted(yrs, key=lambda t: t[1]), y
    return None, None


def iter_gov_rows(lines, min_y, lab_x):
    """Yield (gov_tuple, words_list) for each governorate row, merging orphan
    shifted number lines (e.g. Manouba in 2001 p.28 shifted by 4.6 pt)."""
    i = 0
    n = len(lines)
    while i < n:
        y, ws = lines[i]
        if y <= min_y or y > 765:
            i += 1
            continue
        lab = " ".join(ARABIC.sub("", w[4]) for w in ws if w[0] < lab_x).strip()
        gov = match_gov(lab)
        if not gov:
            i += 1
            continue
        row_ws = list(ws)
        has_num = any(norm_token(w)[0] is not None and w[0] >= lab_x for w in row_ws)
        if not has_num and i + 1 < n:
            ny, nws = lines[i + 1]
            nlab = " ".join(ARABIC.sub("", w[4]) for w in nws if w[0] < lab_x).strip()
            if (ny - y) <= 7.0 and not match_gov(nlab) and not nlab:
                row_ws.extend(nws)
                i += 1
        yield gov, row_ws
        i += 1


def extract_single_col_table(page, metric, val_range):
    lines = lines_of(page.get_text("words"))
    yc, hy = find_year_header(lines)
    if not yc:
        return []
    spacing = (yc[-1][1] - yc[0][1]) / max(1, len(yc) - 1)
    half = spacing * 0.52
    lab_x = yc[0][1] - half
    lo, hi = yc[0][1] - half, yc[-1][1] + half

    rows = []
    for gov, ws in iter_gov_rows(lines, hy + 3, lab_x):
        buckets = {yr: [] for yr, _ in yc}
        for w in ws:
            num, xc = norm_token(w)
            if num is not None and lo <= xc <= hi:
                nearest = min(yc, key=lambda c: abs(c[1] - xc))
                if abs(nearest[1] - xc) <= half:
                    buckets[nearest[0]].append(num)
        for yr, toks in buckets.items():
            v = parse_num(toks)
            if v is not None and val_range[0] <= v <= val_range[1]:
                rows.append((gov[0], gov[1], yr, metric, v))
    return rows


def extract_paired_table(page, count_metric, rate_metric, count_range, rate_range, count_pat, rate_pat):
    """Extract 2-sub-column-per-year tables (Births/TBN or Deaths/TBM)."""
    lines = lines_of(page.get_text("words"))
    yc, hy = find_year_header(lines)
    if not yc:
        return []

    # Locate sub-header line containing rate and count headers
    sub_cols = []
    sub_y = None
    for y, ws in lines:
        if y <= hy + 2 or y > hy + 65:
            continue
        found = []
        for w in ws:
            ft = fold(ARABIC.sub("", w[4]))
            xc = (w[0] + w[2]) / 2
            if re.search(rate_pat, ft):
                found.append(("rate", xc))
            elif re.search(count_pat, ft):
                found.append(("count", xc))
        if len(found) >= len(yc) * 2 - 1:
            sub_cols = sorted(found, key=lambda t: t[1])
            sub_y = y
            break

    if not sub_cols:
        return []

    # Pair each year with its closest rate and count sub-columns
    anchors = []  # (xc, yr, metric, val_range)
    yr_spacing = (yc[-1][1] - yc[0][1]) / max(1, len(yc) - 1)
    for yr, yx in yc:
        near = [sc for sc in sub_cols if abs(sc[1] - yx) <= yr_spacing * 0.55]
        rates = [sc[1] for sc in near if sc[0] == "rate"]
        counts = [sc[1] for sc in near if sc[0] == "count"]
        if rates:
            anchors.append((min(rates, key=lambda x: abs(x - yx)), yr, rate_metric, rate_range))
        if counts:
            anchors.append((min(counts, key=lambda x: abs(x - yx)), yr, count_metric, count_range))

    anchors.sort(key=lambda a: a[0])
    if len(anchors) < len(yc) * 2:
        return []

    sub_spacing = (anchors[-1][0] - anchors[0][0]) / max(1, len(anchors) - 1)
    half = sub_spacing * 0.52
    lab_x = min(120.0, anchors[0][0] - half)
    lo, hi = anchors[0][0] - half, anchors[-1][0] + half

    rows = []
    for gov, ws in iter_gov_rows(lines, sub_y + 3, lab_x):
        buckets = {i: [] for i in range(len(anchors))}
        for w in ws:
            num, xc = norm_token(w)
            if num is not None and lo <= xc <= hi:
                idx = min(range(len(anchors)), key=lambda i: abs(anchors[i][0] - xc))
                if abs(anchors[idx][0] - xc) <= half:
                    buckets[idx].append(num)
        for idx, toks in buckets.items():
            v = parse_num(toks)
            _, yr, metric, vrange = anchors[idx]
            if v is not None and vrange[0] <= v <= vrange[1]:
                rows.append((gov[0], gov[1], yr, metric, v))
    return rows


def extract_table24_pop_total(page, year):
    """Extract Total column from Table 2.4 (Ensemble) in 2001-2008 editions."""
    lines = lines_of(page.get_text("words"))
    tot_x = None
    hy = None
    for y, ws in lines:
        if y > 220:
            break
        for w in ws:
            ft = fold(ARABIC.sub("", w[4]))
            if ft == "total" and w[0] > 90:
                tot_x = (w[0] + w[2]) / 2
                hy = y
                break
        if tot_x is not None:
            break
    if tot_x is None:
        return []

    lab_x = min(115.0, tot_x - 20.0)
    rows = []
    for gov, ws in iter_gov_rows(lines, hy + 3, lab_x):
        toks = []
        for w in ws:
            num, xc = norm_token(w)
            if num is not None and abs(xc - tot_x) <= 22.0:
                toks.append(num)
        v = parse_num(toks)
        if v is not None and 50 <= v <= 2000:
            rows.append((gov[0], gov[1], year, "population_thousands", v))
    return rows


def find_table_page(doc, patterns, require_years=True):
    for i in range(12, min(52, len(doc))):
        ft = fold(doc[i].get_text())
        if "tunis" not in ft or "tataouine" not in ft:
            continue
        if all(p in ft for p in patterns):
            if not require_years:
                return i
            yc, _ = find_year_header(lines_of(doc[i].get_text("words")))
            if yc:
                return i
    return None


def main():
    all_rows = []
    coverage = []

    for pdf in sorted(glob.glob(os.path.join(PDF_DIR, "annuaire-*.pdf"))):
        ed = int(re.search(r"(\d{4})", os.path.basename(pdf)).group(1))
        doc = fitz.open(pdf)
        ed_cov = {"edition": ed}

        # 1. Population by governorate (Table 1.5 in 2011-2021; Table 2.4 Ensemble Total in 2001-2008)
        pg_pop = find_table_page(doc, ["estimation de la population", "par gouvernorat au 1er juillet"])
        if pg_pop is not None:
            r = extract_single_col_table(doc[pg_pop], "population_thousands", (50, 2000))
            all_rows.extend([(g, gn, yr, m, ed, v) for g, gn, yr, m, v in r])
            ed_cov["pop"] = f"p.{pg_pop+1} ({len(r)})"
        elif ed <= 2008:
            # Find Table 2.4 Ensemble (suite et fin) page: match "2.4" in title region (y < 130)
            pg_24 = None
            for i in range(18, min(40, len(doc))):
                top_txt = fold(" ".join(w[4] for w in doc[i].get_text("words") if w[1] < 130))
                all_txt = fold(doc[i].get_text())
                if "2.4" in top_txt and "estimation" in top_txt and "total" in all_txt and "tunis" in all_txt:
                    pg_24 = i
            if pg_24 is not None:
                r = extract_table24_pop_total(doc[pg_24], ed)
                all_rows.extend([(g, gn, yr, m, ed, v) for g, gn, yr, m, v in r])
                ed_cov["pop"] = f"2.4 p.{pg_24+1} ({len(r)})"

        # 2. Births & Crude Birth Rate (Table 2.7 / 1.6)
        pg_bir = find_table_page(doc, ["natalite", "gouvernorat"])
        if pg_bir is not None:
            r = extract_paired_table(
                doc[pg_bir],
                "births_thousands",
                "crude_birth_rate",
                (0.5, 40.0),
                (5.0, 35.0),
                r"^nais",
                r"t\.?b\.?n",
            )
            all_rows.extend([(g, gn, yr, m, ed, v) for g, gn, yr, m, v in r])
            ed_cov["births"] = f"p.{pg_bir+1} ({len(r)})"

        # 3. Deaths & Crude Death Rate (Table 2.14 / 1.15 / 1.12)
        pg_dea = find_table_page(doc, ["mortalite", "gouvernorat"])
        if pg_dea is not None:
            r = extract_paired_table(
                doc[pg_dea],
                "deaths_thousands",
                "crude_death_rate",
                (0.1, 25.0),
                (1.5, 18.0),
                r"^deces",
                r"t\.?b\.?m",
            )
            all_rows.extend([(g, gn, yr, m, ed, v) for g, gn, yr, m, v in r])
            ed_cov["deaths"] = f"p.{pg_dea+1} ({len(r)})"

        # 4. Marriages (Table 2.18 / 1.17 / 1.14)
        pg_mar = find_table_page(doc, ["mariages contractes", "gouvernorat"])
        if pg_mar is not None:
            r = extract_single_col_table(doc[pg_mar], "marriages", (200, 20000))
            all_rows.extend([(g, gn, yr, m, ed, v) for g, gn, yr, m, v in r])
            ed_cov["marriages"] = f"p.{pg_mar+1} ({len(r)})"

        coverage.append(ed_cov)

    print("=== PER-EDITION EXTRACTION COVERAGE ===")
    print(pd.DataFrame(coverage).to_string(index=False))

    df = pd.DataFrame(
        all_rows,
        columns=["governorate_code", "governorate_name", "year", "metric", "edition", "value"],
    )
    df = df.drop_duplicates(["governorate_code", "year", "metric", "edition"])
    latest = (
        df.sort_values("edition")
        .groupby(["governorate_code", "governorate_name", "year", "metric"])
        .tail(1)
    )

    for m in [
        "population_thousands",
        "births_thousands",
        "crude_birth_rate",
        "deaths_thousands",
        "crude_death_rate",
        "marriages",
    ]:
        sub = latest[latest["metric"] == m]
        chk = (
            sub.groupby("year")
            .agg(n_gov=("governorate_code", "nunique"), total=("value", "sum"), mean=("value", "mean"))
            .reset_index()
        )
        print(f"\n=== {m} ({len(chk)} years) ===")
        print(chk.to_string(index=False))

    os.makedirs(OUT_DIR, exist_ok=True)
    df.to_csv(os.path.join(OUT_DIR, "ins_gov_editions.csv"), index=False)
    latest.to_csv(os.path.join(OUT_DIR, "ins_gov_latest.csv"), index=False)


if __name__ == "__main__":
    main()
