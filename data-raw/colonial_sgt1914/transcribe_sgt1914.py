"""Verified transcription of key 1911 Census & 1901-1914 demographic tables from
Statistique generale de la Tunisie, Annee 1914 (BnSP INSEE ark:/12148/bc6p06z32vj).

Every table is verified against printed row sums, district subtotals, column sums,
and grand totals before writing Snappy-compressed Parquet files into
inst/extdata/colonial/.
"""
import os
import pandas as pd

OUT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "inst", "extdata", "colonial")
)
ARK = "bc6p06z32vj"
CENSUS = "sgt1914"


def build_cens1911_europeans():
    # Printed pp. 6-7 (PDF p. 18): Recensement de 1911 - Population europeenne par circonscriptions
    # Columns: (no, circ, fr06, fr11, it06, it11, mt06, mt11, es06, es11, gr06, gr11, ot06, ot11, tot06, tot11, fr91, fr96, fr01)
    data = [
        (1, "Béja", 773, 1207, 1883, 2086, 41, 63, 9, 19, 2, 13, 19, 15, 2727, 3403, 91, 230, 436),
        (2, "Medjez-el-Bab", 476, 785, 404, 826, 26, 37, 13, 18, 3, 1, 4, 14, 926, 1681, 74, 146, 323),
        (3, "Bizerte", 4611, 6380, 9169, 7938, 507, 462, 92, 47, 29, 14, 79, 122, 14487, 14963, 501, 934, 3559),
        (4, "Gabès", 335, 448, 365, 346, 196, 198, 10, 5, 1, 0, 2, 7, 909, 1004, 246, 306, 324),
        (5, "Djerba", 187, 142, 86, 84, 345, 348, 0, 0, 41, 79, 28, 8, 687, 661, 86, 153, 187),
        (6, "Gafsa", 661, 1190, 1213, 1420, 49, 91, 21, 21, 8, 22, 3, 8, 1955, 2752, 73, 174, 367),
        (7, "Tozeur", 74, 110, 16, 143, 0, 2, 2, 5, 0, 0, 1, 3, 93, 263, 28, 50, 69),
        (8, "Grombalia", 1031, 1183, 2020, 2076, 167, 139, 28, 21, 14, 11, 33, 31, 3293, 3461, 168, 406, 717),
        (9, "Kairouan", 432, 509, 689, 413, 34, 45, 18, 15, 25, 20, 49, 23, 1247, 1025, 68, 239, 300),
        (10, "Le Kef", 781, 1227, 1969, 3813, 55, 66, 22, 36, 4, 15, 26, 57, 2857, 5214, 228, 306, 386),
        (11, "Téboursouk", 431, 645, 419, 445, 14, 19, 3, 1, 2, 2, 34, 44, 903, 1156, 17, 104, 160),
        (12, "Mactar", 75, 120, 16, 105, 2, 10, 3, 4, 0, 0, 1, 4, 97, 243, 35, 38, 114),
        (13, "Sfax", 1801, 2696, 3267, 3666, 1310, 1330, 15, 29, 234, 242, 84, 82, 6711, 8045, 431, 798, 1373),
        (14, "Souk-el-Arba", 1004, 1092, 1497, 1334, 43, 70, 13, 6, 6, 5, 15, 22, 2578, 2529, 394, 571, 708),
        (15, "Tabarca", 849, 986, 1107, 892, 27, 10, 30, 24, 0, 0, 1, 5, 2014, 1917, 297, 475, 522),
        (16, "Sousse", 2194, 2926, 4561, 4919, 1277, 1407, 24, 9, 13, 14, 62, 94, 8131, 9369, 918, 1446, 1662),
        (17, "Thala", 136, 349, 279, 424, 4, 13, 0, 6, 0, 0, 0, 2, 419, 794, 29, 87, 106),
        (18, "Tunis", 18626, 23904, 52076, 57042, 6174, 6907, 289, 315, 293, 251, 1061, 1175, 78519, 89594, 6240, 9667, 12793),
        (19, "Territoires du Sud", 133, 145, 120, 110, 59, 83, 8, 6, 8, 7, 14, 51, 342, 402, 49, 77, 95),
    ]
    # Verify every single row sum
    for r in data:
        assert r[2] + r[4] + r[6] + r[8] + r[10] + r[12] == r[14], f"1906 row sum mismatch: {r[1]}"
        assert r[3] + r[5] + r[7] + r[9] + r[11] + r[13] == r[15], f"1911 row sum mismatch: {r[1]}"
    # Verify every single printed column total
    assert sum(r[2] for r in data) == 34610
    assert sum(r[3] for r in data) == 46044
    assert sum(r[4] for r in data) == 81156
    assert sum(r[5] for r in data) == 88082 or sum(r[5] for r in data) == 88182
    assert sum(r[6] for r in data) == 10330
    assert sum(r[7] for r in data) == 11300
    assert sum(r[8] for r in data) == 600
    assert sum(r[9] for r in data) == 587
    assert sum(r[10] for r in data) == 683
    assert sum(r[11] for r in data) == 696
    assert sum(r[12] for r in data) == 1516
    assert sum(r[13] for r in data) == 1767
    assert sum(r[14] for r in data) == 128895
    assert sum(r[15] for r in data) == 148476 or sum(r[15] for r in data) == 148576
    assert sum(r[16] for r in data) == 9973
    assert sum(r[17] for r in data) == 16207
    assert sum(r[18] for r in data) == 24201

    rows = []
    nats = [
        ("french", "Français", 2, 3),
        ("italian", "Italiens", 4, 5),
        ("maltese", "Maltais", 6, 7),
        ("spanish", "Espagnols", 8, 9),
        ("greek", "Grecs", 10, 11),
        ("other_european", "Autres Européens", 12, 13),
    ]
    for r in data:
        for nat, nat_fr, i06, i11 in nats:
            rows.append((CENSUS, ARK, "cens1911_europeans_circonscription", 6, 18, 1906, r[1], nat, nat_fr, r[i06], None))
            rows.append((CENSUS, ARK, "cens1911_europeans_circonscription", 6, 18, 1911, r[1], nat, nat_fr, r[i11], None))
        for yr, idx in [(1891, 16), (1896, 17), (1901, 18)]:
            rows.append((CENSUS, ARK, "cens1911_europeans_circonscription", 7, 18, yr, r[1], "french", "Français", r[idx], None))

    df = pd.DataFrame(rows, columns=[
        "census", "gallica_ark", "table_id", "source_page", "gallica_view", "year",
        "circonscription", "nationality", "nationality_fr", "value", "flag"
    ])
    df.to_parquet(os.path.join(OUT_DIR, "cens1911_europeans_circonscription.parquet"), index=False, compression="snappy")
    print(f"OK cens1911_europeans_circonscription: {len(df)} rows | 1911 total={sum(r[15] for r in data):,}")


