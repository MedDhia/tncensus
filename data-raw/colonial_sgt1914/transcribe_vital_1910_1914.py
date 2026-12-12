"""Verified transcription of 1910-1914 Indigenous Muslim & Jewish vital statistics
from Statistique generale de la Tunisie, Annee 1914 (pp. 24-25, PDF pp. 31-32,
BnSP INSEE ark:/12148/bc6p06z32vj).
"""
import os
import pandas as pd

OUT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "inst", "extdata", "colonial")
)
ARK = "bc6p06z32vj"
CENSUS = "sgt1914"

# Printed p. 24 (PDF p. 31): Etat-civil indigene - Musulmans (1910-1914)
# (caidat, [(b10, d10), (b11, d11), (b12, d12), (b13, d13), (b14, d14)])
MUSLIMS = [
    ("Tunis-Ville", [(2565, 3378), (2429, 3653), (2438, 2774), (2663, 2766), (2472, 2886)]),
    ("Tunis-Banlieue", [(992, 1097), (964, 1775), (964, 594), (1326, 787), (1291, 849)]),
    ("Sousse-Ville", [(152, 292), (190, 310), (255, 256), (279, 258), (310, 294)]),
    ("Sousse-Caïdat", [(1960, 2213), (1551, 1963), (1634, 1390), (2050, 1157), (2409, 1505)]),
    ("Monastir", [(1471, 1210), (2019, 2042), (2013, 2099), (2242, 1297), (2124, 1748)]),
    ("Kairouan", [(1329, 1506), (902, 1426), (1350, 985), (1640, 1225), (1312, 1442)]),
    ("Djemmal", [(630, 609), (None, None), (None, None), (None, None), (None, None)]),
    ("Mahdia", [(972, 950), (1160, 1284), (1268, 1095), (1556, 743), (1533, 1062)]),
    ("Bizerte", [(662, 958), (1203, 1759), (1130, 659), (1264, 700), (1382, 760)]),
    ("Cap-Bon", [(2404, 1865), (1506, 1713), (1304, 897), (1979, 1161), (1748, 1246)]),
    ("Béja", [(344, 423), (483, 515), (538, 638), (769, 630), (1129, 1070)]),
    ("Djerba", [(None, None), (269, 349), (487, 223), (408, 184), (533, 323)]),
    ("Enfida", [(None, None), (1144, 1755), (1311, 645), (1583, 689), (1699, 959)]),
    ("Mateur", [(None, None), (976, 1666), (890, 439), (1510, 579), (902, 571)]),
    ("Kef", [(None, None), (1641, 1538), (1419, 754), (1392, 584), (2243, 1025)]),
    ("Tadjerouine", [(None, None), (1449, 1130), (1609, 848), (1767, 662), (1508, 710)]),
    ("Téboursouk", [(None, None), (363, 497), (208, 164), (329, 215), (494, 419)]),
    ("Sfax", [(None, None), (1637, 1474), (1591, 1523), (1484, 956), (2816, 1428)]),
    ("Aïn-Draham", [(None, None), (753, 498), (785, 355), (1143, 412), (1146, 577)]),
    ("Djendouba", [(None, None), (733, 695), (605, 354), (620, 370), (648, 407)]),
    ("Regba", [(None, None), (773, 452), (605, 263), (780, 293), (816, 332)]),
    ("Ouled-bou-Salem", [(None, None), (538, 446), (407, 256), (690, 272), (541, 315)]),
    ("Zaghouan", [(None, None), (444, 999), (338, 216), (604, 294), (712, 455)]),
    ("Soliman", [(None, None), (778, 815), (898, 590), (1126, 802), (880, 762)]),
    ("Medjez-el-Bab", [(None, None), (None, None), (843, 475), (981, 515), (1289, 674)]),
    ("Gafsa", [(None, None), (None, None), (None, None), (998, 538), (1194, 979)]),
    ("Hammama", [(None, None), (None, None), (None, None), (1214, 482), (984, 746)]),
    ("Tozeur", [(None, None), (None, None), (None, None), (1210, 914), (1223, 960)]),
    ("Ouerghemma", [(None, None), (None, None), (None, None), (2410, 821), (382, 227)]),
    ("Ben-Gardane", [(None, None), (None, None), (None, None), (172, 78), (583, 412)]),
    ("Tatahouine", [(None, None), (None, None), (None, None), (239, 175), (972, 533)]),
    ("Zarzis", [(None, None), (None, None), (None, None), (53, 25), (325, 365)]),
    ("Matmata", [(None, None), (None, None), (None, None), (506, 374), (468, 326)]),
    ("Nefzaoua", [(None, None), (None, None), (None, None), (718, 452), (948, 439)]),
    ("Arad", [(None, None), (None, None), (None, None), (None, None), (1549, 1106)]),
    ("Zlass", [(None, None), (None, None), (None, None), (None, None), (1344, 1080)]),
    ("Ouled Ayar", [(None, None), (None, None), (None, None), (None, None), (785, 452)]),
    ("Ouled Ooun", [(None, None), (None, None), (None, None), (None, None), (548, 356)]),
    ("Skhira", [(None, None), (None, None), (None, None), (None, None), (287, 247)]),
    ("Souassi", [(None, None), (None, None), (None, None), (None, None), (689, 485)]),
    ("Fraichiches", [(None, None), (None, None), (None, None), (None, None), (1181, 745)]),
    ("Madjeurs", [(None, None), (None, None), (None, None), (None, None), (1095, 627)]),
]

