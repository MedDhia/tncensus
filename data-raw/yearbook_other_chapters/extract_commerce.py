#!/usr/bin/env python3
"""Commerce chapter (chapter XII *Commerce et navigation*) of the Statistique générale de la Tunisie.

Done so far: editions sgt1922 to sgt1927, every section-format table of the chapter (the principal-products
tables are built only for the editions in PT_DONE). Printings shown to be misprints are passed over in the
selection through PASS_OVER (see select_legible).
Later edition groups (sgt1925-27, sgt1928-30, sgt1935-39) extend this script: add the edition to EDITIONS_DONE,
write transcribed/commerce_<edition>.txt with the same section names and row codes, and add new tables to TABLES.

  python3 extract_commerce.py check   parse the transcriptions, run every check, print failures
  python3 extract_commerce.py build   ... and write csv/commerce_*.csv, their .md notes,
                                      csv/commerce_survey.md is hand-written (not overwritten),
                                      csv/commerce_validation.json

Source of truth: transcribed/commerce_<edition>.txt (format in yb_tables.py). Yearly series printed for
overlapping ten-year windows: SPEC_ADDENDUM rule 4 (each year from the latest edition printing it, every other
printing compared cell by cell). Printed totals are used for checks only.
"""
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path as _Path

sys.path.insert(0, str(_Path(__file__).resolve().parent))  # shared helper yb_tables.py
from yb_tables import (COMMON, fmt_val, check_col_totals, check_row, is_total, EDITIONS, ORDER, OUT, TR, Checks, coverage_lines, parse, select_latest, ssum, where,
                       write_csv, write_notes, write_validation)

CHAPTER = "Commerce et navigation"
SCRIPT = "extract_commerce.py"
PREFIX = "commerce"
EDITIONS_DONE = ["sgt1913", "sgt1914", "sgt1915", "sgt1916", "sgt1917",
                 "sgt1918", "sgt1919", "sgt1920", "sgt1921", "sgt1922", "sgt1923", "sgt1924", "sgt1925", "sgt1926", "sgt1927",
                 "sgt1928", "sgt1929", "sgt1930", "sgt1931", "sgt1932", "sgt1933", "sgt1934", "sgt1935", "sgt1936",
                 "sgt1937", "sgt1938", "sgt1939"]

# chapter title view .. last view before the next chapter (Colonisation), confirmed on the images
CHAPTER_VIEWS = {"sgt1913": (121, 146), "sgt1914": (166, 199), "sgt1915": (111, 171), "sgt1916": (103, 176), "sgt1917": (104, 181),
                 "sgt1918": (111, 173), "sgt1919": (124, 194), "sgt1920": (132, 211), "sgt1921": (139, 216),
                 "sgt1922": (281, 436), "sgt1923": (771, 926), "sgt1924": (1275, 1430), "sgt1925": (343, 498),
                 "sgt1926": (853, 1008), "sgt1927": (315, 470), "sgt1928": (843, 998), "sgt1929": (321, 476),
                 "sgt1930": (857, 1012), "sgt1931": (258, 360), "sgt1932": (162, 237), "sgt1933": (97, 149),
                 "sgt1934": (95, 147), "sgt1935": (185, 290), "sgt1936": (146, 171), "sgt1937": (61, 74),
                 "sgt1938": (62, 75), "sgt1939": (123, 150)}

FLOW = {"import": "Importation", "export": "Exportation"}
PRODUCT_CLASS = {"animal": "Matières animales", "vegetal": "Matières végétales", "mineral": "Matières minérales",
                 "manufactures": "Fabrications"}

CHK = Checks()
T = "commerce_trade_by_class"

# Cells checked on the crops and found misprinted; the printed value is kept and flagged.
# (edition, section, row, column) -> note
MISPRINTS = {
    **{(ed, "by_class", row, "1915"): note
       for ed in EDITIONS_DONE
       for row, note in [
           ("manufactures.import", "printed 45.087.612; the a) import total and the c) categories give 45.087.412"),
       ]},
    ("sgt1928", "by_class", "animal.import", "1928"): "printed 89.922.000 (-31.000); both c) categories and d) origin groups give 89.953.000",
    ("sgt1928", "by_class", "vegetal.import", "1928"): "printed 351.821.000 (+31.000); both c) categories and d) origin groups give 351.790.000",
    ("sgt1929", "by_class", "animal.import", "1928"): "printed 89.922.000 (-31.000); c) and d) give 89.953.000",
    ("sgt1929", "by_class", "vegetal.import", "1928"): "printed 351.821.000 (+31.000); c) and d) give 351.790.000",
    ("sgt1930", "by_class", "animal.import", "1928"): "printed 89.922.000 (-31.000); c) and d) give 89.953.000",
    ("sgt1930", "by_class", "vegetal.import", "1928"): "printed 351.821.000 (+31.000); c) and d) give 351.790.000",
    **{(ed, "by_class", "mineral.export", "1930"): "printed 221.015.000 (-7.000.000); c) and d) give 228.015.000"
       for ed in ("sgt1930", "sgt1931", "sgt1932", "sgt1933", "sgt1934", "sgt1935")},
    **{(ed, "by_class", "mineral.export", "1932"): "printed 107.125.000 (-2.000); c) and d) give 107.127.000"
       for ed in ("sgt1932", "sgt1933", "sgt1934", "sgt1935")},
}


def rows_of(sec):
    return {r["label"]: r["cells"] for r in sec["rows"] if "cells" in r}


def check_general(sec):
    R = rows_of(sec)
    for c in sec["cols"]:
        CHK.eq(T, f"{where(sec)} {c}: Total = import + export", ssum([R["import"][c].value, R["export"][c].value]),
               R["Total"][c].value)


def check_by_class(sec, general):
    R = rows_of(sec)
    for c in sec["cols"]:
        for k in PRODUCT_CLASS:
            CHK.eq(T, f"{where(sec)} {c}: {k} Total = import + export",
                   ssum([R[f"{k}.import"][c].value, R[f"{k}.export"][c].value]), R[f"Total@{k}"][c].value)
        g = general.get((sec["ed"], c))
        if g:
            for f in FLOW:
                CHK.eq(T, f"{where(sec)} {c}: sum of classes, {f} = a) Mouvement global {f}",
                       ssum(R[f"{k}.{f}"][c].value for k in PRODUCT_CLASS), g[f])


def records(sec):
    out = []
    for lab, cells in rows_of(sec).items():
        if lab.startswith("Total"):
            continue
        k, f = lab.split(".")
        for c in sec["cols"]:
            cell = cells[c]
            flag = cell.flag
            if (sec["ed"], sec["table"], lab, c) in MISPRINTS and not flag:
                flag = "total_mismatch"
            out.append({"census": sec["ed"], "table_id": "general_b", "gallica_ark": sec["ark"],
                        "source_page": sec["page"], "gallica_view": sec["view"], "year": int(c),
                        "product_class": k, "product_class_fr": PRODUCT_CLASS[k], "flow": f, "flow_fr": FLOW[f],
                        "measure": "value", "measure_fr": "valeur", "unit": "francs",
                        "value": cell.value, "flag": flag})
    return out


DIMS = ["product_class", "product_class_fr", "flow", "flow_fr", "measure", "measure_fr", "unit"]
DOC = {
    "census": "edition the value is taken from: the latest edition printing that year (rule 4)",
    "table_id": "`general_b` (Renseignements généraux, b) Résumé ... par classe de produits)",
    "gallica_ark": "Gallica volume ark (views are numbered within a volume)",
    "source_page": "printed page number",
    "gallica_view": "Gallica view (fNNNN)",
    "year": "calendar year of the trade",
    "product_class": "`animal`, `vegetal`, `mineral`, `manufactures` (the four classes of the customs nomenclature)",
    "product_class_fr": "as printed",
    "flow": "`import` or `export`",
    "flow_fr": "as printed",
    "measure": "`value`",
    "measure_fr": "valeur",
    "unit": "`francs`",
    "value": "value in francs as printed",
    "flag": "empty, or `total_mismatch` (see notes)",
}
RULE4 = ("Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten years; each year is stored once, from "
         "the latest edition printing it (1913 from sgt1922, 1914 from sgt1923, 1915 from sgt1924, 1916 from "
         "sgt1925, 1917 from sgt1926, 1918-1927 from sgt1927); every other printing of the same cell is compared "
         "and the differences listed below.")
PARAS = [
    "The printed a) table *Mouvement global des importations et des exportations* (importation, exportation, "
    "total) is not stored: its import and export lines equal the sums of the four classes and are used as a check "
    "(the b) table's class totals, import + export, likewise). Total trade by year = sum of the stored rows.",
    "Footnote (1), printed under the table in every edition (translated): until 1919, to make comparisons with "
    "earlier years easier, the price increases resulting from the war were not taken into account in determining "
    "values. Since 1920 these increases are included, the value of imports and exports being set by a permanent "
    "commission on the basis of valuation rates equivalent to those of Algeria.",
    "1915: the class totals of `vegetal` (91.463.545) and `manufactures` (53.968.433) do not agree with their "
    "import and export lines (37.546.533 + 53.877.012 = 91.423.545; 45.087.612 + 8.921.021 = 54.008.633), and "
    "the four import lines sum to 200 francs more than the a) Mouvement global import (107.246.504). The c) "
    "category table settles it: its vegetal categories sum to 37.546.533 (the printed vegetal import is right, so "
    "the vegetal Total is misprinted, 40.000 too high) and its manufactured categories sum to 45.087.412, which "
    "with the other three classes gives exactly 107.246.504. The manufactures import cell (45.087.612) is "
    "therefore misprinted by 200 francs (flagged `total_mismatch`), and the manufactures Total is a second "
    "misprint (40.000 too low; totals are not stored). The three editions printing 1915 (sgt1922-1924) print the "
    "same figures; re-read on zoomed crops of f1276 (sgt1924) and on f282, f772.",
]


# ----------------------------------------------------------------- c) par catégorie de produits

T_CAT = "commerce_trade_by_category"
# row code -> (product class, category as printed)
CATEGORY = {
    "live_animals": ("animal", "Animaux vivants"),
    "animal_products": ("animal", "Produits et dépouilles d'animaux"),
    "fisheries": ("animal", "Pêches"),
    "animal_medicinal": ("animal", "Substances animales propres à la médecine et à la parfumerie"),
    "hard_materials": ("animal", "Matières dures à tailler"),
    "farinaceous_foods": ("vegetal", "Farineux alimentaires"),
    "fruits_seeds": ("vegetal", "Fruits et graines"),
    "colonial_goods": ("vegetal", "Denrées coloniales de consommation"),
    "oils_saps": ("vegetal", "Huiles et sucs végétaux"),
    "medicinal_plants": ("vegetal", "Espèces médicinales"),
    "wood": ("vegetal", "Bois"),
    "fibres": ("vegetal", "Filaments, tiges et fruits à ouvrer"),
    "dyes_tannins": ("vegetal", "Teintures et tanins"),
    "vegetal_misc": ("vegetal", "Produits et déchets divers"),
    "beverages": ("vegetal", "Boissons"),
    "stones_fuels": ("mineral", "Marbres, pierres, terres et combustibles minéraux"),
    "metals": ("mineral", "Métaux"),
    "chemicals": ("manufactures", "Produits chimiques"),
    "prepared_dyes": ("manufactures", "Teintures préparées"),
    "colours": ("manufactures", "Couleurs"),
    "compositions": ("manufactures", "Compositions diverses"),
    "pottery_glass": ("manufactures", "Poteries, verres et cristaux"),
    "yarns": ("manufactures", "Fils"),
    "fabrics": ("manufactures", "Tissus"),
    "paper": ("manufactures", "Papier et ses applications"),
    "leather_goods": ("manufactures", "Peaux et pelleteries ouvrées"),
    "metal_goods": ("manufactures", "Ouvrages en métaux"),
    "arms": ("manufactures", "Armes, poudres et munitions"),
    "furniture": ("manufactures", "Meubles et ouvrages en bois"),
    "musical_instruments": ("manufactures", "Instruments de musique"),
    "basketry": ("manufactures", "Ouvrages de sparterie et de vannerie"),
    "misc_goods": ("manufactures", "Ouvrages en matières diverses"),
}
# Misprints identified by a failing check (class total of table b) or TOTAUX) together with the printed
# five-year averages; printed value kept, flagged total_mismatch. (category.flow, year) -> editions
CAT_MISPRINTS = {
    ("beverages.import", "1918"): ("sgt1922", "sgt1923", "sgt1925", "sgt1926", "sgt1927"),
    ("vegetal_misc.export", "1919"): ("sgt1922", "sgt1923", "sgt1924", "sgt1926", "sgt1927", "sgt1928"),
    ("pottery_glass.export", "1916"): ("sgt1922", "sgt1923", "sgt1924", "sgt1925"),
    ("yarns.export", "1918"): ("sgt1922", "sgt1923", "sgt1925", "sgt1926", "sgt1927"),
    ("metals.import", "1929"): ("sgt1929", "sgt1930", "sgt1933", "sgt1934", "sgt1935"),
}


def check_by_category(secs, by_class):
    """secs: the by_category sections of one edition (two spreads, each split over two views)."""
    cells = defaultdict(dict)
    where_of = {}
    for s in secs:
        if "year" in s and s["cols"] and "." in s["cols"][0]:
            y = s["year"]
            where_of[y] = where(s)
            for lab, cs in rows_of(s).items():
                prefix = "Total" if lab == "Totaux" else lab
                for f in FLOW:
                    cells[y][f"{prefix}.{f}"] = cs[f].value
                CHK.eq(T_CAT, f"{where(s)} {lab}: import.F + E_via + E_dir = import",
                       ssum([cs["import.F"].value, cs["import.E_via"].value, cs["import.E_dir"].value]),
                       cs["import"].value)
                CHK.eq(T_CAT, f"{where(s)} {lab}: export.F + E = export",
                       ssum([cs["export.F"].value, cs["export.E"].value]), cs["export"].value)
            for c in s["cols"]:
                if c not in FLOW:
                    CHK.eq(T_CAT, f"{where(s)} {c}: sum of categories = Totaux",
                           ssum(cs[c].value for lab, cs in rows_of(s).items() if lab != "Totaux"),
                           rows_of(s)["Totaux"][c].value)
            continue
        for lab, cs in rows_of(s).items():
            for c in s["cols"]:
                cells[c][lab] = cs[c].value
                where_of[c] = where(s)
    for c in sorted(cells):
        R = cells[c]
        for f in FLOW:
            CHK.eq(T_CAT, f"{where_of[c]} {c}: sum of categories, {f} = TOTAUX {f}",
                   ssum(R[f"{k}.{f}"] for k in CATEGORY), R[f"Total.{f}"])
            for cl in PRODUCT_CLASS:
                printed = by_class.get((secs[0]["ed"], c, f"{cl}.{f}"))
                CHK.eq(T_CAT, f"{where_of[c]} {c}: categories of class {cl}, {f} = b) class line",
                       ssum(R[f"{k}.{f}"] for k, (kc, _) in CATEGORY.items() if kc == cl), printed)


def records_cat(sec):
    out = []
    if "year" in sec and sec["cols"] and "." in sec["cols"][0]:
        c = sec["year"]
        for lab, cells in rows_of(sec).items():
            if lab == "Totaux":
                continue
            for f in FLOW:
                cell = cells[f]
                flag = cell.flag
                if sec["ed"] in CAT_MISPRINTS.get((f"{lab}.{f}", c), ()) and not flag:
                    flag = "total_mismatch"
                out.append({"census": sec["ed"], "table_id": "general_c", "gallica_ark": sec["ark"],
                            "source_page": sec["page"], "gallica_view": sec["view"], "year": int(c),
                            "product_class": CATEGORY[lab][0], "product_class_fr": PRODUCT_CLASS[CATEGORY[lab][0]],
                            "product_category": lab, "product_category_fr": CATEGORY[lab][1],
                            "flow": f, "flow_fr": FLOW[f], "measure": "value", "measure_fr": "valeur",
                            "unit": "francs", "value": cell.value, "flag": flag})
        return out
    for lab, cells in rows_of(sec).items():
        if lab.startswith("Total"):
            continue
        k, f = lab.split(".")
        for c in sec["cols"]:
            cell = cells[c]
            flag = cell.flag
            if sec["ed"] in CAT_MISPRINTS.get((lab, c), ()) and not flag:
                flag = "total_mismatch"
            out.append({"census": sec["ed"], "table_id": "general_c", "gallica_ark": sec["ark"],
                        "source_page": sec["page"], "gallica_view": sec["view"], "year": int(c),
                        "product_class": CATEGORY[k][0], "product_class_fr": PRODUCT_CLASS[CATEGORY[k][0]],
                        "product_category": k, "product_category_fr": CATEGORY[k][1],
                        "flow": f, "flow_fr": FLOW[f], "measure": "value", "measure_fr": "valeur",
                        "unit": "francs", "value": cell.value, "flag": flag})
    return out


def select_legible(recs, key, table=None):
    """Rule 4 with two refinements: an illegible printing (gutter) gives way to the latest legible one, and a
    printing listed in PASS_OVER for `table` (shown to be a misprint) gives way to the latest other printing; the
    passed-over printing is still compared with the stored one (and listed among the differences)."""
    passed = [r for r in recs if table and (r["census"], table, tuple(r[k] for k in key)) in PASS_OVER]
    pid = {id(r) for r in passed}
    by = defaultdict(list)
    for r in recs:
        if id(r) not in pid:
            by[tuple(r[k] for k in key)].append(r)
    keep, n_ill = [], 0
    for rs in by.values():
        ok = [r for r in rs if r["value"] is not None]
        n_ill += len(rs) - len(ok)
        keep += ok if ok else rs
    kept, compared, diffs = select_latest(keep, key)
    stored = {tuple(r[k] for k in key): r for r in kept}
    for r in sorted(passed, key=lambda r: ORDER.index(r["census"])):
        k = tuple(r[x] for x in key)
        s = stored[k]          # KeyError: a passed-over printing must have another printing to fall back on
        compared += 1
        if r["value"] != s["value"]:
            diffs.append((k, r["census"], r["value"], s["census"], s["value"]))
    return kept, compared, diffs, n_ill


# Printings passed over in the selection (exception to rule 4): the latest printing of a cell is shown to be a
# misprint, because it fails a check that an earlier printing passes, or because it is a lone outlier against
# several identical earlier printings; the cell is then stored from the latest other printing (see the notes of
# each table). (edition, table, selection key as in the DIFF lists) -> evidence
PASS_OVER = {
    # principal products, sgt1924 a): misprints shown by its own c) boxes and averages (re-read on the scans)
    ("sgt1924", "commerce_product_trade", (1916, "animal_spoils", "peaux_brutes", "import", "quantity")):
        "printed 38; the c) TOTAL of every edition and sgt1922 a) give 384",
    ("sgt1923", "commerce_product_trade", (1916, "animal_spoils", "peaux_brutes", "import", "quantity")):
        "printed 38 as in sgt1924; the c) TOTAL (384) and sgt1922 a) give 384",
    ("sgt1924", "commerce_product_trade", (1918, "fruits_seeds", "dattes_communes", "export", "quantity")):
        "Dattes communes and Graine de lin exchanged (10.452 / 10.485); the c) TOTALs, the printed averages and "
        "sgt1922-1923 give the other way round",
    ("sgt1924", "commerce_product_trade", (1918, "fruits_seeds", "graine_de_lin", "export", "quantity")):
        "exchanged with Dattes communes, see that line",
    ("sgt1927", "commerce_trade_by_origin_group", (1918, "manufactures", "france_algeria", "import")):
        "printed 84.804.002 (re-read on the crop), 48.804.002 in sgt1922-1926; the classes then exceed the "
        "Récapitulation (75.609.140) by 35.000.000 and the b) class line by 35.729.998",
    **{(ed, "commerce_trade_by_origin_group", (1920, "manufactures", "france_algeria", "import")):
       "printed 241.507.431 by sgt1923-1929; sgt1922 prints 241.075.431, which closes the Récapitulation and the "
       "b) class line" for ed in ("sgt1923", "sgt1924", "sgt1925", "sgt1926", "sgt1927", "sgt1928", "sgt1929")},
    **{(ed, "commerce_trade_by_origin_group", (1920, "manufactures", "foreign_colonies", "export")):
       "printed 4.794.383 (missing leading 1); sgt1922-1927 print 14.794.383, which closes the Récapitulation and b) class line"
       for ed in ("sgt1928", "sgt1929")},
    **{(ed, "commerce_trade_by_origin_group", (1925, "animal", "foreign_colonies", "export")):
       "printed 46.240.384 (+4.000); sgt1925-1929 and sgt1931 print 46.236.384, which closes Récapitulation and b) class line"
       for ed in ("sgt1930", "sgt1932")},
    ("sgt1931", "commerce_trade_by_origin_group", (1928, "vegetal", "france_algeria", "import")):
        "printed 219.574 00 (missing trailing 0); sgt1928/1930/1932 print 219.574.000, which closes Récapitulation",
    **{(ed, "commerce_trade_by_origin_group", (1928, "mineral", "foreign_colonies", "import")):
       "printed 102.359.00 (missing trailing 0); sgt1928 prints 102.359.000, which closes Récapitulation and b) class line"
       for ed in ("sgt1929", "sgt1930", "sgt1931", "sgt1932")},
    **{(ed, "commerce_trade_by_origin_group", (1928, "mineral", "foreign_colonies", "export")):
       "printed 151.186.00 (missing trailing 0); sgt1928 prints 151.186.000, which closes Récapitulation and b) class line"
       for ed in ("sgt1929", "sgt1930", "sgt1931", "sgt1932")},
    **{(ed, "commerce_trade_by_origin_group", (1929, "manufactures", "foreign_colonies", "import")):
       "printed 239.213.600 (+600); sgt1931 prints 239.213.000, which closes Récapitulation and b) class line"
       for ed in ("sgt1929", "sgt1930", "sgt1932")},
    **{(ed, "commerce_trade_by_country", (1928, "other", "export")):
       "printed 28.725 00 (missing trailing 0); sgt1928 prints 28.725.000, which closes 1928 export TOTAUX exactly"
       for ed in ("sgt1929", "sgt1930", "sgt1931", "sgt1932")},
    ("sgt1927", "commerce_customs_duties", (1926, "compositions")):
        "printed 874.101,69 (last sort broken, 0 or 9), sgt1926 874.101,60; the sgt1926 1926 column adds exactly "
        "to the TOTAL 22.440.308,64, the sgt1927 one exceeds it by 0,09",
    ("sgt1927", "commerce_export_duties", (1924, "basketry")):
        "printed 24.613,02, 24.616,02 in sgt1924-1926; the lone outlier widens the 1924 gap to the TOTAL from "
        "200,74 to 203,74",
    ("sgt1927", "commerce_cereals_stocks", ("cereals_stocks", "1924", "wheat", "production")):
        "third digit broken, read 2.740; sgt1925 and sgt1926 print 2.710, and sgt1925 2.710 + 135 = 2.845 closes "
        "the identity with the printed remaining",
    **{(ed, "commerce_cereals_stocks", ("cereals_stocks", "1924", "wheat", "campaign")):
       "printed +531 (digits of +135 transposed); sgt1925 +135 closes production + campaign = remaining (2.710 + "
       "135 = 2.845) and agrees with the a) 1924-1925 balances of wheat, flour and semolina in grain equivalent"
       for ed in ("sgt1926", "sgt1927", "sgt1931", "sgt1932")},
    ("sgt1927", "commerce_country_products",
     (1920, "algeria", "import", "laines_en_masses_peignees_ou_cardees_et_laines_teintes", "value")):
        "tens digit a broken sort, read 1.791.951; sgt1922-1925 print 1.791.931 (sgt1926 illegible)",
    ("sgt1926", "commerce_country_products", (1924, "belgium", "export", "peaux_brutes_et_preparees", "value")):
        "printed garbled '.98861' (sgt1927 illegible); sgt1924 and sgt1925 print 16.988, which closes the 1924 "
        "column exactly, while '98.861' leaves it 81.873 above TOTAUX",
}


CAT_DIMS = ["product_class", "product_class_fr", "product_category", "product_category_fr", "flow", "flow_fr",
            "measure", "measure_fr", "unit"]
CAT_DOC = dict(DOC, table_id="`general_c` (Renseignements généraux, c) Résumé ... par catégorie de produits)",
               census="edition the value is taken from: the latest edition printing that year legibly (rule 4; "
                      "see notes on the gutter)",
               product_category="code of the category of the customs nomenclature (32 categories)",
               product_category_fr="category as printed",
               flag="empty, or `total_mismatch` (see notes)")


def build_category(secs, by_class, write):
    recs, used = [], []
    for ed in EDITIONS_DONE:
        es = [s for s in secs if s["table"] == "by_category" and s["ed"] == ed]
        if not es:
            continue
        check_by_category(es, by_class)
        for s in es:
            recs += records_cat(s)
            used.append(s)
    key = ["year", "product_category", "flow"]
    kept, compared, diffs, n_ill = select_legible(recs, key, T_CAT)
    kept.sort(key=lambda r: (r["year"], list(CATEGORY).index(r["product_category"]), r["flow"]))
    fails = CHK.fail[T_CAT]
    flagged = [f"{r['census']} {r['year']} {r['product_category']} {r['flow']}" for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_CAT], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE,
               value_type="francs", illegible_printings_not_compared=n_ill)
    if write:
        cols = COMMON + CAT_DIMS + ["value", "flag"]
        write_csv(T_CAT, cols, kept)
        paras = [
            "The table prints, for each of the 32 categories of the customs nomenclature (5 animal, 10 vegetal, "
            "2 mineral, 15 manufactured), the import and export values of the last ten years, followed on the odd "
            "view by three five-year averages (*Moyenne des années*). The averages and the TOTAUX lines are not "
            "stored; they were used as checks. The sum of the categories of each class is checked against the "
            "class line of table b) (`commerce_trade_by_class`) of the same edition. The same footnote on "
            "valuation (war price rises taken into account from 1920 only) applies.",
            "Gutter. Each spread prints the first four years on the even view and the rest on the odd view; the "
            "fourth year sits against the binding. sgt1923: the 1917 column (f774, f776) loses part of its last "
            "digit but every value is readable; the 1918 column (f775, f777) loses the leading digit(s) on 25 "
            "category lines and both TOTAUX, transcribed `?` (a value is transcribed only where its first digit is "
            "wholly visible). sgt1924: the 1918 column (f1278, f1280) loses its last three digits on every "
            "line (all `?` except `arms` export, printed », i.e. nil), and the 1919 column of f1279 loses the leading digit on 11 lines (`?`). "
            "sgt1925: the 1919 column (f346, f348) loses its last digit on most lines (`?` unless the whole "
            "number is visible). sgt1926 (1920 column at the gutter edge) and sgt1927 (1921 column, digits "
            "compressed) are legible throughout. A year is stored from the latest edition printing it legibly: "
            "1913-1917 from sgt1922-1926 in turn (each legible in the edition concerned), 1918-1927 from sgt1927. "
            f"Illegible printings are not compared ({n_ill} printed cells).",
            "sgt1924 f1280: the two lines of *Produits chimiques* are labelled Exportation / Importation (inverted "
            "relative to every other category and to the other editions); the figures are in the usual order "
            "(import first, identical to sgt1922-1923 for the years in common, and the class checks pass), so they "
            "are stored as import / export. sgt1925-1927 label them in the usual order.",
            "Misprints identified (printed values kept, flagged `total_mismatch` in every printing that carries "
            "them): (i) `beverages` import 1918, "
            "printed 2.604.952 in sgt1922, sgt1923 and sgt1925-1927: the vegetal class line (52.569.271) and TOTAUX "
            "(207.442.588) are 1.000.000 lower than the categories, and the printed 1918-1922 average (3.419.698) "
            "implies 1.604.952. (ii) `vegetal_misc` export 1919, printed 2.780.995 in sgt1922-1924, sgt1926 and "
            "sgt1927 (sgt1925: gutter, `?`): the "
            "class line and TOTAUX are 9.000 higher and the 1918-1922 average (3.746.430) implies 2.789.995. "
            "(iii) `pottery_glass` export 1916, printed 140.527 in sgt1922-1925: the manufactures line and "
            "TOTAUX are 36.000 lower, and the 1913-1917 average (148.564) implies 104.527. (iv) `yarns` export "
            "1918, printed 36.258 (sgt1922, sgt1923, sgt1925-1927): the manufactures line and TOTAUX are 6.000 "
            "lower and the 1918-1922 average (368.325) implies 30.258. sgt1925-1927 reprint the four cells and "
            "fail the same checks by the same amounts (f346-349, f856-859 and f318-321 re-read); (i), (ii) and "
            "(iv) are stored from sgt1927, (iii) from sgt1925, all with the flag. No later printing corrects "
            "any of them.",
            "The sgt1923 and sgt1924 lines of this table were re-typed in full from the page images (f774-777, "
            "f1278-1281), independently of the sgt1922 transcription; every legible cell agrees with the earlier "
            "transcription, the only changes being legibility judgments in the gutter columns (sgt1923 1918: eight "
            "cells whose leading digit is only partly visible now `?`; sgt1924 1918 `arms` export now read as nil).",
        ]
        expl = [
            "Explanation of the other failed checks (each cell re-read on a native-resolution crop): "
            "1913 export (sgt1922): the categories sum to 300 francs less than TOTAUX and the manufactures line "
            "(178.663.605 and 12.717.715, both agreeing with tables a) and b)); the averages do not single out a "
            "cell, nothing flagged. "
            "1915 manufactures import (all editions): the categories give 45.087.412 against the b) line 45.087.612; "
            "TOTAUX (107.246.504) agrees with the categories, so the 200-franc error is in table b) (see "
            "`commerce_trade_by_class`, where this cell is already flagged). "
            "1923 animal import (sgt1923-1927): categories 2.000 below the b) class line and TOTAUX; the "
            "sgt1923 1919-1923 average of `live_animals` import (11.877.863) implies 16.934.116 for the printed "
            "16.932.116, but the sgt1924 1920-1924 average (12.637.641) agrees with the printed cell, so nothing is "
            "flagged; sgt1925-1927 reprint the same cells. "
            "1924 (sgt1924-1927, identical in the four printings): the categories sum to 927.943.822 (import) and "
            "582.343.545 (export) against TOTAUX "
            "927.943.882 and 582.353.545 (differences 60 and 10.000); the averages locate no cell. The b) class "
            "lines for 1924 disagree much more (manufactures import 606.302.506 against 604.302.406 here, export "
            "44.739.278 against 44.630.178, animal export 54.347.560 against 54.347.670): TOTAUX of this table "
            "agree with table a), so the 1924 errors are mostly in table b). sgt1925, sgt1926 and sgt1927 reprint "
            "the 1924 category cells, TOTAUX and b) class lines unchanged, so the reprints do not settle these "
            "errors; nothing is flagged. "
            "1925 vegetal export (sgt1925-1927, the same cells in the three printings): the categories sum to "
            "2.000 less than the vegetal class line (412.120.313) and TOTAUX (846.225.831, which agrees with "
            "table a)); the sgt1927 1923-1927 averages agree with the printed category cells, so no cell is "
            "located. 1926 animal export (sgt1926, sgt1927): the categories exceed the animal class line "
            "(103.237.343) and TOTAUX by 50; the sgt1927 averages agree with the cells, not located. Every cell "
            "of these columns was re-read on native-resolution crops (f347, f349, f857, f859, f319, f321) and "
            "stands as printed. The sgt1925-1927 printings of 1916-1924 agree cell for cell with the earlier "
            "editions (no overlap difference).",
            "Printed averages also disagree, without any failing total, for `fibres` import 1913-1917 (sgt1922: "
            "222.643 printed, cells give 262.644) and `colonial_goods` export 1918-1922 (1.019.121 printed, cells "
            "give 1.018.521): averages are not stored and were not used to change any cell.",
        ]
        write_notes(T_CAT, CHAPTER, SCRIPT, kept, cols, CAT_DOC,
                    "Renseignements généraux : résumé des importations et des exportations par catégorie de produits "
                    "(valeur en francs)",
                    "General information: imports and exports by category of products (value in francs)",
                    paras + expl + ["Survey of the whole chapter: `commerce_survey.md`."],
                    CHK.n[T_CAT], fails, compared, diffs, coverage_lines(used),
                    RULE4.replace("from the latest edition printing it", "from the latest edition printing it "
                                  "legibly"),
                    "Unit: francs (current values). value_type: francs.")
    return res


# ----------------------------------------------------------------- d) par pays de provenance et de destination

T_ORG = "commerce_trade_by_origin_group"
ORIGIN = {"F": ("france_algeria", "de France et d'Algérie"),
          "E": ("foreign_colonies", "de l'Étranger et des Colonies françaises")}
# Misprints located by the Récapitulation line and the b) class lines; printed value kept, flagged.
# (row, column) -> (editions, note)
ORG_MISPRINTS = {
    ("manufactures.import", "1915.E"): ("sgt1922", "sgt1923", "sgt1924"),
    ("animal.import", "1918.F"): ("sgt1922", "sgt1923", "sgt1924", "sgt1925", "sgt1926", "sgt1927"),
    ("manufactures.import", "1918.E"): ("sgt1922", "sgt1923", "sgt1924", "sgt1925", "sgt1926", "sgt1927"),
    ("manufactures.import", "1918.F"): ("sgt1927",),
    ("manufactures.import", "1920.F"): ("sgt1923", "sgt1924", "sgt1925", "sgt1926", "sgt1927", "sgt1928", "sgt1929"),
    ("manufactures.export", "1920.E"): ("sgt1928", "sgt1929"),
    ("manufactures.import", "1923.F"): ("sgt1923", "sgt1924", "sgt1925", "sgt1926", "sgt1927", "sgt1928", "sgt1929", "sgt1930", "sgt1931", "sgt1932"),
    ("manufactures.import", "1923.E"): ("sgt1923", "sgt1924", "sgt1925", "sgt1926", "sgt1927", "sgt1928", "sgt1929", "sgt1930", "sgt1931", "sgt1932"),
    ("animal.export", "1925.E"): ("sgt1930", "sgt1932"),
    ("vegetal.import", "1928.F"): ("sgt1931",),
    ("mineral.import", "1928.E"): ("sgt1929", "sgt1930", "sgt1931", "sgt1932"),
    ("mineral.export", "1928.E"): ("sgt1929", "sgt1930", "sgt1931", "sgt1932"),
    ("manufactures.import", "1929.E"): ("sgt1929", "sgt1930", "sgt1932"),
    ("manufactures.export", "1930.F"): ("sgt1930", "sgt1931", "sgt1932"),
    ("vegetal.import", "1931.E"): ("sgt1931", "sgt1932", "sgt1933", "sgt1934"),
    ("vegetal.import", "1932.E"): ("sgt1932", "sgt1933", "sgt1934"),
    ("manufactures.import", "1932.E"): ("sgt1932", "sgt1933", "sgt1934"),
    ("manufactures.export", "1932.E"): ("sgt1932", "sgt1933", "sgt1934"),
}


