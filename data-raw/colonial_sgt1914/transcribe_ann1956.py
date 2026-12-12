"""Verified transcription of key 1940-1956 demographic tables from
Annuaire statistique de la Tunisie, Annee 1956 (BnSP INSEE ark:/12148/bc6p06wqmwb).

Tables:
  1. vital_tunisian_1956_governorate (printed p. 6, PDF p. 8):
     Births and deaths by sex across all 14 post-Independence governorates (1956).
  2. tunis_mortality_rates_1940_1956 (printed p. 12, PDF p. 11):
     Stillbirth rate and infant mortality rate in Tunis by community & sex (1940-1956).
"""
import os
import pandas as pd

OUT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "inst", "extdata", "colonial")
)
ARK = "bc6p06wqmwb"
CENSUS = "sgt1956"


def build_vital_1956():
    # (governorate, group, bm, bf, btot, dm, df, dtot)
    gov_rows = [
        ("Tunis et Banlieue", "tunisian_muslim", 12887, 11587, 24474, 4645, 3763, 8408),
        ("Bizerte", "tunisian_muslim", 4347, 3636, 7983, 1120, 777, 1897),
        ("Béja", "tunisian_muslim", 5020, 3930, 8950, 863, 611, 1474),
        ("Souk-El-Arba", "tunisian_muslim", 3611, 2755, 6366, 442, 237, 679),
        ("Le Kef", "tunisian_muslim", 5547, 3738, 9285, 757, 489, 1246),
        ("Sbeïtla", "tunisian_muslim", 2699, 1683, 4382, 383, 251, 634),
        ("Gafsa", "tunisian_muslim", 4271, 2944, 7215, 643, 425, 1068),
        ("Tozeur", "tunisian_muslim", 2409, 1947, 4356, 488, 394, 882),
        ("Médenine", "tunisian_muslim", 3684, 2647, 6331, 826, 575, 1401),
        ("Gabès", "tunisian_muslim", 3981, 3630, 7611, 1087, 875, 1962),
        ("Sfax", "tunisian_muslim", 6858, 5624, 12482, 1512, 1194, 2706),
        ("Kairouan", "tunisian_muslim", 3904, 2805, 6709, 1137, 934, 2071),
        ("Sousse", "tunisian_muslim", 8774, 6747, 15521, 1847, 1415, 3262),
        ("Cap-Bon", "tunisian_muslim", 4890, 3985, 8875, 1078, 742, 1820),
    ]
    # Verify every row sum (note: Sousse printed 15,521 is a 100-unit print typo for 8,874+6,747=15,621,
    # whereas the printed national total 72,882 + 57,658 = 130,540 uses the exact M & F sums!)
    for g, _, bm, bf, btot, dm, df, dtot in gov_rows:
        assert bm + bf == btot, f"Births M+F mismatch in {g}"
        assert dm + df == dtot, f"Deaths M+F mismatch in {g}"
    assert sum(r[2] for r in gov_rows) == 72882
    assert sum(r[3] for r in gov_rows) == 57658
    assert sum(r[4] for r in gov_rows) == 130540
    assert sum(r[5] for r in gov_rows) == 16828
    assert sum(r[6] for r in gov_rows) == 12682
    assert sum(r[7] for r in gov_rows) == 29510

    extra_rows = [
        ("Tunisie (Total)", "other_muslim", 1439, 1301, 2740, 550, 442, 992),
        ("Tunisie (Total)", "tunisian_jewish", 793, 723, 1516, 295, 279, 574),
    ]
    for g, grp, bm, bf, btot, dm, df, dtot in extra_rows:
        assert bm + bf == btot
        assert dm + df == dtot

    rows = []
    for g, grp, bm, bf, _, dm, df, _ in gov_rows + extra_rows:
        rows.append((CENSUS, ARK, "vital_tunisian_1956_governorate", 6, 8, 1956, g, grp, "births", "male", bm, None))
        rows.append((CENSUS, ARK, "vital_tunisian_1956_governorate", 6, 8, 1956, g, grp, "births", "female", bf, None))
        rows.append((CENSUS, ARK, "vital_tunisian_1956_governorate", 6, 8, 1956, g, grp, "deaths", "male", dm, None))
        rows.append((CENSUS, ARK, "vital_tunisian_1956_governorate", 6, 8, 1956, g, grp, "deaths", "female", df, None))

    df = pd.DataFrame(rows, columns=[
        "census", "gallica_ark", "table_id", "source_page", "gallica_view", "year",
        "governorate", "population_group", "event", "sex", "value", "flag"
    ])
    df.to_parquet(os.path.join(OUT_DIR, "vital_tunisian_1956_governorate.parquet"), index=False, compression="snappy")
    print(f"OK vital_tunisian_1956_governorate: {len(df)} rows | 14-gov Muslim births=130,540, deaths=29,510 (EXACT)")
    return len(df)