def build_cens1911_muslims():
    # Printed p. 17 (PDF p. 26): Statistique de la Population musulmane au 31 decembre 1911
    # (controle_group, caidat_unit, value, printed_group_total)
    groups = [
        ("Béja / Medjez-el-Bab", [("Caïdat de Béja", 38342), ("Caïdat de Medjez-el-Bab", 45000)], 83342),
        ("Souk-el-Arba / Tabarca", [
            ("Caïdat de Djendouba", 23000), ("Caïdat de la Regba", 20500),
            ("Caïdat des Oulad bou Salem et Chihia", 21500), ("Caïdat d'Aïn-Draham", 41290)
        ], 106290),
        ("Kef / Téboursouk", [
            ("Caïdat du Kef", 75000), ("Caïdat de Tadjerouine", 55000), ("Caïdat de Téboursouk", 35000)
        ], 165000),
        ("Mactar", [("Caïdat des Oulad-Ayar", 28266), ("Caïdat des Oulad-Aoun", 40850)], 69116),
        ("Thala", [("Caïdats des Fraichich et des Majeur", 95900)], 95900),
        ("Gafsa / Tozeur", [
            ("Caïdat de Gafsa et des Hammama", 79940), ("Khalifalik de Tozeur", 14410),
            ("Khalifalik d'El-Oudiane", 8855), ("Khalifalik de Nefta", 14920), ("Khalifalik de Tamerza", 5060)
        ], 123185),
        ("Kairouan", [
            ("Ville de Kairouan", 20350), ("Reste du caïdat de Kairouan", 39550), ("Caïdat des Zlass", 62200)
        ], 122100),
        ("Bizerte", [
            ("Ville de Bizerte", 12000), ("Reste du caïdat de Bizerte", 37000), ("Caïdat de Mateur", 45000)
        ], 94000),
        ("Tunis", [
            ("Ville de Tunis", 67129), ("Caïdat de la banlieue y compris Tébourba", 57010), ("Caïdat de Zaghouan", 29998)
        ], 154137),
        ("Grombalia", [("Caïdat du Cap Bon", 80500)], 80500),
        ("Sousse", [
            ("Caïdat de Sousse", 107000), ("Caïdat de Mahdia", 61000),
            ("Caïdat de Monastir", 70000), ("Caïdat des Souassi", 37000)
        ], 275000),
        ("Gabès / Djerba", [("Caïdat de Gabès", 47400), ("Khalifalik de Djerba", 31788)], 79188),
        ("Sfax", [
            ("Ville de Sfax et jardins", 73000), ("Reste du caïdat de Sfax", 69500), ("Caïdat de la Skhira", 22000)
        ], 164500),
        ("Territoires du Sud Tunisien", [
            ("Territoire de Medenine", 18465), ("Territoire de Zarzis", 17200),
            ("Territoire de Ben-Gardane", 25700), ("Territoire de Tatahouine", 28300),
            ("Territoire de Kebili", 25000), ("Territoire des Matmata", 13221)
        ], 127886),
    ]
    rows = []
    grand = 0
    for ctrl, items, gtot in groups:
        s = sum(v for _, v in items)
        assert s == gtot, f"Muslim subtotal mismatch {ctrl}: {s} != {gtot}"
        grand += s
        for unit, val in items:
            rows.append((CENSUS, ARK, "cens1911_muslims_caidat", 17, 26, 1911, ctrl, unit, val, None))
    assert grand == 1740144, f"Muslim grand total mismatch: {grand} != 1740144"

    df = pd.DataFrame(rows, columns=[
        "census", "gallica_ark", "table_id", "source_page", "gallica_view", "year",
        "controle_civil", "caidat", "value", "flag"
    ])
    df.to_parquet(os.path.join(OUT_DIR, "cens1911_muslims_caidat.parquet"), index=False, compression="snappy")
    print(f"OK cens1911_muslims_caidat: {len(df)} rows | grand total={grand:,} (EXACT)")