def check_origin(sec, by_class):
    R = rows_of(sec)
    for c in sec["cols"]:
        for f in FLOW:
            CHK.eq(T_ORG, f"{where(sec)} {c}: classes, {f} = Récapitulation",
                   ssum(R[f"{k}.{f}"][c].value for k in PRODUCT_CLASS), R[f"Recap.{f}"][c].value)
        CHK.eq(T_ORG, f"{where(sec)} {c}: Récapitulation import + export = Total",
               ssum([R["Recap.import"][c].value, R["Recap.export"][c].value]), R["Total"][c].value)
    for y in sorted({c.split(".")[0] for c in sec["cols"]}):
        for k in PRODUCT_CLASS:
            for f in FLOW:
                CHK.eq(T_ORG, f"{where(sec)} {y}: {k} {f}, France-Algérie + Étranger = b) class line",
                       ssum([R[f"{k}.{f}"][f"{y}.F"].value, R[f"{k}.{f}"][f"{y}.E"].value]),
                       by_class.get((sec["ed"], y, f"{k}.{f}")))


def records_org(sec):
    out = []
    for lab, cells in rows_of(sec).items():
        if lab.startswith(("Recap", "Total")):
            continue
        k, f = lab.split(".")
        for c in sec["cols"]:
            y, g = c.split(".")
            cell = cells[c]
            flag = cell.flag
            if sec["ed"] in ORG_MISPRINTS.get((lab, c), ()) and not flag:
                flag = "total_mismatch"
            out.append({"census": sec["ed"], "table_id": "general_d", "gallica_ark": sec["ark"],
                        "source_page": sec["page"], "gallica_view": sec["view"], "year": int(y),
                        "product_class": k, "product_class_fr": PRODUCT_CLASS[k],
                        "origin_group": ORIGIN[g][0], "origin_group_fr": ORIGIN[g][1],
                        "flow": f, "flow_fr": FLOW[f], "measure": "value", "measure_fr": "valeur",
                        "unit": "francs", "value": cell.value, "flag": flag})
    return out


ORG_DIMS = ["product_class", "product_class_fr", "origin_group", "origin_group_fr", "flow", "flow_fr",
            "measure", "measure_fr", "unit"]
ORG_DOC = dict(DOC, table_id="`general_d` (Renseignements généraux, d) Classement des produits par pays de "
                             "provenance et de destination)",
               census=CAT_DOC["census"],
               origin_group="`france_algeria` (France and Algeria) or `foreign_colonies` (foreign countries and "
                            "French colonies): country group of provenance (imports) or destination (exports)",
               origin_group_fr="column heading as printed",
               flag="empty, `illegible` (gutter, NA) or `total_mismatch` (see notes)")


def build_origin(secs, by_class, write):
    recs, used = [], []
    for s in secs:
        if s["table"] == "by_origin_group":
            check_origin(s, by_class)
            recs += records_org(s)
            used.append(s)
    key = ["year", "product_class", "origin_group", "flow"]
    kept, compared, diffs, n_ill = select_legible(recs, key, T_ORG)
    kept.sort(key=lambda r: (r["year"], list(PRODUCT_CLASS).index(r["product_class"]), r["origin_group"],
                             r["flow"]))
    fails = CHK.fail[T_ORG]
    flagged = [f"{r['census']} {r['year']} {r['product_class']} {r['origin_group']} {r['flow']}"
               for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_ORG], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE,
               value_type="francs", illegible_printings_not_compared=n_ill)
    if write:
        cols = COMMON + ORG_DIMS + ["value", "flag"]
        write_csv(T_ORG, cols, kept)
        paras = [
            "For each of the four classes of products, the table splits imports and exports between two groups "
            "of countries: France and Algeria, and foreign countries with the French colonies. A Récapitulation "
            "(sum of the classes) and a TOTAL (imports + exports) close each column; they are not stored and "
            "were used as checks, together with the b) class lines (`commerce_trade_by_class`: France-Algérie + "
            "Étranger = class line of the same edition).",
            "Gutter: the first five years are on the even view, the last five on the odd view. sgt1922 f289: the "
            "1918 France-Algérie column loses leading digits on `mineral` export and TOTAL (`?`); sgt1923 f779: "
            "the 1919 France-Algérie column is cut on every line (all `?`); these are stored from the latest "
            f"legible printing ({n_ill} illegible printed cells, not compared). sgt1925 (1920 Étranger and 1921 "
            "France-Algérie columns at the gutter edge), sgt1926 and sgt1927 (1922 Étranger column compressed "
            "against the gutter) are legible throughout.",
            "Misprints (printed values kept, flagged `total_mismatch` in each printing carrying them): (i) 1915 "
            "`manufactures` import, Étranger "
            "19.776.907 (sgt1922-1924, the editions printing 1915): the classes exceed the Récapitulation by 200 "
            "and the c) categories give "
            "45.087.412 for the class, so this cell (not France-Algérie) carries the 200-franc error already seen "
            "in the b) class line. (ii) 1918 `animal` import, France-Algérie 5.027.593 (all six editions): the "
            "Récapitulation is 1.000.000 higher than the classes and the b) line (8.036.067) implies about "
            "6.030.000. (iii) 1918 `manufactures` import, Étranger 63.477.415 (all six editions): the b) line "
            "(112.551.419) less France-Algérie gives 63.747.417 and the Récapitulation 63.747.415 (transposed "
            "digits). (iv) 1920 `manufactures` import, France-Algérie: sgt1922 prints 241.075.431, which agrees "
            "with the Récapitulation and the b) line; sgt1923-1927 print 241.507.431 (a reprint error, "
            "432.000 too high, which fails both checks in each of the five reprints). The five reprints are "
            "passed over (`PASS_OVER`) and the cell is stored from sgt1922 (241.075.431, unflagged; before "
            "sgt1925-1927 were added it was stored from sgt1924 with the flag). (v) 1923 `manufactures` import (sgt1923-1927): "
            "France-Algérie 452.548.838, 6.000.000 below the Récapitulation and the b) line (implying "
            "458.548.838), and Étranger 95.088.696, 90 above what the Récapitulation and the b) line imply. "
            "(vi) 1918 `manufactures` import, France-Algérie: sgt1927 prints 84.804.002 (f322, re-read on the "
            "crop: clearly 84) where sgt1922-1926 print 48.804.002; with it the classes exceed the "
            "Récapitulation (75.609.140, printed in every edition) by 35.000.000 and the b) class line by "
            "35.729.998, where the earlier printings fail only by the residuals of (ii)-(iii). The sgt1927 "
            "printing (flagged) is passed over and the cell is stored from sgt1926 (48.804.002).",
            "Explanation of the other failed checks (every cell re-read on a native-resolution crop): 1918 "
            "(all six editions) a residual of 3.000 on `animal` import and of 2 between `mineral` and `manufactures` "
            "import against the b) lines, part of misprints (ii)-(iii), whose exact correct figures the totals do "
            "not fix. 1918 Étranger TOTAL: sgt1922 prints 171.239.679 (= Récapitulation import + export), "
            "sgt1923-1927 171.239.697 (reprint transposition; totals not stored). 1924 (sgt1924-1927, the same "
            "cells in the four printings): the "
            "Récapitulation (676.369.187 + 251.574.695 import, 294.041.360 + 288.312.185 export) agrees exactly "
            "with table a) and the c) TOTAUX, but the class cells exceed it by 10 (France-Algérie import), "
            "199.910 (Étranger import) and fall 4 short (Étranger export); the France-Algérie TOTAL 970.408.547 "
            "is 2.000 below its Récapitulation. The 1924 b) class lines are themselves inconsistent with table "
            "a) (see `commerce_trade_by_class`); against them the class cells also differ on `animal` and "
            "`vegetal` import (100.000 each) and `vegetal` export (4). The c) categories of the same edition agree "
            "with these cells on "
            "`animal` export (54.347.670) and come close on `manufactures` (import 604.302.406 against 604.302.386, "
            "export 44.630.178 against 44.640.178), so the faulty cells cannot be identified; nothing is flagged. "
            "sgt1925, sgt1926 and sgt1927 reprint the 1924 column unchanged (f351, f861, f323 re-read), so the "
            "reprints do not settle it. Apart from (vi), sgt1925-1927 fail no check that the earlier editions "
            "pass, and 1925-1927 are exact in every check.",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_notes(T_ORG, CHAPTER, SCRIPT, kept, cols, ORG_DOC,
                    "Renseignements généraux : classement des produits par pays de provenance et de destination "
                    "(valeur en francs)",
                    "General information: products by country group of provenance and destination (value in "
                    "francs)",
                    paras, CHK.n[T_ORG], fails, compared, diffs, coverage_lines(used),
                    RULE4.replace("from the latest edition printing it", "from the latest edition printing it "
                                  "legibly"),
                    "Unit: francs (current values). value_type: francs.")
    return res


# ----------------------------------------------------------------- e) relations commerciales par pays

T_CTY = "commerce_trade_by_country"
# row code -> (English name, name as printed)
COUNTRY = {
    "france": ("France", "France"), "algeria": ("Algeria", "Algérie"), "england": ("England", "Angleterre"),
    "italy": ("Italy", "Italie"), "tripoli": ("Tripoli (Libya)", "Tripoli"), "spain": ("Spain", "Espagne"),
    "malta": ("Malta", "Malte"), "usa": ("United States", "Etats-Unis (Amérique)"), "egypt": ("Egypt", "Egypte"),
    "morocco": ("Morocco", "Maroc"), "greece": ("Greece", "Grèce"), "portugal": ("Portugal", "Portugal"),
    "switzerland": ("Switzerland", "Suisse"), "brazil": ("Brazil", "Brésil"), "china": ("China", "Chine"),
    "india": ("India: British settlements", "Indes : Comptoirs Anglais"), "netherlands": ("Netherlands", "Hollande"),
    "british_colonies": ("British colonies", "Colonies Anglaises"), "french_colonies": ("French colonies", "Colonies Françaises"),
    "bulgaria": ("Bulgaria", "Bulgarie"), "sweden": ("Sweden", "Suède"), "norway": ("Norway", "Norvège"),
    "austria": ("Austria", "Autriche"), "germany": ("Germany", "Allemagne"), "russia": ("Russia", "Russie"),
    "turkey": ("Turkey", "Turquie"), "denmark": ("Denmark", "Danemark"), "belgium": ("Belgium", "Belgique"),
    "japan": ("Japan", "Japon"), "romania": ("Romania", "Roumanie"),
    "argentina": ("Argentina", "République Argentine"), "gibraltar": ("Gibraltar", "Gibraltar"),
    "dutch_indies": ("Dutch Indies", "Indes, Comptoirs hollandais"), "zanzibar": ("Zanzibar", "Zanzibar"),
    "canada": ("Canada", "Canada"), "albania": ("Albania", "Albanie"), "chile": ("Chile", "Chili"),
    "australia": ("Australia", "Australie"), "persia": ("Persia", "Perse"),
    "paraguay": ("Paraguay", "Paraguay"), "salonika": ("Salonika", "Salonique"), "serbia": ("Serbia", "Serbie"),
    "ships_provisions": ("Ships' provisions", "Provisions de bord des navires"),
    "other": ("Other countries", "Autres pays"),
}
COUNTRY_ALIAS = {"austria_hungary": "austria", "ships_stores": "ships_provisions"}


def build_country(secs, write):
    recs, used = [], []
    avg_fail = []
    ed_codes = defaultdict(set)
    latest_ed_of_year = {}
    for ed in EDITIONS_DONE:
        es = [s for s in secs if s["table"] == "by_country" and s["ed"] == ed]
        if not es:
            continue
        cells, wh = defaultdict(dict), {}
        for s in es:
            used.append(s)
            if "year" in s and s["cols"] == ["import", "export", "total"]:
                c = s["year"]
                wh[c] = where(s)
                latest_ed_of_year[int(c)] = ed
                for lab, cs in rows_of(s).items():
                    CHK.eq(T_CTY, f"{where(s)} {lab}: import + export = total",
                           ssum([cs["import"].value, cs["export"].value]), cs["total"].value)
                    if lab == "Totaux":
                        for f in FLOW:
                            cells[c][f"Total.{f}"] = cs[f].value
                        continue
                    k = COUNTRY_ALIAS.get(lab, lab)
                    ed_codes[(ed, c)].add(k)
                    for f in FLOW:
                        cells[c][f"{k}.{f}"] = cs[f].value
                        cell = cs[f]
                        recs.append({"census": ed, "table_id": "general_e", "gallica_ark": s["ark"],
                                     "source_page": s["page"], "gallica_view": s["view"], "year": int(c),
                                     "country": COUNTRY[k][0], "country_fr": COUNTRY[k][1], "country_code": k,
                                     "flow": f, "flow_fr": FLOW[f], "measure": "value", "measure_fr": "valeur",
                                     "unit": "francs", "value": cell.value,
                                     "flag": cell.flag or ("total_mismatch" if (ed, f"{k}.{f}", c) in CTY_MISPRINTS else "")})
                continue
            for lab, cs in rows_of(s).items():
                for c in s["cols"]:
                    wh[c] = where(s)
                    if c.startswith("A") or lab.startswith("Total"):
                        cells[c][lab] = cs[c].value
                        continue
                    k, f = lab.split(".")
                    k = COUNTRY_ALIAS.get(k, k)
                    cells[c][f"{k}.{f}"] = cs[c].value
                    latest_ed_of_year[int(c)] = ed
                    ed_codes[(ed, c)].add(k)
                    cell = cs[c]
                    recs.append({"census": ed, "table_id": "general_e", "gallica_ark": s["ark"],
                                 "source_page": s["page"], "gallica_view": s["view"], "year": int(c),
                                 "country": COUNTRY[k][0], "country_fr": COUNTRY[k][1], "country_code": k,
                                 "flow": f, "flow_fr": FLOW[f], "measure": "value", "measure_fr": "valeur",
                                 "unit": "francs", "value": cell.value,
                                 "flag": cell.flag or ("total_mismatch" if (ed, lab, c) in CTY_MISPRINTS else "")})
        years = [c for c in cells if not c.startswith("A")]
        for c in sorted(years):
            for f in FLOW:
                CHK.eq(T_CTY, f"{wh[c]} {c}: sum of countries, {f} = TOTAUX {f}",
                       ssum(cells[c][f"{k}.{f}"] for k in COUNTRY if f"{k}.{f}" in cells[c]), cells[c][f"Total.{f}"])
        for c in sorted(c for c in cells if c.startswith("A")):
            y0, y1 = map(int, c[1:].split("-"))
            for lab in cells[c]:
                vals = [cells[str(y)].get(lab) for y in range(y0, y1 + 1)]
                tot = ssum(vals)
                n0 = len(CHK.fail[T_CTY])
                CHK.eq(T_CTY, f"{wh[c]} average {y0}-{y1} {lab}: printed average x {y1 - y0 + 1} = sum of years",
                       tot, None if cells[c][lab] is None else cells[c][lab] * (y1 - y0 + 1),
                       tol=Decimal(y1 - y0 + 1))
                if len(CHK.fail[T_CTY]) > n0:
                    avg_fail.append((ed, y0, y1, lab))
    key = ["year", "country_code", "flow"]
    kept, compared, diffs, n_ill = select_legible(recs, key, T_CTY)
    kept = [r for r in kept if r["country_code"] in ed_codes[(latest_ed_of_year[r["year"]], str(r["year"]))]]
    order = list(COUNTRY)
    kept.sort(key=lambda r: (r["year"], order.index(r["country_code"]), r["flow"]))
    # an average failure is 'corroborated' when every year of its window was printed identically by every
    # edition that printed it legibly (two or three independent printings, each read on its own image)
    printed = defaultdict(set)
    for r in recs:
        if r["value"] is not None:
            printed[(r["year"], r["country_code"], r["flow"])].add(r["value"])
    fails = CHK.fail[T_CTY]
    flagged = [f"{r['census']} {r['year']} {r['country_code']} {r['flow']}" for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_CTY], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE,
               value_type="francs", illegible_printings_not_compared=n_ill)
    if write:
        cols = COMMON + CTY_DIMS + ["value", "flag"]
        write_csv(T_CTY, cols, kept)
        write_notes(T_CTY, CHAPTER, SCRIPT, kept, cols, CTY_DOC,
                    "Renseignements généraux : résumé des relations commerciales avec les différents pays "
                    "(valeur en francs)",
                    "General information: trade with the different countries (value in francs)",
                    CTY_PARAS + ["Survey of the whole chapter: `commerce_survey.md`."],
                    CHK.n[T_CTY], fails, compared, diffs, coverage_lines(used),
                    RULE4.replace("from the latest edition printing it", "from the latest edition printing it "
                                  "legibly"),
                    "Unit: francs (current values; see the valuation footnote in `commerce_trade_by_class`). "
                    "value_type: francs.")
    return res


CTY_DIMS = ["country", "country_fr", "country_code", "flow", "flow_fr", "measure", "measure_fr", "unit"]
CTY_DOC = dict(DOC, table_id="`general_e` (Renseignements généraux, e) Résumé des relations commerciales avec les "
                             "différents pays)",
               census=CAT_DOC["census"],
               country="country of provenance (imports) or destination (exports), English",
               country_fr="country as printed",
               country_code="short code of the country line (`other` = Autres pays)",
               flag="empty or `total_mismatch` (see notes)")
# Misprints located by two independent printed averages and the TOTAUX gap; printed value kept, flagged.
CTY_MISPRINTS = ({(ed, k, "1924") for ed in ("sgt1924", "sgt1925", "sgt1926", "sgt1927", "sgt1928", "sgt1929", "sgt1930", "sgt1931", "sgt1932")
                  for k in ("tripoli.export", "egypt.import")} |
                 {(ed, "belgium.import", "1928") for ed in ("sgt1928", "sgt1929", "sgt1930")} |
                 {(ed, "other.export", "1928") for ed in ("sgt1929", "sgt1930", "sgt1931", "sgt1932")} |
                 {("sgt1931", "other.import", "1929")} |
                 {(ed, "algeria.export", "1936") for ed in ("sgt1936", "sgt1937", "sgt1938")} |
                 {(ed, "netherlands.import", "1937") for ed in ("sgt1937", "sgt1938", "sgt1939")} |
                 {(ed, "french_colonies.import", "1937") for ed in ("sgt1937", "sgt1938")})
CTY_PARAS = [
    "The table prints, for 28 named countries and *Autres pays*, the value of imports from and exports to each "
    "country for the last ten years, then (odd view) three printed averages (*Moyenne des années*: two five-year "
    "and one ten-year) and a TOTAUX line per flow. Averages and TOTAUX are not stored; they were used as checks "
    "(sum of countries = TOTAUX; printed average x number of years = sum of the cells, tolerance one franc per "
    "year for rounding). The TOTAUX agree with the TOTAUX of table c) (`commerce_trade_by_category`) wherever both are "
    "legible, except 1925 export, printed 846.225.631 here by sgt1925-1927 (the countries add to it) and "
    "846.225.831 in tables a), b) and c). "
    "Printed » is stored as 0. Country names are those printed; *Tripoli* is Ottoman, then Italian Tripolitania; "
    "*Indes : Comptoirs Anglais* = British India.",
    "Gutter. The fourth year of each even view lies against the binding. sgt1922: the 1916 column loses its "
    "last digit on most lines (`?`; f290 legible on 10 lines, f292 only on lines printed »), and on f293 the "
    "1917 export TOTAUX loses a middle digit. sgt1923: the 1917 column of f782 loses the last digit on 6 lines "
    "(`?`), and the 1918 column (f781, f783) loses leading digits on the larger values (`?`, a value kept only "
    "when its first digit is wholly visible). sgt1924 is legible throughout; so are sgt1925 (the 1919 column at "
    "the gutter edge, last digits partly cut but read and checked by the printed 1916-1920 averages), sgt1926 and "
    "sgt1927 (the 1921 column of f324 and f326 against the gutter, half-hidden last digits read from their visible "
    "part and consistent with the printed 1918-1922 averages). A year is stored from the latest "
    "edition printing it legibly; illegible printings are not compared. sgt1922 f293 `other` export 1921: the "
    "last digit is damaged type (3 or 5), transcribed `?`; sgt1923 and sgt1924 print 6.910.483.",
    "Every overlapping cell agrees between the six editions (each printing typed from its own image). The TOTAUX "
    "failures are therefore in the printed table itself and recur in every edition printing the year: "
    "1918 import (sum of countries 430 below TOTAUX), 1919 export (600.002 below), 1920 import (667.684 below), "
    "1921 import (300 below), 1922 import (687.602 below) and export (618.940 above), 1923 import (2.999.990 "
    "above) and export (498 above). Every cell of those columns was re-read on native-resolution crops; the "
    "printed averages locate no single cell consistently (for 1923 the sgt1923 1919-1923 averages of `usa`, "
    "`egypt` and `turkey` import would explain the 3 million, but the sgt1924 1920-1924 averages agree with the "
    "printed 1923 cells), so nothing is flagged. sgt1922 1917 export: the TOTAUX is in the gutter (`?`); sgt1923 "
    "and sgt1924 print 125.672.079 and the check passes there.",
    "1924 (sgt1924, reprinted unchanged by sgt1925-1927): the countries exceed TOTAUX import by 906 and fall "
    "23.736 short of TOTAUX export. "
    "Both printed averages containing 1924 (1920-1924 and 1915-1924) imply 10.121.094 for `tripoli` export "
    "(printed 10.101.094, re-read on a zoomed crop) and 401 less than the printed 1.364.829 for `egypt` import; "
    "both corrections go in the direction of the TOTAUX gap, so these two cells are flagged `total_mismatch` "
    "(printed value kept) in the four printings, the stored rows coming from sgt1927. The residuals (3.736 "
    "export, 505 import) are not located. The later averages containing 1924 (sgt1925 1921-1925 and 1916-1925, "
    "sgt1927 1923-1927 and 1918-1927) agree with the printed cells, and the sgt1926 averages of `tripoli` imply "
    "sums 30.000 (export) and 6.000 (import) higher over 1922-1926, so the correction rests on the sgt1924 "
    "averages and the TOTAUX gap only. "
    "1927 export (sgt1927 only): the countries add to 1.024.232.122, 2.441.360 below TOTAUX (1.026.673.482, "
    "which agrees with table a)); every 1927 cell was re-read on f325 and f327 and cross-checked against the "
    "Gallica OCR, and the printed 1923-1927 and 1918-1927 averages locate no cell; not resolved, nothing flagged. "
    "The other TOTAUX failures of sgt1925-1927 (1918-1924) are those listed above, identical in every printing; "
    "1916, 1917, 1925, 1926 and 1927 import are exact.",
    "Failed average checks (averages are not stored and were never used to change a cell). Every year of every "
    "failing average window is printed identically by two or more editions, except the 1924 cells discussed "
    "above, so the failures are misprinted or miscomputed averages: (i) round-number slips in one average only "
    "(e.g. sgt1922 `algeria` export 1913-1922, 1.000.000; sgt1923 `turkey` export 1914-1923, 300.000, `russia` "
    "export 1919-1923, 20.000; sgt1924 `usa` import 1915-1919, 10.000.000, `france` export 1915-1924, 50.000.000, "
    "`belgium` export 1915-1924, 7.000.000, `morocco` export, `india` and `romania` import 1920-1924 and "
    "1915-1924, 500.000; TOTAUX import 1915-1919 and 1915-1924, 5.000.000); (ii) small differences of a few "
    "francs to a few thousand francs (rounding or copying slips); (iii) averages computed on a different "
    "state of the figures: sgt1922 `switzerland` export 1918-1922 and 1913-1922 omit the 1922 value (308.315, "
    "confirmed by sgt1923-1924 and the sgt1923 1919-1923 average), `china` export omits 1921 (32); sgt1924 "
    "`usa` export 1920-1924 and 1915-1924 omit 1924 (7.187.353); sgt1924 `bulgaria` import 1920-1924 repeats "
    "the sgt1923 1919-1923 average (172.237) and `russia` export prints the 1915-1919 average (27.432) in the "
    "1920-1924 column. (iv) sgt1922 `algeria` import 1918-1922 and 1913-1922 both imply 11.560.684 for 1918 "
    "(printed 11.650.684 in sgt1922 and sgt1924, a possible transposition), but correcting it would widen the "
    "1918 TOTAUX gap, so the cell is not flagged. "
    "sgt1925-1927 (the cells of every failing window are printed identically by at least two editions, and the "
    "printed averages of sgt1926 were re-read on crops of f863 and f865): (i) round slips in one average: "
    "sgt1925 `austria` export 1916-1925 (10.000.000 on the ten-year sum), `austria` import 1916-1925 "
    "(2.000.000), `russia` import 1916-1920 (25.000); sgt1926 `england` export 1922-1926 (50.000.000), "
    "`germany` import 1917-1926 (200.000), `japan` import 1917-1926 (10.000), `greece` import 1922-1926 (100); "
    "sgt1927 `sweden` import 1923-1927 (printed 10.056.851 for 6.036.851), `norway` export 1923-1927 (1.000). "
    "(ii) small differences: sgt1926 `belgium` export 1922-1926 (202), `china` export 1922-1926 (printed 2 for "
    "five nil years); sgt1927 `egypt` export (483-486), `sweden` export (178-577), `tripoli` import 1918-1927 "
    "(54). (iii) both windows containing the same years agree with each other but not with the cells: sgt1926 "
    "`brazil` import 1917-1921 and 1917-1926 (540.000 more), `malta` import 1922-1926 and 1917-1926 "
    "(1.000.000 more), `tripoli` export and import 1922-1926 and 1917-1926 (30.000 and 6.000 more); the TOTAUX "
    "of those years show no matching gap and the cells are reprinted identically by sgt1927 (and the earlier "
    "editions), so the averages were computed on other figures; sgt1927 `bulgaria` import 1923-1927 and "
    "1918-1927 omit the 1927 value (977.835; the 1927 import column adds exactly to TOTAUX).",
]


# ----------------------------------------------------------------- f) droits de douane perçus (importation)

T_CUS = "commerce_customs_duties"
# row code -> (product class, line as printed); the c) categories, with Denrées coloniales split into Sucres /
# Autres, Poteries / Verres et cristaux and Meubles / Ouvrages en bois printed on separate lines
DUTY_ROWS = dict(
    [(k, v) for k, v in CATEGORY.items() if list(CATEGORY).index(k) < list(CATEGORY).index("colonial_goods")]
    + [("colonial_sugar", ("vegetal", "Denrées coloniales de consommation : Sucres")),
       ("colonial_other", ("vegetal", "Denrées coloniales de consommation : Autres"))]
    + [(k, v) for k, v in CATEGORY.items()
       if list(CATEGORY).index("colonial_goods") < list(CATEGORY).index(k) < list(CATEGORY).index("pottery_glass")]
    + [("pottery", ("manufactures", "Poteries")), ("glass", ("manufactures", "Verres et cristaux"))]
    + [(k, v) for k, v in CATEGORY.items()
       if list(CATEGORY).index("pottery_glass") < list(CATEGORY).index(k) < list(CATEGORY).index("furniture")]
    + [("furniture", ("manufactures", "Meubles")), ("wood_goods", ("manufactures", "Ouvrages en bois"))]
    + [(k, v) for k, v in CATEGORY.items() if list(CATEGORY).index(k) > list(CATEGORY).index("furniture")])
DUTY_ROWS["paper"] = ("manufactures", "Papiers et ses applications")
# reprint differences judged on the totals: the later printing is the corrected one
CUS_REPRINT = {("1923", "live_animals"): "sgt1923 prints 33.773, sgt1924 23.773"}
# misprinted cells located by the TOTAL and the printed averages (printed value kept, flagged total_mismatch)
CUS_MISPRINTS = {("sgt1927", "1927", "furniture"): "printed 156.491,51; the TOTAL and the 1923-1927 average "
                 "(128.759,85) both imply 156.191,51"}
CUS_DIMS = ["product_class", "product_class_fr", "product_category", "product_category_fr", "measure", "measure_fr",
            "unit"]
CUS_DOC = dict(DOC, table_id="`general_f` (Renseignements généraux, f) Droits de douane perçus, importation)",
               census=CAT_DOC["census"],
               year="calendar year in which the duties were collected",
               product_category="code of the line (customs nomenclature category; see notes)",
               product_category_fr="line as printed",
               measure="`import_duties`", measure_fr="droits de douane perçus (importation)",
               value="duties collected, francs with centimes, as printed",
               flag="empty, `reprint_corrected` or `total_mismatch` (see notes)")


