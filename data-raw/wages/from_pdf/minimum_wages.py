"""Statutory minimum wages and general increases, from the text layer of JORT n° 44
of 30 April 2026 (decrees 2026-66 to 2026-69) and n° 85 of 9 July 2024 (decrees 2024-419
and 2024-420), French editions.

    python3 -I data-raw/wages/from_pdf/minimum_wages.py check|build

Done once; not part of the build, which reads the stored result. Writes recent_minimum_wages.csv: one row per amount, with the decree, the effective date,
the regime (48/40 hours a week), the pay basis and the unit.
"""
import csv
import os
import re
import subprocess
import sys

HERE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PDF = os.path.join(HERE, "cache", "pdf", "smig__jo0442026-58.pdf")
PDF2024 = os.path.join(HERE, "cache", "jort", "fr_2024_085.pdf")
OUT = os.path.join(HERE, "recent_minimum_wages.csv")
JORT = dict(jort_no="44", jort_date="2026-04-30", source="JORT", pdf_file="smig__jo0442026-58.pdf")
MONTHS = {"janvier": 1, "mai": 5}

FIELDS = ["measure", "instrument", "instrument_date", "effective_date", "regime_hours", "pay_basis",
          "staff_group", "bound", "value", "unit", "jort_no", "jort_date", "jort_page", "source", "pdf_file", "note"]


def jort_text():
    return subprocess.run(["pdftotext", "-layout", PDF, "-"], capture_output=True, text=True, check=True).stdout


def decree(text, n):
    """Text of decree 2026-n, and the JORT page it starts on."""
    start = text.index(f"Décret n° 2026-{n} du 30 avril 2026, ", text.index("MINISTERE DES AFFAIRES SOCIALES")
                       if n >= 66 else 0)
    end = text.find("Décret n° 2026-", start + 30)
    body = text[start:end if end > 0 else len(text)]
    # every page carries a running header with "Page NNN": the last one before the decree is its page
    pages = re.findall(r"Page (\d{3})", text[:start])
    return body, pages[-1] if pages else ""


def num(s):
    return float(s)


def rows_from_jort():
    t = jort_text()
    out = []

    # Decree 2026-66: SMAG and technicity bonus
    d, pg = decree(t, 66)
    smag = re.findall(r"([\d.]+) dinars par journée de travail effectif à compter du 1er janvier (\d{4})", d)
    assert len(smag) == 3, smag
    for v, y in smag:
        out.append(dict(measure="smag", instrument="Décret n° 2026-66", effective_date=f"{y}-01-01", pay_basis="daily",
                        value=v, unit="TND/day", jort_page=pg, note="travailleurs âgés de 18 ans au moins"))
    tech = re.findall(r"([\d.]+) dinars par journée à compter du 1er janvier (\d{4})", d)
    assert len(tech) == 6, tech
    for k, (v, y) in enumerate(tech):
        out.append(dict(measure="smag_technicity_bonus_" + ("specialised" if k < 3 else "qualified"),
                        instrument="Décret n° 2026-66", effective_date=f"{y}-01-01", pay_basis="daily", value=v,
                        unit="TND/day", jort_page=pg, note="prime de technicité, s'ajoute au SMAG"))

    # Decree 2026-67: SMIG
    d, pg = decree(t, 67)
    blocks = re.split(r"\d\) A compter du 1er ?janvier (\d{4})", d)
    years = blocks[1::2]
    assert years == ["2026", "2027", "2028"], years
    for y, b in zip(years, blocks[2::2]):
        b = b.split("Le salaire minimum interprofessionnel garanti dans")[0]
        mois, heure = b.split("payés à l’heure")
        for basis, part in (("monthly", mois), ("hourly", heure)):
            vals = re.findall(r"Régime de (\d\d) heures par semaine : ([\d.]+) dinars", part)
            assert [r for r, _ in vals] == ["48", "40"], vals
            for r, v in vals:
                out.append(dict(measure="smig", instrument="Décret n° 2026-67", effective_date=f"{y}-01-01",
                                regime_hours=r, pay_basis=basis, value=v,
                                unit="TND/month" if basis == "monthly" else "TND/hour", jort_page=pg,
                                note="y compris l'indemnité complémentaire provisoire; travailleurs de 18 ans au moins"))

    # Decree 2026-68: +5 % a year on grid base wages, transport and attendance allowances
    d, pg = decree(t, 68)
    assert "Une augmentation annuelle de 5 % est appliquée aux salaires de base" in d
    for y in ("2026", "2027", "2028"):
        out.append(dict(measure="sectoral_grid_increase_pct", instrument="Décret n° 2026-68", effective_date=f"{y}-01-01",
                        value="5", unit="percent", jort_page=pg,
                        note="salaires de base (tous les échelons des dernières grilles annexées aux conventions "
                             "collectives sectorielles), indemnités de transport et de présence; 2027 et 2028 sur les "
                             "montants majorés de l'année précédente"))

    # Decree 2026-69: increases where no sectoral agreement applies
    d, pg = decree(t, 69)
    parts = re.split(r"\d\)\s+à compter du 1er janvier (\d{4})", d)
    years = parts[1::2]
    assert years == ["2026", "2027", "2028"], years
    for y, b in zip(years, parts[2::2]):
        nums = re.findall(r"(?:De )?([\d.]+) dinars", b)
        # execution: hourly48 lo, monthly48 lo, hourly40 lo, monthly40 lo, then the four upper bounds;
        # maitrise: 4 values; cadres: 4 values
        assert len(nums) >= 16, (y, nums)
        ex_lo, ex_hi, mai, cad = nums[0:4], nums[4:8], nums[8:12], nums[12:16]
        cols = [("48", "hourly"), ("48", "monthly"), ("40", "hourly"), ("40", "monthly")]
        for grp, vals, bound in (("execution", ex_lo, "min"), ("execution", ex_hi, "max"),
                                 ("maitrise", mai, ""), ("cadres", cad, "")):
            for (r, basis), v in zip(cols, vals):
                out.append(dict(measure="non_covered_increase", instrument="Décret n° 2026-69",
                                effective_date=f"{y}-01-01", regime_hours=r, pay_basis=basis, staff_group=grp,
                                bound=bound, value=v, unit="TND/hour" if basis == "hourly" else "TND/month",
                                jort_page=pg, note="majoration du salaire de base, secteurs non couverts par une "
                                                   "convention collective sectorielle ni un statut particulier"))
    for r in out:
        r.update(JORT, instrument_date="2026-04-30")
    return out