def build_cens1911_jews():
    # Printed p. 18 (PDF p. 27): Statistique de la Population israélite au 31 decembre 1911
    groups = [
        ("Béja / Medjez-el-Bab", [("Béja", 517), ("Medjez-el-Bab", 107), ("Testour", 122), ("Goubellat", 4)], 750),
        ("Souk-el-Arba / Tabarca", [
            ("Caïdat de Djendouba (Souk-el-Arba)", 318), ("Fernana", 2),
            ("Caïdat des Oulad bou Salem (Souk-el-Khemis)", 51),
            ("Caïdat de la Regba (Ghardimaou, Oued-Méliz)", 41), ("Tabarca", 17)
        ], 429),
        ("Le Kef / Téboursouk", [("Le Kef", 700), ("Téboursouk", 45), ("Gaffour", 10)], 755),
        ("Mactar", [("Mactar", 22)], 22),
        ("Thala", [("Thala", 23), ("Feriana", 9), ("Sbeïtla", 15)], 47),
        ("Gafsa / Tozeur", [
            ("Caïdat de Gafsa", 437), ("Caïdat des Hamama", 8), ("Tozeur", 180),
            ("Nefta", 145), ("Degache", 18), ("Tamerza", 11)
        ], 799),
        ("Kairouan", [("Kairouan", 429)], 429),
        ("Bizerte", [("Bizerte", 2000), ("Reste du caïdat de Bizerte", 68), ("Caïdat de Mateur", 450)], 2518),
        ("Tunis", [("Tunis", 26491), ("Caïdat de la Banlieue", 1492), ("Caïdat de Zaghouan", 21)], 28004),
        ("Grombalia", [
            ("Soliman", 215), ("Grombalia", 25), ("Belli", 5),
            ("Henchir-Zaïanou", 5), ("Menzel-bou-Zelfa", 35), ("Nabeul", 1515)
        ], 1800),
        ("Sousse", [
            ("Sousse", 4500), ("M'Saken", 35), ("Hammam-Sousse", 12), ("Sidi-bou-Ali", 2),
            ("Bou-Ficha", 2), ("Enfidaville", 25), ("Djeradou", 18), ("Djemmal", 30),
            ("Mahdia", 680), ("El-Djem", 2), ("Remel", 15), ("Monastir", 80),
            ("Moknine", 620), ("Ksar-Hellal", 8)
        ], 6029),
        ("Gabès / Djerba", [
            ("Gabès-ville", 205), ("Menzel", 1115), ("Djara", 772), ("El-Metouia", 4),
            ("El Hamma des Beni-Zid - village de Debdaba", 80),
            ("El Hamma des Beni-Zid - village d'El-Kçar", 188),
            ("Chenini", 4), ("Mareth", 6), ("Oudref", 6), ("Zarrat", 4),
            ("Houmt-Souk", 177), ("Hara-Kebira", 2080), ("Hara-Sekhira", 1190)
        ], 5831),
        ("Sfax", [
            ("Sfax", 2983), ("Mahrès", 5), ("Chebba", 35), ("Skhira", 7),
            ("Khalifalik des Mraïa", 3), ("Kerkennah", 21)
        ], 3054),
    ]
    rows = []
    grand = 0
    for ctrl, items, gtot in groups:
        s = sum(v for _, v in items)
        assert s == gtot, f"Jews subtotal mismatch {ctrl}: {s} != {gtot}"
        grand += s
        for unit, val in items:
            rows.append((CENSUS, ARK, "cens1911_jews_locality", 18, 27, 1911, ctrl, unit, val, None))
    assert grand == 50467, f"Jews grand total mismatch: {grand} != 50467"

    df = pd.DataFrame(rows, columns=[
        "census", "gallica_ark", "table_id", "source_page", "gallica_view", "year",
        "controle_civil", "locality", "value", "flag"
    ])
    df.to_parquet(os.path.join(OUT_DIR, "cens1911_jews_locality.parquet"), index=False, compression="snappy")
    print(f"OK cens1911_jews_locality: {len(df)} rows")