def build_customs(secs, write):
    recs, used = [], []
    for s in secs:
        if s["table"] != "customs_duties":
            continue
        used.append(s)
        R = rows_of(s)
        for c in s["cols"]:
            CHK.eq(T_CUS, f"{where(s)} {c}: sum of lines = TOTAL", ssum(R[k][c].value for k in DUTY_ROWS),
                   R["Total"][c].value)
            if "." in c:
                continue
            if f"{c}.F" in s["cols"] and f"{c}.E" in s["cols"]:
                for k in list(DUTY_ROWS) + ["Total"]:
                    CHK.eq(T_CUS, f"{where(s)} {k}: {c}.F + {c}.E = {c}",
                           ssum([R[k][f"{c}.F"].value, R[k][f"{c}.E"].value]), R[k][c].value)
            for k, (cl, fr) in DUTY_ROWS.items():
                cell = R[k][c]
                recs.append({"census": s["ed"], "table_id": "general_f", "gallica_ark": s["ark"],
                             "source_page": s["page"], "gallica_view": s["view"], "year": int(c),
                             "product_class": cl, "product_class_fr": PRODUCT_CLASS[cl], "product_category": k,
                             "product_category_fr": fr, "measure": "import_duties",
                             "measure_fr": "droits de douane perçus (importation)", "unit": "francs",
                             "value": cell.value,
                             "flag": cell.flag or ("total_mismatch" if (s["ed"], c, k) in CUS_MISPRINTS else "")})
    kept, compared, diffs, n_ill = select_legible(recs, ["year", "product_category"], T_CUS)
    for r in kept:
        if (str(r["year"]), r["product_category"]) in CUS_REPRINT and not r["flag"]:
            r["flag"] = "reprint_corrected"
    order = list(DUTY_ROWS)
    kept.sort(key=lambda r: (r["year"], order.index(r["product_category"])))
    fails = CHK.fail[T_CUS]
    flagged = [f"{r['census']} {r['year']} {r['product_category']}" for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_CUS], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE,
               value_type="francs", illegible_printings_not_compared=n_ill)
    if write:
        cols = COMMON + CUS_DIMS + ["value", "flag"]
        write_csv(T_CUS, cols, kept)
        paras = [
            "Import duties collected (droits de douane perçus, importation) by line of the customs nomenclature: "
            "the 32 categories of table c) (`commerce_trade_by_category`), with *Denrées coloniales* split into "
            "Sucres and Autres, *Poteries* and *Verres et cristaux*, *Meubles* and *Ouvrages en bois* printed "
            "on separate lines (35 lines). Francs with centimes; printed » stored as 0. The printed TOTAL and the "
            "three averages (*Moyenne des années*) are not stored; the TOTAL was used as a check (sum of lines). "
            "Total duties by year = sum of the stored rows.",
            "Gutter: sgt1922 f295, the 1917 column loses its leading digits on Sucres, Autres, Tissus and the "
            "TOTAL, and on f294 the last digit of the 1916 TOTAL and of *Produits et déchets divers* (`?`); "
            "sgt1923 f785, the 1918 column is cut on every line except six short values (`?`). A year is stored "
            f"from the latest edition printing it legibly ({n_ill} illegible printed cells, not compared). "
            "sgt1924-1927 print every year legibly (the 1919 centimes of sgt1925 f356 and the 1921 centimes of "
            "sgt1927 f328 lie against the gutter but were read on zoomed crops).",
            "Reprint difference: 1923 *Animaux vivants*, sgt1923 prints 33.773 and sgt1924 23.773 (both read on "
            "zoomed crops); the sgt1924 figure reduces the 1923 TOTAL gap; sgt1925-1927 print 23.773 as "
            "sgt1924, and the cell is stored from sgt1927 (flag `reprint_corrected`). "
            "1922 *Ouvrages en métaux*: sgt1926 prints 853.792,61 (f867, clear on a 3x crop) where sgt1922-1925 "
            "and sgt1927 print 853.702,61; with 853.792,61 the 1922 lines exceed the TOTAL by 89,94, with "
            "853.702,61 they fall 0,06 short as in every other printing: a reprint error of sgt1926 alone; the "
            "stored value (sgt1927, rule 4) is the correct one. "
            "1926 *Compositions diverses*: sgt1927 prints 874.101,69 (f329; the last sort broken, 0 or 9) where "
            "sgt1926 prints 874.101,60; the sgt1926 1926 column adds exactly to the TOTAL (22.440.308,64), the "
            "sgt1927 one exceeds it by 0,09. The sgt1927 printing is passed over (`PASS_OVER`) and the cell is "
            "stored from sgt1926.",
            "Explanation of the failed checks (every cell of the failing columns re-read on native-resolution "
            "crops; the same figures in every edition printing the year): 1918, the lines sum to 20.00 less than "
            "the TOTAL (6.181.022,80; sgt1922 and sgt1924-1927, sgt1923 being illegible); 1922, 0.06 less than "
            "the TOTAL (17.637.371,81; every edition except sgt1926, see above); neither is located. 1923: sgt1923 "
            "lines exceed the TOTAL (24.371.783,13) by "
            "19.005, sgt1924-1927 (with Animaux vivants 23.773) by 9.005. The sgt1924 1920-1924 printed averages agree "
            "with the printed 1923 lines (within rounding) and the TOTAL average equals the mean of the printed "
            "TOTALs, so the residual 9.005 cannot be assigned to a line; nothing flagged. "
            "sgt1926 1922 (89,94) and sgt1927 1926 (0,09): the two reprint differences above. sgt1927 1927: the "
            "lines exceed the TOTAL by 300; *Meubles* is printed 156.491,51 (clear on a 2x crop) while the TOTAL "
            "and the printed 1923-1927 average (128.759,85) both imply 156.191,51: the cell is flagged "
            "`total_mismatch` (printed value kept). The printed 1923-1927 average of *Tissus* (2.363.331,38) is "
            "10.000 below its cells while every TOTAL passes: an average misprint (averages not stored).",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_notes(T_CUS, CHAPTER, SCRIPT, kept, cols, CUS_DOC,
                    "Renseignements généraux : droits de douane perçus (importation)",
                    "General information: import duties collected, by category of products",
                    paras, CHK.n[T_CUS], fails, compared, diffs, coverage_lines(used),
                    RULE4.replace("from the latest edition printing it", "from the latest edition printing it "
                                  "legibly"),
                    "Unit: francs with centimes (current values). value_type: francs.")
    return res


# ----------------------------------------------------------------- droits de sortie perçus (exportation)

T_EXP = "commerce_export_duties"
# row code -> (group as printed or '', line as printed); sgt1924-only lines marked in EXPORT_NEW_1924
EXPORT_ROWS = {
    "horses": ("Bêtes de somme exportées à destination de l'étranger", "Chevaux et juments"),
    "foals": ("Bêtes de somme exportées à destination de l'étranger", "Poulains et pouliches"),
    "mules": ("Bêtes de somme exportées à destination de l'étranger", "Mules et mulets"),
    "donkeys": ("Bêtes de somme exportées à destination de l'étranger", "Anes, ânesses et ânons"),
    "camels": ("Bêtes de somme exportées à destination de l'étranger", "Animaux de l'espèce caméline"),
    "hides_large": ("Peaux brutes", "grandes"),
    "hides_sheep": ("Peaux brutes", "de moutons et d'agneaux"),
    "hides_goat": ("Peaux brutes", "de chèvres et de chevreaux"),
    "poultry": ("", "Volailles et pigeons vivants"),
    "salted_meat": ("", "Viandes salées"),
    "canned_meat": ("", "Conserves de viandes en boîte"),
    "eggs": ("", "Œufs de volailles"),
    "butter_cheese": ("", "Beurres et fromages"),
    "condensed_milk": ("", "Lait concentré pur"),
    "octopus": ("", "Poulpes"),
    "fresh_fish": ("", "Poissons frais autres que le thon et la boutargue"),
    "sponges_washed": ("Eponges", "lavées"),
    "sponges_unwashed": ("Eponges", "non lavées"),
    "bones_hooves": ("", "Os et sabots de bétail"),
    "potatoes": ("", "Pommes de terre"),
    "dried_pulses": ("", "Légumes secs"),
    "fruit_fresh": ("Fruits de table", "frais"),
    "fruit_dried": ("Fruits de table", "secs"),
    "olives_fresh": ("", "Olives fraîches"),
    "condensed_milk_sweet": ("", "Lait concentré sucré"),
    "olive_oil": ("Huiles", "d'olive"),
    "pomace_oil": ("Huiles", "de grignons"),
    "charcoal": ("", "Charbon de bois"),
    "common_wood": ("", "Autres bois communs"),
    "alfa": ("", "Alfa brut"),
    "vegetables_fresh": ("", "Légumes frais"),
    "fodder": ("", "Fourrages"),
    "pomace": ("", "Grignons"),
    "rags": ("", "Chiffons"),
    "cellulose_pulp": ("", "Pâtes de cellulose (pâtes d'alfa et de diss)"),
    "lead_ore": ("", "Minerai de plomb"),
    "lead_metal": ("", "Plomb (métal)"),
    "basketry": ("", "Ouvrages de sparterie (alfa travaillé)"),
    "parcels_sponges": ("Colis postaux", "Eponges"),
    "parcels_olive_oil": ("Colis postaux", "Huiles d'olive"),
    "horse_tax": ("", "Taxes de sortie sur les jeunes chevaux"),
    "piglets": ("Bêtes de somme exportées à destination de l'étranger", "Porcelets"),
    "animal_other": ("", "Autres produits et dépouilles d'animaux"),
    "poultry_dead": ("", "Volailles et pigeons morts"),
    "tuna_salted": ("", "Thon salé"), "tuna_oil": ("", "Thon à l'huile"), "boutargue": ("", "Boutargues"),
    "fish_dried": ("", "Poissons secs, salés ou fumés"), "fish_preserved": ("", "Poissons conservés ou marinés"),
    "lobster": ("", "Langoustes"), "dates_degla": ("", "Dattes degla"), "dates_other": ("", "Dattes autres"),
    "pepper": ("", "Piment"), "colonial_goods": ("", "Denrées coloniales"),
    "resin_essences": ("", "Essences résineuses"), "sea_salt": ("", "Sel marin"),
    "other_products": ("", "Autres produits"), "parcels_dates_degla": ("Colis postaux", "Dattes degla"),
    "parcels_dates_other": ("Colis postaux", "Dattes autres"), "parcels_other": ("Colis postaux", "Autres produits"),
}
EXPORT_LABEL_ED = {("sgt1924", "butter_cheese"): "Beurre, fromages et graisses"}
EXP_DIMS = ["product_group_fr", "product", "product_fr", "measure", "measure_fr", "unit"]
EXP_DOC = dict(DOC, table_id="`export_duties` (Droits de sortie perçus, exportation)",
               census=CAT_DOC["census"],
               year="calendar year in which the duties were collected",
               product_group_fr="group heading as printed (empty when the line stands alone)",
               product="code of the line", product_fr="line as printed (in the edition the value is taken from)",
               measure="`export_duties`", measure_fr="droits de sortie perçus (exportation)",
               value="duties collected, francs with centimes, as printed", flag="empty")


def build_export(secs, write):
    recs, used = [], []
    for s in secs:
        if s["table"] != "export_duties":
            continue
        used.append(s)
        R = rows_of(s)
        lines = [k for k in R if k != "Total"]
        for c in s["cols"]:
            CHK.eq(T_EXP, f"{where(s)} {c}: sum of lines = TOTAL", ssum(R[k][c].value for k in lines),
                   R["Total"][c].value)
            if "." in c:
                continue
            if f"{c}.F" in s["cols"] and f"{c}.E" in s["cols"]:
                for k in lines + ["Total"]:
                    CHK.eq(T_EXP, f"{where(s)} {k}: {c}.F + {c}.E = {c}",
                           ssum([R[k][f"{c}.F"].value, R[k][f"{c}.E"].value]), R[k][c].value)
            for k in lines:
                g, fr = EXPORT_ROWS[k]
                cell = R[k][c]
                recs.append({"census": s["ed"], "table_id": "export_duties", "gallica_ark": s["ark"],
                             "source_page": s["page"], "gallica_view": s["view"], "year": int(c),
                             "product_group_fr": g, "product": k,
                             "product_fr": EXPORT_LABEL_ED.get((s["ed"], k), fr), "measure": "export_duties",
                             "measure_fr": "droits de sortie perçus (exportation)", "unit": "francs",
                             "value": cell.value, "flag": cell.flag})
    kept, compared, diffs, n_ill = select_legible(recs, ["year", "product"], T_EXP)
    order = list(EXPORT_ROWS)
    kept.sort(key=lambda r: (r["year"], order.index(r["product"])))
    fails = CHK.fail[T_EXP]
    flagged = [f"{r['census']} {r['year']} {r['product']}" for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_EXP], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE,
               value_type="francs", illegible_printings_not_compared=n_ill)
    if write:
        cols = COMMON + EXP_DIMS + ["value", "flag"]
        write_csv(T_EXP, cols, kept)
        paras = [
            "Export duties collected (droits de sortie perçus, exportation) by product line, including the "
            "duties on parcel post (Colis postaux) and the exit tax on young horses. Francs with centimes; "
            "printed » stored as 0. The TOTAL and the three averages (*Moyenne des années*) are not stored; the "
            "TOTAL was used as a check. Total export duties by year = sum of the stored rows.",
            "Lines: sgt1922 and sgt1923 print 26 lines; sgt1924 prints 40, adding 14 lines (poultry, salted and "
            "canned meat, eggs, condensed milk pure and sweetened, potatoes, pulses, fresh and dried fruit, "
            "charcoal, other common wood, fresh vegetables, fodder) that are » in every year before 1924, and "
            "renames *Beurres et fromages* to *Beurre, fromages et graisses*. sgt1925 prints 42 lines (adding "
            "*Essences résineuses* and *Autres produits*), sgt1926 44 (adding *Autres produits et dépouilles "
            "d'animaux* and *Denrées coloniales*), sgt1927 59 (adding *Porcelets*, *Volailles et pigeons morts*, "
            "*Thon salé*, *Thon à l'huile*, *Boutargues*, *Poissons secs, salés ou fumés*, *Poissons conservés ou "
            "marinés*, *Langoustes*, *Dattes degla*, *Dattes autres*, *Piment*, *Sel marin* and three *Colis "
            "postaux* lines: Dattes degla, Dattes autres, Autres produits); each added line is printed » for the "
            "years before its first figure. Under rule 4 each year comes with the line set of the edition it is "
            "taken from: 1913 and 1914 have the 26 lines of sgt1922-1923, 1915 the 40 of sgt1924, 1916 the 42 of "
            "sgt1925, 1917 the 44 of sgt1926 and 1918-1927 the 59 of sgt1927 (a line absent from an edition is "
            "absent, not zero, for the years taken from it). The animal lines refer to the decrees of 12 June "
            "and 28 August 1920 (duties on beasts of burden exported to foreign countries).",
            "Gutter: sgt1922 f296, the last digits of the 1916 TOTAL (`?`); sgt1923 f786, the 1917 column loses "
            "its centimes on every non-zero line (`?`), and f787 the 1918 column loses leading digits on five "
            f"lines and the TOTAL (`?`). Illegible printings ({n_ill} cells) are not compared; sgt1924 is legible "
            "throughout, as are sgt1925-1927 (the 1919 centimes of sgt1925 f358, the 1920 column of sgt1926 f868, "
            "where *Poissons frais* and *Huiles de grignons* lose the right half of their last digit, read 0, and "
            "the 1921 centimes of sgt1927 f330 lie against the gutter; each column adds to its TOTAL).",
            "*Autres produits*: sgt1925 and sgt1926 print 1,62 (1925) and 2,82 (1926) on a line *Autres produits* "
            "set below the *Colis postaux* brace (coded `other_products`). sgt1927 prints two lines, *Autres "
            "produits* (`other_products`, 232,23 in 1927 and » before) and *Colis postaux : Autres produits* "
            "(`parcels_other`), and carries the 1,62 and 2,82 on the parcel-post line; the TOTALs are unchanged. "
            "The overlap differences on `other_products` 1925 and 1926 are this reattribution; rule 4 keeps the "
            "sgt1927 lines (1,62 and 2,82 under `parcels_other`, 0 under `other_products`).",
            "Explanation of the failed checks (cells re-read on native-resolution crops; the same figures in every "
            "edition printing the year): 1918, the lines exceed the TOTAL (707.645,24) by 0,05 (sgt1922, "
            "sgt1924-1927; sgt1923 illegible); 1922, they fall 3,00 short of the TOTAL (3.412.803,27; all six "
            "editions); neither is located. 1924 (sgt1924-1926): the lines sum to "
            "2.056.475,22 against a TOTAL of 2.056.675,96 (200,74 short); the printed 1920-1924 averages are "
            "themselves inconsistent on several lines (e.g. camels, large hides, dried fruit, fodder) and do not "
            "locate the gap; nothing flagged. sgt1927 prints *Ouvrages de sparterie* 1924 as 24.613,02 (re-read "
            "on a 3x crop) where sgt1924-1926 print 24.616,02, widening the gap to 203,74: a lone outlier against "
            "three identical printings, passed over (`PASS_OVER`); the cell is stored from sgt1926. 1926 (sgt1926 "
            "and sgt1927): the lines exceed the TOTAL (7.616.420,77) by 0,09 in sgt1926 and 0,10 in sgt1927, whose "
            "*Olives fraîches* reads 158,96 against 158,95; neither printing closes the column, so rule 4 keeps the "
            "sgt1927 cell; not located. 1925 and 1927 are exact.",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_notes(T_EXP, CHAPTER, SCRIPT, kept, cols, EXP_DOC, "Droits de sortie perçus (exportation)",
                    "Export duties collected, by product", paras, CHK.n[T_EXP], fails, compared, diffs,
                    coverage_lines(used),
                    RULE4.replace("from the latest edition printing it", "from the latest edition printing it "
                                  "legibly"),
                    "Unit: francs with centimes (current values). value_type: francs.")
    return res


# ----------------------------------------------------------------- Navigation, mouvement des navires

MOVEMENT = {"E": ("entries", "Entrées"), "S": ("exits", "Sorties")}
NAV_MEASURE = {"ships": ("Nombre de navires", "ships"), "tonnage": ("Tonneaux de jauge", "tons register"),
               "goods": ("Tonnes de marchandises", "tonnes"), "passengers": ("Passagers", "persons"),
               "livestock": ("Têtes de bétail", "head")}
T_PORT = "commerce_navigation_by_port"
# cells checked on the crops and found misprinted (row and column checks both point to them): flagged
NAV_MISPRINTS = {
    ("sgt1922", "Tunis-Goulette", "S.tonnage"): "printed 1.454.848; entries + exits = combined and the column "
    "TOTAUX both give 1.434.848",
    ("sgt1923", "Tabarka", "S.goods"): "printed 9.550; the combined line and the column TOTAUX both give 9.553",
    ("sgt1924", "Sfax", "S.tonnage"): "printed 353.802; the combined line and the column TOTAUX both give 953.802",
    ("sgt1924", "Bizerte", "E.passengers"): "printed 3.303; the combined line and the column TOTAUX both give "
    "8.303",
    ("sgt1925", "Sousse", "E.ships"): "printed 569; the combined line (1.330 - 661) and the column TOTAUX (9.782) "
    "both give 669",
    ("sgt1927", "Bizerte", "S.ships"): "printed 600; the combined line (1.012 - 512) gives 500, and with the next "
    "cell the column TOTAUX (9.325) is reached",
    ("sgt1928", "La Chebba", "E.tonnage"): "printed 763; entries + exits = combined and column TOTAUX both give 762",
    ("sgt1928", "Tabarka", "S.tonnage"): "printed 33.852; entries + exits = combined and column TOTAUX both give 33.872",
    ("sgt1935", "Aghir", "E.tonnage"): "printed 1.268; entries + exits = combined (2.409 - 1.146) and column TOTAUX both give 1.263",
    ("sgt1935", "Adjim", "E.livestock"): "printed 968; entries + exits = combined (969) and column TOTAUX (2.588) both give 969",
    ("sgt1937", "Nabeul", "S.goods"): "printed 58 (repeated from R.goods); row (58 - 33) and S.goods TOTAUX both give 25",
    ("sgt1938", "Sousse", "S.tonnage"): "printed 65.507 (missing trailing 0); row (1.307.719 - 652.649) and S.tonnage TOTAUX both give 655.070",
    ("sgt1927", "Houmt-Souk", "S.ships"): "printed 667; the combined line (1.339 - 678) gives 661 (column TOTAUX: "
    "see the previous cell)",
    ("sgt1927", "Houmt-Souk", "E.tonnage"): "printed 89.064; the combined line (168.004 - 83.940) and the column "
    "TOTAUX both give 84.064",
    ("sgt1927", "Mahdia", "S.passengers"): "printed 167; the combined line (366 - 179) gives 187, and with the next "
    "cell the column TOTAUX (73.486) is reached",
    ("sgt1927", "Aghir", "S.passengers"): "printed 509; the combined line (759 - 259) gives 500 (column TOTAUX: see "
    "the previous cell)",
}
NAV_DOC = dict(DOC, census="edition (each edition prints one year, its reference year)",
               table_id="`navigation_a` (Mouvement des navires, a) Par port)",
               year="year of the movement (not printed in the heading; the reference year of the edition, "
                    "confirmed by c) sur le littoral)",
               port="port as printed", movement="`entries` or `exits`", movement_fr="as printed",
               measure="`ships`, `tonnage`, `goods`, `passengers`, `livestock`", measure_fr="column as printed",
               unit="`ships`, `tons register` (tonneaux de jauge), `tonnes`, `persons`, `head`",
               value="as printed (» stored as 0)", flag="empty or `total_mismatch` (see notes)")


def nav_matrix(secs, table, ed):
    M = defaultdict(dict)
    used = []
    for s in secs:
        if s["table"] == table and s["ed"] == ed:
            used.append(s)
            for r in s["rows"]:
                for c, cell in r["cells"].items():
                    M[r["label"]][c] = (cell, s)
    return M, used


def nav_checks(topic, M, ed, label_of=lambda l: l, total="Totaux"):
    lines = [l for l in M if l != total]
    for m in NAV_MEASURE:
        for mv in ("E", "S", "R"):
            c = f"{mv}.{m}"
            if c in M[total]:
                CHK.eq(topic, f"{ed} {c}: sum of lines = {total}", ssum(M[l][c][0].value for l in lines),
                       M[total][c][0].value)
        for l in M:
            if f"R.{m}" in M[l] and f"E.{m}" in M[l] and f"S.{m}" in M[l]:
                CHK.eq(topic, f"{ed} {label_of(l)} {m}: entries + exits = combined",
                       ssum([M[l][f"E.{m}"][0].value, M[l][f"S.{m}"][0].value]), M[l][f"R.{m}"][0].value)


def nav_records(M, ed, table_id, dims_of, total="Totaux"):
    out = []
    for l, cs in M.items():
        if l == total:
            continue
        for c, (cell, s) in cs.items():
            mv, m = c.split(".")
            if mv == "R":
                continue
            flag = cell.flag or ("total_mismatch" if (ed, l, c) in NAV_MISPRINTS else "")
            out.append(dict({"census": ed, "table_id": table_id, "gallica_ark": s["ark"], "source_page": s["page"],
                             "gallica_view": s["view"], "year": int(s["year"])}, **dims_of(l),
                            movement=MOVEMENT[mv][0], movement_fr=MOVEMENT[mv][1], measure=m,
                            measure_fr=NAV_MEASURE[m][0], unit=NAV_MEASURE[m][1], value=cell.value, flag=flag))
    return out


def build_nav_port(secs, write):
    recs, used = [], []
    for ed in EDITIONS_DONE:
        M, u = nav_matrix(secs, "nav_port", ed)
        used += u
        nav_checks(T_PORT, M, ed)
        recs += nav_records(M, ed, "navigation_a", lambda l: {"port": l})
    kept, compared, diffs = select_latest(recs, ["year", "port", "movement", "measure"])
    fails = CHK.fail[T_PORT]
    flagged = [f"{r['census']} {r['port']} {r['movement']} {r['measure']}" for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_PORT], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE, value_type="count")
    if write:
        cols = COMMON + ["port", "movement", "movement_fr", "measure", "measure_fr", "unit", "value", "flag"]
        paras = [
            "Movement of ships by port (21 ports, printed in order of importance, which changes from one edition "
            "to the next): ships, register tonnage, tonnes of goods, passengers and head of livestock, entries and "
            "exits. The printed *Entrées et sorties réunies* block and the TOTAUX line are not stored; they were "
            "used as checks (entries + exits = combined on every line and measure; lines = TOTAUX).",
            "Year: the heading prints no year. Each edition prints the movement of its reference year (sgt1922: "
            "1922, sgt1923: 1923, ..., sgt1927: 1927); the TOTAUX of entries agree with the yearly series c) *sur le "
            "littoral* of the same edition (see `commerce_navigation_yearly`). The editions do not overlap. Port "
            "names are stored as printed (sgt1927 prints *Mahdia* where the earlier editions print *Mehdia*).",
            "Gutter: the entries livestock column (Têtes de bétail) lies against the binding on the left page "
            "(repeated, cut, at the edge of the right page in sgt1923, sgt1924 and sgt1927); every cell was read on "
            "the crop and equals combined minus exits. sgt1922: the exits ships TOTAUX is partly hidden (`?` in the "
            "transcription; check only).",
            "Explanation of the failed checks (each cell re-read on a zoomed native-resolution crop; in every case "
            "the line check and the column check fail by the same amount, which locates the misprint, flagged "
            "`total_mismatch`): "
            + "; ".join(f"{e} {l} {c}: {n}" for (e, l, c), n in PORT_MISPRINTS.items()) + ". "
            "sgt1927 Gabès: the combined livestock is printed 99 while entries 16 (re-read on both facing pages) "
            "+ exits 78 = 94, and the combined TOTAUX (22.953) agrees with 94: a misprint in the combined block "
            "(not stored). sgt1926 passes every check.",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_csv(T_PORT, cols, kept)
        write_notes(T_PORT, CHAPTER, SCRIPT, kept, cols, NAV_DOC, "Navigation : mouvement des navires, a) par port",
                    "Navigation: movement of ships, by port", paras, CHK.n[T_PORT], fails, compared, diffs,
                    coverage_lines(used), "Selection: each edition prints a single year; no overlap.",
                    "Units: as printed (ships, tonneaux de jauge, tonnes, passengers, head). value_type: count.")
    return res


T_FLAG = "commerce_navigation_by_flag"
SHIP_FLAG = {"Français": "france", "Italien": "italy", "Anglais": "united_kingdom", "Espagnol": "spain",
             "Yougo-Slave": "yugoslavia", "Grec": "greece", "Danois": "denmark", "Norvégien": "norway",
             "Tunisien": "tunisia", "Hollandais": "netherlands", "Américain": "united_states", "Belge": "belgium",
             "Portugais": "portugal", "Allemand": "germany", "Suédois": "sweden", "Russe": "russia",
             "Japonais": "japan", "Péruvien": "peru", "Egyptien": "egypt", "Marocain": "morocco",
             "Dantzikois": "danzig", "Esthonien": "estonia", "Roumain": "romania", "Canadien": "canada",
             "Finlandais": "finland", "Bulgare": "bulgaria", "Turc": "turkey", "Panama": "panama",
             "Argentin": "argentina", "Persan": "persia", "Autrichien": "austria", "Brésilien": "brazil",
             "Chinois": "china", "Interallié": "allied", "Intérallié": "allied", "Urugayen": "uruguay", "Uragayen": "uruguay",
             # sgt1925-27 print country names instead of adjectives
             "Italie": "italy", "France": "france", "Grande-Bretagne": "united_kingdom", "Espagne": "spain",
             "Norvège": "norway", "Allemagne": "germany", "Yougo-Slavie": "yugoslavia", "Tunisie": "tunisia",
             "Grèce": "greece", "Hollande": "netherlands", "Danemark": "denmark", "Suède": "sweden",
             "Portugal": "portugal", "Belgique": "belgium", "Japon": "japan", "Etats-Unis": "united_states",
             "Finlande": "finland", "Tchéco-Slovaquie": "czechoslovakia", "Pologne": "poland",
             "Roumanie": "romania", "Esthonie": "estonia", "Dantzig (Ville libre)": "danzig", "Pérou": "peru",
             # sgt1913-1914 print feminine adjectives
             "Française": "france", "Italienne": "italy", "Anglaise": "united_kingdom", "Espagnole": "spain",
             "Grecque": "greece", "Danoise": "denmark", "Norvégienne": "norway", "Tunisienne": "tunisia",
             "Hollandaise": "netherlands", "Américaine": "united_states", "Belge": "belgium",
             "Allemande": "germany", "Suédoise": "sweden", "Russe": "russia", "Roumaine": "romania",
             "Autrichienne": "austria", "Ottomane": "turkey", "Monténégrine": "montenegro", "Monégasque": "monaco",
             # sgt1928-1930 country names
             "Albanie": "albania", "Egypte": "egypt", "Etats-Unis d'Amérique": "united_states",
             "Lithuanie": "lithuania", "Littonie": "latvia", "Maroc": "morocco", "Russie": "russia",
             "Turquie": "turkey", "U.R.S.S.": "russia"}
PROPULSION = {"vapeurs": "steam", "voiliers": "sail", "mixtes": "mixed", "ensemble": "all"}
FLAG_MISPRINTS = {
    ("sgt1922", "Italien.mixtes", "E.tonnage"): "printed 8.534; combined - exits and the column TOTAUX give 6.534",
    ("sgt1922", "Italien.voiliers", "S.passengers"): "printed 667; combined - entries gives 657 (column TOTAUX "
    "agrees with the next two corrections)",
    ("sgt1922", "Tunisien.voiliers", "S.passengers"): "printed 3.452; combined - entries gives 8.452 (with the "
    "previous cell the column TOTAUX 68.349 is reached)",
    ("sgt1922", "Yougo-Slave.vapeurs", "S.tonnage"): "printed 58.216; combined - entries and the column TOTAUX "
    "give 68.216",
    ("sgt1922", "Suédois.vapeurs", "S.goods"): "printed 14.184; combined - entries gives 14.180",
    ("sgt1922", "Japonais.vapeurs", "S.goods"): "printed 14.726; combined - entries gives 14.720 (with the "
    "previous cell the column TOTAUX 3.015.888 is reached)",
    ("sgt1925", "Italie.mixtes", "E.ships"): "printed 2; combined - exits (17 - 8) and the column TOTAUX (9.782) "
    "give 9",
    ("sgt1927", "Tunisie.vapeurs", "S.ships"): "printed 250; combined - entries (508 - 257) and the column TOTAUX "
    "(9.325) give 251",
    ("sgt1927", "Japon.ensemble", "S.tonnage"): "printed 78.382; combined - entries (36.764 - 18.382) and the column "
    "TOTAUX (4.377.597) give 18.382",
}
PORT_MISPRINTS = dict(NAV_MISPRINTS)   # a) par port only, for its notes
NAV_MISPRINTS.update(FLAG_MISPRINTS)
FLAG_DOC = dict(NAV_DOC, table_id="`navigation_b` (Mouvement des navires, b) Par pavillons)",
                ship_flag="flag (nationality) of the ships, English code", ship_flag_fr="pavillon as printed",
                propulsion="`steam`, `sail`, `mixed`; `all` for a flag printed on one line (sgt1927)",
                propulsion_fr="vapeurs, voiliers, mixtes (as printed); ensemble (no split printed)")


def build_nav_flag(secs, write):
    recs, used = [], []

    def dims(l):
        f, p = l.rsplit(".", 1)
        return {"ship_flag": SHIP_FLAG[f], "ship_flag_fr": f, "propulsion": PROPULSION[p], "propulsion_fr": p}
    for ed in EDITIONS_DONE:
        M, u = nav_matrix(secs, "nav_flag", ed)
        used += u
        nav_checks(T_FLAG, M, ed)
        recs += nav_records(M, ed, "navigation_b", dims)
        # the two tables a) and b) share their TOTAUX
        P, _ = nav_matrix(secs, "nav_port", ed)
        for c in M["Totaux"]:
            if c in P["Totaux"]:
                CHK.eq(T_FLAG, f"{ed} {c}: TOTAUX by flag = TOTAUX by port", P["Totaux"][c][0].value,
                       M["Totaux"][c][0].value)
    kept, compared, diffs = select_latest(recs, ["year", "ship_flag", "propulsion", "movement", "measure"])
    fails = CHK.fail[T_FLAG]
    flagged = [f"{r['census']} {r['ship_flag']} {r['propulsion']} {r['movement']} {r['measure']}"
               for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_FLAG], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE, value_type="count")
    if write:
        cols = COMMON + ["ship_flag", "ship_flag_fr", "propulsion", "propulsion_fr", "movement", "movement_fr",
                         "measure", "measure_fr", "unit", "value", "flag"]
        paras = [
            "Movement of ships by flag (pavillon, in order of importance) and propulsion (vapeurs = steam, "
            "voiliers = sail, mixtes = mixed): ships, register tonnage, tonnes of goods, passengers, head of "
            "livestock, entries and exits. Only the flag / propulsion lines printed are stored (27 lines in "
            "sgt1922, 35 in sgt1923, 36 in sgt1924, 26 in sgt1925, 25 in sgt1926, 28 in sgt1927; a line printed "
            "with » throughout, e.g. Canadien entries 1924, is stored as 0). The *Entrées et sorties réunies* "
            "block and the TOTAUX are checks only; the TOTAUX are also compared with those of a) par port.",
            "Labels: sgt1922-1924 print the flags as adjectives (Français, Italien, Anglais ...), sgt1925-1927 as "
            "country names (France, Italie, Grande-Bretagne ...; sgt1927 heads the table *Par puissances*); "
            "`ship_flag_fr` keeps the printed form and `ship_flag` one code for both. sgt1927 splits only Italie, "
            "France, Espagne and Tunisie by propulsion and prints every other flag on one line, stored with "
            "propulsion `all` (`propulsion_fr` *ensemble*).",
            "Year: not printed; the reference year of each edition (1922 to 1927), as for a) par port. No "
            "overlap between editions.",
            "Gutter: the entries livestock column lies against the binding; every cell read on the crop and equal "
            "to combined minus exits. sgt1925: the combined livestock 11 of France voiliers is printed half a line "
            "low (between France voiliers and Italie vapeurs) and belongs to France voiliers.",
            "Explanation of the failed checks (every cell re-read on a zoomed native-resolution crop): "
            "(i) sgt1922 prints 9.092 as the entries ships TOTAUX, against 9.062 for the sum of the lines, the "
            "TOTAUX of a) par port and combined (18.038) - exits (8.976): a misprinted total (not stored). "
            "(ii) sgt1924 prints 3.818.475 as the combined tonnage of French steamers, for 2.818.475 = entries + "
            "exits, and the combined TOTAUX agrees with 2.818.475: a misprint in the combined block (not stored). "
            "(iii) the remaining failures of sgt1922-1924 locate six misprinted sgt1922 cells, flagged "
            "`total_mismatch`, and those of sgt1925-1927 three more (line check and column check failing by the "
            "same amount): "
            + "; ".join(f"{e} {l} {c}: {n}" for (e, l, c), n in FLAG_MISPRINTS.items()) + ". "
            "(iv) misprints in the combined block (not stored): sgt1926 Finlande vapeurs combined goods 5.869 "
            "(clear on a zoomed crop) for entries » + exits 5.860, hence the combined TOTAUX (4.583.889) 9 below the "
            "lines; sgt1927 France vapeurs combined passengers 892 and livestock 764, evidently truncated (entries + "
            "exits = 89.280 and 3.764, and the combined TOTAUX 145.439 and 22.953 agree with the full figures). "
            "(v) sgt1927 Italie voiliers combined goods 75.743 against entries + exits 75.745 and Japon combined "
            "goods 21.355 against 21.353: the two offset in the combined TOTAUX; not located, nothing flagged.",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_csv(T_FLAG, cols, kept)
        write_notes(T_FLAG, CHAPTER, SCRIPT, kept, cols, FLAG_DOC,
                    "Navigation : mouvement des navires, b) par pavillons",
                    "Navigation: movement of ships, by flag", paras, CHK.n[T_FLAG], fails, compared, diffs,
                    coverage_lines(used), "Selection: each edition prints a single year; no overlap.",
                    "Units: as printed (ships, tonneaux de jauge, tonnes, passengers, head). value_type: count.")
    return res


T_YR = "commerce_navigation_yearly"
YR_MEASURE = {"ships": ("Navires", "ships"), "goods": ("Marchandises (Tonnes)", "tonnes"),
              "passengers": ("Passagers", "persons")}
YR_DOC = dict(NAV_DOC, census=CAT_DOC["census"],
              table_id="`navigation_c` (Mouvement des navires, c) Sur le littoral ; marchandises et passagers)",
              year="calendar year of the movement", measure="`ships`, `goods`, `passengers`",
              unit="`ships`, `tonnes`, `persons`", value="as printed",
              flag="empty or `reprint_corrected` (see notes)")
# reprint differences judged on the checks: the later printings are the corrected ones
YR_REPRINT = {(1923, "exits", "goods"): "sgt1923 prints 3.616.904, sgt1924-1927 3.626.904"}


def build_nav_yearly(secs, write):
    recs, used = [], []
    for s in secs:
        if s["table"] != "nav_yearly":
            continue
        used.append(s)
        P, _ = nav_matrix(secs, "nav_port", s["ed"])
        ref = s["years"].split("-")[1]
        for r in s["rows"]:
            for c, cell in r["cells"].items():
                mv, m = c.split(".")
                if r["label"] == ref:
                    CHK.eq(T_YR, f"{where(s)} {ref} {c} = TOTAUX of a) par port", P["Totaux"][c][0].value,
                           cell.value)
                recs.append({"census": s["ed"], "table_id": "navigation_c", "gallica_ark": s["ark"],
                             "source_page": s["page"], "gallica_view": s["view"], "year": int(r["label"]),
                             "movement": MOVEMENT[mv][0], "movement_fr": MOVEMENT[mv][1], "measure": m,
                             "measure_fr": YR_MEASURE[m][0], "unit": YR_MEASURE[m][1], "value": cell.value,
                             "flag": cell.flag})
    kept, compared, diffs = select_latest(recs, ["year", "movement", "measure"])
    for r in kept:
        if (r["year"], r["movement"], r["measure"]) in YR_REPRINT and not r["flag"]:
            r["flag"] = "reprint_corrected"
    kept.sort(key=lambda r: (r["year"], r["movement"], list(YR_MEASURE).index(r["measure"])))
    fails = CHK.fail[T_YR]
    res = dict(rows=len(kept), checks=CHK.n[T_YR], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs],
               flagged=[f"{r['census']} {r['year']} {r['movement']} {r['measure']}" for r in kept if r["flag"]],
               editions=EDITIONS_DONE, value_type="count")
    if write:
        cols = COMMON + ["movement", "movement_fr", "measure", "measure_fr", "unit", "value", "flag"]
        paras = [
            "Shipping on the Tunisian coast (all ports together), entries and exits: ships, tonnes of goods, "
            "passengers, by calendar year. The last year of each edition was checked against the TOTAUX of a) "
            "*par port* of the same edition (ships, goods and passengers, entries and exits).",
            "Explanation of the failed check and of the overlap difference: sgt1923 prints the 1923 exits of goods "
            "as 3.616.904 tonnes, while its own a) par port and b) par pavillons TOTAUX give 3.626.904; sgt1924, "
            "sgt1925, sgt1926 and sgt1927 reprint the year as 3.626.904, which is the value stored (rule 4, from "
            "sgt1927, flagged `reprint_corrected`). Printings re-read on native-resolution crops of f922 and "
            "f1426. sgt1925-1927: the reference year of each edition agrees with its own a) par port TOTAUX, and "
            "every year they reprint agrees with the earlier printings. The 1921 entries of goods are printed "
            "46.468 tonnes in every edition (apparently a dropped digit; no check covers it, kept as printed).",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_csv(T_YR, cols, kept)
        write_notes(T_YR, CHAPTER, SCRIPT, kept, cols, YR_DOC,
                    "Navigation : c) sur le littoral ; marchandises et passagers",
                    "Navigation: shipping on the coast, goods and passengers, by year", paras, CHK.n[T_YR], fails,
                    compared, diffs, coverage_lines(used), RULE4.replace("1918-1927 from sgt1927", "1918-1927 from sgt1927; every "
                    "cell 1914-1926 printed by two to six editions"),
                    "Units: ships, tonnes, passengers, as printed. value_type: count.")
    return res


T_CAB = "commerce_cabotage"
CAB_DIR = {"dispatch": ("d'expédition", "port of dispatch"), "destination": ("de destination",
                                                                             "port of destination")}
CAB_DOC = dict(NAV_DOC, table_id="`navigation_d` (d) Cabotage ; mouvement par port d'expédition et de destination)",
               port="port as printed (*Ports non occupés* = unstaffed ports, as printed)",
               direction="`dispatch` (port d'expédition) or `destination` (port de destination)",
               direction_fr="as printed", measure="`cargo_weight`", measure_fr="poids des cargaisons",
               unit="`quintaux` (quintaux métriques, 100 kg; not converted)", value="as printed (» stored as 0)",
               flag="empty")


def build_cabotage(secs, write):
    recs, used = [], []
    for s in secs:
        if s["table"] != "cabotage":
            continue
        used.append(s)
        check_col_totals(CHK, T_CAB, s)
        for r in s["rows"]:
            if r["label"] == "Totaux":
                continue
            for c, cell in r["cells"].items():
                recs.append({"census": s["ed"], "table_id": "navigation_d", "gallica_ark": s["ark"],
                             "source_page": s["page"], "gallica_view": s["view"], "year": int(s["year"]),
                             "port": r["label"], "direction": c, "direction_fr": CAB_DIR[c][0],
                             "measure": "cargo_weight", "measure_fr": "poids des cargaisons",
                             "unit": "quintaux", "value": cell.value, "flag": cell.flag})
    kept, compared, diffs = select_latest(recs, ["year", "port", "direction"])
    fails = CHK.fail[T_CAB]
    res = dict(rows=len(kept), checks=CHK.n[T_CAB], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=[], editions=EDITIONS_DONE, value_type="quintaux")
    if write:
        cols = COMMON + ["port", "direction", "direction_fr", "measure", "measure_fr", "unit", "value", "flag"]
        paras = [
            "Coastal trade (cabotage): weight of cargoes by port of dispatch and by port of destination, 25 ports "
            "(the same list in every edition sgt1922-1927), quintaux métriques. Each cargo is counted once at each end, "
            "so the two TOTAUX are equal; TOTAUX not stored (checked against the lines).",
            "Year: not printed; the reference year of each edition (1922 to 1927), as for a) par port. No "
            "overlap between editions. sgt1925 misprints the heading letter as a) for d). Every check passes in "
            "the six editions.",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_csv(T_CAB, cols, kept)
        write_notes(T_CAB, CHAPTER, SCRIPT, kept, cols, CAB_DOC,
                    "Navigation : d) cabotage ; mouvement par port d'expédition et de destination",
                    "Navigation: coastal trade, by port of dispatch and destination", paras, CHK.n[T_CAB], fails,
                    compared, diffs, coverage_lines(used), "Selection: each edition prints a single year; no "
                    "overlap.", "Unit: quintaux métriques (100 kg), as printed, not converted. value_type: "
                    "quintaux.")
    return res

T_FISH = "commerce_fisheries"
FISH_NAT = {"TN": ("tunisia", "Tunisiens"), "IT": ("italy", "Italiens"), "FR": ("france", "Français"),
            "GR": ("greece", "Grecs"), "AM": ("anglo_maltese", "Anglo-Maltais"), "OT": ("other", "Divers")}
FISH_MEASURE = {"ships": ("Navires", "boats"), "tonnage": ("Jauge", "tons register"),
                "crew": ("Équipages", "persons"), "foot": ("Pêcheurs à pied", "persons"),
                "kg": ("Produit de la pêche en kilogrammes", "kg"), "francs": ("Produit de la pêche en francs", "francs")}
FISH_DOC = dict(NAV_DOC, table_id="`fisheries` (Pêches maritimes par nationalité et par genre de pêche)",
                fishing_type_fr="genre de pêche as printed",
                ship_flag="nationality of the boats (`tunisia`, `italy`, `france`, `greece`, `anglo_maltese`); "
                          "`all` for foot fishers and the catch, printed for all nationalities together",
                ship_flag_fr="as printed (empty for `all`)",
                measure="`boats`, `tonnage`, `crew`, `foot_fishers`, `catch_weight`, `catch_value`",
                measure_fr="column as printed", unit="`boats`, `tons register`, `persons`, `kg`, `francs`",
                value="as printed (» stored as 0; empty when the francs were not yet received)",
                flag="empty, `not_applicable` (value not yet received, footnote) or `total_mismatch` (see notes)")
# misprinted cells located by the row (récapitulation) and column (TOTAUX) checks: printed value kept, flagged
FISH_MISPRINTS = {
    ("sgt1926", "Pêche en mer", "FR.tonnage"): "printed 34; the récapitulation (5.244) and the FR TOTAUX (121) both imply 94",
    ("sgt1930", "Thonaires", "AM.ships"): "printed 39 (duplicates Récapitulation 9 TN + 30 IT)",
    ("sgt1930", "Thonaires", "AM.tonnage"): "printed 560 (duplicates Récapitulation 120 TN + 440 IT)",
    ("sgt1930", "Thonaires", "AM.crew"): "printed 245 (duplicates Récapitulation 60 TN + 185 IT)",
}
FISH_KEY = {"ships": "boats", "tonnage": "tonnage", "crew": "crew", "foot": "foot_fishers", "kg": "catch_weight",
            "francs": "catch_value"}


def build_fisheries(secs, write):
    recs, used = [], []
    for s in secs:
        if s["table"] != "fisheries":
            continue
        used.append(s)
        check_col_totals(CHK, T_FISH, s)
        for m in ("ships", "tonnage", "crew"):
            parts = [f"{n}.{m}" for n in FISH_NAT if f"{n}.{m}" in s["cols"]]
            if m == "crew" and s["ed"] in ("sgt1913", "sgt1914", "sgt1915", "sgt1916", "sgt1917") and "foot" in s["cols"]:
                parts.append("foot")
            check_row(CHK, T_FISH, s, f"R.{m}", parts)
        for r in s["rows"]:
            if r["label"] == "Totaux":
                continue
            for c, cell in r["cells"].items():
                if c.startswith("R."):
                    continue
                if "." in c:
                    n, m = c.split(".")
                    fl, flfr = FISH_NAT[n]
                else:
                    m, fl, flfr = c, "all", ""
                recs.append({"census": s["ed"], "table_id": "fisheries", "gallica_ark": s["ark"],
                             "source_page": s["page"], "gallica_view": s["view"], "year": int(s["year"]),
                             "fishing_type_fr": r["label"], "ship_flag": fl, "ship_flag_fr": flfr,
                             "measure": FISH_KEY[m], "measure_fr": FISH_MEASURE[m][0], "unit": FISH_MEASURE[m][1],
                             "value": cell.value,
                             "flag": cell.flag or ("total_mismatch" if (s["ed"], r["label"], c) in FISH_MISPRINTS
                                                   else "")})
    kept, compared, diffs = select_latest(recs, ["year", "fishing_type_fr", "ship_flag", "measure"])
    fails = CHK.fail[T_FISH]
    flagged = [f"{r['census']} {r['fishing_type_fr']} {r['measure']}" for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_FISH], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE, value_type="count")
    if write:
        cols = COMMON + ["fishing_type_fr", "ship_flag", "ship_flag_fr", "measure", "measure_fr", "unit", "value",
                         "flag"]
        paras = [
            "Sea fisheries by type of fishing and nationality of the boats: boats, register tonnage and crews for "
            "Tunisian, Italian, French, Greek and Anglo-Maltese boats; foot fishers (pêcheurs à pied) and the "
            "catch in kilograms and francs, printed for all nationalities together (`ship_flag` = `all`). The "
            "*Récapitulation* columns and the TOTAUX line are not stored; they were used as checks (nationalities "
            "= récapitulation on every line; lines = TOTAUX).",
            "Types of fishing as printed: sgt1922 prints four lines (Sardines, Anchois, Allaches; Pêches en mer et "
            "dans les lacs; Éponges; Thonaires); sgt1923-1927 split sea and lake fishing (printed *Pêche en "
            "mer* and *— dans les lacs*, typed *Pêche dans les lacs*; sgt1926 adds *(Non portés au Titre III)* to "
            "the sardines line). No English translation is attempted.",
            "Year: not printed; the reference year of each edition (1922 to 1927), as for the navigation "
            "tables. No overlap between editions.",
            "Missing values: sgt1922 prints `(1)` for the francs of sea/lake fishing, of the thonaires and of the "
            "total, with the footnote *Au moment de mettre sous presse ces renseignements ne nous sont pas encore "
            "parvenus*: stored empty with `not_applicable`. sgt1923 prints » » for the catch of *Pêche en mer* "
            "(stored 0 as printed, though evidently not reported). sgt1924-1927: the kg of *Pêche en mer* carries the "
            "footnote *A l'exception des ports de : Hammamet, Monastir, Mahdia*.",
            "Gutter: the Greek crews column lies against the binding on the left page; every cell was read on the "
            "native-resolution crop (cut digits repeated at the edge of the right page) and equals the "
            "récapitulation minus the other nationalities.",
            "Explanation of the failed checks (sgt1926 only; sgt1922-1925 and sgt1927 pass every check; cells "
            "re-read on zoomed crops of f1006-1007): the French tonnage of *Pêche en mer* is clearly printed 34, "
            "while the récapitulation (5.244) and the French TOTAUX (121) both imply 94: flagged `total_mismatch` "
            "(printed value kept); this accounts for the récapitulation and TOTAUX tonnage failures. The boats "
            "récapitulation of *Pêche en mer* (2.943) and of the TOTAUX (4.114) exceed the nationalities (2.940, "
            "4.111) by 3; every boats cell stands as printed, not located.",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_csv(T_FISH, cols, kept)
        write_notes(T_FISH, CHAPTER, SCRIPT, kept, cols, FISH_DOC,
                    "Pêches maritimes par nationalité et par genre de pêche",
                    "Sea fisheries, by nationality and type of fishing", paras, CHK.n[T_FISH], fails, compared,
                    diffs, coverage_lines(used), "Selection: each edition prints a single year; no overlap.",
                    "Units: boats, tonneaux de jauge, persons, kg, francs, as printed. value_type: count "
                    "(catch in kg and francs).")
    return res


# ----------------------------------------------------------------- Consommation: animaux abattus

T_SLA = "commerce_slaughter_by_commune"
SLA_SPECIES = {"cattle": "Bœufs ou vaches", "calves": "Veaux", "sheep": "Moutons", "goats": "Chèvres",
               "pigs": "Porcs", "horses": "Chevaux, mulets", "donkeys": "Anes", "camels": "Chameaux", "other": "Autres"}
SLA_SPECIES_1924 = {"cattle": "Bœufs, vaches", "sheep": "Moutons, agneaux", "goats": "Chèvres, chevreaux"}
SLA_LEFT = ("cattle", "calves", "sheep")  # printed on the even (left) view; the rest on view + 1
# (edition, commune) -> {column: realigned value}; printed values interchanged between two lines
SLA_REALIGN = {("sgt1924", "Tunis"): {"cattle": Decimal(37622)}, ("sgt1924", "Tozeur"): {"cattle": Decimal(228)}}
SLA_NONTOTAL = ("A reporter", "Report", "Totaux", "Total")
SLA_DOC = {
    "census": "edition (each prints one year; no overlap)",
    "table_id": "`slaughter` (Consommation : animaux abattus)",
    "gallica_ark": "Gallica volume ark", "source_page": "printed page number", "gallica_view": "Gallica view (fNNNN)",
    "year": "reference year of the edition (not printed: 1922 to 1927)",
    "commune": "commune as printed in that edition",
    "species": "`cattle`, `calves`, `sheep`, `goats`, `pigs`, `horses` (sgt1924-1927), `camels`, `other`",
    "species_fr": "column heading as printed",
    "measure": "`animals_slaughtered`", "measure_fr": "animaux abattus", "unit": "`head`",
    "value": "number of animals as printed (» stored as 0); empty when the slaughter dues were farmed out "
             "or not yet instituted",
    "flag": "empty, `not_applicable`, `row_realigned` or `total_mismatch` (see notes)",
}
# cells located as misprints by the row and column totals together: (edition, commune, species) -> note
SLA_MISPRINT = {("sgt1923", "Sfax", "pigs"): "printed 203; the Sfax total and the pigs TOTAUX both need 208"}


def build_slaughter(secs, write):
    recs, used = [], []
    for s in secs:
        if s["table"] != "slaughter":
            continue
        used.append(s)
        ed = s["ed"]
        sp = [c for c in s["cols"] if c != "total"]
        body = [r for r in s["rows"] if r["label"] not in SLA_NONTOTAL]
        realigned = []
        for r in body:
            vals = {c: r["cells"][c].value for c in s["cols"]}
            vals.update(SLA_REALIGN.get((ed, r["label"]), {}))
            realigned.append((r, vals))
            CHK.eq(T_SLA, f"{ed} f{s['view']} {r['label']}: total = sum of species", ssum(vals[c] for c in sp),
                   vals["total"])
        rep = [r for r in s["rows"] if r["label"] == "Report"]
        tot_rows = [r for r in s["rows"] if r["label"] in ("A reporter", "Totaux", "Total")]
        if tot_rows:
            tot = tot_rows[0]
            for c in s["cols"]:
                got = ssum([v[c] for _, v in realigned if v[c] is not None] + [r["cells"][c].value for r in rep])
                CHK.eq(T_SLA, f"{ed} f{s['view']} {tot['label']} {c} = lines" + (" + Report" if rep else ""), got,
                       tot["cells"][c].value)
        for r, vals in realigned:
            for c in sp:
                cell = r["cells"][c]
                flag = cell.flag
                if (ed, r["label"]) in SLA_REALIGN and c in SLA_REALIGN[(ed, r["label"])]:
                    flag = "row_realigned"
                elif (ed, r["label"], c) in SLA_MISPRINT:
                    flag = "total_mismatch"
                fr = SLA_SPECIES_1924.get(c, SLA_SPECIES[c]) if ORDER.index(ed) >= ORDER.index("sgt1924") \
                    else SLA_SPECIES[c]
                recs.append({"census": ed, "table_id": "slaughter", "gallica_ark": s["ark"],
                             "source_page": s["page"] + (0 if c in SLA_LEFT else 1),
                             "gallica_view": s["view"] + (0 if c in SLA_LEFT or s["ark"].startswith("bc6p") else 1), "year": int(s["year"]),
                             "commune": r["label"], "species": c, "species_fr": fr,
                             "measure": "animals_slaughtered", "measure_fr": "animaux abattus", "unit": "head",
                             "value": vals[c], "flag": flag})
    kept, compared, diffs = select_latest(recs, ["year", "commune", "species"])
    fails = CHK.fail[T_SLA]
    flagged = [f"{r['census']} {r['commune']} {r['species']} {r['flag']}" for r in kept if r["flag"]
               and r["flag"] != "not_applicable"]
    res = dict(rows=len(kept), checks=CHK.n[T_SLA], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE, value_type="count")
    if write:
        cols = COMMON + ["commune", "species", "species_fr", "measure", "measure_fr", "unit", "value", "flag"]
        paras = [
            "Animals slaughtered, by commune and species, one year per edition (the reference year, not printed). "
            "The table runs over two spreads (A reporter / Report); the TOTAUX column and line and the A reporter "
            "/ Report lines are not stored, they were used as checks. Footnote (1) in sgt1922 and sgt1923 "
            "(translated): animals slaughtered outside the centres constituted as communes are not included.",
            "Columns: sgt1922 and sgt1923 print seven species (bœufs ou vaches, veaux, moutons, chèvres, porcs, "
            "chameaux, autres); sgt1924 adds *chevaux, mulets* and prints *moutons, agneaux* and *chèvres, "
            "chevreaux*. Communes as printed in each edition (sgt1924 writes *Ariana (L')*, *El-Hamma*, *Le Kef*, "
            "*La Marsa*, *Zazhouan* [sic] ...; sgt1923 prints Souk-el-Arba before Soliman). sgt1925-1927 print the "
            "eight species of sgt1924 under the same headings; their commune lists change slightly (sgt1925 "
            "reorders a few communes; sgt1926 drops Le Kram, prints *Kalaa-Kebira* and *Zaghouan*, and gives "
            "figures for Medjez-el-Bab; sgt1927 adds Sbeïtla and drops Aïn-Draham, Le Kram and Le Krib). No English "
            "translation or harmonisation of commune names is attempted. Footnotes of sgt1926-1927 (translated): "
            "Aïn-Draham, dues levied at 6 francs per kilogram of meat slaughtered; the total could not be given by "
            "the commune (sgt1926 Aïn-Draham, sgt1927 Bardo: TOTAUX cell », not stored); Bizerte, the *autres* "
            "column includes young bulls and heifers, the *porcs* column wild boars. sgt1925 Tunis *autres* is "
            "printed *205 (ânes)* (donkeys).",
            "Not applicable: sgt1923 Ksour-Essaf and Medjez-el-Bab (*Droits affermés*: slaughter dues farmed out) "
            "and Maharès (*Taxe instituée en 1924*); sgt1924 Medjez-el-Bab (*Droits d'abatage affermés*): stored "
            "empty with `not_applicable`. sgt1924 Souk-el-Arba total printed *10.358 et 829 kig. viande foraine* "
            "(829 kg of meat brought in from outside; not stored).",
            "sgt1924: the bœufs of Tunis and Tozeur are printed 228 and 37.622, evidently interchanged (the two "
            "row totals, 231.499 and 7.977, agree only with the swap); stored realigned, flagged `row_realigned`.",
            "Explanation of the failed checks (every cell concerned re-read on native-resolution crops). "
            "sgt1922: Bizerte prints total 23.799 for lines summing to 27.399, and the A reporter line prints "
            "chèvres 68.683 and total 246.632 where the lines give 67.783 and 245.732; the TOTAUX line agrees "
            "with the lines (the Report line repeats the misprinted A reporter, hence the second-spread failures "
            "of 900). Totals only, nothing stored is affected. "
            "sgt1923: Sfax pigs printed 203; the Sfax total (62.067) and the pigs TOTAUX (5.670) both need 208, "
            "so the cell is flagged `total_mismatch` (printed value kept). The moutons TOTAUX (379.833) and the "
            "grand total (668.683) are 10 below the lines; no single cell could be located (the moutons column "
            "lies against the binding but every figure is legible). "
            "sgt1924: several lines do not add to their printed totals (Ferryville +6, Foum-Tatahouine -11, "
            "Souk-el-Arba -7, Teboursouk +9) and the A reporter / TOTAUX lines differ from the column sums "
            "(moutons, chameaux, total on the first spread; bœufs 18.009 lower, veaux 100 lower, chèvres and "
            "porcs slightly higher on the second). The printed TOTAUX line is consistent with itself (the "
            "species add to 704.508 within one unit), so it was evidently set from different figures than the "
            "lines; the cells stand as printed and nothing is flagged. "
            "sgt1925 (every row concerned re-read on 2x zooms of f466-469): Bizerte prints total 26.909 for "
            "species summing to 14.697 (the moutons 1.350 are clear; a dropped figure of about 13.562 would close "
            "it but cannot be located); Gafsa 9.970 for 9.976, Soliman 4.980 for 5.090, Souk-el-Khemis 6.550 for "
            "6.546; the A reporter moutons (110.969) exceed the first-spread lines by 365, an excess not carried "
            "into the TOTAUX moutons (429.315, 365 below the lines + Report); TOTAUX bœufs 60.031 and grand total "
            "702.509 differ from the lines by +100 and -100. "
            "sgt1926 (re-read on zoomed crops of f976-979): row totals differ from their species at Ben-Gardane "
            "(+800), Béja (+4.000), Djemmal (+30), Feriana (+14), Kalaa-Kebira (-3), Le Krib (-1) and "
            "Menzel-bou-Zelfa (+1); A reporter moutons +31; TOTAUX veaux +1 and grand total -4.809. Sidi-bou-Saïd "
            "bœufs: first digit a broken sort, read 385, which closes both the row and the column. "
            "sgt1927 (re-read on 1.6-3x crops of f438-441, the Gallica OCR agreeing): row totals differ at Ariana "
            "(-2), Bizerte (-20), El-Djem (+1), Gafsa (-1.000), Kalaa-Kebira (+100), Le Kef (+3), Maharès (-1), "
            "Mahdia (-10), Mateur (+30), Maxula-Radès (-2) and Sousse (-4); the A reporter line differs from the "
            "first-spread columns (bœufs -101, veaux -2, chèvres -101, total +90) and its moutons 122.593 are "
            "carried as 122.595; the TOTAUX line differs from lines + Report on bœufs (+96), veaux (+5), moutons "
            "(-22), chèvres (+402), porcs (-102) and the grand total (+2.850). In all three editions the printed "
            "table carries several errors per column, so no single cell is located and nothing is flagged; "
            "totals are not stored.",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_csv(T_SLA, cols, kept)
        write_notes(T_SLA, CHAPTER, SCRIPT, kept, cols, SLA_DOC, "Consommation : animaux abattus",
                    "Consumption: animals slaughtered, by commune", paras, CHK.n[T_SLA], fails, compared, diffs,
                    coverage_lines(used), "Selection: each edition prints a single year; no overlap.",
                    "Unit: head (number of animals), as printed. value_type: count.")
    return res


# ----------------------------------------------------------------- Céréales : a) importation et exportation

T_CER = "commerce_cereals_balance"
CER_PRODUCT = {"wheat": "Blés (dur et tendre)", "flour": "Farine", "rye": "Seigle", "rye_flour": "Farine de seigle",
               "semolina_groats": "Semoules en gruaux", "semolina_pasta": "Semoules en pâtes", "barley": "Orge",
               "barley_flour": "Farine d'orge", "oats": "Avoine", "oats_flour": "Farine d'avoine",
               "maize": "Maïs et sorgho", "maize_flour": "Farine de maïs"}
CER_FLOW = {"import": "Importation", "export": "Exportation", "balance": "Balance", "all": "Ensemble"}
# printed sign contradicted by the import/export lines and by the printed five-year averages of the balance
CER_MISPRINTS = {("1916-1917", "maize", "balance"), ("1919-1920", "wheat", "balance"),
                 ("1920-1921", "wheat", "balance"), ("1920-1921", "maize", "balance"),
                 ("1926-1927", "semolina_pasta", "balance")}
# printed one line too high (above the Importation line); the balance confirms the line
CER_REALIGN = {("sgt1922", "1912-1913", "flour", "import")}
CER_DOC = {
    "census": "edition (each prints the last ten campaigns)",
    "table_id": "`cereals` (Céréales : a) Importation et exportation par campagne commerciale)",
    "gallica_ark": "Gallica volume ark", "source_page": "printed page number", "gallica_view": "Gallica view (fNNNN)",
    "year": "year in which the commercial campaign ends (campaign 1912-1913 -> 1913)",
    "campaign": "commercial campaign as printed (e.g. `1912-1913`)",
    "product": "`wheat`, `flour`, `semolina_groats`, `semolina_pasta`, `barley`, `oats`, `maize`",
    "product_fr": "line heading as printed",
    "flow": "`import`, `export`, `balance` (balance = import - export, printed with its sign: + = excess of "
            "imports, - = excess of exports)",
    "flow_fr": "Importation, Exportation, Balance",
    "measure": "`quantity`", "measure_fr": "quantité", "unit": "`quintals` (printed *quint*, metric quintals)",
    "value": "quantity as printed (» stored as 0); balances signed as printed",
    "flag": "empty, `total_mismatch` or `row_realigned` (see notes)",
}


def build_cereals(secs, write):
    recs, used, cells, avgs = [], [], {}, {}
    for s in secs:
        if s["table"] != "cereals":
            continue
        used.append(s)
        ed = s["ed"]
        for r in s["rows"]:
            prod, flow = r["label"].split(".") if "." in r["label"] else (r["label"], "all")
            for c, cell in r["cells"].items():
                if c.startswith("avg"):
                    avgs[(ed, prod, flow, c)] = cell.value
                    continue
                cells[(ed, prod, flow, c)] = cell.value
                flag = cell.flag
                if (c, prod, flow) in CER_MISPRINTS:
                    flag = "total_mismatch"
                elif (ed, c, prod, flow) in CER_REALIGN:
                    flag = "row_realigned"
                recs.append({"census": ed, "table_id": "cereals", "gallica_ark": s["ark"], "source_page": s["page"],
                             "gallica_view": s["view"], "year": int(c[5:]), "campaign": c, "product": prod,
                             "product_fr": CER_PRODUCT[prod], "flow": flow, "flow_fr": CER_FLOW[flow],
                             "measure": "quantity", "measure_fr": "quantité", "unit": "quintals",
                             "value": cell.value, "flag": flag})
    for (ed, prod, flow, c), b in sorted(cells.items()):
        if flow == "balance":
            i, e = cells[(ed, prod, "import", c)], cells[(ed, prod, "export", c)]
            if None not in (i, e):
                CHK.eq(T_CER, f"{ed} {c} {prod}: balance = import - export", i - e, b)
    for (ed, prod, flow, a), printed in sorted(avgs.items()):
        y0, y1 = int(a[3:7]), int(a[8:12])
        vals = [v for (e2, p2, f2, c), v in cells.items() if (e2, p2, f2) == (ed, prod, flow) and y0 <= int(c[5:]) <= y1]
        if len(vals) == y1 - y0 + 1 and None not in vals:
            CHK.eq(T_CER, f"{ed} {prod} {flow}: printed average {y0 - 1}-{y0}/{y1 - 1}-{y1} = mean of the years",
                   (sum(vals) / len(vals)).quantize(Decimal(1)), printed, tol=Decimal(1))
    kept, compared, diffs, n_ill = select_legible(recs, ["campaign", "product", "flow"], T_CER)
    kept.sort(key=lambda r: (r["year"], list(CER_PRODUCT).index(r["product"]), list(CER_FLOW).index(r["flow"])))
    fails = CHK.fail[T_CER]
    flagged = [f"{r['census']} {r['campaign']} {r['product']} {r['flow']} {r['flag']}" for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_CER], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE, value_type="count",
               illegible_printings_skipped=n_ill)
    if write:
        cols = COMMON + ["campaign", "product", "product_fr", "flow", "flow_fr", "measure", "measure_fr", "unit",
                         "value", "flag"]
        paras = [
            "Imports, exports and balance of cereals and cereal products by commercial campaign (quintals). Full "
            "printed title: *Céréales (blé dur et dérivés, blé tendre et dérivés, orge, avoine, maïs) : a) "
            "Importation et exportation par campagne commerciale*. Footnote (1) (translated): the sign + indicates "
            "the excess of imports over exports; the sign -, the excess of exports over imports. The balance line "
            "is printed and is stored as printed (signed), and also used as a check (balance = import - export). "
            "The three printed averages (*Moyenne des années*, two five-campaign and one ten-campaign average) were "
            "transcribed as checks and are not stored.",
            "Gutter: the fourth campaign of each spread lies against the binding. sgt1922 1915-1916 maize (three "
            "cells) and sgt1923 1916-1917 (whole column) have digits hidden in the fold and were typed `?`; sgt1923 "
            "flour export 1914-1915 has its first digit under an ink blot (`?`). Each of these campaigns is legible "
            "in another printing, from which it is stored (latest legible printing). sgt1922 prints the flour import "
            "of 1912-1913 (596.204) one line too high, above *Importation*; stored on the import line (the balance "
            "596.204 - 33.024 = 563.180 agrees), flagged `row_realigned`. sgt1925 (1918-1919), sgt1926 "
            "(1919-1920) and sgt1927 (1920-1921) print their binding column legibly.",
            "Explanation of the failed balance checks (each cell re-read on native-resolution crops of every printing; "
            "every one recurs identically in every printing of the campaign, up to six, each typed from its own "
            "image): maize 1916-1917 is printed *+ 16.720* in sgt1922-1926 while exports (18.663) exceed imports "
            "(1.943); the printed five-campaign averages of sgt1924 (+57.407, i.e. the mean with - 16.720) confirm the "
            "negative value, so the cell is flagged `total_mismatch` (printed sign kept). Wheat 1919-1920 (703 - 311.077, "
            "printed - 311.374), wheat 1920-1921 (printed 497.996 for 498.096) and maize 1920-1921 (463.985 for "
            "472.985): the printed averages of the balance that include these campaigns are higher by exactly "
            "(1.000 + 100) / 5 = 220 (wheat, sgt1922-1924 and again sgt1926 1916-17/1920-21 and sgt1927 "
            "1917-18/1921-22; the ten-campaign averages by 110) and 9.000 / 5 = 1.800 (maize, sgt1923, sgt1924 and "
            "sgt1927; sgt1922 2.400; the sgt1927 ten-campaign average by 900), i.e. they were "
            "computed from the correct balances; the three cells are flagged `total_mismatch` (printed value kept) "
            "in every printing. "
            "Flour 1920-1921 (850 for 855), semolina in pasta 1913-1914 (2.843 for 2.793) and 1915-1916 (2.099 for "
            "2.100): the import and export lines and the balance are each clearly printed and the averages do not "
            "decide; so nothing is flagged. The maize balance 1921-1922 is printed 8.673 by sgt1923 and sgt1925 "
            "(sgt1925 re-read at 3x zoom) and 8.678 by sgt1922, sgt1924, sgt1926 and sgt1927, which agrees with "
            "9.113 - 435; the value stored (sgt1927, rule 4) is the correct one. "
            "New in sgt1925-1927: semolina in pasta 1926-1927 (sgt1927) printed *+ 878* while 1.061 - 1.183 = "
            "-122, and the printed 1922-23/1926-27 and 1917-18/1926-27 balance averages (+515, -2.194) are lower "
            "by exactly 1.000 / 5 and 1.000 / 10, i.e. computed with -122: flagged `total_mismatch` (printed value "
            "kept). Semolina in groats 1925-1926 (sgt1926 and sgt1927): export 19.645 (clear in both printings) "
            "and balance -18.722, while 743 - 19.645 = -18.902; the sgt1926 export averages imply 19.465 "
            "(transposed digits, balance right), but the sgt1927 balance averages imply -18.902 (export right), so "
            "the two editions' averages point to different cells; not located, nothing flagged.",
            "Explanation of the remaining failed average checks (besides those explained above by the four flagged "
            "balances): the printed averages were evidently computed from figures "
            "differing slightly from the yearly lines (differences of a few units to a few hundred quintals on most "
            "lines, larger on balances, which the printer averaged from balances that do not always equal import - "
            "export). A few are grossly wrong (sgt1922 semolina in groats export 1912-13/1916-17 printed 55.405 "
            "where the five campaigns average 1.494; sgt1923 oats import 1918-19/1922-23 5.465 for 3.465; sgt1924 "
            "semolina in pasta export 1919-20/1923-24 3.090 for 6.091). The yearly cells concerned were re-read and "
            "stand as transcribed; averages are not stored, so nothing is flagged on their account. "
            "sgt1925-1927: the sgt1925 ten-campaign balance averages of semolina in groats, semolina in pasta and "
            "maize (29.254, -2.708, 86.044) equal the mean of the absolute values of the two printed five-campaign "
            "averages (the compiler ignored their signs); sgt1926 flour import and balance 1921-22/1925-26 are "
            "2.000 below the mean of the printed campaigns (10.000 on the sum), and its maize balance averages "
            "1916-17/1920-21 and 1916-17/1925-26 are 4.888 and 2.444 below that mean (24.440 on the sums), which no "
            "single campaign explains; sgt1927 barley import and balance averages differ by 9-18, "
            "oats import 1922-23/1926-27 by 70 (8.210 for 8.280); none of these locates a cell.",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_csv(T_CER, cols, kept)
        write_notes(T_CER, CHAPTER, SCRIPT, kept, cols, CER_DOC,
                    "Céréales : a) Importation et exportation par campagne commerciale",
                    "Cereals: imports and exports by commercial campaign", paras, CHK.n[T_CER], fails, compared,
                    diffs, coverage_lines(used),
                    "Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten campaigns (sgt1922 "
                    "1912-1913 to 1921-1922, sgt1923 to 1922-1923, ..., sgt1927 to 1926-1927); each campaign is stored "
                    "once, from the latest edition printing it legibly; every other printing is compared and the "
                    "differences listed below.",
                    "Unit: metric quintals, as printed. value_type: count (quantity).")
    return res


# ----------------------------------------------------------------- Céréales : b) stocks, c) consommation moyenne

T_CST = "commerce_cereals_stocks"
CST_PRODUCT = {"wheat": "Blés (1)", "barley": "Orge", "oats": "Avoine", "maize": "Maïs et sorgho",
               "olive_oil": "Huile d'olive"}
CST_MEASURE = {"production": ("Production", "thousand_quintals"),
               "campaign": ("Campagne commerciale consécutive", "thousand_quintals"),
               "surplus_grain": ("Excédent du grain", "thousand_quintals"),
               "surplus_flour": ("Excédent des farines et semoules", "thousand_quintals"),
               "remaining": ("Quantités restant dans le pays", "thousand_quintals"),
               "seed": ("Quantités prélevées pour les semences", "thousand_quintals"),
               "consumption": ("Quantités restant pour la consommation", "thousand_quintals"),
               "per_capita": ("Consommation par habitant", "kilograms_per_inhabitant"),
               "avg_consumption_total": ("Consommation moyenne totale", "quintals"),
               "avg_consumption_per_capita": ("Consommation moyenne par habitant", "kilograms_per_inhabitant")}
# printed average omits one year of the b) column (see notes)
CST_MISPRINTS = {("sgt1923", "maize", "avg_consumption_total"), ("sgt1927", "maize", "avg_consumption_total")}
CST_DOC = {
    "census": "edition the value is taken from (b: latest edition printing the harvest, rule 4; c: each edition "
              "prints its own ten-year period)",
    "table_id": "`cereals_stocks` (b) Stoks disponibles) or `cereals_consumption` (c) Consommation moyenne)",
    "gallica_ark": "Gallica volume ark", "source_page": "printed page number", "gallica_view": "Gallica view (fNNNN)",
    "year": "b: harvest year (Récolte); c: last year of the averaging period",
    "period": "b: harvest year; c: averaging period as printed (e.g. `1912-1921`)",
    "product": "`wheat`, `barley`, `oats`, `maize` (c) has no oats line)",
    "product_fr": "line heading as printed",
    "measure": "`production`, `campaign`, `remaining`, `seed`, `consumption` (b); `avg_consumption_total`, "
               "`avg_consumption_per_capita` (c)",
    "measure_fr": "column heading (translated column codes in the notes)",
    "unit": "`thousand_quintals` (b, printed *1.000 qt*), `quintals` (c total), `kilograms_per_inhabitant` (c per "
            "capita)",
    "value": "as printed; campaign signed as printed (+ = excess of imports, - = excess of exports)",
    "flag": "empty, `not_applicable` (per capita printed », not computed) or `total_mismatch` (see notes)",
}


def build_cereals_stocks(secs, write):
    recs, used, b = [], [], {}
    for s in secs:
        if s["table"] not in ("cereals_stocks", "cereals_consumption"):
            continue
        used.append(s)
        ed = s["ed"]
        for r in s["rows"]:
            if s["table"] == "cereals_stocks":
                y, prod = r["label"].split(".")
                if "-" in y:
                    yy = y[5:] if ed == "sgt1915" else y[:4]
                    year, period = int(yy), yy
                else:
                    year, period = int(y), y
            else:
                prod, period = r["label"], s["period"]
                year = int(period[5:])
            for c, cell in r["cells"].items():
                m = c if s["table"] == "cereals_stocks" else "avg_consumption_" + c
                if s["table"] == "cereals_stocks":
                    b[(ed, year, prod, c)] = cell.value
                unit = s.get("unit", CST_MEASURE[m][1]) if s["table"] == "cereals_consumption" and c == "total" else CST_MEASURE[m][1]
                recs.append({"census": ed, "table_id": s["table"], "gallica_ark": s["ark"], "source_page": s["page"],
                             "gallica_view": s["view"], "year": year, "period": period, "product": prod,
                             "product_fr": CST_PRODUCT[prod] if s["table"] == "cereals_stocks"
                             else {"wheat": "Blé (1)"}.get(prod, CST_PRODUCT[prod]),
                             "measure": m, "measure_fr": CST_MEASURE[m][0], "unit": unit,
                             "value": cell.value,
                             "flag": "total_mismatch" if (ed, prod, m) in CST_MISPRINTS else cell.flag})
    for (ed, y, prod, c), val in sorted(b.items()):
        if c == "remaining" and val is not None:
            if (ed, y, prod, "campaign") in b:
                CHK.eq(T_CST, f"{ed} {y} {prod}: production + campaign = remaining",
                       ssum([b[(ed, y, prod, "production")], b[(ed, y, prod, "campaign")]]), val)
            elif (ed, y, prod, "surplus_grain") in b:
                p, sd, sg, sf = b[(ed, y, prod, "production")], b[(ed, y, prod, "seed")], b[(ed, y, prod, "surplus_grain")], b[(ed, y, prod, "surplus_flour")]
                if None not in (p, sd, sg, sf):
                    CHK.eq(T_CST, f"{ed} {y} {prod}: production - seed + surplus_grain + surplus_flour = remaining",
                           p - sd + sg + sf, val)
        if c == "consumption" and val is not None:
            if (ed, y, prod, "remaining") in b:
                CHK.eq(T_CST, f"{ed} {y} {prod}: remaining - seed = consumption",
                       b[(ed, y, prod, "remaining")] - b[(ed, y, prod, "seed")], val)
            elif (ed, y, prod, "surplus_grain") in b:
                p, sd, sg, sf = b[(ed, y, prod, "production")], b[(ed, y, prod, "seed")], b[(ed, y, prod, "surplus_grain")], b[(ed, y, prod, "surplus_flour")]
                if None not in (p, sd, sg, sf):
                    CHK.eq(T_CST, f"{ed} {y} {prod}: production - seed + surplus_grain + surplus_flour = consumption",
                           p - sd + sg + sf, val)
    for r in recs:
        if r["measure"] == "avg_consumption_total" and r["value"] is not None:
            y0, y1 = int(r["period"][:4]), int(r["period"][5:])
            if r["unit"] == "thousand_quintals":
                vals = [b[(r["census"], y, r["product"], "consumption")] if (r["census"], y, r["product"], "consumption") in b
                        else b[(r["census"], y, r["product"], "remaining")]
                        for y in range(y0, y1)
                        if (r["census"], y, r["product"], "consumption") in b or (r["census"], y, r["product"], "remaining") in b]
                if len(vals) == y1 - y0 and None not in vals:
                    CHK.eq(T_CST, f"{r['census']} {r['product']}: average consumption {r['period']} = mean of the b) "
                           f"consumption column", (sum(vals) / len(vals)).quantize(Decimal(1)), r["value"],
                           tol=Decimal(1))
            else:
                vals = [b[(r["census"], y, r["product"], "consumption")] for y in range(y0, y1 + 1)
                        if (r["census"], y, r["product"], "consumption") in b]
                if len(vals) == y1 - y0 + 1 and None not in vals:
                    CHK.eq(T_CST, f"{r['census']} {r['product']}: average consumption {r['period']} = mean of the b) "
                           f"consumption column x 1000", sum(vals) * 1000 / len(vals), r["value"])
    kept, compared, diffs, n_ill = select_legible(recs, ["table_id", "period", "product", "measure"], T_CST)
    kept.sort(key=lambda r: (r["table_id"] != "cereals_stocks", r["year"], list(CST_PRODUCT).index(r["product"]),
                             list(CST_MEASURE).index(r["measure"])))
    fails = CHK.fail[T_CST]
    flagged = [f"{r['census']} {r['period']} {r['product']} {r['measure']} {r['flag']}" for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_CST], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE, value_type="count",
               illegible_printings_skipped=n_ill)
    if write:
        cols = COMMON + ["period", "product", "product_fr", "measure", "measure_fr", "unit", "value", "flag"]
        paras = [
            "Cereal stocks available after each harvest and average consumption. Full printed titles: *Céréales : "
            "b) Stoks disponibles* (two-page spread) and *c) Consommation moyenne des années 1912 à 1921* (sgt1922; "
            "sgt1923 *1913 à 1922*, sgt1924 *1914-1923*, sgt1925 *1915-1924*, sgt1926 *1916 à 1925*, sgt1927 "
            "*1917 à 1926*; sgt1925-1927 print the maize line *Maïs et sorgho*). Footnotes (translated): (1) wheat includes flours and "
            "semolinas, counted as the corresponding weight of grain; (2) the sign + indicates the excess of imports "
            "over exports, the sign -, the excess of exports over imports; (3) seed not included.",
            "Column codes of b) (all in thousands of quintals): `production` = Production; `campaign` = Campagne "
            "commerciale consécutive (net trade of the commercial campaign following the harvest, signed); "
            "`remaining` = Quantités restant dans le pays; `seed` = Quantités prélevées pour les semences; "
            "`consumption` = Quantités restant pour la consommation. The identities production + campaign = "
            "remaining and remaining - seed = consumption are checks (all values are stored as printed). The c) "
            "totals are checked against the mean of the b) consumption column of the same edition (x 1000).",
            "c) prints a per-capita figure for wheat only; the barley and maize cells are printed » (no figure "
            "computed) and are stored as NA with flag `not_applicable` rather than 0.",
            "sgt1923 labels its last harvest *1923* (f901); the sequence runs 1913-1921 then 1923 and sgt1924 prints "
            "the same four lines under 1922 (and different ones under 1923), so the label is a misprint and the "
            "lines were transcribed as harvest 1922 (stored from sgt1924 under rule 4 in any case).",
            "Explanation of the failed checks (cells re-read on native-resolution crops of f410-411, f900-901 and "
            "f1404-1405; each recurs identically in every printing of the harvest, each typed from its own "
            "image). Oats 1916 "
            "(360 - 277 = 83, printed remaining 93) and oats 1919 (450 - 318 = 132, printed 148): the campaign "
            "figures agree with the a) table (`commerce_cereals_balance`, oats balance 1916-1917 -277.087 and "
            "1919-1920 -317.983 quintals) and remaining - seed = consumption holds (93 - 42 = 51, 148 - 38 = 110), "
            "so either the production or the remaining-and-consumption figures are misprinted; the table does not "
            "decide which, so nothing is flagged. sgt1923 c) maize total is printed 138.200 quintals while the ten "
            "harvests 1913-1922 average 154.700; 138.200 is the sum of the nine harvests 1914-1922 (1.382 thousand "
            "quintals) divided by ten, i.e. the 1913 line (165) was left out. sgt1924 (141.900) and sgt1922 "
            "(215.600) agree with their columns. The printed value is kept and flagged `total_mismatch`. "
            "sgt1925-1927: oats 1916 (sgt1925, sgt1926) and oats 1919 (all three) repeat the failures above. "
            "Wheat 1924: sgt1925 prints production 2.710, campaign +135, remaining 2.845, which closes the "
            "identity, and +135 (thousand quintals) agrees with the a) 1924-1925 balances of wheat (+35.358), flour "
            "(+70.397) and semolina (+2.990 quintals) counted in grain; sgt1926 prints the campaign +531 (digits "
            "transposed; 2.710 + 531 = 3.241 against 2.845), and sgt1927 prints +531 and a production whose third "
            "digit is broken, read 2.740. The seed and consumption columns agree with the remaining 2.845 in all "
            "three. The sgt1926 and sgt1927 campaign and the sgt1927 production are passed over (`PASS_OVER`): "
            "the 1924 production is stored from sgt1926 (2.710) and the campaign from sgt1925 (+135). "
            "c) sgt1926 maize total 137.500 against the mean of its b) consumption column, 137.700 (the column is "
            "in thousands of quintals, so a rounding difference; not flagged); sgt1927 maize total printed 115.800 "
            "while the column gives 155.800 (second digit misprinted): flagged `total_mismatch`. sgt1927 barley "
            "campaign 1918 is printed with a broken leading 1 ('! 070'), read -1.070 (2.850 - 1.780).",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_csv(T_CST, cols, kept)
        write_notes(T_CST, CHAPTER, SCRIPT, kept, cols, CST_DOC,
                    "Céréales : b) Stoks disponibles ; c) Consommation moyenne",
                    "Cereals: available stocks and average consumption", paras, CHK.n[T_CST], fails, compared,
                    diffs, coverage_lines(used),
                    "Selection (SPEC_ADDENDUM rule 4): b) each edition prints the last ten harvests (sgt1922 "
                    "1912-1921, sgt1923 1913-1922, ..., sgt1927 1917-1926); each harvest is stored once, from the "
                    "latest edition printing it (except the 1924 wheat cells passed over, see above); every other "
                    "printing is compared and differences listed below. c) each edition prints a different "
                    "ten-year average; all six are stored.",
                    "Units: thousands of quintals (b), quintals and kilograms per inhabitant (c), as printed; "
                    "value_type: count (quantity).")
    return res


# ----------------------------------------------------------------- Huile d'olive et vins : a) b) c)

T_OW = "commerce_oil_wine_balance"
OW_PRODUCT = {"olive_oil": "Huile d'olive", "wine": "Vins"}
OW_MEASURE = {"import": "Importation", "export": "Exportation", "balance": "Balance",
              "production": "Production", "campaign": "Campagne commerciale consécutive",
              "remaining": "Quantités restant dans le pays",
              "avg_consumption_total": "Consommation moyenne totale",
              "avg_consumption_per_capita": "Consommation moyenne par habitant"}
OW_UNIT = {("olive_oil", "ab"): "thousand_quintals", ("wine", "ab"): "thousand_hectolitres",
           ("olive_oil", "total"): "kilograms", ("wine", "total"): "hectolitres",
           ("olive_oil", "per_capita"): "kilograms_per_inhabitant", ("wine", "per_capita"): "litres_per_inhabitant"}
OW_DOC = {
    "census": "edition the value is taken from (a, b: latest edition printing the campaign or harvest, rule 4; "
              "c: each edition prints its own ten-year average)",
    "table_id": "`oil_wine_trade` (a) Importation et exportation par campagne commerciale), `oil_wine_stocks` "
                "(b) Stoks disponibles) or `oil_wine_consumption` (c) Consommation moyenne)",
    "gallica_ark": "Gallica volume ark", "source_page": "printed page number", "gallica_view": "Gallica view (fNNNN)",
    "year": "a: first year of the campaign; b: harvest year; c: last year of the averaging period",
    "period": "a: commercial campaign (e.g. `1912-1913`); b: harvest year (Récolte); c: averaging period as printed",
    "product": "`olive_oil` or `wine`", "product_fr": "line heading as printed",
    "measure": "`import`, `export`, `balance` (a); `production`, `campaign`, `remaining` (b); "
               "`avg_consumption_total`, `avg_consumption_per_capita` (c)",
    "measure_fr": "line or column heading as printed",
    "unit": "`thousand_quintals` (oil a, b), `thousand_hectolitres` (wine a, b), `kilograms`, `hectolitres`, "
            "`kilograms_per_inhabitant`, `litres_per_inhabitant` (c), as printed",
    "value": "as printed; balance and campaign signed (+ = excess of imports, - = excess of exports)",
    "flag": "empty or `row_realigned` (see notes)",
}


# b) wine, sgt1925-1927: the figure lines of the first page are printed one row out of step with the year labels
# (the five lines of sgt1925 f476 read, labels 1915-1919, the harvests 1919, 1915, 1916, 1917, 1918; sgt1926
# f986 labels 1916-1919 hold 1915-1918 and 1919 is not printed; sgt1927 f448 labels 1917-1919 hold 1916-1918).
# sgt1922-1924 and the agriculture chapter's wine production (125.000, 450.000, 432.200, 608.106, 444.157 hl for
# 1915-1919) fix the true years. (edition, product, printed label) -> harvest; stored realigned, `row_realigned`.
OW_REALIGN = {("sgt1925", "wine", 1915): 1919, ("sgt1925", "wine", 1916): 1915, ("sgt1925", "wine", 1917): 1916,
              ("sgt1925", "wine", 1918): 1917, ("sgt1925", "wine", 1919): 1918,
              ("sgt1926", "wine", 1916): 1915, ("sgt1926", "wine", 1917): 1916, ("sgt1926", "wine", 1918): 1917,
              ("sgt1926", "wine", 1919): 1918,
              ("sgt1927", "wine", 1917): 1916, ("sgt1927", "wine", 1918): 1917, ("sgt1927", "wine", 1919): 1918,
              ("sgt1928", "wine", 1918): 1917, ("sgt1928", "wine", 1919): 1918,
              ("sgt1929", "wine", 1919): 1918}
# printings misprinted in the latest edition and passed over in the selection (checked, compared in the notes):
# sgt1927 f447 olive oil 1922 production printed 480 (480 - 137 = 343, remaining printed 43); sgt1923-1926 print 180.
OW_SKIP = {("sgt1927", "olive_oil", "production", 1922)}


def build_oil_wine(secs, write):
    recs, used, a, b, avgs, bp = [], [], {}, {}, {}, {}
    for s in secs:
        if not s["table"].startswith("oil_wine_"):
            continue
        used.append(s)
        ed, prod, tab = s["ed"], s["product"], s["table"]
        for r in s["rows"]:
            for c, cell in r["cells"].items():
                if tab == "oil_wine_trade":
                    if c.startswith("avg"):
                        avgs[(ed, prod, r["label"], c)] = cell.value
                        continue
                    m, period, year, unit = r["label"], c, int(c[:4]), OW_UNIT[(prod, "ab")]
                    a[(ed, prod, m, year)] = cell.value
                elif tab == "oil_wine_stocks":
                    year = OW_REALIGN.get((ed, prod, int(r["label"])), int(r["label"]))
                    m, period, unit = c, str(year), OW_UNIT[(prod, "ab")]
                    b[(ed, prod, m, year)] = cell.value
                    bp[(ed, prod, m, int(r["label"]))] = cell.value   # as printed (c) is computed from it)
                    if (ed, prod, m, year) in OW_SKIP:
                        continue
                else:
                    m, period, year = "avg_consumption_" + c, s["period"], int(s["period"][5:])
                    unit = s.get("unit", OW_UNIT[(prod, c)]) if c == "total" else OW_UNIT[(prod, c)]
                recs.append({"census": ed, "table_id": tab, "gallica_ark": s["ark"], "source_page": s["page"],
                             "gallica_view": s["view"], "year": year, "period": period, "product": prod,
                             "product_fr": OW_PRODUCT[prod], "measure": m, "measure_fr": OW_MEASURE[m],
                             "unit": unit, "value": cell.value,
                             "flag": cell.flag or ("row_realigned" if tab == "oil_wine_stocks" and
                                                   (ed, prod, int(r["label"])) in OW_REALIGN else "")})
    for (ed, prod, m, y), v in sorted(a.items()):
        if m == "balance":
            CHK.eq(T_OW, f"{ed} {prod} {y}-{y + 1}: balance = import - export",
                   a[(ed, prod, "import", y)] - a[(ed, prod, "export", y)], v)
    for (ed, prod, m, c), printed in sorted(avgs.items()):
        y0, y1 = int(c[3:7]) - 1, int(c[8:12]) - 1
        vals = [a[(ed, prod, m, y)] for y in range(y0, y1 + 1)]
        CHK.eq(T_OW, f"{ed} {prod} {m}: printed average {y0}-{y0 + 1}/{y1}-{y1 + 1} = mean of the campaigns",
               sum(vals) / len(vals), printed, tol=Decimal(1))
    for (ed, prod, m, y), v in sorted(b.items()):
        if m == "remaining":
            CHK.eq(T_OW, f"{ed} {prod} {y}: production + campaign = remaining",
                   b[(ed, prod, "production", y)] + b[(ed, prod, "campaign", y)], v)
        if m == "campaign" and (ed, prod, "balance", y) in a:
            CHK.eq(T_OW, f"{ed} {prod} {y}: b) campaign = a) balance {y}-{y + 1}", a[(ed, prod, "balance", y)], v)
    for r in recs:
        if r["measure"] == "avg_consumption_total" and r["value"] is not None:
            y0, y1 = int(r["period"][:4]), int(r["period"][5:])
            if r["unit"] in ("thousand_quintals", "thousand_hectolitres"):
                yrs = [y for y in range(y0, y1) if (r["census"], r["product"], "remaining", y) in bp]
                vals = [bp[(r["census"], r["product"], "remaining", y)] for y in yrs]
                if len(vals) == y1 - y0 and None not in vals:
                    CHK.eq(T_OW, f"{r['census']} {r['product']}: average consumption {r['period']} = mean of the b) "
                           f"remaining column, in {r['unit']}", (sum(vals) / len(vals)).quantize(Decimal(1)),
                           r["value"], tol=Decimal(1))
            else:
                vals = [bp[(r["census"], r["product"], "remaining", y)] for y in range(y0, y1 + 1)]
                mult = 100000 if r["product"] == "olive_oil" else 1000
                CHK.eq(T_OW, f"{r['census']} {r['product']}: average consumption {r['period']} = mean of the b) "
                       f"remaining column, in {r['unit']}", sum(vals) * mult / len(vals), r["value"])
    kept, compared, diffs, n_ill = select_legible(recs, ["table_id", "product", "period", "measure"], T_OW)
    kept.sort(key=lambda r: (list(OW_PRODUCT).index(r["product"]),
                             ["oil_wine_trade", "oil_wine_stocks", "oil_wine_consumption"].index(r["table_id"]),
                             r["year"], list(OW_MEASURE).index(r["measure"])))
    fails = CHK.fail[T_OW]
    flagged = [f"{r['census']} {r['period']} {r['product']} {r['measure']} {r['flag']}" for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_OW], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE, value_type="count",
               illegible_printings_skipped=n_ill)
    if write:
        cols = COMMON + ["period", "product", "product_fr", "measure", "measure_fr", "unit", "value", "flag"]
        paras = [
            "Olive oil and wine: imports and exports by commercial campaign, stocks available after each harvest, "
            "and average consumption. Printed titles: *Huile d'olive (1)* and *Vins*, each with *a) Importation et "
            "exportation par campagne commerciale*, *b) Stoks disponibles* and *c) Consommation moyenne des années "
            "1912 à 1921* (sgt1922; each later edition one year later, sgt1927 1917 à 1926). Footnotes (translated): olive oil "
            "(1) not including oils and *grignons* (pomace); wine a) (1) exports include those of the Navy; the "
            "sign + indicates the excess of imports over exports, the sign -, the excess of exports over imports; "
            "olive oil b) (1) the harvest considered is the one beginning at the end of the year and continuing "
            "into the first months of the next; wine c) (2) Muslims and Jews not included (per capita figure).",
            "a) and b) are printed in thousands of quintals (oil) and thousands of hectolitres (wine); the balance "
            "line (a) and the campaign column (b) are stored signed as printed and also used as checks (balance = "
            "import - export; production + campaign = remaining; b) campaign of harvest Y = a) balance of campaign "
            "Y-(Y+1)). The c) totals are checked against the mean of the b) *remaining* column of the same edition "
            "(1.000 quintals = 100.000 kg; 1.000 hl = 1.000 hl). The three printed averages of a) (*Moyenne des "
            "années*) were transcribed as checks (tolerance 1) and are not stored. Printed » = 0. sgt1922 prints "
            "the oil per capita figure as *7,046* (kilograms, decimal comma); sgt1923 and sgt1924 print 7; sgt1925-1927 "
            "again print three decimals (7,364, 8,214, 7,443).",
            "Explanation of the failed checks (cells re-read on native-resolution crops of f412-415, f902-905, "
            "f1406-1409, f474-477, f984-987 and f446-449; each line typed separately from its own edition's "
            "images). Olive oil 1919: production 165, "
            "campaign - 20, remaining printed 135 (165 - 20 = 145), identically in all six editions; the campaign "
            "agrees with a) (1919-1920 export 20) and the printed c) totals (14.590.000, 14.530.000, 14.680.000 kg) "
            "agree with the remaining column as printed (135), so the production figure (or the remaining figure "
            "from which consumption was computed) is misprinted; the table does not decide which, nothing flagged. "
            "Wine 1916: production 450, campaign - 212, remaining printed 288 (450 - 212 = 238), in all six "
            "editions; sgt1923 and sgt1924 c) totals agree with 288, so the same remark applies. sgt1922 wine c) "
            "total printed 218.800 hl while the ten remaining figures 1912-1921 average 226.000 (221.000 with 238 "
            "for 1916): not explained by any single cell, kept as printed. Failed average checks (three, all "
            "sgt1923 olive oil): the import average 1913-14/1917-18 is printed 1 and the ten-campaign import "
            "average 0, while the campaigns (1, 6, 4, 1, », all re-read, and printed identically in sgt1922 and "
            "sgt1924) average 2,4 and 1,2; the balance average 1913-14/1917-18 (printed - 128) equals the printed "
            "export average 129 minus that import average 1, so the printer averaged a different import figure; the "
            "yearly cells stand. No figure is flagged since averages are not stored.",
            "Wine b), sgt1925-1927: the five figure lines of the first page are printed one row out of step with "
            "the harvest labels. sgt1925 f476 prints, against the labels 1915-1919, the lines of the harvests 1919, "
            "1915, 1916, 1917 and 1918; sgt1926 f986 prints the 1915-1918 lines against the labels 1916-1919 (the "
            "1919 line is not printed); sgt1927 f448 prints the 1916-1918 lines against 1917-1919. The harvests "
            "are fixed by sgt1922-1924 and by the wine production of the agriculture chapter (125.000, 450.000, "
            "432.200, 608.106 and 444.157 hl for 1915-1919), and the realigned campaign column then agrees with a) "
            "in every edition. These printings are stored under their true harvest, flagged `row_realigned`; c) "
            "was checked against the remaining column as printed.",
            "Olive oil b) 1922: sgt1927 f447 prints the production 480 (re-read on a zoomed crop) where sgt1923-"
            "1926 print 180; 480 - 137 = 343 against the printed remaining 43, while 180 - 137 = 43. The sgt1927 "
            "printing is taken as a misprint and passed over: the 1922 production is stored from sgt1926 (180).",
            "Survey of the whole chapter: `commerce_survey.md`.",
        ]
        write_csv(T_OW, cols, kept)
        write_notes(T_OW, CHAPTER, SCRIPT, kept, cols, OW_DOC,
                    "Huile d'olive ; Vins : a) Importation et exportation par campagne commerciale ; b) Stoks "
                    "disponibles ; c) Consommation moyenne",
                    "Olive oil and wine: imports and exports by commercial campaign, available stocks and average "
                    "consumption", paras, CHK.n[T_OW], fails, compared, diffs, coverage_lines(used),
                    "Selection (SPEC_ADDENDUM rule 4): a) and b) each edition prints the last ten campaigns or "
                    "harvests; each is stored once, from the latest edition printing it; every other printing is "
                    "compared and differences listed below. c) each edition prints a different ten-year average; "
                    "all are stored (one per edition).",
                    "Units as printed (see `unit`); value_type: count (quantity).")
    return res


T_PRI = "commerce_prices"
PRI_MARKET = {"tunis": "Place de Tunis", "sousse": "Place de Sousse", "sfax": "Place de Sfax",
              "bizerte": "Place de Bizerte"}
# column code -> (product, product_fr as printed, unit as printed)
_KG, _Q = "francs_per_kilogram", "francs_per_quintal"
PRI_PRODUCT = {
    "beef": ("beef_live", "Bœuf, sur pied", _KG), "veal": ("veal_live", "Veau, sur pied", _KG),
    "mutton": ("mutton_live", "Mouton, sur pied", _KG), "pork": ("pork_live", "Porc, sur pied", _KG),
    "beef_slaughtered": ("beef_slaughtered", "Bœuf, viande abattue", _KG),
    "veal_slaughtered": ("veal_slaughtered", "Veau, viande abattue", _KG),
    "mutton_slaughtered": ("mutton_slaughtered", "Mouton, viande abattue", _KG),
    "pork_slaughtered": ("pork_slaughtered", "Porc, viande abattue", _KG),
    "beef_cat1": ("beef_cat1", "Bœuf, 1re catégorie", _KG),
    "beef_cat2": ("beef_cat2", "Bœuf, 2e catégorie", _KG),
    "beef_cat3": ("beef_cat3", "Bœuf, 3e catégorie", _KG),
    "mutton_cat1": ("mutton_cat1", "Mouton, 1re catégorie", _KG),
    "mutton_cat2": ("mutton_cat2", "Mouton, 2e catégorie", _KG),
    "lamb": ("lamb", "Agneau", _KG),
    "beef_fillet": ("beef_fillet", "Bœuf, 1re catégorie, filets", _KG),
    "beef_sirloin": ("beef_sirloin", "Bœuf, 1re catégorie, aloyaux", _KG),
    "beef_thigh": ("beef_thigh", "Bœuf, 1re catégorie, cuisses", _KG),
    "beef_rib": ("beef_rib", "Bœuf, 1re catégorie, côtes", _KG),
    "beef_breast_neck": ("beef_breast_neck", "Bœuf, 2e catégorie, poitrine et collier", _KG),
    "beef_shoulder": ("beef_shoulder", "Bœuf, 2e catégorie, épaules", _KG),
    "beef_short_rib": ("beef_short_rib", "Bœuf, 2e catégorie, plats de côtes", _KG),
    "veal_flank": ("veal_flank", "Veau, 1re catégorie, pans", _KG),
    "veal_leg": ("veal_leg", "Veau, 1re catégorie, cuisseaux", _KG),
    "veal_rack": ("veal_rack", "Veau, 1re catégorie, carrés", _KG),
    "veal_loin": ("veal_loin", "Veau, 2e catégorie, longes", _KG),
    "veal_shoulder": ("veal_shoulder", "Veau, 2e catégorie, épaules", _KG),
    "veal_breast": ("veal_breast", "Veau, 2e catégorie, poitrines", _KG),
    "mutton_leg": ("mutton_leg", "Mouton, 1re catégorie, gigots", _KG),
    "mutton_rack": ("mutton_rack", "Mouton, 1re catégorie, carrés", _KG),
    "mutton_fillet": ("mutton_fillet", "Mouton, 1re catégorie, filets", _KG),
    "mutton_breast_neck": ("mutton_breast_neck", "Mouton, 2e catégorie, poitrine et collets", _KG),
    "mutton_scrag": ("mutton_scrag", "Mouton, 2e catégorie, bas carrés", _KG),
    "mutton_shoulder": ("mutton_shoulder", "Mouton, 2e catégorie, épaules", _KG),
    "pork_fillet": ("pork_fillet", "Porc, 1re catégorie, filets", _KG),
    "pork_loin": ("pork_loin", "Porc, 1re catégorie, reins", _KG),
    "pork_ham": ("pork_ham", "Porc, 1re catégorie, jambons", _KG),
    "pork_belly": ("pork_belly", "Porc, 1re catégorie, poitrine", _KG),
    "pork_shoulder": ("pork_shoulder", "Porc, 2e catégorie, épaules", _KG),
    "pork_chine": ("pork_chine", "Porc, 2e catégorie, échine", _KG),
    "pork_head": ("pork_head", "Porc, 2e catégorie, tête", _KG),
    "cattle_hides": ("cattle_hides", "Peaux de bœuf", _Q),
    "sheep_skins": ("sheep_skins", "Peaux de mouton", "francs_per_piece"),
    "goat_skins": ("goat_skins", "Peaux de chèvre", "francs_per_piece"),
    "greasy_wool": ("greasy_wool", "Laines en suint", _Q),
    "eggs": ("eggs", "Œufs", "francs_per_hundred"),
    "durum_wheat_machine": ("durum_wheat_machine", "Blé dur (machine)", _Q),
    "durum_wheat": ("durum_wheat", "Blé dur", _Q), "soft_wheat": ("soft_wheat", "Blé tendre", _Q),
    "barley": ("barley", "Orge", _Q), "oats": ("oats", "Avoine", _Q), "maize": ("maize", "Maïs", _Q),
    "daris": ("daris", "Daris (sorgho blanc)", _Q), "broad_beans": ("broad_beans", "Fèves et fèverolles", _Q),
    "chickpeas": ("chickpeas", "Pois chiches", _Q), "linseed": ("linseed", "Graines de lin", _Q),
    "oil_first_press": ("olive_oil_first_pressing", "Huile d'olive, 1re pression", _Q),
    "oil_second_press": ("olive_oil_second_pressing", "Huile d'olive, 2e pression", _Q),
    "oil_edikh": ("olive_oil_edikh", "Huile d'olive, Edikh", _Q),
    "oil_masri_lampante": ("olive_oil_masri_lampante", "Huile d'olive, masri lampante", _Q),
    "pomace_oil": ("pomace_oil", "Huile de grignons", _Q),
    "green_soap": ("green_soap", "Savon vert", _Q),
    "white_soap": ("white_soap", "Savon blanc", _Q),
    "red_wine_deg": ("red_wine", "Vin rouge", "francs_per_degree"),
    "red_wine_hl": ("red_wine", "Vin rouge", "francs_per_hectolitre"),
    "white_wine_deg": ("white_wine", "Vin blanc", "francs_per_degree"),
    "white_wine_hl": ("white_wine", "Vin blanc", "francs_per_hectolitre"),
    "beef_q": ("beef_live", "Bœuf, sur pied", _Q),
    "mutton_q": ("mutton_live", "Mouton, sur pied", _Q),
    "pork_q": ("pork_live", "Porc, sur pied", _Q),
    "sheep_skins_q": ("sheep_skins", "Peaux de mouton", _Q),
    "goat_skins_doz": ("goat_skins", "Peaux de chèvre", "francs_per_dozen"),
    "goat_skins_q": ("goat_skins", "Peaux sèches de chèvre", _Q),
    "fodder": ("fodder", "Fourrages", _Q),
    "straw": ("straw", "Paille", _Q),
}
PRI_MEASURE = {"min": ("minimum", "minimum"), "max": ("maximum", "maximum"), "avg": ("average", "moyenne")}
PRI_TABLE = {"prices_live": "Animaux (viande sur pied)",
             "prices_retail": "Prix moyen mensuel du kilogr. de viande au détail par catégories et par espèces",
             "prices_wholesale": "Prix du kilog de viande par espèces et par catégories, à Tunis (Prix d'achat à la cheville ou prix de revient à l'étal)",
             "prices_animal_products": "Dépouilles et produits animaux (peaux, laine en suint et œufs)",
             "prices_cereals": "Céréales (blé; orge; avoine; maïs; sorgho; fèves, pois chiches; graine de lin)",
             "prices_oils": "Huiles végétales (huile d'olive; huile de grignons)", "prices_wine": "Vins"}
PRI_MOYEN = {"prices_live"}  # average column headed 'moyen' (elsewhere 'moyenne')
PRI_MOYEN_ED = (
    {(ed, "sfax", "oil_masri_lampante") for ed in EDITIONS_DONE if ed != "sgt1919"}
    | {("sgt1931", "sfax", p) for p in ("oil_first_press", "oil_second_press", "oil_edikh", "oil_masri_lampante")}
)
PRI_LABEL_ED = {("sgt1924", "veal_leg"): "Veau, 1re catégorie, cuissots"}
# cells printed with their hundreds digit missing (located by the minimum / average / maximum of the line)
PRI_MISPRINTS = {
    ("sgt1924", "durum_wheat", 12, "min"): "printed '1 38'; the maximum 146,25 and average 142,10 imply 138",
    ("sgt1924", "soft_wheat", 12, "max"): "printed '1 31'; the minimum 125,50 and average 128,25 imply 131",
    ("sgt1926", "pork", 12, "max"): "printed '17 35'; the minimum 5,37 and average 6,36 imply 7,35",
    ("sgt1938", "daris", 3, "max"): "printed '11 ,60' (dropped units digit; minimum is 113,80)",
}
PRI_DOC = {
    "census": "edition (each prints one year, its reference year; no overlap)",
    "table_id": "`prices_live`, `prices_retail`, `prices_animal_products`, `prices_cereals`, `prices_oils`, "
                "`prices_wine` (sub-tables of *Mercuriales*)",
    "gallica_ark": "Gallica volume ark", "source_page": "printed page number", "gallica_view": "Gallica view (fNNNN)",
    "year": "reference year of the edition (not printed in the heading: 1922 to 1927)",
    "month": "month, 1-12 (printed Janvier ... Décembre)",
    "market": "`tunis`, `sousse`, `sfax`", "market_fr": "as printed (Place de ...)",
    "product": "product code (live animal, cut of meat, hide, cereal, oil, wine)",
    "product_fr": "column headings as printed, joined with commas",
    "measure": "`minimum`, `maximum`, `average` (retail meat: average only)",
    "measure_fr": "column heading as printed (retail meat: prix moyen mensuel)",
    "unit": "`francs_per_kilogram`, `francs_per_quintal`, `francs_per_piece`, `francs_per_hundred` (eggs), "
            "`francs_per_degree`, `francs_per_hectolitre` (wine), as printed",
    "value": "price in francs, with centimes (printed '1 35' = 1.35; » in the centimes column = .00)",
    "flag": "empty, `not_applicable` (printed — (1) *Aucune transaction* / *Sans affaires*), `illegible` or "
            "`total_mismatch` (see notes)",
}


PRI_PARAS = [
    "Market prices (*Mercuriales*) for the reference year of each edition (the heading prints no year: sgt1922 "
    "1922, sgt1923 1923, ..., sgt1927 1927; consecutive editions do not overlap). Sub-tables (table_id): `prices_live` "
    "*Animaux (Viande sur pied et viande abattue)*, live weight per kg, minimum / maximum / moyen; `prices_retail` "
    "*Prix moyen mensuel du kilogr. de viande au détail par catégories et par espèces* (beef, veal, mutton, pork "
    "by cut and category; one monthly average per cut); `prices_animal_products` *Dépouilles et produits animaux* "
    "(cattle hides per quintal, sheep and goat skins per piece, greasy wool per quintal, eggs per hundred); "
    "`prices_cereals` *Céréales* (prices per quintal: the unit is not printed in this sub-table; stored as "
    "`francs_per_quintal`, the usual unit of the Tunis cereal market and consistent with the magnitudes); "
    "`prices_oils` *Huiles végétales* a) Tunis, b) Sousse, c) Sfax, per quintal; `prices_wine` *Vins*, Tunis, per "
    "degree and (sgt1922 only) per hectolitre. All markets are *Place de Tunis* unless stated (`market`).",
    "Content differs between editions: sgt1922 prints live veal, eggs, chickpeas and the wine price per hectolitre; "
    "sgt1923 and sgt1924 do not (their live-animal table has beef, mutton and pork; the beef 'moyen' column "
    "lies against the binding and is repeated, cut, at the edge of the facing page). Products are stored only for "
    "the editions that print them. sgt1925-1927 print the sub-tables of sgt1924 (no eggs), with *Blé tendre* "
    "before *Blé dur*, the veal and mutton 2e catégorie retail cuts in another order (sgt1926, sgt1927) and, in "
    "sgt1927, a single *Cours moyen* per oil at Sfax (stored as the average); columns are coded by their printed "
    "headings, so the codes are unchanged.",
    "Values: francs with centimes ('1 35' = 1,35; '2 »' = 2,00), stored with two decimals. A dash with footnote "
    "(1) *Aucune transaction* / *Sans affaires* (sgt1922), or a lone » with footnote (») *Aucune transaction* / "
    "*Sans affaires* (sgt1923-1927), means no transaction that month: stored empty, flag `not_applicable` (so "
    "are sgt1925 pork retail May-August, sgt1925 Sfax oils December and sgt1926 Sfax oils June-September, "
    "printed » in every column). "
    "Daris (white sorghum): every edition prints the three headings as *maximum | minimum | moyenne*, but the "
    "first column is always the lower; stored as `minimum` / `maximum` by position, `measure_fr` keeping the "
    "printed heading.",
    "Gutter cells (binding): sgt1923 beef live average November and cattle-hide average September and November: "
    "centimes cut, stored empty with flag `illegible`; sgt1923 retail veal *longes* (2e catégorie): the whole "
    "column lies in the binding (only the » of some centimes visible), stored `illegible`. sgt1923 oats minimum: "
    "the tens digit is partly cut; read from its visible remnant, each reading agreeing with the printed maximum "
    "and average. The remaining gutter columns (sgt1922 veal carrés / longes, oats and maize; sgt1923 veal "
    "carrés, barley average; sgt1924 veal carrés, barley average; sgt1925 veal carrés and longes, hide and barley "
    "averages, oats minimum; sgt1927 veal carrés, oats minimum) were read on the crops of both facing pages.",
    "Checks: on every line with minimum, maximum and average, minimum <= average <= maximum (the average is not "
    "always the midpoint, so no stricter check is made). Explanation of the failed checks (all cells re-read on "
    "native-resolution crops; the printed values are kept): sgt1922 Sfax masri lampante February, average printed "
    "236,25 between 202,50 and 210 (probably 206,25); sgt1922 cattle hides August, maximum printed 48 (probably "
    "248); sgt1923 daris November, average 58,75 below the minimum 59,25 (probably 59,75); sgt1923 durum wheat July "
    "average 71,35 (74,80-77,90, probably 76,35) and September average 79,10 (71,25-77; probably 74,10); sgt1923 "
    "greasy wool September, average 453,75 (463,75-543,75, probably 503,75); sgt1923 Tunis first-pressing oil "
    "October, average 349,35 (475-483,75, probably 479,35); sgt1924 Sfax second-pressing oil April, average "
    "675,30 above the maximum 673,10 (probably 670,30); sgt1924 barley May, average 68,50 (57,50-59,50, probably "
    "58,50); sgt1924 cattle hides September, average 568,75 above the maximum 537,50 (the minimum 400 or the "
    "average is misprinted; not decidable); sgt1924 soft wheat December, maximum printed '1 31' (hundreds digit "
    "missing). The cells printed with a digit missing or added are flagged `total_mismatch`: "
    + "; ".join(f"{e} {p} month {m} {s}: {n}" for (e, p, m, s), n in PRI_MISPRINTS.items()) + " (the "
    "first passes the check only because 1,38 is below the average). Not caught by the check: sgt1922 Tunis masri "
    "lampante June maximum printed 843,75 (minimum 335, average 339,35; probably 343,75), kept as printed. "
    "sgt1925-1927 (each cell re-read on native-resolution crops; printed values kept): sgt1925 mutton live "
    "February average 3,64 above the maximum 3,15; barley July average 87,70 above the maximum 86 (probably "
    "84,70); linseed September average 138,75 below the minimum 171,25 (probably 173,75); Sousse first-pressing "
    "oil August average 732,50 below the minimum 735 (probably 737,50); Sfax second-pressing oil June average "
    "656 above the maximum 652 (probably 648) and July 672,50 below the minimum 675 (probably 677,50); Sfax "
    "second-pressing August minimum 696,87 and maximum 695,62 (interchanged in print). sgt1926 cattle hides May "
    "maximum 618 below the average 655 (probably 718); soft wheat December average 484 (181-187, probably 184); "
    "greasy wool June average 1.049 below the minimum 1.058 (probably 1.099); Sousse masri lampante June "
    "average 1.048,50 (1.016-1.021, probably 1.018,50); Tunis second-pressing oil November average 906 "
    "(996-1.016, probably 1.006). sgt1927 greasy wool October minimum 849 above the maximum 791 (average 820); "
    "Tunis first-pressing oil February average 1.162 above the maximum 1.127; Sousse second-pressing March "
    "average 1.046 below the minimum 1.088; Sousse pomace oil June average 484 above the maximum 467. Not caught "
    "by the check, kept as printed: sgt1926 maize September maximum 185 (minimum 127, average 131; probably 135) "
    "and linseed August maximum 287 (226, 231,50; probably 237); sgt1926 pork live December maximum printed "
    "'17 35' (minimum 5,37, average 6,36: 7,35), an extra digit, flagged `total_mismatch` (listed above).",
    "The Gallica OCR was used only as a cross-check (it renders » and the centimes column unreliably).",
    "Survey of the whole chapter: `commerce_survey.md`.",
]


def build_prices(secs, write):
    recs, used = [], []
    trip = defaultdict(dict)
    for s in secs:
        if s["table"] not in PRI_TABLE:
            continue
        used.append(s)
        ed, mk = s["ed"], s["market"]
        swap = s.get("heading_swap", "")
        for r in s["rows"]:
            month = int(r["label"])
            for c, cell in r["cells"].items():
                code, stat = c.split(".") if "." in c else (c, "avg")
                prod, prod_fr, unit = PRI_PRODUCT[code]
                prod_fr = PRI_LABEL_ED.get((ed, code), prod_fr)
                m, m_fr = PRI_MEASURE[stat]
                if s["table"] == "prices_retail" and "." not in c:
                    m_fr = "prix moyen mensuel"
                elif s["table"] in PRI_MOYEN or (ed, mk, code) in PRI_MOYEN_ED:
                    m_fr = "moyen" if stat == "avg" else m_fr
                if code == swap and stat in ("min", "max"):
                    m_fr = {"min": "maximum", "max": "minimum"}[stat]
                val = None if cell.value is None else cell.value.quantize(Decimal("0.01"))
                if "." in c:
                    trip[(ed, mk, code, month, f"f{s['view']}")][stat] = val
                recs.append({"census": ed, "table_id": s["table"], "gallica_ark": s["ark"], "source_page": s["page"],
                             "gallica_view": s["view"], "year": int(ed[3:]), "month": month, "market": mk,
                             "market_fr": PRI_MARKET[mk], "product": prod, "product_fr": prod_fr, "measure": m,
                             "measure_fr": m_fr, "unit": unit, "value": val,
                             "flag": cell.flag or ("total_mismatch" if (ed, code, month, stat) in PRI_MISPRINTS else "")})
    for (ed, mk, code, month, view), d in sorted(trip.items()):
        if d.get("min") is not None and d.get("max") is not None:
            if d.get("avg") is not None:
                CHK.n[T_PRI] += 1
                if not d["min"] <= d["avg"] <= d["max"]:
                    CHK.fail[T_PRI].append(f"{ed} {view} {mk} {code} month {month}: minimum <= average <= maximum: printed "
                                           f"{d['min']}, {d['avg']}, {d['max']}")
            else:
                CHK.n[T_PRI] += 1
                if not d["min"] <= d["max"]:
                    CHK.fail[T_PRI].append(f"{ed} {view} {mk} {code} month {month}: minimum <= maximum: printed "
                                           f"{d['min']}, {d['max']}")
    kept, compared, diffs = select_latest(recs, ["year", "market", "product", "unit", "month", "measure"])
    order = list(PRI_TABLE)
    codes = [p[0] for p in PRI_PRODUCT.values()]
    kept.sort(key=lambda r: (r["year"], order.index(r["table_id"]), list(PRI_MARKET).index(r["market"]),
                             codes.index(r["product"]), r["unit"], r["month"],
                             ["minimum", "maximum", "average"].index(r["measure"])))
    fails = CHK.fail[T_PRI]
    flagged = [f"{r['census']} {r['market']} {r['product']} {r['month']} {r['measure']} {r['flag']}"
               for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_PRI], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE, value_type="francs")
    if write:
        cols = COMMON + ["month", "market", "market_fr", "product", "product_fr", "measure", "measure_fr", "unit",
                         "value", "flag"]
        write_csv(T_PRI, cols, kept)
        write_notes(T_PRI, CHAPTER, SCRIPT, kept, cols, PRI_DOC, "Mercuriales",
                    "Market prices (mercuriales): monthly minimum, maximum and average prices", PRI_PARAS,
                    CHK.n[T_PRI], fails, compared, diffs, coverage_lines(used),
                    "Selection: each edition prints a single year (its reference year); no overlap, all stored.",
                    "Unit: francs (with centimes) per unit as printed (see `unit`). value_type: francs.")
    return res

T_WH = "commerce_bonded_warehouses"
WH_PORT = {"tunis": ("a", "Magasins de Tunis"), "sousse": ("b", "Magasins de Sousse"), "sfax": ("c", "Magasins de Sfax")}
WH_KIND = {"general": "Magasins généraux", "bonded": "Entrepôt réel"}
WH_PRODUCT = {
    "misc": "Marchandises diverses", "spirits": "Liqueurs et spiritueux", "food": "Produits alimentaires",
    "colonial": "Denrées coloniales", "dates": "Dattes", "dates_degla": "Dattes dégla",
    "dates_degla_aliques": "Dattes degla et aliques",
    "silk_waste": "Soies et shappes", "seeds_grains": "Grains", "wood_tar": "Goudron végétal",
    "machines": "Machines", "hides": "Cuirs et peaux",
    "chemicals": "Produits chimiques", "cereals": "Céréales et grains", "wool": "Laines", "paper": "Papier",
    "oils": "Huiles", "textiles": "Tissus et cotonnades", "soap": "Savons", "coffee_tea": "Café et thé",
    "drugs": "Drogueries", "scourtins": "Scourtins", "metals": "Métaux", "casks": "Futailles",
    "sacks": "Sacs vides", "candles": "Bougies", "wine": "Vins", "mineral_oil": "Huile minérale", "sugar": "Sucre",
    "tea": "Thé", "olive_oil": "Huiles d'olive", "sponges": "Eponges", "pulses": "Légumes secs",
    "flour": "Farines et semoules", "esparto_goods": "Sparteries", "almonds": "Amandes",
    "hoop_iron": "Feuillard", "tarpaulins": "Bâches", "marjoram": "Marjolaines",
    "caustic_soda": "Soude caustique", "orange_peel": "Ecorce d'oranges", "scrap_iron": "Ferraille",
    "broad_beans": "Fèves", "esparto_ties": "Liens d'alfa", "esparto_ties_scourtins": "Liens d'alfa et scourtins",
    "carobs": "Caroubes", "pine_tar": "Goudron de pin",
    "cask_wood": "Bois pour fûts", "green_soap": "Savon vert", "textiles_wool": "Tissus et laine",
    "twine": "Ficelle", "flotsam": "Epaves maritimes",
    "halters": "Licols", "copper": "Cuivre", "cast_iron": "Fonte",
    "oats": "Avoine", "durum_wheat": "Blé dur", "soft_wheat": "Blé tendre", "buttons": "Boutons",
    "coffee": "Café", "ropes": "Cordages", "linseed": "Graines de lin", "groats_flour": "Gruaux et farines",
    "pomace_oil": "Huile de grignons", "palm_oil": "Huile de palme", "barley": "Orge", "maize": "Maïs",
    "oil_mill_materials": "Matériel d'huilerie", "millstones": "Meules", "chickpeas": "Pois chiches",
    "peas": "Petits pois", "rivets": "Rivets", "bagging": "Toile d'emballage",
    "scourtins_spanish": "Scourtins d'Espagne", "scourtins_hergla": "Scourtins de Hergla", "semolina": "Semoules",
    "dates_bassorah": "Dattes « Bassorah »", "silk_schappe": "Soies et schappes", "seeds": "Graines", "ores": "Minerais",
    "salt": "Sel", "broad_beans_peas": "Fèves et petits pois",
    "sousse_grouped_goods": "Bâches, thé, savon, scourtins, futailles, cotons, laines, farine",
    "oils_misc": "Huiles diverses",
    "bran": "Sons", "bottles": "Bouteilles", "capers": "Câpres", "belts": "Courroies", "leather": "Cuir",
    "fishing_nets": "Filets de pêche", "peanut_oil": "Huile d'arachide", "engines": "Moteurs",
    "tapis": "Tapis", "utensils": "Ustensiles"}
# designations printed differently by port
WH_PRODUCT_PORT = {("sousse", "flour"): "Farine et Semoule", ("sousse", "cereals"): "Céréales", ("sousse", "textiles"): "Tissus",
                   ("sousse", "misc"): "Articles divers", ("sfax", "cereals"): "Céréales",
                   ("sfax", "textiles"): "Tissus", ("sfax", "coffee_tea"): "Café et thé",
                   ("sfax", "misc"): "Articles divers"}
# Sousse: unit column as printed (dittos resolved to the unit above); Articles divers print no quantity
WH_UNIT_SOUSSE = {"cereals": "kilo", "oils": "kilo", "wool": "kilo", "soap": "kilo", "textiles": "pièces",
                  "coffee_tea": "kilo", "drugs": "kilo", "scourtins": "douzaines", "metals": "kilo",
                  "casks": "pièces", "candles": "caisses", "wine": "hectolitres", "misc": "",
                  "mineral_oil": "kilo", "sugar": "kilo", "tea": "kilo", "flour": "balles", "hoop_iron": "paquets",
                  "tarpaulins": "pièces", "colonial": "kilo", "hides": "kilo", "olive_oil": "kilo",
                  "caustic_soda": "barils", "orange_peel": "", "scrap_iron": "", "broad_beans": "quint.",
                  "esparto_ties": "", "esparto_ties_scourtins": "kil.", "carobs": "kil.", "pine_tar": "kil.",
                  "cask_wood": "carates", "green_soap": "kil.", "textiles_wool": "kil.", "twine": "",
                  "flotsam": "kil.", "halters": "", "copper": "", "cast_iron": ""}
WH_UNIT_SOUSSE_KIND = {("general", "sacks"): "pièces", ("bonded", "sacks"): "balles"}
# Sousse unit printed differently by an edition: (edition, warehouse, line) -> unit
WH_UNIT_SOUSSE_ED = {
    ("sgt1916", "general", "misc"): "fûts vides", ("sgt1916", "general", "food"): "caiss.",
    ("sgt1916", "general", "colonial"): "quint.", ("sgt1916", "general", "cereals"): "quint.",
    ("sgt1916", "general", "seeds"): "quint.", ("sgt1916", "general", "ores"): "tonn.",
    ("sgt1916", "general", "spirits"): "", ("sgt1916", "general", "dates_bassorah"): "",
    ("sgt1916", "general", "machines"): "", ("sgt1916", "general", "silk_schappe"): "",
    ("sgt1916", "general", "chemicals"): "", ("sgt1916", "general", "paper"): "",
    ("sgt1916", "general", "salt"): "",
    ("sgt1917", "general", "ores"): "tonn.", ("sgt1917", "general", "olive_oil"): "kil.",
    ("sgt1917", "general", "esparto_ties"): "kil.", ("sgt1917", "general", "carobs"): "quint.",
    ("sgt1917", "general", "wine"): "litre", ("sgt1917", "general", "candles"): "caiss.",
    ("sgt1917", "general", "textiles"): "caiss.", ("sgt1917", "bonded", "sacks"): "balle 100 sacs",
    ("sgt1917", "general", "twine"): "quint.", ("sgt1917", "general", "halters"): "kil.",
    ("sgt1926", "bonded", "tea"): "caisses", ("sgt1927", "bonded", "tea"): "caisses",
    ("sgt1928", "bonded", "tea"): "caisses",
}
WH_UNIT_PORT_ED = {
    ("sgt1917", "sfax", "cereals"): "sacs", ("sgt1917", "sfax", "flour"): "sacs",
    ("sgt1917", "sfax", "esparto_goods"): "millions",
    ("sgt1918", "sfax", "esparto_goods"): "millions",
    ("sgt1929", "sfax", "textiles"): "mètres", ("sgt1929", "sfax", "scourtins"): "douzaines",
    ("sgt1930", "sfax", "textiles"): "mètres", ("sgt1930", "sfax", "scourtins"): "douzaines",
}
WH_MEASURE = {"existing": "Existant en magasin au 1er janvier", "entries": "Entrées pendant l'année",
              "exits": "Sorties pendant l'année", "remaining": "Restant en magasin au 1er janvier (année suivante)"}
WH_QV = {"q": ("quantity", "Quantités"), "v": ("value", "Valeur")}
# Cells found misprinted on the crops (the failing identity is located by the other cells); kept, flagged.
WH_MISPRINTS = {
    ("sgt1922", "sousse", "general", "coffee_tea", "entries.v"),
    ("sgt1922", "sousse", "general", "wine", "remaining.q"),
    ("sgt1922", "sousse", "bonded", "cereals", "remaining.q"),
    ("sgt1924", "tunis", "general", "cereals", "existing.v"),
    ("sgt1924", "tunis", "general", "food", "exits.q"),
    ("sgt1924", "sfax", "general", "almonds", "entries.v"),
    ("sgt1925", "sousse", "bonded", "tea", "exits.v"),
    ("sgt1925", "sfax", "general", "coffee_tea", "existing.q"),
    ("sgt1926", "tunis", "general", "cereals", "entries.q"),
    ("sgt1926", "tunis", "general", "cereals", "entries.v"),
    ("sgt1926", "sousse", "general", "oils", "existing.v"),
    ("sgt1927", "sfax", "general", "almonds", "remaining.q"),
}
WH_DOC = dict(DOC, census="edition (each edition prints one year, its reference year)",
              table_id="`warehouses_a` (Tunis), `warehouses_b` (Sousse), `warehouses_c` (Sfax)",
              year="year of the movement (entries and exits during that year)",
              port="`tunis`, `sousse`, `sfax`", port_fr="sub-table heading as printed",
              warehouse="`general` (Magasins généraux) or `bonded` (Entrepôt réel, Sousse only)",
              warehouse_fr="as printed", product="row code (see product_fr)", product_fr="désignation as printed",
              measure="`existing_quantity`, `existing_value` (stock on 1 January), `entries_*`, `exits_*` (during "
                      "the year), `remaining_*` (stock on 1 January of the next year)",
              measure_fr="column heading as printed", unit="quantity: `quintaux` (Tunis, Sfax) or the Sousse unit "
                      "column as printed (`kilo`, `pièces`, `douzaines`, `caisses`, `hectolitres`, `balles`; empty "
                      "for Articles divers, printed without quantity); value: `francs`",
              value="as printed (» stored as 0; Sfax quantities with centièmes)",
              flag="empty or `total_mismatch` (misprinted cell, see notes)")


def build_warehouses(secs, write):
    recs, used, stock = [], [], {}
    for s in secs:
        if s["table"] != "warehouses":
            continue
        used.append(s)
        ed, port, kind = s["ed"], s["port"], s["warehouse"]
        year = int(s.get("year", ed[3:]))
        sub, port_fr = WH_PORT[port]
        if port == "tunis":
            check_col_totals(CHK, T_WH, s)
        for r in s["rows"]:
            c = {k: x.value for k, x in r["cells"].items()}
            lab = r["label"]
            for qv in "qv":
                if c.get(f"existing.{qv}") is not None and c.get(f"entries.{qv}") is not None and c.get(f"total.{qv}") is not None:
                    CHK.eq(T_WH, f"{where(s)} {lab}: total.{qv} = existing + entries",
                           ssum([c[f"existing.{qv}"], c[f"entries.{qv}"]]), c[f"total.{qv}"])
                if c.get(f"total.{qv}") is not None and c.get(f"exits.{qv}") is not None and c.get(f"remaining.{qv}") is not None:
                    CHK.eq(T_WH, f"{where(s)} {lab}: remaining.{qv} = total - exits",
                           c[f"total.{qv}"] - c[f"exits.{qv}"], c[f"remaining.{qv}"])
            if is_total(lab):
                continue
            for qv in "qv":
                if f"existing.{qv}" in c:
                    stock[(year, port, kind, lab, "existing", qv)] = (c[f"existing.{qv}"], f"{ed} f{s['view']}")
                if f"remaining.{qv}" in c:
                    stock[(year, port, kind, lab, "remaining", qv)] = (c[f"remaining.{qv}"], f"{ed} f{s['view']}")
            for col, cell in r["cells"].items():
                m, qv = col.split(".")
                if m == "total":
                    continue
                if qv == "v":
                    unit = "francs"
                elif port == "sousse":
                    unit = ("quintaux" if int(ed[3:]) >= 1929 else
                            WH_UNIT_SOUSSE_ED.get((ed, kind, lab),
                                                  WH_UNIT_SOUSSE_KIND.get((kind, lab), WH_UNIT_SOUSSE.get(lab))))
                else:
                    unit = "kilo" if ed in ("sgt1914", "sgt1915") and port == "tunis" else WH_UNIT_PORT_ED.get((ed, port, lab), "quintaux")
                flag = cell.flag or ("total_mismatch" if (ed, port, kind, lab, col) in WH_MISPRINTS else "")
                recs.append({"census": ed, "table_id": f"warehouses_{sub}", "gallica_ark": s["ark"],
                             "source_page": s["page"], "gallica_view": s["view"], "year": year, "port": port,
                             "port_fr": port_fr, "warehouse": kind, "warehouse_fr": WH_KIND[kind], "product": lab,
                             "product_fr": WH_PRODUCT_PORT.get((port, lab), WH_PRODUCT[lab]),
                             "measure": f"{m}_{WH_QV[qv][0]}", "measure_fr": f"{WH_MEASURE[m]} : {WH_QV[qv][1]}",
                             "unit": unit, "value": cell.value, "flag": flag})
    # stock continuity: remaining on 1 January of year y+1 (edition y) = existing on 1 January (edition y+1)
    for (y, port, kind, lab, m, qv), (val, src) in sorted(stock.items()):
        nxt = stock.get((y + 1, port, kind, lab, "existing", qv))
        if m == "remaining" and nxt is not None:
            CHK.eq(T_WH, f"{port} {kind} {lab} {qv}: existing 1 Jan {y + 1} ({nxt[1]}) = remaining ({src})",
                   val, nxt[0])
    kept, compared, diffs = select_latest(recs, ["year", "port", "warehouse", "product", "measure"])
    order = list(WH_PRODUCT)
    kept.sort(key=lambda r: (r["year"], list(WH_PORT).index(r["port"]), list(WH_KIND).index(r["warehouse"]),
                             [x["product"] for x in recs if x["census"] == r["census"] and x["port"] == r["port"]
                              and x["warehouse"] == r["warehouse"]].index(r["product"]),
                             list(WH_MEASURE).index(r["measure"].split("_")[0]), r["measure"]))
    fails = CHK.fail[T_WH]
    flagged = [f"{r['census']} {r['port']} {r['warehouse']} {r['product']} {r['measure']} {r['flag']}"
               for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_WH], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE,
               value_type="mixed (quantities in the printed units; values in francs)")
    if write:
        cols = COMMON + ["port", "port_fr", "warehouse", "warehouse_fr", "product", "product_fr", "measure",
                         "measure_fr", "unit", "value", "flag"]
        write_csv(T_WH, cols, kept)
        write_notes(T_WH, CHAPTER, SCRIPT, kept, cols, WH_DOC,
                    "Magasins généraux : mouvement des marchandises",
                    "General (bonded) warehouses: movement of goods at Tunis, Sousse and Sfax", WH_PARAS,
                    CHK.n[T_WH], fails, compared, diffs, coverage_lines(used),
                    "Selection: each edition prints a single year (its reference year); no overlap, all stored. "
                    "The opening stock of each year is compared with the closing stock printed the year before "
                    "(check only).",
                    "Units: quantities as printed (quintaux at Tunis and Sfax; the unit column at Sousse), values in "
                    "francs; never converted. The TOTAL column (existing + entries) and the Tunis TOTAUX line are "
                    "checks only, not stored. value_type: mixed.")
    return res