# Printed p. 25 (PDF p. 32): Etat-civil indigene - Israelites (1910-1914)
JEWS = [
    ("Tunis-Ville", [(920, 602), (944, 783), (936, 467), (1027, 559), (938, 548)]),
    ("Tunis-Banlieue", [(28, 11), (22, 4), (16, 1), (24, 2), (43, 21)]),
    ("Sousse-Ville", [(111, 55), (88, 59), (95, 56), (103, 22), (99, 62)]),
    ("Monastir", [(29, 24), (33, 27), (22, 15), (28, 18), (29, 17)]),
    ("Kairouan", [(14, 4), (13, 21), (11, 6), (24, 10), (21, 10)]),
    ("Mahdia", [(1, 1), (9, 16), (7, 2), (9, 0), (10, 3)]),
    ("Bizerte", [(14, 7), (35, 24), (39, 17), (36, 22), (38, 21)]),
    ("Cap-Bon", [(16, 13), (10, 21), (13, 9), (40, 14), (64, 31)]),
    ("Djerba", [(68, 69), (95, 64), (145, 92), (158, 84), (150, 112)]),
    ("Enfida", [(None, None), (1, 0), (1, 0), (1, 0), (1, 0)]),
    ("Béja", [(None, None), (14, 6), (14, 5), (15, 4), (30, 14)]),
    ("Mateur", [(None, None), (18, 12), (11, 5), (13, 4), (15, 4)]),
    ("Kef", [(None, None), (27, 17), (19, 6), (29, 7), (22, 6)]),
    ("Téboursouk", [(None, None), (None, None), (None, None), (1, 0), (None, None)]),
    ("Sfax", [(None, None), (41, 3), (39, 5), (9, 8), (59, 16)]),
    ("Djendouba", [(None, None), (1, 1), (None, None), (None, None), (2, 0)]),
    ("Ouled-bou-Salem", [(None, None), (1, 1), (1, 0), (1, 1), (2, 0)]),
    ("Soliman", [(None, None), (12, 9), (12, 6), (10, 15), (12, 5)]),
    ("Medjez-el-Bab", [(None, None), (None, None), (8, 2), (3, 0), (1, 0)]),
    ("Gafsa", [(None, None), (None, None), (None, None), (7, 4), (10, 10)]),
    ("Tozeur", [(None, None), (None, None), (None, None), (8, 3), (6, 0)]),
    ("Ouerghemma", [(None, None), (None, None), (None, None), (29, 11), (9, 4)]),
    ("Ben-Gardane", [(None, None), (None, None), (None, None), (0, 1), (4, 3)]),
    ("Tatahouine", [(None, None), (None, None), (None, None), (2, 1), (12, 5)]),
    ("Zarzis", [(None, None), (None, None), (None, None), (2, 0), (12, 9)]),
    ("Matmata", [(None, None), (None, None), (None, None), (1, 2), (3, 1)]),
    ("Nefzaoua", [(None, None), (None, None), (None, None), (5, 6), (12, 7)]),
    ("Arad", [(None, None), (None, None), (None, None), (None, None), (119, 83)]),
    ("Fraichiches", [(None, None), (None, None), (None, None), (None, None), (1, 0)]),
]

years = [1910, 1911, 1912, 1913, 1914]
rows = []
for rel, pg, vw, dataset in [("muslim", 24, 31, MUSLIMS), ("jewish", 25, 32, JEWS)]:
    for caidat, pairs in dataset:
        for yr, (b, d) in zip(years, pairs):
            if b is not None:
                rows.append((CENSUS, ARK, "vital_indigenous_1910_1914", pg, vw, yr, caidat, rel, "births", b, None))
            if d is not None:
                rows.append((CENSUS, ARK, "vital_indigenous_1910_1914", pg, vw, yr, caidat, rel, "deaths", d, None))

df = pd.DataFrame(rows, columns=[
    "census", "gallica_ark", "table_id", "source_page", "gallica_view", "year",
    "caidat", "religion", "event", "value", "flag"
])
df.to_parquet(os.path.join(OUT_DIR, "vital_indigenous_1910_1914.parquet"), index=False, compression="snappy")

# Update colonial index.parquet
idx_path = os.path.join(OUT_DIR, "index.parquet")
idx = pd.read_parquet(idx_path)
new_row = pd.DataFrame([{
    "table": "vital_indigenous_1910_1914",
    "census": "sgt",
    "table_id": "vital_indigenous_1910_1914",
    "title_fr": "État-civil indigène (Musulmans et Israélites) : Statistique des naissances et des décès constatés depuis l'année 1910 (1910-1914)",
    "title_en": "Indigenous vital statistics (Muslims and Jews): births and deaths by caïdat (1910-1914)",
    "pages": "24-25",
    "gallica_ark": ARK,
    "n_rows": len(df),
    "value_type": "count",
}])
idx = idx[idx["table"] != "vital_indigenous_1910_1914"]
idx = pd.concat([idx, new_row], ignore_index=True)
idx["n_rows"] = idx["n_rows"].astype("int64")
idx.to_parquet(idx_path, index=False, compression="snappy")

print(f"OK vital_indigenous_1910_1914: {len(df)} rows")
print(df.groupby(["religion", "year", "event"])["value"].sum().unstack("event").to_string())