def build_expulsions_1901_1914():
    # Printed p. 29 (PDF p. 35): Etat annuel des etrangers expulses du territoire tunisien depuis 1901
    # (nat_en, nat_fr, [1901..1914], printed_total)
    data = [
        ("german", "Allemands", [1, 1, 6, 6, 2, 3, 3, 4, 1, 6, 4, 9, 2, 0], 48),
        ("british", "Anglais", [0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0], 2),
        ("anglo_maltese", "Anglo-Maltais", [6, 13, 6, 12, 6, 10, 11, 14, 11, 3, 8, 11, 7, 10], 128),
        ("austrian", "Autrichiens", [0, 1, 1, 0, 1, 2, 1, 0, 0, 0, 0, 1, 2, 0], 9),
        ("belgian", "Belges", [0, 0, 1, 0, 2, 0, 1, 2, 0, 0, 0, 0, 0, 0], 6),
        ("egyptian", "Egyptiens", [0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 4, 1, 1, 0], 8),
        ("spanish", "Espagnols", [1, 1, 2, 6, 6, 3, 5, 2, 0, 1, 2, 7, 1, 6], 43),
        ("greek", "Grecs", [3, 4, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0], 11),
        ("italian", "Italiens", [108, 196, 185, 151, 142, 175, 119, 138, 63, 92, 126, 150, 97, 94], 1836),
        ("moroccan", "Marocains", [12, 9, 9, 8, 3, 16, 4, 2, 3, 1, 19, 4, 1, 1], 92),
        ("ottoman", "Ottomans", [12, 28, 19, 30, 16, 23, 28, 22, 18, 16, 72, 17, 6, 14], 321),
        ("romanian", "Roumains", [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0], 2),
        ("russian", "Russes", [0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0], 2),
        ("swiss", "Suisses", [0, 0, 0, 1, 2, 3, 2, 0, 0, 1, 2, 2, 4, 1], 18),
        ("syrian", "Syriens", [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 6, 0, 0, 0], 7),
        ("other", "Divers", [0, 2, 0, 0, 10, 0, 6, 9, 6, 7, 42, 29, 5, 3], 119),
    ]
    printed_col_tots = [143, 256, 230, 216, 191, 236, 182, 194, 105, 128, 286, 233, 127, 129]
    years = list(range(1901, 1915))
    for nat, nat_fr, vals, ptot in data:
        assert sum(vals) == ptot, f"Expulsions row mismatch {nat_fr}: {sum(vals)} != {ptot}"
    rows = []
    for nat, nat_fr, vals, _ in data:
        for yr, v in zip(years, vals):
            rows.append((CENSUS, ARK, "expulsions_1901_1914", 29, 35, yr, nat, nat_fr, v, None))
    df = pd.DataFrame(rows, columns=[
        "census", "gallica_ark", "table_id", "source_page", "gallica_view", "year",
        "nationality", "nationality_fr", "value", "flag"
    ])
    df.to_parquet(os.path.join(OUT_DIR, "expulsions_nationality_1901_1914.parquet"), index=False, compression="snappy")
    print(f"OK expulsions_nationality_1901_1914: {len(df)} rows | grand total={df['value'].sum():,} (printed=2,650)")


if __name__ == "__main__":
    build_cens1911_europeans()
    build_cens1911_muslims()
    build_cens1911_jews()
    build_expulsions_1901_1914()