WH_PARAS = [
    "Three sub-tables per edition: a) Magasins de Tunis, b) Magasins de Sousse (Magasins généraux and Entrepôt "
    "réel), c) Magasins de Sfax. For each line the printed columns are the stock on 1 January, entries and exits "
    "during the year, the TOTAL (stock + entries) and the stock remaining on 1 January of the next year, each as "
    "quantity and value. Product lists differ between editions (Sousse adds Entrepôt réel scourtins, huile minérale "
    "and thé in 1923; prints no Articles divers in 1924; from 1925 prints *Farine et Semoule* (balles), "
    "*Feuillard* (paquets) and sugar in the general warehouses and *Bâches* (pièces) in the Entrepôt réel, without "
    "the café et thé, drogueries, métaux, sacs vides and vins lines; the Entrepôt réel *Thé* is counted in caisses "
    "from 1926); every line printed is stored. At Sfax several lines print "
    "» for the quantity but a value (goods counted only in francs); » is stored as 0 as printed.",
    "Explanation of the failed checks (every cell involved re-read on a native-resolution crop; printed values "
    "kept). The TOTAL column is not stored, so a misprint located there needs no flag. "
    "sgt1922 Tunis: céréales TOTAL value 11.573.105 (stock + entries and the TOTAUX line give 11.573.015). "
    "sgt1922 Sousse: céréales quantities (TOTAL 3.706.640 for 3.706.040; remaining 189.000) cannot be reconciled "
    "to one cell, not flagged; laines and savons remaining values 22.202 and 57.285 (32.199 and 58.275 by "
    "difference) are reprinted unchanged as the 1923 opening stock, not flagged; café et thé entries value "
    "532.048 (88.557 - 35.353 = 53.204, an extra digit; flagged) and TOTAL quantity 17.738 for 17.733; métaux "
    "TOTAL value 11.640 for 41.640, and the remaining value 31.790 agrees with neither; futailles remaining 84 / "
    "13.689 for 74 / 24.688 (reprinted in 1923); vins remaining 16 hl for 558 - 442 = 116 (flagged); Articles "
    "divers TOTAL value 120.937 for 123.937; Entrepôt réel céréales remaining 6.277 for 3.710.100 - 3.082.400 = "
    "627.700 kg (flagged; apparently quintaux, reprinted as the 1923 opening stock). "
    "sgt1922 Sfax: café et thé TOTAL 368.40 q for 300 + 88.40 = 388.40 (exits + remaining = 388.40). "
    "sgt1923 Sousse: the TOTAL column omits the opening stock on every line without entries (café et thé, "
    "métaux, futailles, vins, Articles divers, Entrepôt réel céréales: TOTAL printed », exits equal to the stock), "
    "and the Entrepôt réel céréales stock 6.277 / 961.222 francs is neither taken out nor carried over; céréales, "
    "huiles, laines and savons TOTAL values do not equal stock + entries (céréales entries value 2.183.160 against "
    "TOTAL 229.656 and exits 128.380; the value columns of that line are mutually inconsistent and no cell can be "
    "located); céréales remaining quantity 260.020 for 280.020. Not flagged. "
    "sgt1923 Sfax: sucre 3.92 + 10209 = 10212.92, printed 10.213 (rounded); sucre remaining value 102.000 for "
    "2.655.320 - 2.653.320 = 2.000 (102.000 reprinted as the 1924 opening stock; the exits value is probably "
    "misprinted), not flagged. "
    "sgt1924 Tunis: céréales opening-stock value 341.723 (sgt1923 closing 3.111.723; the TOTAL 6.080.643 and the "
    "TOTAUX line need 3.111.723; leading digits dropped; flagged); produits chimiques TOTAL value 126.696 for "
    "162.696 (transposed digits; the remaining 116.926 agrees with 162.696 - 45.770); produits alimentaires exits "
    "5.079 q (the exits TOTAUX and the remaining 820 need 5.075; flagged). "
    "sgt1924 Sousse: tissus TOTAL value 70.000 for 7.000, and the remaining 2.250 does not equal 7.000 - 3.750. "
    "sgt1924 Sfax: céréales remaining value 292.040 for 297.040; amandes entries value printed 440.50 (thousands "
    "point misplaced; 298.883 - 254.833 = 44.050; flagged); sparteries TOTAL and exits printed » although the "
    "stock 72.630 francs is carried to the remaining. "
    "Opening-stock continuity: Sfax huiles d'olive 1924 opening 2.133 q against 8.133 closing in sgt1923 (each "
    "printing internally consistent); Sfax tissus 56.186 against 56.181 francs; Tunis céréales (misprint above). "
    "sgt1925 (re-read on 2x crops of f484-486): Sousse Entrepôt réel thé exits value printed 2.505 (the exits "
    "quantity repeated; total 48.960 and remaining » need 48.960; flagged); Sousse tissus remaining value 34.270 "
    "for total - exits = 40.270 (34.270 is carried as the 1926 opening stock, so the exits or TOTAL figure is "
    "wrong; not located); Sousse futailles remaining value 31.920 for 31.980 (266 pieces x 120 = 31.920 agrees "
    "with the unit value of the line, so the exits value 56.100 is probably the misprint; not flagged); Sfax "
    "café et thé opening quantity printed 128 for 128,22 (the TOTAL 450,07 and the sgt1924 closing stock both "
    "need 128,22; flagged); Sfax céréales opening value 297.040, the correct sgt1924 closing value (see the "
    "sgt1924 misprint above); Sousse céréales opening quantity 832.726 against the sgt1924 closing 832.727 "
    "(each printing internally consistent). "
    "sgt1926 (re-read on zoomed crops of f994-996): Tunis prints every value in round thousands and an opening "
    "stock that continues the sgt1925 closing stock on no line except the empty ones (the 26 continuity "
    "failures for Tunis 1926; each line and the TOTAUX are internally consistent, and the sgt1927 opening stock "
    "continues the sgt1926 closing stock), evidently a re-estimated statement; stored as printed. Tunis "
    "céréales entries quantity 106.060 (condensed type) and value 16.950.000 (damaged middle digit, re-read on 6x "
    "crops): the TOTAL (146.230, 23.395.000) and the entries TOTAUX (109.348, 19.148.000) both need 106.000 and "
    "16.960.000; both flagged. Sousse huiles opening value printed 1.587.392 (clear on a 2x crop): the TOTAL "
    "5.977.038 and the sgt1925 closing stock 1.587.398 both need 1.587.398; flagged. Sousse céréales opening "
    "value 4.119.470 against the sgt1925 closing 4.119.472 (each printing internally consistent); Sousse tissus "
    "remaining value 32.200 for 34.270 - 1.870 = 32.400 (carried unchanged to 1927; not located). "
    "sgt1927 (f456-458): at Sousse the TOTAL column is printed » on every line without entries (laines, savons, "
    "tissus, futailles, farine et semoule, feuillard, thé) and on bougies and the Entrepôt réel céréales, so the "
    "36 identity checks on these nine lines fail by construction (the TOTAL is not stored; the other columns "
    "are consistent with the 1926 closing stock). Sfax céréales remaining quantity 5.815,08 for 58.486 - "
    "52.669,92 = 5.816,08 (not located); Sfax amandes remaining quantity printed '1.031 »' for 10,31 (2.715,30 - "
    "2.704,99; point misplaced, flagged). Tunis *Marchandises diverses* remaining quantity (broken leading digit) "
    "read 940 and the entries TOTAUX (small type) read 165.145, both as the other cells require.",
    "Survey of the whole chapter: `commerce_survey.md`.",
]

