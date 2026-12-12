"""Extract and structure ALL chapters from all 18 INS Annuaire Statistique
de la Tunisie PDFs (2001-2021) into tidy chapter-level Parquet files.

Outputs (to INS_PARQUET_DIR, default inst/extdata/ins_annuaires):
  - One Parquet file per chapter (<chapter>.parquet), snappy-compressed
  - A master table catalog (catalog.parquet) summarizing every chapter,
    table_id, edition, title, unit, row/column counts, and year coverage.
"""
import fitz
import glob
import os
import re
import sys
import unicodedata
from collections import defaultdict
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PDF_DIR = os.environ.get("INS_ANNUAIRE_DIR", os.path.join(HERE, "pdf"))
OUT_DIR = os.environ.get(
    "INS_PARQUET_DIR",
    os.path.abspath(os.path.join(HERE, "..", "..", "inst", "extdata", "ins_annuaires")),
)

ARABIC = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]+")
TABLE_ID_RE = re.compile(r"^(\d{1,2}\s*\.\s*\d{1,2}(?:\s*\.\s*\d{1,2})?)\b")
YEAR_4_RE = re.compile(r"^(19[89]\d|20[0-2]\d)$")
ACAD_YR_RE = re.compile(r"^(\d{2})\s*[-/]\s*(\d{2})$")
ACAD_YR4_RE = re.compile(r"^(199\d|20[0-2]\d)\s*[-/]\s*(\d{2,4})$")

# Order matters: agriculture before education_culture (contains 'culture'),
# transport before youth_sport (contains 'sport').
CH_RULES = [
    ("population", ["population"]),
    ("agriculture", ["agriculture"]),
    ("transport", ["transport"]),
    ("education_culture", ["enseignement", "culture"]),
    ("youth_sport", ["jeunesse", "sport"]),
    ("health", ["sante"]),
    ("justice", ["justice"]),
    ("employment_wages", ["emploi", "salaire"]),
    ("energy", ["energie"]),
    ("industry", ["industrie"]),
    ("tourism", ["tourisme"]),
    ("communications", ["communication"]),
    ("domestic_trade", ["commerce interieur"]),
    ("foreign_trade", ["commerce exterieur"]),
    ("money_banking", ["monnaie", "banque"]),
    ("state_budget", ["budget"]),
    ("national_accounts", ["comptes", "nation"]),
    ("climatology", ["climatologie"]),
    ("environment", ["environnement"]),
    ("enterprises", ["entreprise"]),
    ("annex", ["annexe"]),
]


def fold(s):
    s = "".join(
        c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)
    ).lower()
    return re.sub(r"\s+", " ", s).strip()


