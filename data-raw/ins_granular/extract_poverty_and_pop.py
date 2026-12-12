"""Extract two high-granularity INS PDF datasets:
1. Delegation-level Poverty Map (INS / World Bank, Sept 2020, Tableau A3, pp. 94-100)
   -> ins_poverty_delegations.csv (264 delegations)
2. Annual Population Estimates by Delegation and Commune (Jan 1, 2024-2026)
   -> ins_population_estimates.csv (governorates, delegations, and communes)
"""
import fitz
import os
import re
import pandas as pd

BASE = os.environ.get(
    "INS_GRANULAR_DIR",
    "/Users/mohameddhiahammami/.gemini/antigravity/brain/ffb58098-7846-4484-9021-162a03dc9707/scratch/ins_granular",
)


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


def extract_poverty_map():
    pdf_path = os.path.join(BASE, "carte_pauvrete_2020.pdf")
    doc = fitz.open(pdf_path)
    rows = []
    for pg in range(94, 101):  # 1-based pages 94..100 (Tableau A3)
        page = doc[pg - 1]
        for y, ws in lines_of(page.get_text("words"), tol=4.0):
            # Look for a 4-digit delegation code (1151..6356)
            code_idx = None
            for i, w in enumerate(ws):
                if re.fullmatch(r"(1[1-7]|2[1-4]|3[1-4]|4[1-3]|5[1-3]|6[1-3])[5-9]\d", w[4]):
                    code_idx = i
                    break
            if code_idx is None:
                continue
            name = " ".join(w[4] for w in ws[:code_idx]).strip()
            code = int(ws[code_idx][4])
            nums = []
            for w in ws[code_idx + 1 :]:
                t = w[4].replace(",", ".").replace(" ", "")
                if re.fullmatch(r"\d+(?:\.\d+)?", t):
                    nums.append(float(t))
            if len(nums) >= 3 and name:
                rows.append(
                    {
                        "delegation_code": code,
                        "delegation_name_pdf": name,
                        "governorate_code": code // 100,
                        "population_2014": int(round(nums[0])),
                        "poverty_rate": nums[1],
                        "poverty_se": nums[2],
                    }
                )
    df = pd.DataFrame(rows).drop_duplicates("delegation_code").sort_values("delegation_code")
    print(f"Poverty Map: {len(df)} delegations, total pop = {df['population_2014'].sum():,}, "
          f"weighted poverty rate = {(df['population_2014'] * df['poverty_rate']).sum() / df['population_2014'].sum():.2f}%")
    df.to_csv(os.path.join(BASE, "ins_poverty_delegations.csv"), index=False)
    return df


def extract_pop_estimates_pdf(pdf_path, year):
    doc = fitz.open(pdf_path)
    rows = []
    for pg in range(6, len(doc) + 1):
        page = doc[pg - 1]
        txt = page.get_text()
        if not any(k in txt for k in ("البلديات", "المعتمديات", "املعتمديات")):
            continue
        # Must be a governorate page with both delegations and communes (contains ولاية / والية)
        m_gov = re.search(r"(?:ولاية|والية)\s+([^\n]+)", txt)
        if not m_gov:
            continue
        gov_ar = m_gov.group(1).strip()
        if "الأقاليم" in gov_ar or "األقاليم" in gov_ar or "والواليات" in gov_ar:
            continue

        # Split page at horizontal midpoint (~297 pt on A4 portrait ~595 pt)
        mid_x = page.rect.width * 0.50
        words = page.get_text("words")
        for y, ws in lines_of(words, tol=4.5):
            if y < 95 or y > 780:
                continue
            left_ws = [w for w in ws if (w[0] + w[2]) / 2 < mid_x]
            right_ws = [w for w in ws if (w[0] + w[2]) / 2 >= mid_x]

            for level, side_ws in [("commune", left_ws), ("delegation", right_ws)]:
                if not side_ws:
                    continue
                # Extract numeric population and Arabic name from this side
                num_tokens = []
                name_tokens = []
                for w in side_ws:
                    t = w[4].replace("\u202f", "").replace("\u00a0", "")
                    # Handle fused digits + Arabic like '186008بنزرت' or '85193بنزرت'
                    m_fused = re.match(r"^(\d+)(.+)$", t)
                    m_fused2 = re.match(r"^([^\d]+)(\d+)$", t)
                    if re.fullmatch(r"\d+", t):
                        num_tokens.append((w[0], t))
                    elif m_fused and len(m_fused.group(1)) >= 3:
                        num_tokens.append((w[0], m_fused.group(1)))
                        name_tokens.append((w[0] + 1, m_fused.group(2)))
                    elif m_fused2 and len(m_fused2.group(2)) >= 3:
                        name_tokens.append((w[0], m_fused2.group(1)))
                        num_tokens.append((w[0] + 1, m_fused2.group(2)))
                    else:
                        name_tokens.append((w[0], t))
                if not num_tokens or not name_tokens:
                    continue
                pop_str = "".join(t for _, t in sorted(num_tokens, key=lambda x: x[0]))
                if not re.fullmatch(r"\d+", pop_str):
                    continue
                pop = int(pop_str)
                if pop < 500 or pop > 2000000:
                    continue
                # In Arabic RTL visual order, words left-to-right need reverse order for logical Arabic?
                # PyMuPDF already outputs each Arabic word in logical Unicode order; join right-to-left by x0 desc
                unit_ar = " ".join(t for _, t in sorted(name_tokens, key=lambda x: -x[0])).strip()
                if any(k in unit_ar for k in ("المجموع", "املجموع", "عدد السكان", "البلديات", "المعتمديات", "املعتمديات")):
                    continue
                rows.append(
                    {
                        "year": year,
                        "level": level,
                        "governorate_name_ar_pdf": gov_ar,
                        "unit_name_ar": unit_ar,
                        "population": pop,
                        "page": pg,
                    }
                )
    return pd.DataFrame(rows)


def main():
    extract_poverty_map()
    pop_dfs = []
    for yr, fn in [(2025, "pop_est_2025.pdf"), (2026, "pop_est_2026.pdf")]:
        p = os.path.join(BASE, fn)
        if os.path.exists(p):
            df_y = extract_pop_estimates_pdf(p, yr)
            if len(df_y) == 0:
                continue
            print(f"\nPop Est {yr}:")
            for lvl in ["delegation", "commune"]:
                sub = df_y[df_y["level"] == lvl]
                print(f"  {lvl:10s}: {len(sub):3d} rows | {sub['governorate_name_ar_pdf'].nunique():2d} govs | total = {sub['population'].sum():,}")
            pop_dfs.append(df_y)
    if pop_dfs:
        pop_all = pd.concat(pop_dfs, ignore_index=True)
        pop_all.to_csv(os.path.join(BASE, "ins_population_estimates.csv"), index=False)


if __name__ == "__main__":
    main()