# ----------------------------------------------------------------- Poids et mesures : a) b) c)

T_WM = "commerce_weights_measures"
WM_PLACE = {"tunis_1_2": "1re et 2e Tunis", "tunis_1_2_3": "1re, 2e et 3e Tunis",
            "tunis_city_1_3": "Tunis (Ville), 1re, 2e et 3e Tunis",
            "tunis_city_1_4": "Tunis (Ville), 1re, 2e, 3e et 4e Tunis", "tunis": "Circonscriptions de Tunis",
            "tunis_city": "Tunis (ville)", "tunis_1": "1re Tunis", "tunis_2": "2e Tunis", "tunis_3": "3e Tunis",
            "tunis_4": "4e Tunis", "bizerte": "Bizerte",
            "sousse_1_2": "1re et 2e Sousse", "sousse_1": "1re Sousse", "sousse_2": "2e Sousse",
            "sousse": "Sousse", "sfax": "Sfax", "all": "Ensemble (résultats généraux)"}
_PRES = "Nombre d'instruments présentés : "
_VER = "Vérification première, nombre d'instruments vérifiés : "
# column code -> (measure_fr in a)/b), measure_fr in c), unit)
WM_MEASURE = {
    "makers_mark": ("Nombre de fabricants ou ajusteurs ayant déposé leur marque", None, "makers"),
    "makers_active": ("Nombre de fabricants ou ajusteurs ayant exercé leur profession en {y}", None, "makers"),
    "made_tunisia": (_PRES + "Fabriqués en Tunisie", _VER + "Fabriqués en Tunisie", "instruments"),
    "renovated": (_PRES + "Remis à neuf", _VER + "Remis à neuf", "instruments"),
    "imported": (_PRES + "Importés", _VER + "Importés", "instruments"),
    "admitted": ("Nombre d'instruments : Admis", None, "instruments"),
    "refused": ("Nombre d'instruments : Refusés", None, "instruments"),
    "refused_adjust": ("Nombre d'instruments refusés : Mis à rajuster", None, "instruments"),
    "refused_withdrawn": ("Nombre d'instruments refusés : Mis hors service ou retournés au fabricant", None, "instruments"),
    "total_presented": (_PRES + "Total", None, "instruments"),
    "subjects": ("Nombre d'assujettis exercés", "Nombre d'assujettis exercés", "persons"),
    "offices": ("Nombre de bureaux installés", None, "offices"),
    "subjects_defective": ("Nombre d'assujettis ayant des instruments défectueux", None, "persons"),
    "taxes": ("Montant des taxes", "Montant des taxes perçues", "francs"),
    "decime": ("Produit du décime", "Produit du décime", "francs"),
    "stamp": ("Droit de timbre", "Droit de timbre", "francs"),
    "civil": ("Nombre d'établissements publics vérifiés gratuitement : Civils",
              "Nombre d'établissements publics vérifiés gratuitement : Civils", "establishments"),
    "military": ("Nombre d'établissements publics vérifiés gratuitement : Militaires",
                 "Nombre d'établissements publics vérifiés gratuitement : Militaires", "establishments"),
    "adjusted": ("Nombre d'instruments défectueux : Rajustés", "Nombre d'instruments reconnus défectueux : Rajustés",
                 "instruments"),
    "withdrawn": ("Nombre d'instruments défectueux : Mis hors service",
                  "Nombre d'instruments reconnus défectueux : Mis hors service", "instruments"),
    "reports": ("Nombre de procès-verbaux dressés", "Nombre de procès-verbaux dressés", "reports"),
}
# cells found misprinted (column total and line identity both fail; the other cells agree); kept, flagged
WM_MISPRINTS = {
    ("sgt1922", "weights_a", "tunis_1_2", "admitted"): "printed 13.073; the column total 21.021 and the line "
    "(10.466 + 3.018 + 103 - 411) give 13.176",
    ("sgt1923", "weights_a", "tunis_1_2", "renovated"): "printed 1.423; the column total 9.667 and the line "
    "(16.001 + 308 - 12.454 - 1.432) give 2.423",
    ("sgt1935", "weights_a", "sousse", "admitted"): "printed 9.449; the column total 28.913 and row (473 + 9.652 - 631) both give 9.494",
}
WM_DOC = dict(DOC, census="edition the value is taken from (a), b): the edition's reference year; c): rule 4)",
              table_id="`weights_a` (a) Vérification première des instruments), `weights_b` (b) Vérification "
                       "périodique), `weights_c` (c) Résultats généraux, ten years)",
              year="year of the verification",
              circonscription="verification district code; `all` for the c) country totals",
              circonscription_fr="as printed (Tunis 1re/2e, and 3e from 1924, bracketed in a))",
              measure="column code (see measure_fr)", measure_fr="column heading as printed",
              unit="`makers`, `instruments`, `persons` (assujettis), `establishments`, `reports` (procès-verbaux) "
                   "or `francs`",
              value="as printed (» stored as 0; francs with centimes)",
              flag="empty or `total_mismatch` (misprinted cell, see notes)")