def clean_fr(s):
    s = ARABIC.sub(" ", s)
    s = re.sub(r"[\u200e\u200f\u202a-\u202e\ufeff\u00a0\u202f]", " ", s)
    s = re.sub(r"[_]{3,}", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def map_chapter(title):
    ft = fold(title)
    if not ft or ft in ("preface", "sommaire"):
        return None
    for slug, kws in CH_RULES:
        if any(k in ft for k in kws):
            return slug
    return None


def build_page_chapter_map(doc, ed):
    """Map 1-based page number -> canonical chapter slug."""
    n_pages = len(doc)
    toc = doc.get_toc()
    if toc:
        in_fr = ed == 2001
        starts = []
        for lvl, title, pg in toc:
            t = title.strip()
            if fold(t) == "sommaire":
                in_fr = True
                continue
            if not in_fr:
                continue
            if lvl == 2:
                slug = map_chapter(t)
                if slug:
                    starts.append((pg, slug))
        starts.sort(key=lambda x: x[0])
        pg_map = {}
        for idx, (spg, slug) in enumerate(starts):
            epg = starts[idx + 1][0] - 1 if idx + 1 < len(starts) else n_pages
            for pg in range(spg, epg + 1):
                pg_map[pg] = slug
        return pg_map

    # Fallback for editions without embedded TOC (2015): scan top running headers
    pg_map = {}
    cur_ch = None
    for i in range(n_pages):
        ws = doc[i].get_text("words")
        top = " ".join(w[4] for w in ws if w[1] < 48)
        slug = map_chapter(top)
        if slug:
            cur_ch = slug
        if cur_ch:
            pg_map[i + 1] = cur_ch
    return pg_map


def lines_of(words, tol=4.2):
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


def parse_year_token(txt):
    t = txt.strip("()* :;.,")
    if YEAR_4_RE.fullmatch(t):
        return int(t), t
    m = ACAD_YR4_RE.fullmatch(t)
    if m:
        return int(m.group(1)), t
    m = ACAD_YR_RE.fullmatch(t)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if abs(a - b) == 1 or (a == 99 and b == 0) or (a == 0 and b == 99):
            # INS RTL headers often print "22-21" meaning 2021-2022 or "21-20" -> 2020-2021
            lo_yr = min(a, b) if not (a == 99 or b == 99) else 99
            yr = 1900 + lo_yr if lo_yr >= 90 else 2000 + lo_yr
            return yr, f"{yr}-{yr+1}"
    return None, None


def norm_num_token(w):
    """Extract numeric token string and corrected x-center from a PyMuPDF word."""
    x0, y0, x1, y1, txt = w[0], w[1], w[2], w[3], w[4]
    t = re.sub(r"[\u200e\u200f\u202a-\u202e\ufeff\s\u00a0\u202f]", "", txt)
    if not t:
        return None, (x0 + x1) / 2
    if ARABIC.search(t):
        # Fused Arabic + number token (e.g. 'تونس60.4' or 'الزيجات63')
        m = re.search(r"(-?[0-9][0-9.,]*)", t)
        if m:
            num = m.group(1)
            return num, x0 + 2.6 * len(num)
        return None, (x0 + x1) / 2
    t2 = t.strip("()*").rstrip("*%")
    if t2 in ("-", "—", "–", "..", "...", "n.d", "nd"):
        return None, (x0 + x1) / 2
    if re.fullmatch(r"-?\.?[0-9][0-9.,]*", t2):
        xc = x0 + 2.6 * len(t2) if t.startswith(")") else (x0 + x1) / 2
        return t2, xc
    return None, (x0 + x1) / 2


def parse_float(tokens):
    if not tokens:
        return None, ""
    raw = " ".join(tokens)
    s = "".join(tokens).replace(",", ".")
    # Reject multiple decimal points (e.g., dates '1.7.2001' or table IDs '2.1.3')
    if s.count(".") > 1:
        return None, raw
    # Reject stray minus signs in middle
    if s.count("-") > 1 or ("-" in s and not s.startswith("-")):
        return None, raw
    try:
        return float(s), raw
    except ValueError:
        return None, raw


def is_total_label(lab):
    fl = fold(lab)
    return bool(
        re.search(
            r"\b(total|totaux|ensemble|moyenne|sous-?total|district|general)\b", fl
        )
    )


def get_vertical_rules(page, y_lo, y_hi):
    """Return sorted x-coordinates of vertical ruling lines spanning the table."""
    xs = []
    try:
        for d in page.get_drawings():
            r = d["rect"]
            w, h = r.x1 - r.x0, r.y1 - r.y0
            if w <= 2.5 and h >= 25 and r.y0 <= y_hi and r.y1 >= y_lo:
                xs.append((r.x0 + r.x1) / 2)
    except Exception:
        pass
    if not xs:
        return []
    xs.sort()
    dedup = [xs[0]]
    for x in xs[1:]:
        if x - dedup[-1] > 4.0:
            dedup.append(x)
    return dedup


def clean_title_fr(ws):
    """Extract clean French title from left/center of page, excluding mirrored Arabic table IDs on the right."""
    fr = clean_fr(" ".join(w[4] for w in ws if w[0] < 385))
    fr = re.sub(r"^\d{1,2}\s*\.\s*\d{1,2}(?:\s*\.\s*\d{1,2})?\s*", "", fr)
    fr = re.sub(r"\s+\d{1,2}\.\d{1,2}(?:\.\d{1,2})?$", "", fr)
    return fr.strip()


def split_table_blocks(lines):
    """Split a page's lines into table blocks starting at numbered table titles."""
    # Filter out running page headers (y < 36) and page footers (y > 785)
    body = [(y, ws) for y, ws in lines if 36 <= y <= 785]
    if not body:
        return []

    starts = []
    for idx, (y, ws) in enumerate(body):
        # Look for table ID token near left margin (x < 95)
        left_ws = [w for w in ws if w[0] < 95]
        if not left_ws:
            continue
        left_txt = clean_fr(" ".join(w[4] for w in left_ws[:3]))
        m = TABLE_ID_RE.match(left_txt)
        if not m:
            continue
        tid = re.sub(r"\s+", "", m.group(1))
        # Must also have alphabetic title words on the same line OR on the immediately following line (2001 layout)
        rest_fr = clean_title_fr([w for w in ws if w[0] >= 45])
        if len(re.findall(r"[A-Za-zÀ-ÿ]{3,}", rest_fr)) >= 2:
            starts.append((idx, tid, rest_fr))
        elif len(ws) <= 3 and idx + 1 < len(body):
            ny, nws = body[idx + 1]
            if ny - y <= 18:
                next_fr = clean_title_fr([w for w in nws if w[0] >= 45])
                if len(re.findall(r"[A-Za-zÀ-ÿ]{3,}", next_fr)) >= 2:
                    starts.append((idx, tid, next_fr))

    if not starts:
        # Continuation page (no new table title on page)
        return [(None, None, body)]

    blocks = []
    for k, (idx, tid, title_line) in enumerate(starts):
        end_idx = starts[k + 1][0] if k + 1 < len(starts) else len(body)
        blk = body[idx:end_idx]
        # Append 2nd title line if wrapped within 22 pt and has no years/numbers
        title = title_line
        if len(blk) >= 2:
            y0 = blk[0][0]
            y1, ws1 = blk[1]
            if y1 - y0 <= 22:
                t1 = clean_title_fr(ws1)
                if (
                    t1
                    and not fold(t1).startswith(("unite", "source", "gouvernorat", "degre"))
                    and not any(parse_year_token(w[4])[0] for w in ws1)
                    and len(re.findall(r"[A-Za-zÀ-ÿ]{3,}", t1)) >= 1
                    and len([w for w in ws1 if norm_num_token(w)[0] is not None]) <= 1
                ):
                    title = (title + " " + t1).strip()
        blocks.append((tid, title.strip(), blk))
    return blocks


def extract_unit_and_ref_year(blk, title):
    unit = ""
    ref_year = None
    # Check title for a 4-digit year (e.g. "AU 1.7.2001" or "en 2021")
    m = re.search(r"\b(199\d|20[0-2]\d)\b", title or "")
    if m:
        ref_year = int(m.group(1))
    for y, ws in blk[:8]:
        fr = clean_fr(" ".join(w[4] for w in ws if w[0] < 390))
        ff = fold(fr)
        if ff.startswith("unite") or "1000 tonnes" in ff or "million de dinars" in ff or "degre centigrade" in ff or "le millier" in ff:
            u = re.sub(r"^unit[ée]\s*[:.]?\s*", "", fr, flags=re.I).strip()
            if u and not unit:
                unit = u[:120]
        if ref_year is None and ("annee" in ff or "au 1" in ff):
            m2 = re.search(r"\b(199\d|20[0-2]\d)\b", fr)
            if m2:
                ref_year = int(m2.group(1))
    return unit, ref_year


def find_year_columns(blk):
    """Detect time-series year header row (and optional paired sub-headers)."""
    for idx, (y, ws) in enumerate(blk[:12]):
        yrs = []
        for w in ws:
            if w[0] < 95 or w[0] > 575:
                continue
            yr, lbl = parse_year_token(w[4])
            if yr is not None:
                yrs.append((yr, lbl, (w[0] + w[2]) / 2))
        if len(yrs) >= 2:
            # Verify years are distinct (not repeated footnote numbers)
            yrs.sort(key=lambda t: t[2])
            if len({t[0] for t in yrs}) >= 2:
                # Check for paired sub-header line within 50 pt below
                sub_anchors = detect_paired_subheaders(blk[idx + 1 : idx + 6], y, yrs)
                if sub_anchors:
                    return sub_anchors[0], sub_anchors[1]
                anchors = [(xc, lbl, yr) for yr, lbl, xc in yrs]
                return anchors, y
    return None, None


def detect_paired_subheaders(next_lines, hy, yrs):
    """Detect 2-sub-column-per-year headers (e.g. T.B.N | Naissances, Valeur | Quantité)."""
    if len(yrs) < 2:
        return None
    yr_spacing = (yrs[-1][2] - yrs[0][2]) / max(1, len(yrs) - 1)
    if yr_spacing < 42:
        return None  # Too narrow for 2 sub-columns per year

    for y, ws in next_lines:
        if y <= hy + 2 or y > hy + 55:
            continue
        # Collect non-Arabic, non-numeric header tokens in the year x-span
        lo_x = yrs[0][2] - yr_spacing * 0.55
        hi_x = yrs[-1][2] + yr_spacing * 0.55
        toks = []
        for w in ws:
            xc = (w[0] + w[2]) / 2
            if not (lo_x <= xc <= hi_x):
                continue
            ft = clean_fr(w[4])
            if not ft or norm_num_token(w)[0] is not None:
                continue
            if len(ft) >= 1 and re.search(r"[A-Za-zÀ-ÿ%]", ft):
                toks.append((xc, ft))
        # Need ~2x as many sub-header tokens as years
        if len(toks) >= len(yrs) * 2 - 1 and len(toks) <= len(yrs) * 3:
            # Group tokens close together (< 14 pt) into single sub-header labels
            toks.sort(key=lambda t: t[0])
            merged = [[toks[0][0], toks[0][1]]]
            for xc, ft in toks[1:]:
                if xc - merged[-1][0] < 16:
                    merged[-1][1] += " " + ft
                    merged[-1][0] = (merged[-1][0] + xc) / 2
                else:
                    merged.append([xc, ft])
            if len(merged) == len(yrs) * 2:
                anchors = []
                for k, (yr, lbl, yx) in enumerate(yrs):
                    for sub_x, sub_lbl in merged[2 * k : 2 * k + 2]:
                        anchors.append((sub_x, f"{lbl} | {sub_lbl}", yr))
                return anchors, y
    return None


def detect_cross_sectional_columns(page, blk, ref_year):
    """Detect named columns for cross-sectional tables using vertical lines or numeric x-clusters."""
    if len(blk) < 4:
        return None, None
    y_lo, y_hi = blk[0][0], blk[-1][0]

    # Identify first data row: line with >= 2 numeric tokens to the right of x=105
    first_data_idx = None
    data_xs = []
    for idx, (y, ws) in enumerate(blk):
        if idx == 0:
            continue
        fr_left = clean_fr(" ".join(w[4] for w in ws if w[0] < 140))
        if fold(fr_left).startswith(("source", "unite", "note")):
            continue
        nums = [norm_num_token(w) for w in ws if w[0] >= 105]
        nums = [(n, xc) for n, xc in nums if n is not None]
        if len(nums) >= 2:
            if first_data_idx is None:
                first_data_idx = idx
            for _, xc in nums:
                data_xs.append(xc)

    if first_data_idx is None or len(data_xs) < 6:
        return None, None

    # Use vertical PDF rules inside the table body if available (>= 3 rules)
    vrules = [x for x in get_vertical_rules(page, blk[1][0], y_hi) if 95 <= x <= 555]
    col_bounds = []
    if len(vrules) >= 3:
        for a, b in zip(vrules[:-1], vrules[1:]):
            if b - a >= 18:
                # Keep only intervals that contain numeric data
                cnt = sum(1 for x in data_xs if a <= x <= b)
                if cnt >= 2:
                    col_bounds.append((a, b))

    # Fallback: cluster numeric x-centers into columns
    if len(col_bounds) < 2:
        data_xs.sort()
        clusters = [[data_xs[0]]]
        for x in data_xs[1:]:
            if x - clusters[-1][-1] <= 18.0:
                clusters[-1].append(x)
            else:
                clusters.append([x])
        # Filter tiny noise clusters
        med_c = sorted(len(c) for c in clusters)[len(clusters) // 2]
        good = [c for c in clusters if len(c) >= max(2, int(med_c * 0.25))]
        if len(good) < 2:
            return None, None
        centers = [sum(c) / len(c) for c in good]
        col_bounds = []
        for k, cx in enumerate(centers):
            lo = (centers[k - 1] + cx) / 2 if k > 0 else cx - 22
            hi = (cx + centers[k + 1]) / 2 if k + 1 < len(centers) else cx + 22
            col_bounds.append((lo, hi))

    # Build column headers from French words in header band (between title and first data row)
    hdr_lines = blk[1:first_data_idx]
    anchors = []
    for k, (lo, hi) in enumerate(col_bounds):
        cx = (lo + hi) / 2
        h_words = []
        for _, ws in hdr_lines:
            for w in ws:
                wxc = (w[0] + w[2]) / 2
                if lo - 4 <= wxc <= hi + 4:
                    ft = clean_fr(w[4])
                    if ft and not fold(ft).startswith(("unite", "annee", "gouvernorat")):
                        h_words.append(ft)
        hdr_txt = " ".join(h_words).strip()
        if not hdr_txt:
            hdr_txt = f"col_{k+1}"
        anchors.append((cx, hdr_txt[:80], ref_year))

    hy = blk[first_data_idx - 1][0] if first_data_idx > 0 else blk[0][0]
    return anchors, hy


def merge_bucket_tokens(tok_items):
    """Merge space-separated thousands tokens (x0, x1, num_str) only when
    horizontally adjacent (gap <= 7.5 pt) and validly grouped."""
    if not tok_items:
        return None, ""
    tok_items = sorted(tok_items, key=lambda t: t[0])
    # Group into contiguous number clusters by horizontal gap
    groups = [[tok_items[0]]]
    for item in tok_items[1:]:
        prev = groups[-1][-1]
        gap = item[0] - prev[1]
        # Valid thousands continuation: gap <= 7.5 pt and next part starts with 3 digits (or decimal)
        if gap <= 7.5 and (re.match(r"^\d{3}(\.\d+)?$", item[2]) or item[2].startswith(".")):
            groups[-1].append(item)
        else:
            groups.append([item])
    # Pick the longest / rightmost group if multiple stray tokens fell in one bucket
    best = max(groups, key=lambda g: (len(g), g[-1][1]))
    return parse_float([t[2] for t in best])


def extract_block_rows(page, blk, chapter, ed, pg, tid, title):
    unit, ref_year = extract_unit_and_ref_year(blk, title)
    anchors, hy = find_year_columns(blk)
    if not anchors:
        anchors, hy = detect_cross_sectional_columns(page, blk, ref_year)
    if not anchors or len(anchors) < 2:
        return []

    anchors.sort(key=lambda a: a[0])
    # Compute per-column half-widths from adjacent anchor spacing
    bounds = []
    for k, (cx, col_hdr, yr) in enumerate(anchors):
        left_gap = (cx - anchors[k - 1][0]) * 0.50 if k > 0 else min(42.0, (anchors[1][0] - cx) * 0.62)
        right_gap = (anchors[k + 1][0] - cx) * 0.50 if k + 1 < len(anchors) else min(38.0, (cx - anchors[k - 1][0]) * 0.52)
        bounds.append((cx - left_gap, cx + right_gap, cx, col_hdr, yr))

    lab_x = max(75.0, bounds[0][0] - 2.0)
    lo_x, hi_x = bounds[0][0], bounds[-1][1]

    out = []
    pending_label = ""
    for y, ws in blk:
        if y <= hy + 2:
            continue
        full_fr = clean_fr(" ".join(w[4] for w in ws if w[0] < 450))
        ff = fold(full_fr)
        if ff.startswith(("source", "note", "(*)", "(1)", "(2)", "n.b", "t.b.n1=", "t.b.m1=")):
            break

        # Assign numeric tokens to column buckets (pulling leading thousands prefix near col 0 out of label)
        buckets = {k: [] for k in range(len(bounds))}
        used_as_num = set()
        n_nums = 0
        for wi, w in enumerate(ws):
            num, xc = norm_num_token(w)
            if num is not None and (lo_x - 16.0) <= xc <= hi_x:
                best_k = min(range(len(bounds)), key=lambda k: abs(bounds[k][2] - xc))
                lo_k = bounds[best_k][0] - (16.0 if best_k == 0 else 0.0)
                if lo_k <= xc <= bounds[best_k][1]:
                    buckets[best_k].append((w[0], w[2], num))
                    used_as_num.add(wi)
                    n_nums += 1

        # Row label = French words to the left of first data column (excluding numeric prefixes assigned to col 0)
        lab_parts = [clean_fr(w[4]) for wi, w in enumerate(ws) if w[0] < lab_x and wi not in used_as_num]
        lab = " ".join(p for p in lab_parts if p).strip()
        # Collapse spaced-out "T o t a l" -> "Total"
        lab = re.sub(r"\bT\s+o\s+t\s+a\s+l\b", "Total", lab, flags=re.I)

        if n_nums == 0:
            if lab and len(lab) <= 90 and not ff.startswith("unite"):
                pending_label = lab
            continue

        if not lab and pending_label:
            lab = pending_label
            pending_label = ""
        elif lab:
            pending_label = ""
        else:
            continue

        # Skip stray header repetitions or single-char / pure-number garbage labels (keep age brackets like 0-4, 80+)
        if fold(lab) in ("gouvernorat", "annee", "station", "activite", "rubriques", "libelle"):
            continue
        if len(lab) < 2 or (not re.search(r"[A-Za-zÀ-ÿ]", lab) and not re.search(r"[-+]", lab)):
            continue

        tot_flag = is_total_label(lab)
        for k, toks in buckets.items():
            if not toks:
                continue
            val, raw = merge_bucket_tokens(toks)
            if val is None:
                continue
            _, _, _, col_hdr, yr = bounds[k]
            out.append(
                (
                    chapter,
                    ed,
                    pg,
                    tid or "",
                    title or "",
                    unit,
                    lab[:160],
                    col_hdr,
                    yr,
                    val,
                    raw,
                    tot_flag,
                )
            )
    return out


def process_edition(pdf_path):
    ed = int(re.search(r"(\d{4})", os.path.basename(pdf_path)).group(1))
    doc = fitz.open(pdf_path)
    pg_map = build_page_chapter_map(doc, ed)

    rows = []
    last_tid, last_title = None, None
    for pg in range(1, len(doc) + 1):
        ch = pg_map.get(pg)
        if not ch:
            continue
        page = doc[pg - 1]
        words = page.get_text("words")
        if len(words) < 12:
            continue
        lines = lines_of(words)
        blocks = split_table_blocks(lines)
        for tid, title, blk in blocks:
            if tid is not None:
                last_tid, last_title = tid, title
            else:
                tid, title = last_tid, last_title
            if not tid:
                continue
            r = extract_block_rows(page, blk, ch, ed, pg, tid, title)
            rows.extend(r)
    doc.close()
    return ed, rows


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    eds_filter = set(int(x) for x in sys.argv[1:]) if len(sys.argv) > 1 else None
    pdfs = sorted(glob.glob(os.path.join(PDF_DIR, "annuaire-*.pdf")))

    by_chapter = defaultdict(list)
    ed_stats = []
    for p in pdfs:
        ed = int(re.search(r"(\d{4})", os.path.basename(p)).group(1))
        if eds_filter and ed not in eds_filter:
            continue
        ed, rows = process_edition(p)
        n_tabs = len({(r[0], r[3]) for r in rows})
        n_chs = len({r[0] for r in rows})
        ed_stats.append((ed, n_chs, n_tabs, len(rows)))
        print(f"Edition {ed}: {n_chs:2d} chapters, {n_tabs:3d} tables, {len(rows):6d} data cells", flush=True)
        for r in rows:
            by_chapter[r[0]].append(r)

    cols = [
        "chapter",
        "edition",
        "page",
        "table_id",
        "table_title_fr",
        "unit",
        "row_label",
        "col_header",
        "year",
        "value",
        "value_raw",
        "is_total",
    ]

    catalog_rows = []
    total_cells = 0
    print("\n=== CHAPTER SUMMARY ===")
    for ch in sorted(by_chapter.keys()):
        df = pd.DataFrame(by_chapter[ch], columns=cols)
        df["edition"] = df["edition"].astype("int32")
        df["page"] = df["page"].astype("int32")
        df["year"] = pd.array(df["year"], dtype="Int32")
        df["value"] = df["value"].astype("float64")
        df["is_total"] = df["is_total"].astype("bool")

        out_path = os.path.join(OUT_DIR, f"{ch}.parquet")
        df.to_parquet(out_path, index=False, compression="snappy")
        sz_kb = os.path.getsize(out_path) / 1024
        n_eds = df["edition"].nunique()
        n_tabs = df.groupby(["edition", "table_id"]).ngroups
        total_cells += len(df)
        print(f"  {ch:20s}: {len(df):7d} cells | {n_eds:2d} eds | {n_tabs:4d} ed-tables | {sz_kb:6.1f} KB")

        # Build catalog entries per (chapter, edition, table_id)
        grp = (
            df.groupby(["chapter", "edition", "table_id"], as_index=False)
            .agg(
                page=("page", "min"),
                table_title_fr=("table_title_fr", "first"),
                unit=("unit", "first"),
                n_rows=("row_label", "nunique"),
                n_cols=("col_header", "nunique"),
                n_cells=("value", "count"),
                year_min=("year", "min"),
                year_max=("year", "max"),
            )
        )
        catalog_rows.append(grp)

    if catalog_rows:
        cat = pd.concat(catalog_rows, ignore_index=True)
        cat_path = os.path.join(OUT_DIR, "catalog.parquet")
        cat.to_parquet(cat_path, index=False, compression="snappy")
        print(f"\nTOTAL: {total_cells:,} data cells across {len(by_chapter)} chapters -> {OUT_DIR}")


if __name__ == "__main__":
    main()