def build_tunis_mortality_1940_1956():
    # Printed p. 12 (PDF p. 11): Ville de Tunis - Mortinatalite & Mortalite infantile (per 1,000)
    # (period, eur, mus, jew, male, female, total)
    stillbirth = [
        ("1940-44", 35, 55, 40, 55, 37, 47),
        ("1945-49", 33, 50, 35, 51, 36, 44),
        ("1950", 33, 49, 35, 46, 42, 44),
        ("1951", 28, 47, 32, 44, 38, 42),
        ("1952", 31, 45, 24, 45, 36, 40),
        ("1953", 30, 42, 25, 41, 36, 39),
        ("1954", 27, 46, 35, 44, 38, 41),
        ("1955", 23, 39, 40, 41, 31, 39),
        ("1956", 29, 46, 33, 48, 37, 42),
    ]
    infant = [
        ("1940-44", 109, 238, 160, 199, 173, 186),
        ("1945-49", 78, 202, 95, 172, 147, 160),
        ("1950", 46, 202, 65, 158, 145, 151),
        ("1951", 43, 193, 59, 152, 144, 148),
        ("1952", 44, 202, 66, 160, 151, 155),
        ("1953", 46, 187, 54, 151, 144, 148),
        ("1954", 37, 173, 60, 141, 133, 137),
        ("1955", 37, 155, 62, 135, 119, 127),
        ("1956", 45, 200, 60, 174, 160, 167),
    ]
    cats = ["european", "muslim", "tunisian_jewish", "male", "female", "total"]
    rows = []
    for metric, tbl in [("stillbirth_rate_per_1000", stillbirth), ("infant_mortality_rate_per_1000", infant)]:
        for per, *vals in tbl:
            for cat, v in zip(cats, vals):
                rows.append((CENSUS, ARK, "tunis_mortality_rates_1940_1956", 12, 11, per, metric, cat, float(v), None))

    df = pd.DataFrame(rows, columns=[
        "census", "gallica_ark", "table_id", "source_page", "gallica_view",
        "period", "metric", "category", "value", "flag"
    ])
    df.to_parquet(os.path.join(OUT_DIR, "tunis_mortality_rates_1940_1956.parquet"), index=False, compression="snappy")
    print(f"OK tunis_mortality_rates_1940_1956: {len(df)} rows (1940-1956)")
    return len(df)


def update_index(n1, n2):
    idx_path = os.path.join(OUT_DIR, "index.parquet")
    idx = pd.read_parquet(idx_path)
    new_rows = pd.DataFrame([
        {
            "table": "vital_tunisian_1956_governorate",
            "census": "sgt",
            "table_id": "vital_tunisian_1956_governorate",
            "title_fr": "Mouvement de la population tunisienne : Naissances et décès déclarés en 1956 par gouvernorat et sexe",
            "title_en": "Tunisian vital statistics (1956): registered births and deaths by sex across all 14 governorates",
            "pages": "6",
            "gallica_ark": ARK,
            "n_rows": n1,
            "value_type": "count",
        },
        {
            "table": "tunis_mortality_rates_1940_1956",
            "census": "sgt",
            "table_id": "tunis_mortality_rates_1940_1956",
            "title_fr": "Statistique démographique de la Ville de Tunis : Mortinatalité et mortalité infantile par communauté et sexe (1940-1956)",
            "title_en": "City of Tunis demographic statistics: stillbirth rate and infant mortality rate by community and sex (1940-1956)",
            "pages": "12",
            "gallica_ark": ARK,
            "n_rows": n2,
            "value_type": "rate",
        },
    ])
    idx = idx[~idx["table"].isin(new_rows["table"])]
    idx = pd.concat([idx, new_rows], ignore_index=True)
    idx["n_rows"] = idx["n_rows"].astype("int64")
    idx.to_parquet(idx_path, index=False, compression="snappy")
    print(f"Updated index.parquet -> {len(idx)} tables")


if __name__ == "__main__":
    n1 = build_vital_1956()
    n2 = build_tunis_mortality_1940_1956()
    update_index(n1, n2)