WM_PARAS = [
    "Three tables per edition: a) Vérification première des instruments (makers who deposited their mark and "
    "who practised in the year, instruments presented: made in Tunisia, renovated, imported; instruments admitted "
    "and refused) and b) Vérification périodique (persons subject to verification, amount of fees and stamp duty "
    "in francs, public establishments verified free of charge, defective instruments adjusted or taken out of "
    "service, reports drawn up), both by circonscription for the edition's reference year; c) Résultats "
    "généraux, the country totals of both for the last ten years. In a) the Tunis circonscriptions are bracketed "
    "into one line (1re and 2e; 1re, 2e and 3e in sgt1924, which adds a 3e Tunis to b)). The a) heading reads "
    "'exercé leur profession en 1921' in sgt1922 (1923 and 1924 in the next two editions; sgt1925 and sgt1926 "
    "still print 1924), stored as printed. "
    "Footnote (1) to Importés: weights and measures that passed the first verification in France are exempt in "
    "Tunisia. The TOTAUX lines are checks only; c) for the reference year repeats the a) and b) TOTAUX "
    "(compared, stored once in each table as printed).",
    "Checks: column totals (TOTAUX) of a) and b); in a) on every line made + renovated + imported = admitted + "
    "refused; c) reference year = TOTAUX of a) (instruments presented) and b). Explanation of the failed checks "
    "(re-read on native-resolution crops; printed values kept and flagged `total_mismatch`): sgt1922 a) 1re-2e "
    "Tunis admitted printed 13.073 (column admitted sums to 20.918 against TOTAUX 21.021, and the line is short by "
    "the same 103); sgt1923 a) 1re-2e Tunis renovated printed 1.423 (column sums to 8.667 against TOTAUX 9.667, "
    "the line short by the same 1.000). The TOTAUX and c) agree with the corrected values. sgt1924 b) Rajustés: "
    "the seven lines sum to 22.005, TOTAUX (and c) 1924) 22.004; every cell re-read on a zoomed crop, the misprint "
    "cannot be located, nothing flagged. sgt1925 b) taxes: the lines sum to 263.613,75 against TOTAUX "
    "263.615,75 (2,00 short; every cell clear on the crop of f487, Sousse printed 52.457 »); sgt1926 b) taxes: "
    "0,11 short of TOTAUX 279.624,30 (Sousse printed 57.847,44 on a zoomed crop of f997). Neither is located, "
    "nothing flagged; c) of each edition repeats the printed TOTAUX. sgt1927 and the c) series of sgt1925-1927 "
    "(compared with every earlier printing, no difference) pass every check.",
    "Survey of the whole chapter: `commerce_survey.md`.",
]