def rows_from_2024():
    """Decrees 2024-419 (SMIG) and 2024-420 (SMAG) of 9 July 2024, JORT n° 85 of the same day, pages 1801-1803."""
    s = subprocess.run(["pdftotext", "-f", "8", "-l", "10", PDF2024, "-"], capture_output=True, text=True, check=True).stdout
    s = re.sub(r"\s+", " ", s).replace("er 1 janvier 2025", "1er janvier 2025")  # the superscript "er" is set apart once
    dates = {"1er mai 2024": "2024-05-01", "1er janvier 2025": "2025-01-01"}
    out = []
    a = s.index("1) A compter du 1er mai 2024 :")
    b = s.index("Le salaire minimum interprofessionnel garanti dans les secteurs non agricoles tel que fixé", a)
    blocks = re.split(r"\d\) A compter du (1er mai 2024|1er janvier 2025) :", s[a:b])
    assert blocks[1::2] == list(dates), blocks[1::2]
    for when, part in zip(blocks[1::2], blocks[2::2]):
        vals = re.findall(r"Régime de (\d\d) heures par semaine : ([\d.]+\d) dinars", part)
        assert [r for r, _ in vals] == ["48", "40", "48", "40"], vals
        for (r, v), basis in zip(vals, ("monthly", "monthly", "hourly", "hourly")):
            out.append(dict(measure="smig", instrument="Décret n° 2024-419", effective_date=dates[when], regime_hours=r,
                            pay_basis=basis, value=v, unit="TND/month" if basis == "monthly" else "TND/hour", jort_page="1802",
                            note="y compris l'indemnité complémentaire provisoire; travailleurs de 18 ans au moins"))
    smag = re.findall(r"([\d.]+) dinars par journée de travail effectif à compter du (1er mai 2024|1er janvier 2025)", s)
    tech = re.findall(r"([\d.]+) dinars par journée à compter du (1er mai 2024|1er janvier 2025)", s)
    assert [d for _, d in smag] == list(dates) and [d for _, d in tech] == list(dates) * 2, (smag, tech)
    for v, d in smag:
        out.append(dict(measure="smag", instrument="Décret n° 2024-420", effective_date=dates[d], pay_basis="daily", value=v,
                        unit="TND/day", jort_page="1803", note="travailleurs âgés de 18 ans au moins"))
    for k, (v, d) in enumerate(tech):
        out.append(dict(measure="smag_technicity_bonus_" + ("specialised" if k < 2 else "qualified"),
                        instrument="Décret n° 2024-420", effective_date=dates[d], pay_basis="daily", value=v, unit="TND/day",
                        jort_page="1803", note="prime de technicité, s'ajoute au SMAG"))
    for r in out:
        r.update(jort_no="85", jort_date="2024-07-09", source="JORT", pdf_file="fr_2024_085.pdf", instrument_date="2024-07-09")
    return out


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    rows = rows_from_2024() + rows_from_jort()
    # check: SMIG monthly 48h = hourly 48h x 208 to the dinar; 40h = hourly x 173.33
    for r in rows:
        if r["measure"] == "smig" and r["pay_basis"] == "monthly":
            h = next(x for x in rows if x["measure"] == "smig" and x["pay_basis"] == "hourly"
                     and x["regime_hours"] == r["regime_hours"] and x["effective_date"] == r["effective_date"])
            hours = 208 if r["regime_hours"] == "48" else 173.33
            ratio = float(r["value"]) / float(h["value"])
            print(f"SMIG {r['effective_date']} {r['regime_hours']}h: monthly/hourly = {ratio:.2f} (expected ~{hours})")
    print(f"{len(rows)} rows")
    if mode == "build":
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
            w.writeheader()
            for r in rows:
                w.writerow({k: r.get(k, "") for k in FIELDS})
        print("wrote", OUT)


if __name__ == "__main__":
    main()