def build_weights(secs, write):
    recs, used, tot = [], [], {}
    for s in secs:
        if not s["table"].startswith("weights_"):
            continue
        used.append(s)
        ed, tid = s["ed"], s["table"]
        if tid in ("weights_a", "weights_b"):
            check_col_totals(CHK, T_WM, s)
            if tid == "weights_a":
                if "refused" in s["cols"]:
                    check_row(CHK, T_WM, s, "admitted", ["made_tunisia", "renovated", "imported", "-refused"])
                elif "total_presented" in s["cols"]:
                    check_row(CHK, T_WM, s, "total_presented", ["made_tunisia", "renovated", "imported"])
                    check_row(CHK, T_WM, s, "total_presented", ["admitted", "refused_adjust", "refused_withdrawn"])
        for r in s["rows"]:
            lab = r["label"]
            if is_total(lab):
                tot.update({(ed, c): x.value for c, x in r["cells"].items()})
                continue
            year, place = (int(lab), "all") if tid == "weights_c" else (int(ed[3:]), lab)
            for c, cell in r["cells"].items():
                if c == "total_presented":
                    continue
                ab, cc, unit = WM_MEASURE[c]
                m_fr = (cc if tid == "weights_c" else ab).format(y=s.get("active_year"))
                if tid == "weights_c" and year == int(ed[3:]):
                    CHK.eq(T_WM, f"{where(s)} {year} {c}: c) = TOTAUX of a)/b) ({ed})", tot.get((ed, c)), cell.value)
                flag = cell.flag or ("total_mismatch" if (ed, tid, lab, c) in WM_MISPRINTS else "")
                recs.append({"census": ed, "table_id": tid, "gallica_ark": s["ark"], "source_page": s["page"],
                             "gallica_view": s["view"], "year": year, "circonscription": place,
                             "circonscription_fr": WM_PLACE[place], "measure": c, "measure_fr": m_fr,
                             "unit": unit, "value": cell.value, "flag": flag})
    kept, compared, diffs = select_latest(recs, ["table_id", "year", "circonscription", "measure"])
    order = list(WM_MEASURE)
    places = list(WM_PLACE)
    kept.sort(key=lambda r: (r["table_id"], r["year"], places.index(r["circonscription"]), order.index(r["measure"])))
    fails = CHK.fail[T_WM]
    flagged = [f"{r['census']} {r['table_id']} {r['circonscription']} {r['measure']} {r['flag']}"
               for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_WM], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE,
               value_type="mixed (counts; fees in francs)")
    if write:
        cols = COMMON + ["circonscription", "circonscription_fr", "measure", "measure_fr", "unit", "value", "flag"]
        write_csv(T_WM, cols, kept)
        write_notes(T_WM, CHAPTER, SCRIPT, kept, cols, WM_DOC, "Poids et mesures",
                    "Weights and measures: first and periodic verification of instruments", WM_PARAS,
                    CHK.n[T_WM], fails, compared, diffs, coverage_lines(used),
                    "Selection: a) and b) print the edition's reference year only (all stored). c) prints the last "
                    "ten years (SPEC_ADDENDUM rule 4): each year stored once, from the latest edition printing it; "
                    "every other printing compared cell by cell.",
                    "Units: counts as printed (see `unit`); fees and stamp duty in francs with centimes; never "
                    "converted. value_type: mixed.")
    return res

# ----------------------------------------------------------------- Laboratoire de chimie : analyses effectuées

T_CHEM = "commerce_chemistry_lab"
CH_SAMPLE = {
    "alcohol": "Alcools", "denatured": "Alcools dénaturés et composants", "alcohol_denat": "Alcools et dénaturants",
    "alloys": "Alliages", "silver_alloys": "Alliages d'argent",
    "beets": "Betteraves", "coffee_tea": "Cafés et thés", "limestone": "Calcaire, chaux, ciments et mortiers",
    "chocolate": "Chocolat",
    "cereals": "Céréales et graines diverses", "glues": "Colles, gélatines, clarifiants", "fuels": "Combustibles",
    "tomato": "Conserves de tomates", "colours": "Couleurs",
    "marine_insurance": "Divers pour expertises assurances maritimes", "waters": "Eaux", "fertilisers": "Engrais",
    "spices": "Epices", "flours": "Farines et farineux alimentaires", "tars": "Goudrons, huiles de goudrons, résines",
    "vegetable_tars": "Goudrons végétaux", "resins": "Résines, poix",
    "food_fats": "Graisses alimentaires", "mineral_greases": "Graisses minérales",
    "grignons": "Grignons, huiles de grignons", "oil_linseed": "Huiles : de lin", "oil_mineral": "Huiles : minérales",
    "oil_olive": "Huiles : d'olive", "oil_other": "Huiles : autres", "oil_essential": "Huiles : essentielles",
    "milk": "Laits", "milk_condensed": "Laits condensés", "milk_all": "Laits et laits condensés",
    "lyes": "Lessives", "lemonades": "Limonades et sirops", "metals": "Métaux et objets métalliques",
    "ores": "Minerais et métaux", "musts": "Moûts mutés", "olives": "Olives",
    "perfumery": "Parfumerie et extraits alcooliques", "petroleum": "Pétroles, mazouts", "phosphates": "Phosphates",
    "prod_food": "Produits : alimentaires divers", "prod_chem": "Produits : chimiques",
    "prod_pharma": "Produits : pharmaceutiques", "prod_pharmacy": "Produits : divers pour pharmacies",
    "prod_other": "Produits : divers autres", "soaps": "Savons", "salts": "Sels",
    "bran": "Sons, aliments pour le bétail", "spirits": "Spiritueux et liqueurs",
    "sulphur": "Soufres, produits anticryptogamiques", "sugars": "Sucres, miels, confiseries, confitures",
    "tartars": "Tartres et lies", "earths": "Terres", "textiles": "Tissus, textiles, bonneterie", "urines": "Urines analyses médicales",
    "wines": "Vins, boissons alcooliques", "vinegars": "Vinaigres",
    "benzine_tar": "Benzine et dérivés du goudron", "benzine": "Benzine et dérivés du goudron",
    "chicory": "Chicorée", "chocolate_confectionery": "Chocolat et confiseries",
    "drugs_medicines": "Drogues et médicaments", "drugs": "Drogues et médicaments",
    "mastic": "Mastic", "paper": "Papiers, cartons", "prod_ceramic": "Produits : céramiques",
    "earths_arts": "Terres servant aux arts", "oilcakes": "Tourteaux",
    "rubber": "Caoutchouc et succédanés", "prod_food_canned": "Produits alimentaires : conserves",
    "prod_canned": "Produits alimentaires : conserves", "canned_food": "Conserves alimentaires",
    "prod_chem_soda": "Produits chimiques : carbonate de soude",
    "soda_carbonate": "Produits chimiques : carbonate de soude",
    "prod_chem_hypochlorite": "Produits chimiques : hypochlorite",
    "coal_gas": "Gaz d'éclairage", "tannins": "Tanins",
    "fertilisers_anticryptogamic": "Engrais, produits anticryptogamiques",
}
# designations printed differently in the later editions
CH_SAMPLE_ED = {
    ("sgt1923", "tars"): "Goudrons, huiles de goudron", ("sgt1924", "tars"): "Goudrons, huiles de goudron",
    ("sgt1923", "prod_chem"): "Produits : chimiques divers", ("sgt1924", "prod_chem"): "Produits : chimiques divers",
    ("sgt1923", "salts"): "Sel marin", ("sgt1924", "salts"): "Sel marin",
    ("sgt1923", "urines"): "Urines, analyses médicales", ("sgt1924", "urines"): "Urines, analyses médicales",
    ("sgt1924", "fertilisers"): "Engrais, phosphates", ("sgt1924", "petroleum"): "Pétroles, mazouts, essences",
    ("sgt1924", "prod_other"): "Produits : divers autres pour herboristes",
    ("sgt1919", "chocolate"): "Chocolats",
    ("sgt1920", "chocolate"): "Chocolats",
}
CH_SERVICE = {"customs": "Douanes (échantillons reconnus)", "fraud_good": "Répression des fraudes : Bons",
              "fraud_suspect": "Répression des fraudes : Suspects", "excise": "Contributions",
              "excise_good": "Contributions indirectes : Bons", "excise_suspect": "Contributions indirectes : Suspects",
              "other_admin": "Autres administrations", "studies": "Études et recherches",
              "public": "Analyses payantes pour le public",
              "colonists": "Analyses gratuites pour les colons"}
# cells located by a failing line total and a failing column total of the same size; printed value kept, flagged
CH_MISPRINTS = {
    ("sgt1922", "marine_insurance", "public"): "printed », line TOTAL 216; the public column is short by 216 + 20",
    ("sgt1922", "urines", "public"): "printed 5; line TOTAL 51 and the public column need 25",
    ("sgt1923", "alcohol_denat", "customs"): "printed 55; line TOTAL 54 and the customs column need 53",
    ("sgt1924", "prod_other", "fraud_good"): "printed 55; line TOTAL 126 and the Bons column need 5",
}
CH_DOC = dict(DOC, census="edition (each edition prints one year)",
              table_id="`chemistry` (Laboratoire de chimie, analyses effectuées)",
              year="edition reference year (the table prints no year; assumed to be the edition's year)",
              sample="row code (see sample_fr)", sample_fr="nature des échantillons as printed (sub-lines of the "
              "Huiles and Produits brackets prefixed with the bracket heading)",
              service="`customs`, `fraud_good`, `fraud_suspect`, `excise`, `other_admin`, `studies`, `public`",
              service_fr="service column heading as printed",
              measure="`analyses`", measure_fr="analyses effectuées", unit="`analyses`",
              value="number of analyses as printed (» stored as 0)",
              flag="empty or `total_mismatch` (misprinted cell, see notes)")
CH_PARAS = [
    "Analyses made by the chemistry laboratory, by nature of the sample (rows) and requesting service (columns): "
    "customs (samples examined), fraud repression (samples found good / suspect), Contributions (headed "
    "*Contributions diverses* in sgt1922 and *Contributions indirectes* in sgt1923; the column is absent in "
    "sgt1924), other administrations, studies and research, paid analyses for the public. The line totals "
    "(TOTAUX par catégories) and the column totals (TOTAUX par service) are checks only, not stored. The list of "
    "samples changes between editions (sgt1922 prints alcohols and denatured alcohols, milk and condensed milk "
    "separately and essential oils; sgt1923 adds beets, cereals, glues; sgt1924 merges fertilisers and "
    "phosphates and adds products for pharmacies); every line printed is stored, with its designation as printed. "
    "No year is printed in the heading; the year stored is the edition's reference year. sgt1925 prints the "
    "table outside the chapter, at f341 (p. 317, just before the chapter title), with the columns of sgt1924 and "
    "one more line, *Tartres et lies*; sgt1926 and sgt1927 print no chemistry table (their slot, f999 and f461, "
    "is blank). The sgt1925 table passes every check.",
    "Explanation of the failed checks (all cells re-read on zoomed native-resolution crops; printed values kept): "
    + "; ".join(f"{e} {r} {c}: {n}" for (e, r, c), n in CH_MISPRINTS.items()) + " (these four flagged "
    "`total_mismatch`). sgt1922: the customs column sums to 1.878 against TOTAUX 1.879 and the line totals sum to "
    "5.007 against 5.008; every line agrees with its total "
    "apart from the two above, so the one-unit difference cannot be located (not flagged). sgt1924: the grand "
    "total is printed 5.255; the corrected columns and the line totals give 5.265 (the grand total is not stored).",
    "Survey of the whole chapter: `commerce_survey.md`.",
]


def build_chemistry(secs, write):
    recs, used = [], []
    for s in secs:
        if s["table"] != "chemistry" or s.get("lab") == "sfax":
            continue
        used.append(s)
        ed = s["ed"]
        svc = [c for c in s["cols"] if c != "total"]
        check_col_totals(CHK, T_CHEM, s)
        check_row(CHK, T_CHEM, s, "total", svc)
        for r in s["rows"]:
            lab = r["label"]
            if lab == "Totaux":
                continue
            for c in svc:
                cell = r["cells"][c]
                s_fr = s["contrib"] if c == "excise" else CH_SERVICE[c]
                recs.append({"census": ed, "table_id": "chemistry", "gallica_ark": s["ark"], "source_page": s["page"],
                             "gallica_view": s["view"], "year": int(ed[3:]), "sample": lab,
                             "sample_fr": CH_SAMPLE_ED.get((ed, lab), CH_SAMPLE[lab]), "service": c,
                             "service_fr": s_fr, "measure": "analyses", "measure_fr": "analyses effectuées",
                             "unit": "analyses", "value": cell.value,
                             "flag": cell.flag or ("total_mismatch" if (ed, lab, c) in CH_MISPRINTS else "")})
    kept, compared, diffs = select_latest(recs, ["year", "sample", "service"])
    smp, sv = list(CH_SAMPLE), list(CH_SERVICE)
    kept.sort(key=lambda r: (r["year"], smp.index(r["sample"]), sv.index(r["service"])))
    fails = CHK.fail[T_CHEM]
    flagged = [f"{r['census']} {r['sample']} {r['service']} {r['flag']}" for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_CHEM], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE, value_type="counts")
    if write:
        cols = COMMON + ["sample", "sample_fr", "service", "service_fr", "measure", "measure_fr", "unit", "value",
                         "flag"]
        write_csv(T_CHEM, cols, kept)
        write_notes(T_CHEM, CHAPTER, SCRIPT, kept, cols, CH_DOC, "Laboratoire de chimie : analyses effectuées",
                    "Chemistry laboratory: analyses made, by nature of sample and service", CH_PARAS,
                    CHK.n[T_CHEM], fails, compared, diffs, coverage_lines(used),
                    "Selection: each edition prints a single year; no overlap, all stored.",
                    "Unit: number of analyses. value_type: counts.")
    return res


# ----------------------------------------------------------------- relations commerciales avec les principaux pays

T_CP = "commerce_country_products"
CP_COUNTRIES = ["france", "algeria", "england", "italy", "usa", "belgium"]
CP_MEASURE = {"quantity": "quantité", "value": "valeur"}


# product lines printed differently by the editions -> one code (the label of the earlier editions)
CP_HARMONISE = {"Papier et ses applications en 1923": "Papier et ses applications",
                "Métaux en 1923": "Métaux",
                "Armes et munitions": "Armes, poudres et munitions",
                "Bijouterie, orfèvrerie, etc.": "Bijouterie et horlogerie",
                "Glaces, verres, cristaux, verres à vitres": "Glaces, verres, cristaux, bouteilles",
                "Laines en suint et laine lavée": "Laines en masse, peignées ou cardées",
                "OEufs de volailles": "Œufs de volailles",
                "Poissons secs, salés, fumés ou autrement conservés": "Poissons frais, secs ou autrement conservés",
                "Riz (brisures, entier, farines et semoules)": "Riz",
                "Sumac, fustet et épine-vinette moulus": "Sumac, fustet et épine-vinette (écorces, feuilles, brindilles)",
                "Colis postaux (autres que les huiles, les éponges et les dattes)": "Colis postaux (autres que les huiles et les éponges)",
                "Tissus de laine tapis et couvertures": "Tissus de laine (tapis et couvertures)"}


def cp_slug(label):
    import unicodedata
    label = CP_HARMONISE.get(label, label).replace("Œ", "Oe").replace("œ", "oe")
    t = unicodedata.normalize("NFKD", label).encode("ascii", "ignore").decode().lower()
    t = "".join(ch if ch.isalnum() else "_" for ch in t)
    return "_".join(w for w in t.split("_") if w)[:60]


def build_country_products(secs, write):
    recs, used = [], []
    cty_tot = {}
    for s in secs:
        if s["table"] == "by_country":
            for lab, cs in rows_of(s).items():
                for c in s["cols"]:
                    if not c.startswith("A"):
                        cty_tot[(s["ed"], lab, c)] = cs[c].value
    units, order = {}, {}
    vals = defaultdict(dict)    # (ed, country, flow, year) -> {product: value}
    totals = {}
    for s in secs:
        if s["table"] != "country_products":
            continue
        used.append(s)
        ed, k, f, m = s["ed"], s["country"], s["flow"], s["measure"]
        for r in s["rows"]:
            lab = r["label"]
            if lab == "TOTAUX":
                for c in s["cols"]:
                    totals[(ed, k, f, c)] = (r["cells"][c].value, s)
                continue
            prod_fr, unit = (lab.split(";") + [None])[:2]
            if m == "quantity":
                units[(ed, k, f, prod_fr)] = unit
            order.setdefault((k, f, prod_fr), len(order))
            for c in s["cols"]:
                cell = r["cells"][c]
                if m == "value" and cell.flag != "not_applicable":
                    vals[(ed, k, f, c)][prod_fr] = cell.value
                recs.append({"census": ed, "table_id": "country_products", "gallica_ark": s["ark"],
                             "source_page": s["page"], "gallica_view": s["view"], "year": int(c),
                             "country": COUNTRY[k][0], "country_fr": COUNTRY[k][1], "country_code": k,
                             "flow": f, "flow_fr": FLOW[f], "product": cp_slug(prod_fr), "product_fr": prod_fr,
                             "measure": m, "measure_fr": CP_MEASURE[m],
                             "unit": unit if m == "quantity" else "francs", "value": cell.value,
                             "flag": cell.flag or ("total_mismatch" if (int(c), k, f, cp_slug(prod_fr), m)
                                                   in CP_MISPRINTS else "")})
    for (ed, k, f, c), (tot, s) in sorted(totals.items()):
        CHK.eq(T_CP, f"{where(s)} {k} {f} {c}: sum of product values = TOTAUX",
               ssum(vals[(ed, k, f, c)].values()), tot)
        CHK.eq(T_CP, f"{where(s)} {k} {f} {c}: TOTAUX = commerce_trade_by_country (same edition)",
               tot, cty_tot.get((ed, f"{k}.{f}", c)))
    key = ["year", "country_code", "flow", "product", "measure"]
    kept, compared, diffs, n_ill = select_legible(recs, key, T_CP)
    for r in kept:
        if tuple(r[k] for k in key) in CP_REPRINT and not r["flag"]:
            r["flag"] = "reprint_corrected"
    porder = {}
    for (k, f, p), i in order.items():
        porder.setdefault((k, f, cp_slug(p)), i)
    kept.sort(key=lambda r: (r["year"], CP_COUNTRIES.index(r["country_code"]), r["flow"],
                             porder[(r["country_code"], r["flow"], r["product"])], r["measure"]))
    fails = CHK.fail[T_CP]
    flagged = [f"{r['census']} {r['year']} {r['country_code']} {r['flow']} {r['product']} {r['measure']} {r['flag']}"
               for r in kept if r["flag"]]
    res = dict(rows=len(kept), checks=CHK.n[T_CP], failed=list(fails), overlap_compared=compared,
               overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=sorted({s["ed"] for s in used}),
               value_type="quantities as printed and francs", illegible_printings_not_compared=n_ill,
               done=CP_DONE)
    if write:
        cols = COMMON + CP_DIMS + ["value", "flag"]
        write_csv(T_CP, cols, kept)
        write_notes(T_CP, CHAPTER, SCRIPT, kept, cols, CP_DOC,
                    "Relations commerciales avec les principaux pays de provenance et de destination",
                    "Trade with the principal countries of provenance and destination, by product "
                    "(quantity and value)",
                    CP_PARAS + ["Survey of the whole chapter: `commerce_survey.md`."],
                    CHK.n[T_CP], fails, compared, diffs, coverage_lines(used),
                    RULE4.replace("from the latest edition printing it", "from the latest edition printing it "
                                  "legibly"),
                    "Units: quantities in the unit printed in the UNITÉ column (Tête, Kilo, Quint = quintal "
                    "métrique, Hect/Hecto = hectolitre, Pièce, Paire, Gr = gramme), never converted; values in "
                    "francs. value_type: quantities and francs.")
    return res


CP_DONE = ("sgt1922 to sgt1930, all six countries")
# single misprinted cells identified by the TOTAUX check (printed value kept, flagged in every printing):
# (year, country, flow, product, measure)
CP_MISPRINTS = {(1920, "england", "export", "alfa", "value"),
                (1924, "usa", "import", "huiles_lourdes_et_residus_de_petrole", "value"),
                (1924, "italy", "import", "fils_de_coton", "value")}
CP_DIMS = ["country", "country_fr", "country_code", "flow", "flow_fr", "product", "product_fr", "measure",
           "measure_fr", "unit"]
CP_DOC = dict(DOC, table_id="`country_products` (Relations commerciales avec les principaux pays, by country)",
              census="edition the value is taken from: the latest edition printing that year legibly (rule 4)",
              year="calendar year of the trade",
              country="country of provenance (imports) or destination (exports), English",
              country_fr="country as printed in the heading of the table",
              country_code="short code (as in `commerce_trade_by_country`)",
              product="code derived from the printed line (ASCII slug of `product_fr`)",
              product_fr="line as printed (ditto marks of the line heading expanded); no nomenclature number is "
                         "printed in these tables",
              measure="`quantity` or `value`", measure_fr="quantité / valeur",
              unit="unit as printed in the UNITÉ column (its ditto marks resolved), `francs` for values",
              value="as printed; » stored as 0",
              flag="empty, `illegible` (gutter), `total_mismatch` (misprinted cell) or `reprint_corrected` (see "
                   "notes)")
CP_PARAS = [
    "Each country occupies two spreads per flow: the even view prints the product lines (grouped under Animaux et "
    "produits animaux, Produits végétaux, Produits minéraux, Fabrications; the group headings are not stored), "
    "the UNITÉ column and the quantities for ten years; the odd view the values in francs for the same lines and, "
    "at the end of each flow, a TOTAUX line of the values. TOTAUX is not stored: it is checked against the sum "
    "of the product values and against the country line of `commerce_trade_by_country` (same edition). No "
    "quantity total is printed (units differ). No nomenclature number is printed, so no `product_no` column is "
    "given; `product` is a code derived from the printed line.",
    "Editions: sgt1922 (f298-325, years 1913-1922), sgt1923 (f788-815, 1914-1923), sgt1924 (f1292-1319, "
    "1915-1924), sgt1925 (f360-387, 1916-1925), sgt1926 (f870-897, 1917-1926) and sgt1927 (f332-359, "
    "1918-1927), all six countries (France, Algérie, Angleterre, Italie, États-Unis, Belgique), both flows, "
    "transcribed in full. The tables are reprinted from standing type, so the same broken sorts recur in "
    "successive printings. sgt1926 and sgt1927 misprint some column heads (sgt1926 Angleterre exports 1923 headed "
    "1924, Italie exports 1924 headed 1914; sgt1927 likewise); the columns are taken in their printed order. "
    "sgt1925 adds three Italie export lines (Espèce mulassière; Os, sabots et cornes de bétail; Plomb en masses, "
    "barres ou plaques), and several lines change order between editions (stored under their own codes).",
    "Product codes are harmonised across editions: `product` is the ASCII slug of the line, so punctuation "
    "variants give one code (Italie exports *Bois Liège* / *Bois, Liège* -> `bois_liege`, *Bois Autres* / "
    "*Bois, Autres* -> `bois_autres`), and sgt1924 Italie imports *Papier et ses applications en 1923* and "
    "*Métaux en 1923* are coded as the earlier editions' *Papier et ses applications* and *Métaux* (the figures "
    "of the overlap years agree). `product_fr` is kept as printed in the edition the value is taken from. Œ is "
    "coded `oe`. sgt1924 drops two lines (France exports *Œufs de volailles*, Algérie exports *Huiles de "
    "grignons d'olives*); their 1923 figures come from sgt1923 only.",
    "Units are kept as printed in each edition, never converted. sgt1924 prints *Kilo* for Belgique imports "
    "*Peaux et pelleteries* and the lines below it (Machines et mécaniques, Wagons, Ouvrages en métaux, Armes, "
    "Autres marchandises), where sgt1922 and sgt1923 print *Quint*; the figures of the overlap years are "
    "identical, so one of the two unit columns is a misprint, but the CSV keeps the unit of the printing the "
    "value comes from (Quint for 1913-1914, Kilo for 1915-1927; sgt1925-1927 print Kilo as sgt1924). Other unit "
    "differences are only a missing unit "
    "on *Autres marchandises* in the earlier editions and *Quin.* / *Quint*. Belgique *Fils de coton* is printed "
    "in *1000 mètres*.",
    "Gutter. The quantity of the last year of each edition lies against the binding: its right-hand digits are "
    "hidden, so every last-year quantity is typed `?` (sgt1926 types the 1926 quantities that are wholly "
    "visible, and » as 0) and taken from the next edition (rule 4 with the "
    "refinement that an illegible printing gives way to the latest legible one). The 1927 quantities, printed "
    "only by sgt1927, stay `illegible` (300 rows; » visible is stored 0), as does the 1923 quantity of France "
    "exports *Œufs de volailles* (dropped by sgt1924). The value columns are legible, apart from single broken "
    "sorts typed `?` (listed in the transcription comments; each is stored from another printing).",
    "Overlap, sgt1922-1924. 11.384 printings were compared with the stored one; 31 cells differed after the first "
    "transcription. Each was re-read on the native-resolution image of every edition printing it. 24 were "
    "misreadings, mostly of broken sorts that recur in the three printings (a 6 with a damaged upper bow read "
    "as 5, a 0 with a broken lower left read as 9, a 5 with a broken stem read as 3, a broken 8 read as 3), and "
    "were corrected in the transcriptions: France imports Peaux brutes 1922 qty (sgt1923 223 -> 228), Fromages "
    "1920 qty (sgt1922 267.605 -> 267.606), Lait concentré 1921 qty (sgt1922, sgt1924 28.275 -> 28.276), "
    "Matériaux de construction 1921 qty (sgt1923 285.683 -> 285.688), Houille 1916 qty (sgt1923 4.392 -> "
    "4.992), Huiles de pétrole 1919 qty (sgt1922, sgt1924 154 -> 164), Horlogerie 1921 qty (sgt1923, sgt1924 "
    "3.591 -> 3.691), Peaux et pelleteries ouvrées 1916 value (sgt1922, sgt1923 2.510.545 -> 2.510.645); France "
    "exports Citrons 1918 qty (sgt1924 72.945 -> 72.915), Graine de lin 1916 value (sgt1922 145.973 -> "
    "115.973), Huiles de grignons 1921 value (sgt1923 2.382.575 -> 2.382.576), Vins de liqueur 1920 value "
    "(sgt1924 683.800 -> 685.800); Algérie exports Sel 1915 qty (sgt1923 16.479 -> 16.470), Vins 1918 value "
    "(sgt1923 1.130 -> 1.150); Angleterre imports Goudron minéral 1918 qty (sgt1924 2.232.254 -> 2.232.542: "
    "sgt1924 prints 2.232. 54 with the final 2 displaced above the line), Autres tissus 1920 qty (sgt1923 6.149 "
    "-> 6.140); Angleterre exports Eponges 1920 value (sgt1923 50.689 -> 50.680; the values of this line are "
    "multiples of 5), Orge 1923 value (sgt1924 17.174.390 -> 17.174.300, which closes the 1923 column); Italie "
    "imports Bois 1916 qty (sgt1923, sgt1924 3.599 -> 3.590), Colis postaux 1917 qty (sgt1923 31.929 -> "
    "31.920), Sucres 1922 value (sgt1922 1.730 -> 1.760, closing 1922), Bois 1915 value (sgt1922 81.852 -> "
    "81.862, closing 1915); Italie exports Plomb en masses 1915 qty (sgt1924 26.032 -> 26.062); États-Unis "
    "imports Maïs 1921 qty (sgt1923 65.353 -> 65.333), Métaux bruts 1922 qty (sgt1923 275.409 -> 275.499). "
    "The readings of the broken sorts in Vins de liqueur 1920, Vins 1918 (5 or 3) and the 0/9 cells are the "
    "most doubtful; each follows the majority of the printings or the rounding of the line.",
    "Overlap, sgt1925-1927 (29.158 printings compared in all six editions). The cells differing from another "
    "printing were re-read on the native-resolution images (by the transcribers, see the section comments, and "
    "again for this comparison where a check depends on them); two were mis-typed and are "
    "corrected in the transcriptions (sgt1926 France exports *Froment* 1919 value 24.485.640 -> 24.485.610; "
    "sgt1927 Italie imports *Fils de coton* 1920 qty 291.303 -> 291.308). The others stand as printed: "
    "(a) the later printing is a lone outlier and is passed over (`PASS_OVER`), the cell being stored from the "
    "latest other printing: Algérie imports *Laines en masses* 1920 value, sgt1927 1.791.951 (broken tens digit) "
    "against 1.791.931 in sgt1922-1925, stored from sgt1925; Belgique exports *Peaux brutes et préparées* 1924 "
    "value, sgt1926 '.98861' (garbled; sgt1927 illegible) against 16.988 in sgt1924-1925, which closes the 1924 "
    "column exactly, stored from sgt1925. (b) the stored latest printing agrees with the majority and an earlier "
    "printing is the outlier (broken sorts or a reprint slip): France exports *Vins de liqueur* 1920 (sgt1925 "
    "683.800, others 685.800), Algérie imports *Huile d'olive* 1921 (sgt1925 4.228, others 4.328), Angleterre "
    "imports *Goudron minéral* 1922 qty (sgt1926 5.837.829, others 5.887.829), France imports *Outils* 1923 qty "
    "(sgt1924 313.287, others 318.287), Algérie exports *Orge* 1923 qty (sgt1926 23.020, clear, others 28.020). "
    "(c) the latest printing corrects an earlier one: Italie imports *Beurre* 1924 qty, printed » by sgt1924 "
    "against a value of 1.243 francs, 1 by sgt1925-1927 (flagged `reprint_corrected`). (d) not decided by the "
    "checks, rule 4 kept: Algérie exports *Eponges* and *Vins* 1918 values (1.753 / 1.750 and 1.150 / 1.130, "
    "broken sorts; no combination closes the column); Algérie imports 1924 *Semoules en pâtes* (sgt1924 "
    "212.434, sgt1925-1927 61.960) and *Bois* (1.447.553, later 1.447.053): with the sgt1924 figures the 1924 "
    "residual is 10.000, with the later ones 160.974, but 61.960 francs for 295 quintals is the plausible unit "
    "value, so the later printing is kept; Algérie exports *Teintures et tanins* 1924 (sgt1924 586.850, later "
    "586.055; residuals 80.600 and 81.395); France exports *Phosphates* 1926 value (sgt1926 64.039.854, faint, "
    "sgt1927 64.030.854, clear; residuals 1.000 and 10.000); the 1925-1926 quantities printed in the sgt1926 "
    "gutter column and again, away from the gutter, by sgt1927 (Angleterre exports *Minerai de fer* 1925, "
    "France imports *Fruits et graines*, *Huiles d'olive*, *Huiles de graines*, *Bois*, *Ficelles* 1926, "
    "Algérie exports *Vins* 1926, Angleterre exports *Alfa* 1926), for which the sgt1927 reading is stored. "
    "(e) Algérie exports *Ouvrages de sparterie et de vannerie* quantity 1924-1926: sgt1925-1926 print 56.491, "
    "64.650 and 151.171, sgt1927 56, 64 and 151 (clear), all under the unit Quint; the values (112.982, "
    "135.324, 377.928 francs) give about 2 francs per unit with the first figures and 2.000-2.500 francs with "
    "the second, against 110-180 francs per quintal in 1918-1923, so the earlier figures look like kilograms and "
    "sgt1927 has dropped their last three digits; neither fits the printed unit, rule 4 kept (sgt1927).",
    "Genuine differences between the printings of sgt1922-1924 (kept as printed; the latest edition is "
    "stored): France exports "
    "Avoine 1916 qty (sgt1922 135.582, sgt1923/sgt1924 135.282) and Plomb en masses 1915 qty (sgt1922 16.571, "
    "later 16.371); Belgique imports Tissus de coton 1918 value (sgt1922 350, which closes TOTAUX 9.870; "
    "sgt1923/sgt1924 320, leaving 30) and Fils de coton 1921 qty (sgt1922 182.534, later 182.354); Belgique "
    "exports Phosphates naturels 1921 qty (sgt1922 725.652, later 725.625); France imports Fromages 1923 value "
    "(sgt1923 179.932, sgt1924 4.179.932; the 425.223 kg of 1923 make the sgt1924 figure the plausible one, "
    "although the sgt1923 column then exceeds its TOTAUX by 1.000.890 and the sgt1924 one by 5.000.890); Italie "
    "imports Fils de coton 1923 value (sgt1923 2.808.332, with the line above blank and the column adding "
    "exactly; sgt1924 3.973.566 and 370.437 above it, the column then 1.535.572 above TOTAUX). sgt1925-1927 "
    "reprint the later figure of each of these cells.",
    "Failed checks (each repeated in every edition printing the year unless stated; a printing with a `?` "
    "cell in the column is not checked). (i) Sum of the lines vs "
    "TOTAUX: every column with a residual was re-read on zoomed native-resolution crops (see the comments in "
    "the transcriptions) and stands as printed; the residuals are identical in the reprints, so they are in "
    "the printed tables. Round residuals (e.g. France imports 1920 -9.890.402, France exports 1916 "
    "-10.185.526 where *Vins ordinaires* 11.403.490 would explain 10.000.000 if read 1.403.490, Italie "
    "imports 1920 -999.991, États-Unis imports 1919 +1.000.000 and 1920 +1.991.400, Algérie exports 1923 "
    "+300.000) suggest dropped or wrong leading digits, but no single cell can be identified, so nothing is "
    "flagged. (ii) Three cells are identified as misprints and flagged `total_mismatch` (printed value kept): "
    "Angleterre exports *Alfa* 1920, printed 12.722 francs for 555.745 quintals (truncated; TOTAUX exceeds "
    "the lines by 12.769.413); États-Unis imports *Huiles lourdes* 1924, clearly 1.968.255 (1.868.255 closes "
    "1924); Italie imports *Fils de coton* 1924, faintly 515.797 (4.515.797 leaves +1 against a residual of "
    "+4.000.001). (iii) TOTAUX vs `commerce_trade_by_country`: France exports 1915 (-600.000), 1916 (+89.900) "
    "and 1919 (+9.000.000), Belgique exports 1919 (-600.000) and 1921 (+4.000), États-Unis imports 1916 (+300) "
    "and 1920 (-3.000.000), Algérie exports 1921 (+300) and sgt1922 Italie imports 1914 (+100.000) are "
    "disagreements between the two tables of the same edition, reprinted unchanged; sgt1923/sgt1924 Angleterre "
    "exports 1923 (51.221.639 against 51.221.669; the lines add to TOTAUX), États-Unis imports 1923 "
    "(+3.000.000) and exports 1923 (+90.500); sgt1924 Angleterre imports 1924 (TOTAUX 38.344.042 agrees with the "
    "lines, the other table prints 39.344.042), Algérie imports 1924 (7), Belgique exports 1924 (-3.000). "
    "TOTAUX is not stored, so these do not affect the CSV. sgt1922 1913-1914 residuals come from the gutter "
    "column (leading digits restored where TOTAUX allowed, otherwise as read).",
    "Failed checks of sgt1925-1927 (TOTAUX minus the lines; every column concerned re-read on zoomed "
    "native-resolution crops, see the comments of each section in the transcriptions). (i) The 1916-1924 "
    "residuals are those of sgt1922-1924, reprinted identically, except where an edition's own reading of a "
    "cell differs (the cells of (b)-(d) above): France exports 1920 +360.000 in sgt1925 (Vins de liqueur), "
    "Algérie imports 1921 +250 in sgt1925 (Huile d'olive), 1920 -8 in sgt1927 (Laines), 1924 +160.974 in "
    "sgt1925-1927 against +10.000 in sgt1924 (Semoules, Bois), Algérie exports 1918 +13 in sgt1925 and -7 in "
    "sgt1927 against -10 in sgt1922-1923 (Eponges, Vins), 1924 +81.395 against +80.600 (Teintures), Belgique "
    "exports 1924 -81.873 in sgt1926 (Peaux). (ii) Years first printed in sgt1925-1927, the same in every "
    "printing unless stated, none located: France imports 1925 +789.509, 1926 -94.900, 1927 -7.018.375; France "
    "exports 1925 +3.001.000, 1926 +1.000 (sgt1926) / +10.000 (sgt1927, Phosphates), 1927 -120; Algérie "
    "imports 1925 +1.000.000, 1927 +10.030.000; Algérie exports 1927 +100; Italie imports 1925 -1.020, 1927 "
    "-60.038; Italie exports 1926 -3.969.800, 1927 -929.460; États-Unis imports 1925 -1.409; Belgique imports "
    "1926 +2.001.000 (sgt1927; sgt1926 has Papier illegible). Angleterre imports and exports and États-Unis "
    "exports add exactly in 1925-1927. (iii) TOTAUX vs `commerce_trade_by_country`, new: Belgique imports 1926 "
    "(TOTAUX 28.407.376, the other table 26.407.376, against which the lines leave 1.000; sgt1926 and sgt1927); "
    "sgt1927 France imports 1927 (995.527.304 against 995.525.304) and Angleterre exports 1927 (71.077.327 "
    "against 71.149.725). The 1924 TOTAUX, reprinted by sgt1925-1927, give the same differences as in "
    "sgt1924. The three cells flagged `total_mismatch` (Angleterre *Alfa* 1920, États-Unis *Huiles lourdes* "
    "1924, Italie *Fils de coton* 1924) are printed identically by sgt1925-1927 and carry the flag in every "
    "printing.",
]
# the latest printing corrects an earlier one (printed value of the stored edition kept, flagged)
CP_REPRINT = {(1924, "italy", "import", "beurre", "quantity"): "sgt1924 prints », sgt1925-1927 print 1 (value "
              "1.243 francs in all four)"}


# ----------------------------------------------------------------- Commerce des principaux produits (f326-403)
#
# Two tables from the section *Commerce des principaux produits (1913-1922)* (sgt1922 f326-403; sgt1923 +490,
# sgt1924 +994): commerce_product_trade (a) quantities and b) values by year, per product line and flow) and
# commerce_product_trade_by_country (c) quantities by country of provenance / destination). Transcription format:
# the header comment before the first @product_trade section of transcribed/commerce_sgt1922.txt.
#
# To add an edition (e.g. sgt1923): transcribe its views with the same section names, group codes and product
# labels as printed, then add the edition and the views done to PT_DONE. Editions not listed in PT_DONE are
# ignored (no rows, no checks), whatever their transcription files contain.

T_PT = "commerce_product_trade"
T_PC = "commerce_product_trade_by_country"
# edition -> views transcribed (sgt1922 numbering + offset); sections outside these views are ignored
PT_DONE = {"sgt1922": (326, 403), "sgt1923": (326, 403), "sgt1924": (326, 403)}
PT_OFFSET = {"sgt1922": 0, "sgt1923": 490, "sgt1924": 994}
# group code -> (product class, group heading as printed, commerce_trade_by_category categories it belongs to)
PT_GROUP = {
    "live_animals": ("animal", "Animaux vivants", ("live_animals",)),
    "animal_spoils": ("animal", "Dépouilles d'animaux", ()),
    "animal_products": ("animal", "Produits animaux", ()),
    "fisheries": ("animal", "Pêches", ()),
    "cereals": ("vegetal", "Céréales et farineux alimentaires", ()),
    "fruits_seeds": ("vegetal", "Fruits et graines", ()),
    "vegetable_oils": ("vegetal", "Huiles végétales", ()),
    "other_vegetal": ("vegetal", "Autres produits végétaux", ()),
    "mineral_fuels": ("mineral", "Combustibles minéraux", ()),
    "mining": ("mineral", "Produits miniers", ()),
    "metals": ("mineral", "Métaux", ("metals",)),
    "chemicals": ("manufactures", "Produits chimiques", ("chemicals",)),
    "fabrics": ("manufactures", "Tissus", ()),
    "leather": ("manufactures", "Peaux et pelleterie", ("leather_goods",)),
    "metal_goods": ("manufactures", "Ouvrages en métaux", ("metal_goods",)),
    "other_manufactures": ("manufactures", "Autres produits fabriqués", ()),
}
# groups whose b) lines are the whole of their commerce_trade_by_category categories (sum checked)
PT_CAT_COMPLETE = set()
PT_MEASURE = {"quantity": "quantité", "value": "valeur en francs"}
# country as printed in the c) boxes -> code of COUNTRY (commerce_trade_by_country) or a new code
PT_COUNTRY = {v[1]: k for k, v in COUNTRY.items()}
PT_COUNTRY.update({"Etats-Unis": "usa", "Etats-Unis (Amérique)": "usa", "Indes (Comptoirs Anglais)": "india",
                   "Indes (Cies anglais)": "india"})
PT_COUNTRY_EXTRA = {"french_colonies": ("French colonies", "Colonies françaises"),
                    "gibraltar": ("Gibraltar", "Gibraltar"),
                    "argentina": ("Argentina", "République Argentine")}  # codes absent from COUNTRY
PT_COUNTRY.update({v[1]: k for k, v in PT_COUNTRY_EXTRA.items()})
# products of the c) boxes compared with commerce_country_products: product as in a) -> line of that table
PT_CP_PRODUCT = {p: p for p in ("Espèce chevaline", "Espèce mulassière", "Espèce asine", "Espèce bovine",
                                "Espèce ovine", "Espèce caprine", "Espèce porcine")}
# misprinted cells identified by a failing check (printed value kept, flagged total_mismatch):
# (edition, table, year, product, flow, measure or country)
# a) cells partly hidden in the fold, completed from the c) TOTAL of the same product and year (flag
# derived_from_totals): (edition, year, product, flow, measure)
PT_DERIVED = {("sgt1922", 1916, "Peaux brutes", "import", "quantity"),
              ("sgt1922", 1922, "Pommes de terre", "import", "value"),
              ("sgt1922", 1916, "Dattes communes", "import", "quantity"),
              ("sgt1922", 1916, "Vins ordinaires", "export", "quantity"),
              ("sgt1922", 1916, "Machines dynamo-électriques", "import", "quantity"),
              ("sgt1922", 1916, "Machines-outils", "import", "quantity")}
PT_MISPRINTS = {
    # c) Espèce ovine imports 1921: the countries add to 30.704, TOTAL and a) print 30.702; France prints 2
    # where commerce_country_products prints » (0), so the France cell is the misprint
    ("sgt1922", "pc", 1921, "Espèce ovine", "import", "france"),
    # a) Avoine 1924 (sgt1924 f1339): import 176.914 and export 14.537 printed exchanged; the c) boxes (f1344-1345)
    # give import 14.537 and export 176.914. Only sgt1924 prints 1924: kept as printed, flagged.
    ("sgt1924", "pt", 1924, "Avoine", "import", "quantity"),
    ("sgt1924", "pt", 1924, "Avoine", "export", "quantity"),
}


def pt_in_scope(s):
    lo, hi = PT_DONE.get(s["ed"], (1, 0))
    return lo + PT_OFFSET[s["ed"]] <= s["view"] <= hi + PT_OFFSET[s["ed"]]


def pt_avg_cols(c):
    a, b = c[1:].split("-")
    return [str(y) for y in range(int(a), int(b) + 1)]


def build_product_trade(secs, write):
    pt_secs = [s for s in secs if s["table"] in ("product_trade", "product_by_country") and s["ed"] in PT_DONE
               and pt_in_scope(s)]
    recs, crecs = [], []
    line = defaultdict(dict)       # (ed, group, measure, product, flow) -> {col: Cell}
    where_of = {}
    units, order = {}, {}
    for s in pt_secs:
        if s["table"] != "product_trade":
            continue
        g, m = s["group"], s["measure"]
        for r in s["rows"]:
            parts = r["label"].split(";")
            prod, flow = parts[0], parts[-1]
            if len(parts) == 3:
                units[(s["ed"], g, prod, flow)] = parts[1]
            key = (s["ed"], g, m, prod, flow)
            order.setdefault((g, prod), len(order))
            for c, cell in r["cells"].items():
                line[key][c] = (cell, s)
            where_of[key] = s
    # checks: printed averages, group TOTAL lines
    for key, cells in line.items():
        ed, g, m, prod, flow = key
        s = where_of[key]
        for c in cells:
            if not c.startswith("A"):
                continue
            ys = pt_avg_cols(c)
            vals = [cells[y][0].value if y in cells else None for y in ys]
            if any(x is None for x in vals) or cells[c][0].value is None:
                continue
            mean = sum(vals, Decimal(0)) / len(vals)
            CHK.eq(T_PT, f"{where(s)} {prod} {flow} {m}: average {c[1:]}", mean.quantize(Decimal("0.1")),
                   cells[c][0].value, tol=Decimal(1))
    for key, cells in line.items():
        ed, g, m, prod, flow = key
        if prod != "TOTAL":
            continue
        for c, (cell, s) in cells.items():
            parts = [line[k][c][0].value for k in line if k[:3] == (ed, g, m) and k[4] == flow
                     and k[3] != "TOTAL" and c in line[k]]
            CHK.eq(T_PT, f"{where(s)} {g} {flow} {m} {c}: sum of lines = TOTAL", ssum(parts), cell.value)
    # records of a) b)
    for key, cells in line.items():
        ed, g, m, prod, flow = key
        if prod == "TOTAL":
            continue
        cl, gfr, _ = PT_GROUP[g]
        unit = units.get((ed, g, prod, flow)) if m == "quantity" else "francs"
        for c, (cell, s) in cells.items():
            if c.startswith("A"):
                continue
            flag = cell.flag or ("total_mismatch" if (ed, "pt", int(c), prod, flow, m) in PT_MISPRINTS else
                                 "derived_from_totals" if (ed, int(c), prod, flow, m) in PT_DERIVED else "")
            recs.append({"census": ed, "table_id": "principal_products_ab", "gallica_ark": s["ark"],
                         "source_page": s["page"], "gallica_view": s["view"], "year": int(c),
                         "product_class": cl, "product_class_fr": PRODUCT_CLASS[cl], "product_group": g,
                         "product_group_fr": gfr, "product": cp_slug(prod), "product_fr": prod, "flow": flow,
                         "flow_fr": FLOW[flow], "measure": m, "measure_fr": PT_MEASURE[m], "unit": unit,
                         "value": cell.value, "flag": flag})
    # check b) group values against commerce_trade_by_category, where the group is the whole category
    cat = {}
    for s in secs:
        if s["table"] == "by_category":
            for lab, cs in rows_of(s).items():
                for c in s["cols"]:
                    cat[(s["ed"], lab, c)] = cs[c].value
    # c) by country
    for s in pt_secs:
        if s["table"] != "product_by_country":
            continue
        g, prod, flow = s["group"], s["product"], s["flow"]
        R = rows_of(s)
        tot = R.get("TOTAL", R.get("Néant"))
        for c in s["cols"]:
            CHK.eq(T_PC, f"{where(s)} {prod} {flow} {c}: sum of countries = TOTAL",
                   ssum(cs[c].value for lab, cs in R.items() if lab not in ("TOTAL", "Néant")) if "TOTAL" in R else None, tot[c].value)
            a = line.get((s["ed"], g, "quantity", prod, flow), {}).get(c)
            CHK.eq(T_PC, f"{where(s)} {prod} {flow} {c}: TOTAL = a) quantity", tot[c].value,
                   a[0].value if a else None)
        cl, gfr, _ = PT_GROUP[g]
        for lab, cs in R.items():
            if lab in ("TOTAL", "Néant"):
                continue
            k = PT_COUNTRY[lab]
            en = COUNTRY[k][0] if k in COUNTRY else PT_COUNTRY_EXTRA[k][0]
            for c in s["cols"]:
                cell = cs[c]
                flag = cell.flag or ("total_mismatch" if (s["ed"], "pc", int(c), prod, flow, k) in PT_MISPRINTS
                                     else "")
                crecs.append({"census": s["ed"], "table_id": "principal_products_c", "gallica_ark": s["ark"],
                              "source_page": s["page"], "gallica_view": s["view"], "year": int(c),
                              "product_class": cl, "product_class_fr": PRODUCT_CLASS[cl], "product_group": g,
                              "product_group_fr": gfr, "product": cp_slug(prod), "product_fr": prod,
                              "flow": flow, "flow_fr": FLOW[flow], "country": en, "country_fr": lab,
                              "country_code": k, "measure": "quantity", "measure_fr": "quantité",
                              "unit": s["unit"], "value": cell.value, "flag": flag})
    # c) vs commerce_country_products (same edition, same country, flow and product line, same unit)
    cp = {}
    for s in secs:
        if s["table"] == "country_products" and s["measure"] == "quantity":
            for r in s["rows"]:
                pfr, u = (r["label"].split(";") + [None])[:2]
                for c in s["cols"]:
                    cp[(s["ed"], s["country"], s["flow"], pfr, c)] = r["cells"][c].value
    xcmp, xdiff = 0, []
    for r in crecs:
        p = PT_CP_PRODUCT.get(r["product_fr"])
        x = cp.get((r["census"], r["country_code"], r["flow"], p, str(r["year"]))) if p else None
        if x is None or r["value"] is None:
            continue
        xcmp += 1
        if x != r["value"]:
            xdiff.append(f"{r['census']} {r['product_fr']} {r['flow']} {r['country_fr']} {r['year']}: "
                         f"c) {fmt_val(r['value'])}, commerce_country_products {fmt_val(x)}")
    # b) values of a group whose lines make up whole commerce_trade_by_category categories
    catcmp = []
    for g, (cl, gfr, cats) in PT_GROUP.items():
        if not cats:
            continue
        for ed in PT_DONE:
            for flow in FLOW:
                ks = [k for k in line if k[:3] == (ed, g, "value") and k[4] == flow and k[3] != "TOTAL"]
                if not ks:
                    continue
                for c in [c for c in line[ks[0]] if not c.startswith("A")]:
                    got = ssum(line[k][c][0].value for k in ks)
                    printed = ssum(cat.get((ed, f"{x}.{flow}", c)) for x in cats)
                    if g in PT_CAT_COMPLETE:
                        CHK.eq(T_PT, f"{where(line[ks[0]][c][1])} {g} {flow} {c}: sum of b) values = "
                               f"commerce_trade_by_category {'+'.join(cats)}", got, printed)
                    elif got is not None and printed is not None:
                        catcmp.append(f"{ed} {g} {flow} {c}: b) lines {fmt_val(got)} of category "
                                      f"{fmt_val(printed)} ({(got / printed * 100):.1f}%)" if printed else "")
    out = {}
    for T_, rs, key, dims, tid in (
            (T_PT, recs, ["year", "product_group", "product", "flow", "measure"], PT_DIMS, "ab"),
            (T_PC, crecs, ["year", "product_group", "product", "flow", "country_code"], PC_DIMS, "c")):
        kept, compared, diffs, n_ill = select_legible(rs, key, T_)
        kept.sort(key=lambda r: (r["year"], list(PT_GROUP).index(r["product_group"]),
                                 order[(r["product_group"], r["product_fr"])], list(FLOW).index(r["flow"]),
                                 r.get("country_code", ""), r["measure"]))
        fails = CHK.fail[T_]
        flagged = [" ".join(str(r[k]) for k in ["census"] + key) + f" {r['flag']}" for r in kept if r["flag"]]
        used = [s for s in pt_secs if (s["table"] == "product_trade") == (tid == "ab")]
        out[T_] = dict(rows=len(kept), checks=CHK.n[T_], failed=list(fails), overlap_compared=compared,
                       overlap_diffs=[list(d) for d in diffs], flagged=flagged,
                       editions=sorted({s["ed"] for s in used}), value_type="quantities as printed and francs",
                       illegible_printings_not_compared=n_ill,
                       done={e: f"f{a + PT_OFFSET[e]}-{b + PT_OFFSET[e]}" for e, (a, b) in PT_DONE.items()})
        if tid == "ab":
            out[T_].update(category_shares=catcmp)
        else:
            out[T_].update(cross_table_compared=xcmp, cross_table_diffs=xdiff)
        if write:
            cols = COMMON + dims + ["value", "flag"]
            write_csv(T_, cols, kept)
            if tid == "ab":
                write_notes(T_, CHAPTER, SCRIPT, kept, cols, PT_DOC, "Commerce des principaux produits : "
                            "importation et exportation par année solaire (quantité ; valeur en francs)",
                            "Trade in the principal products: imports and exports by calendar year (quantity; "
                            "value in francs)", PT_PARAS + PT_EDITION_PARAS + pt_cat_paras(catcmp), CHK.n[T_], fails, compared, diffs, coverage_lines(used),
                            RULE4.replace("from the latest edition printing it", "from the latest edition "
                                          "printing it legibly"), PT_UNIT)
            else:
                write_notes(T_, CHAPTER, SCRIPT, kept, cols, PC_DOC, "Commerce des principaux produits : "
                            "importation et exportation par pays de provenance et de destination",
                            "Trade in the principal products: imports and exports by country of provenance and "
                            "destination (quantity)", PC_PARAS + pt_cp_paras(xcmp, xdiff), CHK.n[T_], fails, compared, diffs,
                            coverage_lines(used), RULE4.replace("from the latest edition printing it",
                                                                "from the latest edition printing it legibly"),
                            PT_UNIT)
    return out[T_PT], out[T_PC]


PT_EDITION_PARAS = [
    "Editions sgt1922 (1913-1922), sgt1923 (1914-1923) and sgt1924 (1915-1924), each transcribed from its own scans "
    "and verified separately (blind samples of 80 stored cells: 80/80 in each of sgt1923 and sgt1924; every "
    "failing check re-read or traced). Each year is stored from the latest edition printing it legibly; the other "
    "printings are compared and the differences listed below. Printings shown by the page to be misprints are "
    "passed over: Peaux brutes import 1916 (sgt1923 and sgt1924 print 38; the c) TOTALs and sgt1922 give 384, "
    "stored from sgt1922) and the exchanged sgt1924 1918 export lines of Dattes communes and Graine de lin "
    "(stored from sgt1923, which agrees with the c) TOTALs and the printed averages). Avoine 1924 (sgt1924 only): "
    "a) prints import 176.914 and export 14.537, which the c) boxes give the other way round; kept as printed, "
    "flagged `total_mismatch`. Most failures are printed averages that disagree with the printed years by round "
    "amounts (1.000, 10.000, 1.000.000), consistent with addition slips in the original; the year cells were "
    "re-read and, for quantities, agree with the independent c) TOTALs.",
]


def pt_cp_paras(n, diffs):
    p = (f"Comparison with `commerce_country_products` (same edition, country, flow and line): {n} cells compared, "
         f"{len(diffs)} differ.")
    if diffs:
        p += (" The differing cells were re-read on both tables' images and stand as printed (the two tables of "
              "the same edition disagree; neither is corrected): " + "; ".join(diffs) + ".")
    return [p] + PC_XNOTES


def pt_cat_paras(rows):
    if not rows:
        return []
    return ["Share of the commerce_trade_by_category value covered by the b) lines of each group (information, "
            "not a check; the categories also contain products not detailed here): " + "; ".join(rows) + "."]


PT_DIMS = ["product_class", "product_class_fr", "product_group", "product_group_fr", "product", "product_fr",
           "flow", "flow_fr", "measure", "measure_fr", "unit"]
PC_DIMS = ["product_class", "product_class_fr", "product_group", "product_group_fr", "product", "product_fr",
           "flow", "flow_fr", "country", "country_fr", "country_code", "measure", "measure_fr", "unit"]
PT_DOC = dict(DOC, table_id="`principal_products_ab` (Commerce des principaux produits, a) quantité and b) valeur "
                            "en francs, par année solaire)",
              census="edition the value is taken from: the latest edition printing that year legibly (rule 4)",
              product_group="code of the group heading (e.g. `live_animals`)",
              product_group_fr="group heading as printed (e.g. *Animaux vivants*)",
              product="code derived from the printed line (ASCII slug of `product_fr`)",
              product_fr="product line as printed; no nomenclature number is printed in these tables",
              measure="`quantity` (table a) or `value` (table b)", measure_fr="quantité / valeur en francs",
              unit="unit as printed in the UNITÉ column of table a) (its ditto resolved), `francs` for values",
              value="as printed; » stored as 0",
              flag="empty, `illegible` or `total_mismatch` (misprinted cell, see notes)")
PC_DOC = dict(PT_DOC, table_id="`principal_products_c` (Commerce des principaux produits, c) par pays de "
                               "provenance et de destination)",
              country="country of provenance (imports) or destination (exports), English",
              country_fr="country as printed", country_code="short code (as in `commerce_trade_by_country`)",
              measure="`quantity`", measure_fr="quantité",
              unit="unit as printed in the heading of the box (e.g. *par têtes*, *en quintaux*)")
PC_XNOTES = []   # explanations of the differences with commerce_country_products
PT_UNIT = ("Units: quantities in the unit printed (Tête, Kilo, Quint = quintal métrique, Hectol. = hectolitre, "
           "Pièce), never converted; values in francs. value_type: quantities and francs.")
PT_PARAS = [
    "Each product group of the section *Commerce des principaux produits (1913-1922)* prints a) quantities and "
    "b) values in francs by calendar year, one line per product and flow (Importation / Exportation), followed "
    "by three averages (*Moyenne des années* 1913-1917, 1918-1922, 1913-1922). The averages are not stored; "
    "each is checked against the mean of the stored years (the printed averages are rounded or truncated to "
    "the unit, so a difference below 1 passes). The quantities by country of the same products (table c) are "
    "in `commerce_product_trade_by_country`; their TOTAL lines are checked against the a) quantities.",
    "Survey of the whole chapter and of the views still to transcribe: `commerce_survey.md`.",
]
PC_PARAS = [
    "Table c) of each product group of the section *Commerce des principaux produits (1913-1922)*: for each "
    "product, one box of imports by country of provenance (even view) and one of exports by country of "
    "destination (odd view), quantities for ten years, with a TOTAL line. TOTAL is not stored: it is checked "
    "against the sum of the countries and against the a) quantity of `commerce_product_trade` (same edition). "
    "Where the product and the country also appear in `commerce_country_products` (same line and unit), the "
    "quantities are compared as well. Boxes printed *Néant* are not stored.",
    "Survey of the whole chapter and of the views still to transcribe: `commerce_survey.md`.",
]


def build(write):
    secs = []
    for ed in EDITIONS_DONE:
        secs += parse(TR / f"commerce_{ed}.txt", ed)
    general = defaultdict(dict)
    for s in secs:
        if s["table"] == "general":
            check_general(s)
            R = rows_of(s)
            for c in s["cols"]:
                general[(s["ed"], c)] = {f: R[f][c].value for f in FLOW}
    recs = []
    used = []
    by_class = {}
    for s in secs:
        if s["table"] == "by_class":
            for lab, cs in rows_of(s).items():
                for c in s["cols"]:
                    by_class[(s["ed"], c, lab)] = cs[c].value
    for s in secs:
        if s["table"] == "by_class":
            check_by_class(s, general)
            recs += records(s)
            used.append(s)
    kept, compared, diffs = select_latest(recs, ["year", "product_class", "flow"])
    kept.sort(key=lambda r: (r["year"], list(PRODUCT_CLASS).index(r["product_class"]), r["flow"]))
    fails = CHK.fail[T]
    flagged = [f"{r['census']} {r['year']} {r['product_class']} {r['flow']}" for r in kept if r["flag"]]
    res = {T: dict(rows=len(kept), checks=CHK.n[T], failed=list(fails), overlap_compared=compared,
                   overlap_diffs=[list(d) for d in diffs], flagged=flagged, editions=EDITIONS_DONE,
                   value_type="francs")}
    res[T_CAT] = build_category(secs, by_class, write)
    res[T_ORG] = build_origin(secs, by_class, write)
    res[T_CTY] = build_country(secs, write)
    res[T_CUS] = build_customs(secs, write)
    res[T_EXP] = build_export(secs, write)
    res[T_PORT] = build_nav_port(secs, write)
    res[T_FLAG] = build_nav_flag(secs, write)
    res[T_YR] = build_nav_yearly(secs, write)
    res[T_CAB] = build_cabotage(secs, write)
    res[T_FISH] = build_fisheries(secs, write)
    res[T_SLA] = build_slaughter(secs, write)
    res[T_CER] = build_cereals(secs, write)
    res[T_CST] = build_cereals_stocks(secs, write)
    res[T_OW] = build_oil_wine(secs, write)
    res[T_PRI] = build_prices(secs, write)
    res[T_WH] = build_warehouses(secs, write)
    res[T_WM] = build_weights(secs, write)
    res[T_CHEM] = build_chemistry(secs, write)
    res[T_CP] = build_country_products(secs, write)
    res[T_PT], res[T_PC] = build_product_trade(secs, write)
    if write:
        cols = COMMON + DIMS + ["value", "flag"]
        write_csv(T, cols, kept)
        expl = ["Explanation of the failed checks. (i) Nine failures are the 1915 misprints described above (vegetal "
                "Total, manufactures import and Total), repeated in each of the three editions printing 1915; re-read on "
                "native-resolution crops of f282, f772 and f1276. "
                "(ii) sgt1924, 1924: the four classes sum to 929.943.922 (imports) and 582.452.535 (exports), "
                "while the a) table prints 927.943.882 and 582.353.545 (differences 2.000.040 and 98.990). Every "
                "class line agrees with its class total, so the b) table is internally consistent; the a) table "
                "and the c) category TOTAUX agree with each other, so b) was probably set from a different "
                "(provisional) state of the 1924 returns. Every 1924 cell of f1277 was re-read on a zoomed "
                "native-resolution crop and stands as transcribed. The c) category table of the same edition differs "
                "from b) on manufactures import (604.302.406), manufactures export (44.630.178) and animal export "
                "(54.347.670), but the differences (2.000.100, 109.100, -110) do not equal the a) discrepancies, so "
                "no single b) cell can be identified as the misprint and nothing is flagged. "
                "(iii) sgt1925, sgt1926 and sgt1927 reprint the 1924 column of a) and b) unchanged (the same two "
                "failures, 2.000.040 and 98.990, in each; f345, f855 and f317 re-read on native crops), and their "
                "c) tables reprint the same 1924 category cells, so the later editions do not settle the 1924 "
                "discrepancy; the stored 1924 rows (from sgt1927) are as printed, nothing flagged. Every other "
                "year of sgt1925-1927 (1916-1923, 1925-1927) passes both checks, and the 1916-1924 cells agree with "
                "every earlier printing (no overlap difference)."]
        paras = PARAS + expl + ["Survey of the whole chapter: `commerce_survey.md`."]
        write_notes(T, CHAPTER, SCRIPT, kept, cols, DOC,
                    "Renseignements généraux : résumé des importations et des exportations par classe de produits "
                    "(valeur en francs)",
                    "General information: imports and exports by class of products (value in francs)",
                    paras, CHK.n[T], fails, compared, diffs, coverage_lines(used), RULE4,
                    "Unit: francs (current values; see footnote on valuation from 1920). value_type: francs.")
        write_validation(OUT / f"{PREFIX}_validation.json",
                         dict(res, _chapter_views=CHAPTER_VIEWS, _editions_done=EDITIONS_DONE,
                              _passed_over=[[e, t, list(k), n] for (e, t, k), n in PASS_OVER.items()],
                              _remaining="see commerce_survey.md, section 'Work plan and status'"))
    return res


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    res = build(write=(mode == "build"))
    for out, d in res.items():
        print(f"{out}: {d['rows']} rows, {d['checks']} checks, {len(d['failed'])} failed, "
              f"{d['overlap_compared']} compared, {len(d['overlap_diffs'])} diffs, {len(d['flagged'])} flagged")
        for f in d["failed"]:
            print("   FAIL", f)
        for x in d["overlap_diffs"]:
            print("   DIFF", x)
        for x in d.get("cross_table_diffs", []):
            print("   XDIFF", x)
        for x in d.get("category_shares", []):
            print("   CAT", x)


if __name__ == "__main__":
    main()
