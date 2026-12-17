#!/usr/bin/env python3
"""Meteorology (*Météorologie*, *Relevé pluviométrique*) of the Statistique générale de la Tunisie,
sgt1922-sgt1930 (end of the Agriculture chapter) and sgt1935, sgt1936 (after the research institutions).

  python3 extract_meteo.py check   parse the transcriptions, run every check, print failures
  python3 extract_meteo.py build   ... and write csv/meteo_*.csv, their .md notes, csv/meteo_survey.md
                                   and csv/meteo_validation.json

Source of truth: transcribed/meteo_<edition>.txt. Format (after yb_tables.py):

    @<section> view=<left view> page=<left page> year=<year> split=<n>   section header; the first n columns are
                                   printed on the left page (view, page), the others on the right page (+1)
    img: all                       every cell read on native-resolution crops
    cols: m01 .. m12 myr d01 .. d12 dyr
    region: <text>                 region heading as printed (applies to the station lines below)
    station: <text>                station heading (part d: the lines below are periods of that station)
    controle: <text>               contrôle heading as printed
    <station> | v1 v2 ...          one printed line

Cell tokens (idea copied from extract_research.py's Cell): number; 'g' = printed "gttes"/"gouttes" (traces:
value 0, obs = traces); '-' = printed dash, pas d'observation (NA, not_applicable, obs = no_observation);
'oi' = printed "O.I." alone (NA, not_applicable, obs = incomplete); '<number>oi' = a value printed with "O.I."
(value kept, obs = incomplete); 'x' = printed "×", nombre de jours non observés (NA, not_applicable,
obs = days_not_observed); 'n' = printed "»" (néant: value 0, obs = nil; sgt1929 Manoubia wind table only); '?' = illegible (NA, illegible); trailing '!' = ocr_corrected; trailing 'd' = cell hidden in the binding gutter and
typed as the printed Année minus the other months (flag derived_from_totals; its annual check is then
not independent).
Printed annual totals (Année) are checks, not rows.
Text columns (TEXT_COLS: dates of the absolute temperatures, vent dominant) keep the typed token, '_' = space,
'-' = nothing printed.
Every transcribed/meteo_<edition>*.txt file is read (e.g. meteo_sgt1930.txt then meteo_sgt1930_cd.txt).
"""
import re
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path as _Path

sys.path.insert(0, str(_Path(__file__).resolve().parent))
from yb_tables import COMMON, EDITIONS, ORDER, OUT, TR, Checks, ssum, write_csv, write_validation  # noqa: E402

CHAPTER = "Météorologie"
SCRIPT = "extract_meteo.py"
PREFIX = "meteo"
CHK = Checks()
CREDIT = "Source gallica.bnf.fr / Ministère des Affaires étrangères."

PRINTED = {"g": "traces", "oi": "incomplete", "x": "days_not_observed", "-": "no_observation"}
IN_PROGRESS = set()  # editions whose transcription is not finished: skipped by build
X_RAIN_NOT_MEASURED = {"sgt1922", "sgt1923", "sgt1925", "sgt1926", "sgt1927", "sgt1928"}  # editions whose key defines "×" as "pluie non mesurée"
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
          "november", "december"]
MONTHS_FR = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre",
             "Novembre", "Décembre"]


class Cell:
    __slots__ = ("raw", "value", "flag", "obs")

    def __init__(self, raw):
        self.raw, self.flag, self.obs = raw, "", ""
        t = raw
        if t.endswith("!") and len(t) > 1:
            self.flag, t = "ocr_corrected", t[:-1]
        if t.endswith("d") and len(t) > 1:
            self.flag, t = "derived_from_totals", t[:-1]
        if t.endswith("oi") and len(t) > 2:
            self.obs, t = "incomplete", t[:-2]
        if "?" in t:
            self.value, self.flag = None, "illegible"
        elif t.lower() in ("-", "oi", "x", "."):
            self.value, self.flag, self.obs = None, "not_applicable", PRINTED.get(t.lower(), "absent")
        elif t == "g":
            self.value, self.obs = Decimal(0), PRINTED[t]
        elif t == "n":   # printed "»" (néant, sgt1929 Manoubia wind table): nothing, value 0
            self.value, self.obs = Decimal(0), "nil"
        else:
            self.value = Decimal(t)

    def __repr__(self):
        return self.raw


TEXT_COLS = {"amaxd", "amind", "wdom", "abs_max_date", "abs_min_date"}


class Text:
    __slots__ = ("raw", "value", "flag", "obs")

    def __init__(self, raw):
        self.raw, self.flag, self.obs = raw, "", ""
        self.value = None if raw == "-" else raw.replace("_", " ")

    def __repr__(self):
        return self.raw


def parse(path, ed):
    secs, cur, region, controle, station = [], None, "", "", ""
    for n, line in enumerate(path.read_text().splitlines(), 1):
        line = line.rstrip()
        if line.startswith("# d) Pluies, moyennes décennales"):
            break
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("@"):
            head = line[1:]
            name = head.split()[0]
            cur = {"table": name, "ed": ed, "ark": EDITIONS[ed], "rows": [], "cols": None, "img": "", "line": n}
            for k, v1, v2 in re.findall(r'(\w+)=(?:"([^"]*)"|(\S+))', head[len(name):]):
                cur[k] = v1 or v2
            for k in ("view", "page", "year", "split"):
                if k in cur:
                    cur[k] = int(cur[k])
            secs.append(cur)
            continue
        if line.startswith("img:"):
            cur["img"] = line[4:].strip()
            continue
        if line.startswith("cols:"):
            cur["cols"] = line[5:].split()
            continue
        if line.startswith("region:") or line.startswith("zone:"):
            region, controle = line.split(":", 1)[1].strip(), ""
            continue
        if line.startswith("station:"):
            station = line[8:].strip()
            continue
        if line.startswith("controle:"):
            controle = line[9:].strip()
            continue
        if line.count("|") > 1:
            parts = [x.strip() for x in line.split("|")]
            label, toks = parts[0], parts[1:]
        else:
            label, vals = line.rsplit("|", 1)
            toks = vals.split()
        if cur["cols"] is None:
            raise ValueError(f"{path.name}:{n}: no cols: line")
        if len(toks) != len(cur["cols"]):
            raise ValueError(f"{path.name}:{n} row {label!r}: {len(toks)} values for {len(cur['cols'])} "
                             "columns")
        cells = [(Text if col in TEXT_COLS else Cell)(x) for col, x in zip(cur["cols"], toks)]
        cur["rows"].append({"label": label.strip(), "region": region, "controle": controle, "station": station,
                            "cells": dict(zip(cur["cols"], cells)), "line": n})
    return secs


def where(sec, r):
    return f"{sec['ed']} p.{sec['page']} (f{sec['view']}) {r['label']}"


# Cells flagged total_mismatch: the annual total does not equal the months, re-read on crops (see FAIL_NOTES).
# sgt1936 p.113 (f124): the printed Mai rainy-days column repeats the Avril column line for line (confirmed on
# the crop), so the annual totals fail; the Mai cells of the failing lines are flagged.
FLAGS = {("sgt1936", st, "d05"): "total_mismatch" for st in (
    "Bizerte (Port)", "Aïn-bou-Rass (Captage)", "Mateur", "El-Oggaline (Aïn-Rhelal)", "Tamera (Aïn-Kherma)",
    "Utique I", "Selma", "Djebel-Abiod", "Béja", "Oum-el-Aguareb", "El-Guéria", "Aïn-Essid", "Le Munchar",
    "Guermanez", "M'Zourah (Sidi-Khalled)", "Tabarka", "Aïn-Sebaa", "Aïn-Draham")}
# sgt1930 p.262 (f820) Menzel-Temime: Printemps printed 172.6, identical to Hiver; the printed Année 410.3 implies
# 66.9 (confirmed on a zoomed crop): the Printemps cell repeats the Hiver cell, kept as printed and flagged.
FLAGS[("sgt1930", "Menzel-Temime", "spr")] = "total_mismatch"
# sgt1929 p.283 (f311) Ben-Gardane: the extrême maxima "42.0 Août" is printed alone one line below the station's
# line (in the blank gap before Gafsa); typed on the Ben-Gardane line.
FLAGS[("sgt1929", "Ben-Gardane", "amax")] = "row_realigned"
# sgt1929 p.284 (f312) Manoubia, rainfall Juillet SE printed "8" (no decimal; clear on a zoomed crop) while the
# SE Année 19.1 is the sum of the other months: kept as printed, flagged.
FLAGS[("sgt1929", "rain", "Juillet", "SE")] = "total_mismatch"
# sgt1926 p.278-280 (temperature means 1901-1925): month / season cells contradicting both the mean of their
# months (or the season / Année means) and moyenne = (minima + maxima) / 2, every digit clear on zoomed crops;
# the misprinted cell is identified (e.g. Thala Mai maxima 29.72 for 24.72 restores both the Print. and the
# Année means and the midpoint); kept as printed, flagged.
for _k in (("Aïn-Draham", "mean", "aut"), ("Thala", "max", "m05"), ("Mactar", "min", "m12"),
           ("Ben-Gardane", "mean", "m09")):
    FLAGS[("sgt1926",) + _k] = "total_mismatch"
FAIL_NOTES = {
    "meteo_climate": "Both failures re-read on zoomed native-resolution crops; printed values kept. sgt1930 p. 286 "
                     "Béja, mois le plus froid: maxima 14.6, minima 4.1, moyenne 10.3, every digit clear (the "
                     "midpoint is 9.35; misprinted cell not identifiable). p. 287 Djerba: wind days N 41, NE 31, "
                     "E 108, SE 44, S 27, SW 32, W 44, NW 38, calm 0, vent dominant printed W (E has the most "
                     "days): printed as such. sgt1929 p. 282 (f310), every cell re-read on native-resolution "
                     "crops, printed values kept: the hottest-month moyenne is printed 0.35-0.7 below the "
                     "midpoint of maxima and minima at Bizerte (Carouba), Tunis (Manoubia), Grombalia, "
                     "Medjez-el-Bab, Thala, Kairouan, Sousse, Bou-Thadi, Zarzis and Kébili, and 1.2 below at "
                     "Souk-el-Arba (40.1 / 19.5 / 28.6, every digit clear); the coldest-month moyenne is 0.35 "
                     "above the midpoint at Bizerte (Carouba) and Medjez-el-Bab. In sgt1929 the printed moyenne "
                     "is evidently computed from the daily means, not the midpoint, so these are not misprints. "
                     "Fort Saint coldest month: maxima 14.2, minima printed \"— 1.2\" (dash as at Mactar and "
                     "Thala, typed -1.2), moyenne 7.5: the midpoint is 6.5 (7.7 if the dash were a stray mark); "
                     "kept as printed.",
    "meteo_means": "Both failures re-read on zoomed native-resolution crops; printed values kept. sgt1930 p. 288 "
                   "Mabtouha (St-Victor) 1926-1930: Décembre 84, Janvier 113, Février 42 give 239, Hiver printed "
                   "199, and the printed Année 423 = 110 + 199 + 111 + 3 agrees with the Hiver: one of the three "
                   "month cells is misprinted (likely Janvier 113 for 73), not identifiable with certainty. p. 290 "
                   "Sousse 1926-1930: Septembre 64, Octobre 15, Novembre 25 give 104, Automne printed 106 (the "
                   "Année 257 agrees with 106): a printed inconsistency beyond rounding.",
    "meteo_rainfall_season": "Every failure was re-read on a zoomed native-resolution crop of the line; printed "
                             "values kept. sgt1930 p. 262 Menzel-Temime: Printemps (172.6) is printed identical "
                             "to Hiver, the Année implies 66.9, so the Printemps cell is flagged `total_mismatch`. "
                             "p. 265 Djebel-Mansour (Sainte-Gilberte) (540.8 vs 510.8, a difference of exactly "
                             "30: one digit misprinted, cell not identifiable). Small differences (p. 260 "
                             "Aïn-Sebaâ -0.6, p. 263 Le Kef I +0.2, p. 265 Sainte Maurice de Djebibina +0.1, "
                             "Kundar +0.9): printed inconsistencies, every digit clear. sgt1929 (every digit "
                             "clear on a zoomed crop, printed inconsistencies): p. 261 El-Alem (Henriville) "
                             "(seasons 508.0, Année 507.5), Mahédia (447.5 vs 447.3); p. 262 Bordj-Lacroix "
                             "(233.4 vs 233.7), Maknassy (Saint-Félix) (301.7 vs 305.7), Gabès (118.9 vs "
                             "119.5).",
    "meteo_rain_days": "sgt1936 p. 113 (f124): the Mai column is printed as an exact copy of the Avril column on "
                       "every line of the page, which explains all eighteen failures on that page (Mai cells "
                       "flagged `total_mismatch`; the true May values are not recoverable from the annual total "
                       "alone with certainty, so the printed values are kept). Every other failure below was "
                       "re-read month by month on zoomed native-resolution crops; the printed values are kept and "
                       "the misprinted cell cannot be identified unless stated: sgt1936 p. 115 Henchir-French, "
                       "Radès; p. 117 Fedjet-Khemakhem, Dridjat, Djebel-Oust, Menzel-bou-Zelfa, Beni-Aïech, "
                       "Bir-bou-Rekba; p. 121 Mell-Rechga; p. 123 Testour-Briouik; p. 123 Ksar-bou-Kriss "
                       "(Ouled-Zaïr), Henchir-Sidi-bou-Goussa, Henchir-el-Bey and Sidi-bou-Rouis (Gare): the "
                       "four days-Année cells at the foot of the page are printed out of line (the month sums "
                       "57, 54, 92, 40 match the printed 40/55/92/55 only after shifting), a misprint in the "
                       "totals, so no row is flagged; p. 125 Lorbeuss (Gare); p. 127 Sbeïtla (Henchir-Touille), "
                       "Sbeïtla-Nord; p. 129 El-Djem. sgt1935 p. 149 Djebel Oust (96 vs 101), p. 153 Sidi bou "
                       "Becker (91 vs 93), p. 157 Le Sers (gare) (60 vs 58), Tadjerouine (Aïn-Zouagha) (68 vs 73) "
                       "and Mactar (68 vs 78): every month re-read on zoomed crops; printed inconsistencies. sgt1929 (every "
                       "cell re-read on zoomed crops, printed values kept): p. 270-271 La Forestière (months 91, "
                       "Total printed 81); p. 274-275 Sbeïtla (Henchir-Touille) (months 90, Total printed 60, "
                       "likely 90 misprinted).",
    "meteo_rainfall_monthly": "Every failure was re-read on zoomed native-resolution crops of both pages; printed "
                              "values kept; misprint cell not identifiable unless stated. sgt1936: p. 112-113 "
                              "Aïn-bou-Rass (Captage); p. 116-117 Saint-Cyprien, Mengoub; p. 118-119 Zaghouan "
                              "(Contrôle), Djebel-Mansour (Saint-Joseph), Djebel-Mansour (Henchir-Karbine), Dhomda I; "
                              "p. 120-121 Bir-el-Akhdar; p. 122-123 Testour-Briouik (434.0 vs 494.0, October clearly "
                              "31.2, so the Année looks misprinted), Testour (Henchir-Aïn-Milled), Sidi-Attia, "
                              "Aïn-Tounga; p. 126-127 Sbeïtla (Henchir-Touille) (8 of the Année overprinted), "
                              "Dar-Ouled-Sidi-Ferhatt (273.1 vs 373.1: Année misprint by 100); p. 128-129 El-Kheley, "
                              "Monastir, Teboulba (Bonne-Veine) (388.4 vs 288.4: Année misprint by 100); p. 130-131 "
                              "Le Jujubier, Beauregard, La Provence (Limaya): the three Année cells are permuted in "
                              "print (months add to 142.1, 134.9, 183.2); p. 132-133 Tatahouine (167.8 vs 193.7). "
                              "sgt1935: p. 146 Mateur (Décembre clearly 108.0); p. 152-153 El-Akhouat (gare) "
                              "(Décembre clearly 42.7); p. 154-155 El-Aroussa (Fme-Alsacienne); p. 156 Rohia; p. 160 "
                              "Kundar (298.4 vs 318.4), Ksour-Essaf (262.0 vs 163.0, Janvier clearly 110.0, Année "
                              "misprint by 99); p. 162 Roderiebourg (Novembre printed \"4.0\" at the gutter, possibly "
                              "a lost leading digit; not derived because the fragment is complete as printed). "
                              "sgt1935 cells flagged `derived_from_totals` (Novembre lost in the binding gutter, typed "
                              "as Année minus the other months) cannot fail their check by construction. sgt1930 (cells re-read on "
                              "zoomed crops, printed values kept): p. 268-269 Bizerte Carouba (months 753.0, "
                              "Total 753.2; Juillet printed \"4 7\" read 4.7; part c) also prints 753.2), De "
                              "Carnières (Saint-Antoine) (445.3 vs 444.3); p. 270-271 El-Aouina (372.2 vs 362.2, "
                              "Total misprint by 10); p. 282-283 Sousse (237.2 vs 232.2: part c) prints 237.2, so "
                              "the part b) Total is the misprint), Maknassy (gare) (153.4 vs 371.4: every month "
                              "clear; the Total is not a plausible sum of the line, misprinted). sgt1929 (re-read "
                              "on zoomed crops, printed inconsistencies): p. 266-267 Saint-Cyprien (417.7 vs "
                              "417.6); p. 270-271 Dhomda II (533.0 vs 533.1), Sidi bou Becker (531.2 vs 541.2, one "
                              "digit off by 10); p. 272-273 Aïn-Tounga (531.0 vs 524.0).",
}
# sgt1926-sgt1928 failures (each re-read on zoomed native-resolution crops by the transcribing agent; printed
# values kept; details also commented in the transcription files).
_FN_LATE = {
    "meteo_rainfall_season":
        " sgt1928 (1927-28): La Forestière 825.5 vs 825.0, Mengoub 542.7 vs 537.7, Bahara 584.7 vs 581.1, Métlaoui "
        "128.1 vs 128.0 (seasons vs printed Année). sgt1927 (1926-27): Tunis (Manoubia) 233.4 vs 233.3, "
        "Aïn-Tebornok 305.8 vs 305.0, Dhomda 291.4 vs 391.4 (the 3 is clear: misprint). sgt1926 (1925-26): "
        "Aïn-Kettan (0.1), Sainte-Marie-du-Zit (60.0; Printemps 27.0 probably meant 87.0), Coucha (6.0), Sbeïtla "
        "(0.2), La Fauconnerie (0.1).",
    "meteo_rainfall_monthly":
        " sgt1928: Mabtouha 503.9 vs 505.2, Beauce Tunisienne 684.9 vs 685.2, Ségermès 511.2 vs 512.2, Sidi-Attia "
        "644.1 vs 644.0, Chahal (Salavy) 239.9 vs 230.9 (months vs printed Total). sgt1927: Bir-bou-Rekba 230.4 vs "
        "330.4 (November \"14.1\" at the gutter; 114.1 would reconcile but no hundreds digit is visible), "
        "Montarnaud II 258.5 vs 256.5 (November \"21.8\" at the gutter). sgt1926: Sedjoumi (0.1), Kouba-Kbira (5.0), "
        "Djebel-Djouggar (0.2), Saint-Maurice-de-Djebibina (16.2), Kheniguet (10.2), Salines de Lorbeuss (9.0; "
        "September blurred, 79.2 kept), Sakiet-Mine (6.0), Mactar (0.5; November at the gutter), "
        "Ste-Madeleine-d'Ousseltia (10.0; the other months already exceed the Total), Val Suzon (2.0), Djeradou "
        "Nord (0.2), Enfidaville (18.0; Total 268.8 vs months 286.8, a digit swap), Tozeur (0.8), Zarzis (1.0; part "
        "c gives 117.3, matching the months, so the printed Total 118.3 is the misprint), and the remaining small "
        "differences listed in the transcription.",
    "meteo_rain_days":
        " sgt1928: Tabarka 133 vs 132, Tunis (Av. Gambetta) 72 vs 82 (December printed 5; 15 would fit), Zaghouan "
        "(ville) 96 vs 95, Tataouine 43 vs 39. sgt1927: Chahal (Salavy) 33 vs 34. sgt1926: Aïn-Draham 83 vs 93, "
        "Bordj Chakir 47 vs 41, Sakiet-Mine 94 vs 101 (months vs printed Total).",
    "meteo_climate":
        " sgt1928: Béja hottest-month moyenne printed 28.5 (maxima 27.2, minima 19.8 give 23.5); moyenne 0.35-0.55 "
        "off the midpoint at Nabeul, Thala, Kairouan, Gabès and Zarzis (twice). sgt1927: Tozeur wind days add to "
        "369 (> 365); Médenine hottest-month moyenne 31.6 vs midpoint 32.35. The 31 sgt1927 coldest-month "
        "moyennes lie in the binding gutter with only the integer visible and are derived as the midpoint of "
        "maxima and minima (`derived_from_totals`); the printed moyenne is not always the exact midpoint (see "
        "sgt1928-sgt1929), so these are approximations. sgt1926: moyenne 0.35-0.8 off the midpoint at Tabarca, "
        "Aïn-Draham, Béja, Zaghouan (twice), Le Thibar, La Smala des Souassi, La Fauconnerie; Bizerte (Contrôle) "
        "wind days add to 388 (> 365).",
    "meteo_means":
        " sgt1927 (1901-1925 means): Thala October mean 32, but the printed running total from September is 71 "
        "(36 + 32 = 68); the months add to 445 against an Année of 448 and Automne fails.",
}
FAIL_NOTES["meteo_means"] += (
    " sgt1925 p. 308-310 (f332-f334, part d, five-year agricultural means 1900-1901 à 1924-1925): every failing "
    "line was re-read on zoomed native-resolution crops by the transcribing agent (digits clear; printed values "
    "kept; list in the header of `meteo_sgt1925_cd.txt`). The printed Année column is evidently computed from the "
    "yearly totals and the Moyenne générale Année is the mean of the printed period Années (e.g. Thala 1905-10 "
    "Année 429 with seasons adding to 329, Djerba 1915-20 153 vs 253, yet both Moyenne générale Années equal the "
    "mean of the printed Années), so a disagreement between seasons and Année does not by itself identify the "
    "misprinted cell; these are left unflagged. Flagged `total_mismatch` only where one cell contradicts both its "
    "line and the mean of the five periods: Saint-Victor (Mabtouha) Année column 59, 754, 756, 444 and Moyenne "
    "générale 581 (seasons 421, 529, 527, 441, 456; only 1915-20 agrees: misprinted column); Aïn-Draham Moyenne "
    "générale Hiver 631 (periods give 651.2, which also restores the Année 1484 within the 1915-25 pattern); Gafsa "
    "Moyenne générale Printemps 39 (periods give 48.6, restoring the Année 153); Tunis Moyenne générale Année 383 "
    "(seasons 404, mean of the period Années 403.2); Kélibia Moyenne générale Année 521 (528, 528.6). Small "
    "differences of the Moyenne générale against the mean of the periods (Le Thibar Hiver 1.6, Sousse Année 1.6, "
    "El-Djem Hiver 2.4 and Printemps 4.2) are printed inconsistencies, cell not identifiable.")
FAIL_NOTES["meteo_temperature_means"] = (
    "Every failure re-read on zoomed native-resolution crops; printed values kept. Identified misprints (flagged "
    "`total_mismatch`): p. 278 Aïn-Draham Moyennes Autom. printed 16.17 (months and (minima + maxima) / 2 both "
    "give 16.77); p. 279 Thala Maxima Mai printed 29.72 (24.72 restores the Print. 19.86, the Année 21.51 and the "
    "midpoint 17.38); Mactar Minima Décembre printed 7.79 (2.79 restores the Hiver 1.93, the Année 8.97 and the "
    "midpoint 6.40); p. 280 Ben-Gardane Moyennes Septembre printed 27.84 (25.84 restores the Autom. 21.50, the "
    "Année 19.25 and the midpoint); sgt1922 p. 249 Tunis Eté moyenne printed 25.13 ((minima + maxima) / 2 = "
    "25.23, which also restores the Année 18.12 as the mean of the seasons; the printed value gives 18.085). Small printed inconsistencies, cell not identifiable (every digit clear): "
    "p. 278 Bizerte Maxima Print. (19.89 vs 19.93) and Année (22.14 vs 22.16), Bizerte Avril moyenne 15.51 vs "
    "midpoint 15.56; p. 279 Le Kef Minima Hiver (3.32 vs 3.29), Le Kef Décembre moyenne 8.27 vs midpoint 8.23; "
    "p. 281 Médenine Minima Autom. 15.74 (months give 15.54), Maxima Autom. 28.34 (28.28), Octobre moyenne 22.25 "
    "vs midpoint 22.15, Autom. moyenne 21.94 vs midpoint 22.04. p. 279 Le Kef Extrêmes Minima Print. printed -1 "
    "although Mars is printed -5 (both clear): printed inconsistency. sgt1922 part d (1911-1920, f272|f273), "
    "digits clear on native-resolution crops, printed inconsistencies, cell not identifiable: p. 248 Aïn-Draham "
    "Automne moyenne 16.83 vs midpoint 16.865; p. 249 Sfax Eté moyenne 25.63 vs midpoint 25.655; Tunis Année "
    "maxima 23.11 vs mean of the seasons 23.088; Tunis Année moyenne 18.12 fails only through the flagged Eté "
    "moyenne.")
FAIL_NOTES["meteo_humidity_means"] = (
    "Every failure re-read on zoomed native-resolution crops; printed values kept (every digit clear, printed "
    "inconsistencies, cell not identifiable): p. 280 Souk-el-Arba Moyennes Hiver printed 71 (Décembre 71, Janvier "
    "73, Février 73 give 72.3); p. 281 Marsa Minima Eté printed 39 (Juin 34, Juillet 33, Août 36); p. 283 "
    "Tatahouine Minima Automne printed 27 (Septembre 17, Octobre 31, Novembre 23).")
FAIL_NOTES["meteo_rain_by_wind"] = (
    "p. 284 rainfall SE: Juillet printed \"8\" (no decimal point, unlike every other rainfall cell; clear on a "
    "zoomed crop) while the printed Année 19.1 = Février 2.3 + Mai 1.1 + Novembre 15.7: the Juillet cell is "
    "evidently a misprint (broken \"»\" or \"0\"), kept as printed and flagged `total_mismatch`.")
for _k, _v in _FN_LATE.items():
    FAIL_NOTES[_k] = FAIL_NOTES.get(_k, "") + _v


def rain_cells(sec):
    """Monthly rainfall (mm) and rainy days of the solar-year table; the annual totals are checks."""
    out_mm, out_d = [], []
    cols = sec["cols"]
    for r in sec["rows"]:
        c = r["cells"]
        for kind, store, tot in (("m", out_mm, "myr"), ("d", out_d, "dyr")):
            mcols = [f"{kind}{i:02d}" for i in range(1, 13)]
            vals = [c[m].value for m in mcols]
            # annual total checked only when every month is observed and the total is printed
            if all(c[m].obs in ("", "traces") for m in mcols):
                CHK.eq(f"{PREFIX}_{'rainfall_monthly' if kind == 'm' else 'rain_days'}",
                       f"{where(sec, r)} {'mm' if kind == 'm' else 'days'}: months vs Année", ssum(vals),
                       c[tot].value)
            for i, m in enumerate(mcols):
                cell = c[m]
                left = cols.index(m) < sec["split"]
                flag = FLAGS.get((sec["ed"], r["label"], m), cell.flag)
                store.append({
                    "census": sec["ed"], "table_id": "rainfall_solar_year", "gallica_ark": sec["ark"],
                    "source_page": sec["page"] if left else sec["page"] + 1,
                    "gallica_view": sec["view"] if left else sec["view"] + 1, "year": sec["year"],
                    "region": r["region"], "controle": r["controle"], "station": r["label"],
                    "month": MONTHS[i], "month_fr": MONTHS_FR[i],
                    "measure": "rainfall" if kind == "m" else "rain_days",
                    "measure_fr": "Hauteur totale en millimètres et dixièmes" if kind == "m" else "Nombre de jours",
                    "unit": "mm" if kind == "m" else "days", "value": cell.value, "obs": cell.obs, "flag": flag})
    return out_mm, out_d


SEASONS = [("aut", "autumn", "Automne"), ("win", "winter", "Hiver"), ("spr", "spring", "Printemps"),
           ("sum", "summer", "Eté")]


def season_cells(sec):
    """a) Agricultural-year rainfall by season. The printed Année of the year is a check, not a row; the printed
    normal annual rainfall (Année 1901-1925) is stored as a row with period 1901-1925."""
    out = []
    y = sec["year"]
    per = f"{y - 1}-{y}"
    for r in sec["rows"]:
        c = r["cells"]
        if "aw" in c:
            seasons = [("aw", "autumn_winter", "1re période (sept.-fév.)"),
                       ("spr", "spring", "2e période (mars-mai)")] + (
                       [("sum", "summer", "3e période (juin-août)")] if "sum" in c else [])
            if all(c[k].obs in ("", "traces") and c[k].flag != "illegible" for k in ("aw", "spr", "aws")):
                CHK.eq("meteo_rainfall_season", f"{where(sec, r)}: aw + spr vs aws",
                       ssum([c["aw"].value, c["spr"].value]), c["aws"].value)
            if "yr" in c and all(c[k].obs in ("", "traces") and c[k].flag != "illegible" for k, _, _ in seasons):
                CHK.eq("meteo_rainfall_season", f"{where(sec, r)}: seasons vs Année {per}",
                       ssum([c[k].value for k, _, _ in seasons]), c["yr"].value)
        else:
            seasons = SEASONS
            vals = [c[k].value for k, _, _ in seasons]
            if all(c[k].obs in ("", "traces") and c[k].flag != "illegible" for k, _, _ in seasons):
                CHK.eq("meteo_rainfall_season", f"{where(sec, r)}: seasons vs Année {per}", ssum(vals), c["yr"].value)
        base = {"census": sec["ed"], "table_id": "rainfall_agricultural_year", "gallica_ark": sec["ark"],
                "source_page": sec["page"], "gallica_view": sec["view"], "region": r["region"],
                "controle": r["controle"], "station": r["label"], "measure": "rainfall",
                "measure_fr": "Relevé des pluies totales par saison et pour l'année", "unit": "mm"}
        for k, en, fr in seasons:
            cell = c[k]
            out.append(dict(base, year=y, period=per, season=en, season_fr=fr, value=cell.value, obs=cell.obs,
                            flag=FLAGS.get((sec["ed"], r["label"], k), cell.flag)))
        if "nor" not in c:
            continue
        cell = c["nor"]
        if cell.obs == "no_observation":   # no normal printed for this station: no row
            continue
        out.append(dict(base, year=None, period=sec.get("normal", "1901-1925"), season="year",
                        season_fr="Année", measure="rainfall_mean", value=cell.value, obs=cell.obs,
                        flag=cell.flag))
    return out


# c) Données climatologiques essentielles: column -> (measure, measure_fr, unit, date column)
CLIMATE = [
    ("mm", "rainfall", "Pluies : millimètres", "mm", None),
    ("days", "rain_days", "Pluies : nombre de jours", "days", None),
    ("hmax", "temp_hottest_month_max", "Température moyenne du mois le plus chaud : maxima", "degC", None),
    ("hmin", "temp_hottest_month_min", "Température moyenne du mois le plus chaud : minima", "degC", None),
    ("hmean", "temp_hottest_month_mean", "Température moyenne du mois le plus chaud : moyenne", "degC", None),
    ("cmax", "temp_coldest_month_max", "Température moyenne du mois le plus froid : maxima", "degC", None),
    ("cmin", "temp_coldest_month_min", "Température moyenne du mois le plus froid : minima", "degC", None),
    ("cmean", "temp_coldest_month_mean", "Température moyenne du mois le plus froid : moyenne", "degC", None),
    ("amax", "temp_absolute_max", "Température extrême annuelle : maxima", "degC", "amaxd"),
    ("amin", "temp_absolute_min", "Température extrême annuelle : minima", "degC", "amind"),
    ("ymax", "temp_annual_mean_max", "Température moyenne annuelle : maxima", "degC", None),
    ("ymin", "temp_annual_mean_min", "Température moyenne annuelle : minima", "degC", None),
    ("ymean", "temp_annual_mean", "Température moyenne annuelle : moyenne", "degC", None),
] + [(f"w{d}", f"wind_days_{d.lower()}", f"Nombre de jours au cours de l'année pendant lesquels le vent dominant "
      f"a été : {d}", "days", None) for d in ("N", "NE", "E", "SE", "S", "SW", "W", "NW")] + [
    ("wcalm", "calm_days", "Nombre de jours au cours de l'année pendant lesquels le vent dominant a été : Calme",
     "days", None)]
WINDS = ["wN", "wNE", "wE", "wSE", "wS", "wSW", "wW", "wNW"]
FOOTNOTES = {
    ("sgt1927", "1"): "Manque les pluies de mars.",
    ("sgt1927", "2"): "Manque les pluies des mois de juin, juillet et août.",
    ("sgt1930", "1"): "Manque les maxima de janvier.",
    ("sgt1930", "2"): "Manque les minima de décembre.",
    ("sgt1930", "3"): "Manque les maxima de janvier et février.",
    ("sgt1930", "4"): "Manque les maxima de mai.",
    ("sgt1930", "5"): "Manque les maxima de juillet, août, octobre; les minima d'octobre.",
    ("sgt1929", "1"): "Manque les minima du mois de juillet.",
    ("sgt1929", "2"): "Manque les maxima de décembre.",
    ("sgt1931", "1"): "Manque maxima et minima de novembre.",
    ("sgt1931", "2"): "Manque maxima et minima d'avril.",
    ("sgt1931", "3"): "Manque maxima et minima de novembre.",
    ("sgt1932", "1"): "Manque août et septembre.",
    ("sgt1932", "2"): "Manque maxima décembre.",
}


def climate_cells(sec):
    """c) One row per station and measure; the vent dominant is a text row (value NA, direction in text_fr).
    Checks: moyenne = (maxima + minima) / 2 (tolerance 0.3: the printed moyenne is computed from the daily
    observations and is only close to the midpoint); the wind days add to at most the days of the year
    (they add to 365 at only some stations: days without observation are not counted); the vent dominant is the direction with the most days (calm aside)."""
    out, t = [], "meteo_climate"
    ndays = Decimal(366 if sec["year"] % 4 == 0 else 365)
    for r in sec["rows"]:
        c = r["cells"]
        m = re.match(r"^(.*?)\s*\((\d)\)$", r["label"])
        station, note = (m.group(1), FOOTNOTES.get((sec["ed"], m.group(2)), "")) if m else (r["label"], "")
        for mx, mn, me, what in (("hmax", "hmin", "hmean", "hottest month"), ("cmax", "cmin", "cmean",
                                 "coldest month"), ("ymax", "ymin", "ymean", "annual mean")):
            if c[me].flag != "derived_from_totals" and c[mx].value is not None and c[mn].value is not None:
                CHK.eq(t, f"{where(sec, r)}: {what} moyenne vs (maxima + minima) / 2", (c[mx].value + c[mn].value)
                       / 2, c[me].value, Decimal("0.3"))
        tot = ssum(c[w].value for w in WINDS + ["wcalm"])
        if tot is not None:   # days without a wind observation are simply not counted: at most the year
            CHK.n[t] += 1
            if tot > ndays:
                CHK.fail[t].append(f"{where(sec, r)}: wind days add to {tot}, more than the {ndays} days of the year")
        if c["wdom"].value and all(c[w].value is not None for w in WINDS):
            top = max(c[w].value for w in WINDS)
            got = " - ".join(w[1:] for w in WINDS if c[w].value == top)
            CHK.n[t] += 1
            if set(got.split(" - ")) != set(c["wdom"].value.split(" - ")):
                CHK.fail[t].append(f"{where(sec, r)}: vent dominant printed {c['wdom'].value}, most days {got}")
        base = {"census": sec["ed"], "table_id": "climate_essentials", "gallica_ark": sec["ark"], "year": sec["year"],
                "region": r["region"], "station": station, "note_fr": note}
        for col, meas, mfr, unit, dcol in CLIMATE:
            cell = c[col]
            left = sec["cols"].index(col) < sec["split"]
            date = c[dcol].value if dcol else None
            out.append(dict(base, source_page=sec["page"] + (not left), gallica_view=sec["view"] + (not left),
                            measure=meas, measure_fr=mfr, unit=unit, value=cell.value, date_fr=date or "",
                            text_fr="", obs=cell.obs, flag=FLAGS.get((sec["ed"], r["label"], col), cell.flag)))
        w = c["wdom"]
        out.append(dict(base, source_page=sec["page"] + 1, gallica_view=sec["view"] + 1, measure="dominant_wind",
                        measure_fr="Vent dominant", unit="direction", value=None, date_fr="", text_fr=w.value or "",
                        obs="" if w.value else "no_observation", flag="not_applicable"))
    return out


SUMMARY_MEASURES = [
    ("tmax_mean", "temp_annual_mean_max", "Température moyenne annuelle : maxima", "degC", None),
    ("tmin_mean", "temp_annual_mean_min", "Température moyenne annuelle : minima", "degC", None),
    ("abs_max", "temp_abs_max", "Température extrême annuelle : maxima", "degC", "abs_max_date"),
    ("abs_min", "temp_abs_min", "Température extrême annuelle : minima", "degC", "abs_min_date"),
    ("rain_days", "rain_days", "Pluies : nombre de jours", "days", None),
    ("rain_mm", "rainfall", "Pluies : millimètres", "mm", None),
    ("rel_humidity", "relative_humidity", "Humidité relative", "percent", None),
    ("siroco_days", "siroco_days", "Nombre de jours de siroco", "days", None),
]


def summary_cells(sec):
    out = []
    for r in sec["rows"]:
        c = r["cells"]
        oi = c["siroco_oi"].value == 1 if "siroco_oi" in c and c["siroco_oi"].value is not None else False
        note = "Observations incomplètes (siroco)" if oi else ""
        base = {"census": sec["ed"], "table_id": "meteo_summary", "gallica_ark": sec["ark"],
                "source_page": sec["page"], "gallica_view": sec["view"], "year": sec["year"],
                "region": r["region"], "station": r["label"], "note_fr": note}
        for col, meas, mfr, unit, dcol in SUMMARY_MEASURES:
            cell = c[col]
            date = c[dcol].value if dcol else None
            out.append(dict(base, measure=meas, measure_fr=mfr, unit=unit, value=cell.value, date_fr=date or "",
                            text_fr="", obs=cell.obs, flag=cell.flag))
    return out


MEANS_COLS = [(f"m{i:02d}", MONTHS[i - 1], MONTHS_FR[i - 1], "month") for i in (9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7, 8)]
MEANS_COLS += [(k, en, fr, "season") for k, en, fr in SEASONS] + [("yr", "year", "Année", "year")]
SEASON_MONTHS = {"aut": ("m09", "m10", "m11"), "win": ("m12", "m01", "m02"), "spr": ("m03", "m04", "m05"),
                 "sum": ("m06", "m07", "m08")}


def means_cells(sec):
    """d) Mean rainfall (whole mm) by month, season and year for a period; every printed cell is a row (the
    printed seasons and year are means in their own right, not totals of rows). Checks (rounding tolerance):
    each season = its three months (1 mm), Année = the four seasons (2 mm)."""
    out, t = [], "meteo_means"
    for r in sec["rows"]:
        c = r["cells"]
        ok = lambda ks: all(c[k].obs in ("", "traces") and c[k].flag not in ("illegible", "derived_from_totals")
                            for k in ks)
        for s, ms in SEASON_MONTHS.items():
            if ok(ms + (s,)):
                CHK.eq(t, f"{sec['ed']} p.{sec['page']} (f{sec['view']}) {r['station']} {r['label']}: months vs "
                       f"{s}", ssum(c[m].value for m in ms), c[s].value, Decimal(1))
        if ok(tuple(SEASON_MONTHS) + ("yr",)):
            CHK.eq(t, f"{sec['ed']} p.{sec['page']} (f{sec['view']}) {r['station']} {r['label']}: seasons vs "
                   f"Année", ssum(c[s].value for s in SEASON_MONTHS), c["yr"].value, Decimal(2))
        for col, en, fr, level in MEANS_COLS:
            cell = c[col]
            out.append({"census": sec["ed"], "table_id": "rainfall_means", "gallica_ark": sec["ark"],
                        "source_page": sec["page"], "gallica_view": sec["view"], "year": None,
                        "station": r["station"], "period": r["label"], "level": level, "month": en,
                        "month_fr": fr, "measure": "rainfall_mean",
                        "measure_fr": "Pluies moyennes mensuelles, par saison et annuelles", "unit": "mm",
                        "value": cell.value, "obs": cell.obs,
                        "flag": FLAGS.get((sec["ed"], r["station"], r["label"], col), cell.flag)})
    return out


# d) "Pluviométrie agricole des années 1900-1901 à 19xx. Tableaux comparatifs des moyennes saisonnales et annuelles
# calculées pour les cinq périodes quinquennales" (sgt1923 1900-1920, sgt1925 1900-1925): no monthly columns, so
# @means does not fit; the transcription records each printed line as a comment line
#     #d p<page> <station> | <y1>-<y2> or moyenne | A H P E Année
# (ignored by parse(), read by parse_agmeans()). Editions are loaded only once listed here, with the offset
# gallica_view - printed page of their part d (so a half-written transcription of another edition is skipped).
AGMEANS_VIEW_OFFSET = {"sgt1923": 502, "sgt1925": 24}
AGMEANS_TITLE = ("Pluviométrie agricole : moyennes saisonnales et annuelles des périodes quinquennales")
AGMEANS_COLS = SEASONS + [("yr", "year", "Année")]
# Identified misprints of part d (printed values kept): the cell contradicts both its own line and the mean of the
# five periods (see FAIL_NOTES["meteo_means"]).
for _st, _per, _col in (
        [("Saint-Victor", p, "yr") for p in ("1900-1905", "1905-1910", "1910-1915", "1920-1925", "moyenne")]
        + [("Aïn-Draham", "moyenne", "win"), ("Gafsa", "moyenne", "spr"), ("Tunis", "moyenne", "yr"),
           ("Kélibia", "moyenne", "yr")]):
    FLAGS[("sgt1925", _st, "agmeans", _per, _col)] = "total_mismatch"


def agmeans_period(p):
    """'1900-1905' -> '1900-1901 à 1904-1905' (as printed, years in full); 'moyenne' -> 'Moyenne générale'."""
    if p == "moyenne":
        return "Moyenne générale"
    y1, y2 = map(int, p.split("-"))
    if y2 - y1 != 5:
        raise ValueError(f"part d period {p!r} is not five agricultural years")
    return f"{y1}-{y1 + 1} à {y2 - 1}-{y2}"


def parse_agmeans(path, ed):
    """Rows of the '#d' comment lines of one transcription file: (station, page, period key, cells)."""
    out = []
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if not line.startswith("#d "):
            continue
        head, per, vals = (x.strip() for x in line[3:].split("|"))
        page, station = head.split(" ", 1)
        cells = [Cell(x) for x in vals.split()]
        if not page.startswith("p") or len(cells) != len(AGMEANS_COLS):
            raise ValueError(f"{path.name}:{n}: bad part d line")
        out.append((station.strip(), int(page[1:]), per, dict(zip((c[0] for c in AGMEANS_COLS), cells))))
    return out


def agmeans_cells(lines, ed):
    """d) five-year agricultural rainfall means (whole mm) by station: five periods and the Moyenne générale,
    columns Automne, Hiver, Printemps, Été, Année; every printed cell is a row of meteo_means (level season /
    year). Checks: Année = the four seasons within 2 mm (four rounded means, as for @means); the Moyenne générale
    = the mean of the five periods within 1 mm, column by column."""
    out, t, off = [], "meteo_means", AGMEANS_VIEW_OFFSET[ed]
    by = defaultdict(dict)
    for st, page, per, c in lines:
        by[st][per] = (page, c)
    for st, pers in by.items():
        for per, (page, c) in pers.items():
            tag = f"{ed} p.{page} (f{page + off}) {st} {agmeans_period(per)}"
            if all(c[k].value is not None for k in ("aut", "win", "spr", "sum", "yr")):
                CHK.eq(t, f"{tag}: seasons vs Année", ssum(c[k].value for k in ("aut", "win", "spr", "sum")),
                       c["yr"].value, Decimal(2))
        five = [c for per, (_, c) in pers.items() if per != "moyenne"]
        if "moyenne" in pers and len(five) >= 4:
            page, mo = pers["moyenne"]
            for k, *_ in AGMEANS_COLS:
                vals = [c[k].value for c in five]
                if None in vals or mo[k].value is None:
                    continue
                CHK.eq(t, f"{ed} p.{page} (f{page + off}) {st} Moyenne générale {k}: mean of the {len(vals)} "
                       f"periods", (ssum(vals) / len(vals)).quantize(Decimal("0.1")), mo[k].value, Decimal(1))
        for per, (page, c) in pers.items():
            for k, en, fr in AGMEANS_COLS:
                cell = c[k]
                out.append({"census": ed, "table_id": "agricultural_rainfall_means", "gallica_ark": EDITIONS[ed],
                            "source_page": page, "gallica_view": page + off, "year": None, "station": st,
                            "period": agmeans_period(per), "level": "year" if k == "yr" else "season",
                            "month": en, "month_fr": fr, "measure": "rainfall_mean", "measure_fr": AGMEANS_TITLE,
                            "unit": "mm", "value": cell.value, "obs": cell.obs,
                            "flag": FLAGS.get((ed, st, "agmeans", per, k), cell.flag)})
    return out


# d) means 1901-1925 of temperature (sgt1926) and relative humidity (sgt1928): printed line -> (measure,
# measure_fr, kind). kind "avg": a mean of daily values (season = mean of its three months, Année = mean of the
# twelve); "min" / "max": an extreme (season = lowest / highest of its three months, Année = of the twelve).
MEANS2 = {
    "tempmeans": dict(out="meteo_temperature_means", table_id="temperature_means", unit="degC",
                      title="Températures moyennes et extrêmes mensuelles, saisonnales et annuelles", lines={
        "min": ("temp_mean_min", "Minima", "avg"),
        "max": ("temp_mean_max", "Maxima", "avg"),
        "mean": ("temp_mean", "Moyennes", "avg"),
        "emin": ("temp_extreme_min", "Extrêmes : Minima", "min"),
        "emax": ("temp_extreme_max", "Extrêmes : Maxima", "max")}, tol=Decimal("0.015"), tol_mid=Decimal("0.015")),
    "hummeans": dict(out="meteo_humidity_means", table_id="humidity_means", unit="percent",
                     title="Humidité relative. Moyennes et extrêmes mensuelles et annuelles", lines={
        "mean": ("humidity_mean", "Moyennes", "avg"),
        "min": ("humidity_min", "Minima", "min"),
        "max": ("humidity_max", "Maxima", "max")}, tol=Decimal(1), tol_mid=None),
}
MEANS2_COLS = [(f"m{i:02d}", MONTHS[i - 1], MONTHS_FR[i - 1], "month") for i in range(1, 13)]
MEANS2_COLS += [("yr", "year", "Année", "year"), ("win", "winter", "Hiver", "season"),
                ("spr", "spring", "Printemps", "season"), ("sum", "summer", "Eté", "season"),
                ("aut", "autumn", "Automne", "season")]
SEASON2 = {"win": ("m12", "m01", "m02"), "spr": ("m03", "m04", "m05"), "sum": ("m06", "m07", "m08"),
           "aut": ("m09", "m10", "m11"), "yr": tuple(f"m{i:02d}" for i in range(1, 13))}


def means2_cells(sec):
    """Temperature (sgt1926 p. 278-281) or relative humidity (sgt1928 p. 280-283) by station: means and extremes
    of the period 1901-1925 for each month, season and the year. These exist only as means / extremes of the
    period, so every printed cell is stored (seasons and Année included). Checks: for a mean line, each season
    and the Année = the mean of its months within rounding (0.015 degC, 1 percent); for an extreme line, the
    season / Année = the lowest (minima) or highest (maxima) of its months; in every column the minima <= the
    moyenne <= the maxima, and for temperatures the extremes lie outside the mean minima / maxima and the
    moyenne = (minima + maxima) / 2 within 0.015."""
    spec = MEANS2[sec["table"]]
    t = spec["out"]
    lines = defaultdict(dict)
    for r in sec["rows"]:
        lines[(r["region"], r["station"])][r["label"]] = r
    out = []
    for (region, station), ls in lines.items():
        tag = f"{sec['ed']} p.{sec['page']} (f{sec['view']}) {station}"
        for lab, r in ls.items():
            c = r["cells"]
            kind = spec["lines"][lab][2]
            for agg, ms in SEASON2.items():
                vals = [c[m].value for m in ms]
                if any(v is None for v in vals) or c[agg].value is None or c[agg].flag == "derived_from_totals":
                    continue
                if kind == "avg":
                    got = (ssum(vals) / len(vals)).quantize(Decimal("0.001"))
                    CHK.eq(t, f"{tag} {lab}: mean of months vs {agg}", got, c[agg].value, spec["tol"])
                else:
                    CHK.eq(t, f"{tag} {lab}: {kind} of months vs {agg}", (min if kind == "min" else max)(vals),
                           c[agg].value)
        order = [x for x in (("emin", "min", "mean", "max", "emax") if "emin" in spec["lines"] else
                             ("min", "mean", "max")) if x in ls]
        for col, *_ in MEANS2_COLS:
            vals = [(x, ls[x]["cells"][col].value) for x in order if ls[x]["cells"][col].value is not None]
            for (a, va), (b, vb) in zip(vals, vals[1:]):
                CHK.n[t] += 1
                if va > vb:
                    CHK.fail[t].append(f"{tag} {col}: {a} {va} > {b} {vb}")
            if spec["tol_mid"] is not None and all(x in ls for x in ("min", "mean", "max")):
                mn, me, mx = (ls[x]["cells"][col].value for x in ("min", "mean", "max"))
                if None not in (mn, me, mx):
                    CHK.eq(t, f"{tag} {col}: moyenne vs (minima + maxima) / 2", (mn + mx) / 2, me, spec["tol_mid"])
        for lab, r in ls.items():
            meas, mfr, _ = spec["lines"][lab]
            for col, en, fr, level in MEANS2_COLS:
                cell = r["cells"][col]
                out.append({"census": sec["ed"], "table_id": spec["table_id"], "gallica_ark": sec["ark"],
                            "source_page": sec["page"], "gallica_view": sec["view"], "year": None,
                            "region": region, "station": station, "period": sec["period"], "level": level,
                            "month": en, "month_fr": fr, "measure": meas, "measure_fr": mfr, "unit": spec["unit"],
                            "value": cell.value, "obs": cell.obs,
                            "flag": FLAGS.get((sec["ed"], station, lab, col), cell.flag)})
    return out


# d) sgt1922 "Statistique thermométrique pour la période 1911-1920" (p. 248|249, f272|f273): no monthly
# columns, five blocks (Automne, Hiver | Printemps, Eté, Année), each max. min. moyennes, extrêmes max. min.
# Transcribed as "#t" comment lines (a prefix distinct from the "#d" rainfall-means lines of parse_agmeans), read
# only for the editions listed here: edition -> (period, {block: (page, view)}).
TEMPD = {"sgt1922": ("1911-1920", {"aut": (248, 272), "win": (248, 272), "spr": (249, 273), "sum": (249, 273),
                                   "yr": (249, 273)})}
TEMPD_LINES = ("max", "min", "mean", "emax", "emin")
# p. 249 Tunis Eté moyenne printed 25.13: (minima + maxima) / 2 gives 25.23, which also restores the Année 18.12
# as the mean of the seasons (18.11; the printed 25.13 gives 18.085). Every digit clear: identified misprint.
FLAGS[("sgt1922", "Tunis", "tempd", "mean", "sum")] = "total_mismatch"


def parse_tempd(path, ed):
    """'#t station | aut: max min mean emax emin | win: ... | spr: ... | sum: ... | yr: ...' -> (station, cells)."""
    out = []
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if not line.startswith("#t "):
            continue
        station, *blocks = (x.strip() for x in line[3:].split("|"))
        cells = {}
        for b in blocks:
            k, vals = (x.strip() for x in b.split(":", 1))
            vs = [Cell(x) for x in vals.split()]
            if k not in TEMPD[ed][1] or len(vs) != len(TEMPD_LINES):
                raise ValueError(f"{path.name}:{n}: bad part d temperature line")
            cells[k] = dict(zip(TEMPD_LINES, vs))
        if set(cells) != set(TEMPD[ed][1]):
            raise ValueError(f"{path.name}:{n}: part d temperature line lacks a block")
        out.append((station, cells))
    return out


def tempd_cells(lines, ed):
    """sgt1922 part d temperature means and extremes 1911-1920 by station, season and year, into
    meteo_temperature_means (level season / year). Checks: moyenne = (minima + maxima) / 2 within 0.015; extreme
    minima <= mean minima <= moyenne <= mean maxima <= extreme maxima; for the mean lines the Année = the mean of
    the four seasons within 0.015; for the extremes the Année = the lowest / highest of the seasons."""
    t, spec = "meteo_temperature_means", MEANS2["tempmeans"]
    period, pages = TEMPD[ed]
    cols = {c[0]: c for c in MEANS2_COLS}
    meas = {"max": "max", "min": "min", "mean": "mean", "emax": "emax", "emin": "emin"}
    out = []
    for st, cells in lines:
        for k, c in cells.items():
            page, view = pages[k]
            tag = f"{ed} p.{page} (f{view}) {st} {k}"
            v = {x: c[x].value for x in TEMPD_LINES}
            if None not in (v["min"], v["mean"], v["max"]):
                CHK.eq(t, f"{tag}: moyenne vs (minima + maxima) / 2", (v["min"] + v["max"]) / 2, v["mean"],
                       spec["tol_mid"])
            vals = [(x, v[x]) for x in ("emin", "min", "mean", "max", "emax") if v[x] is not None]
            for (a, va), (b, vb) in zip(vals, vals[1:]):
                CHK.n[t] += 1
                if va > vb:
                    CHK.fail[t].append(f"{tag}: {a} {va} > {b} {vb}")
        tag = f"{ed} p.{pages['yr'][0]} (f{pages['yr'][1]}) {st} yr"
        for x in TEMPD_LINES:
            ss = [cells[k][x].value for k in ("aut", "win", "spr", "sum")]
            yv = cells["yr"][x].value
            if None in ss or yv is None:
                continue
            if x.startswith("e"):
                CHK.eq(t, f"{tag} {x}: {'min' if x == 'emin' else 'max'} of seasons vs Année",
                       (min if x == "emin" else max)(ss), yv)
            else:
                CHK.eq(t, f"{tag} {x}: mean of seasons vs Année", (ssum(ss) / 4).quantize(Decimal("0.001")), yv,
                       spec["tol"])
        for x in ("min", "max", "mean", "emin", "emax"):
            m, mfr, _ = spec["lines"][meas[x]]
            for k in ("yr", "win", "spr", "sum", "aut"):
                _, en, fr, level = cols[k]
                page, view = pages[k]
                cell = cells[k][x]
                out.append({"census": ed, "table_id": "temperature_means_1911_1920", "gallica_ark": EDITIONS[ed],
                            "source_page": page, "gallica_view": view, "year": None, "station": st,
                            "period": period, "level": level, "month": en, "month_fr": fr, "measure": m,
                            "measure_fr": mfr, "unit": "degC", "value": cell.value, "obs": cell.obs,
                            "flag": FLAGS.get((ed, st, "tempd", x, k), cell.flag)})
    return out


# sgt1929 p. 284 Manoubia: printed block -> (measure, measure_fr, unit)
WIND_BLOCKS = {
    "rain": ("rainfall", "Hauteur de pluie en millimètres pour chaque direction de vent", "mm"),
    "freq": ("rainy_wind_frequency", "Fréquence des vents pluvieux observés", "observations"),
    "dry": ("dry_day_dominant_wind", "Direction du vent dominant pendant les jours sans pluie", "days"),
}
WIND_DIRS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


def wind_cells(sec):
    """Station centrale de la Manoubia de Tunis, année 1929 (sgt1929 p. 284): three blocks of month lines by wind
    direction. The printed Année line of each block is a check (= sum of the twelve months), not a row."""
    t, out = "meteo_rain_by_wind", []
    for r in sec["rows"]:
        c = r["cells"]
        if r["label"] == "Année":
            months = [x for x in sec["rows"] if x["region"] == r["region"] and x["label"] != "Année"]
            for d in WIND_DIRS:
                CHK.eq(t, f"{sec['ed']} p.{sec['page']} (f{sec['view']}) {r['region']} {d}: months vs Année",
                       ssum(m["cells"][d].value for m in months), c[d].value)
            continue
        meas, mfr, unit = WIND_BLOCKS[r["region"]]
        i = MONTHS_FR.index(r["label"])
        for d in WIND_DIRS:
            cell = c[d]
            out.append({"census": sec["ed"], "table_id": "manoubia_rain_by_wind", "gallica_ark": sec["ark"],
                        "source_page": sec["page"], "gallica_view": sec["view"], "year": sec["year"],
                        "station": sec["station"], "month": MONTHS[i], "month_fr": r["label"],
                        "wind_direction": d, "measure": meas, "measure_fr": mfr, "unit": unit,
                        "value": cell.value, "obs": cell.obs,
                        "flag": FLAGS.get((sec["ed"], r["region"], r["label"], d), cell.flag)})
    return out


DOC = {
    "census": "Source edition (`sgt1936` = *Statistique générale de la Tunisie*, 1936 edition).",
    "table_id": "`rainfall_solar_year` = *Relevé pluviométrique, année (solaire)*.",
    "gallica_ark": "Gallica ark of the volume (views are only unique within a volume).",
    "source_page": "Printed page number of the cell (mm January-September on the left page; mm October-December "
                   "and every rainy-days column on the right page).",
    "gallica_view": "Gallica view of `source_page`.",
    "year": "Calendar (solar) year of the observations.",
    "region": "Region heading as printed, without its roman numeral and in one case form across editions "
              "(e.g. `Tunisie du Nord`, `Tunisie du Centre (Hautes Plaines)`, `Haute Vallée de la Medjerdah`).",
    "controle": "Contrôle civil heading as printed (e.g. `Contrôle de Bizerte`).",
    "station": "Rain-gauge station exactly as printed.",
    "month": "Month (English); `month_fr` as printed.",
    "month_fr": "Month heading as printed.",
    "measure": "`rainfall` (total height of rain) or `rain_days` (number of days with rain).",
    "measure_fr": "Column heading as printed.",
    "unit": "`mm` (millimetres, one decimal) or `days`.",
    "value": "Value as printed; NA when nothing was observed.",
    "obs": "Printed observation sign: `traces` (\"gttes\", gouttes: rain too small to measure, value 0); "
           "`no_observation` (\"—\", pas d'observation, value NA); `incomplete` (\"O.I.\", observations "
           "incomplètes: NA when printed alone, the printed partial value when printed beside a number); "
           "`days_not_observed` (\"×\", nombre de jours non observés, NA), or `rain_not_measured` (\"×\" in sgt1922, sgt1923 and sgt1925-sgt1928, whose key reads \"pluie non mesurée\", NA). Empty otherwise.",
    "flag": "Empty, `not_applicable` (no value printed: see `obs`), `illegible`, `ocr_corrected`, "
            "`total_mismatch`, `derived_from_totals` (sgt1935: cell lost in the binding gutter, value = printed "
            "Année minus the other eleven months; its integer part, where visible, agrees).",
}
DIMS = ["region", "controle", "station", "month", "month_fr", "measure", "measure_fr", "unit"]
TABLES = {
    "meteo_rainfall_season": dict(
        title_fr="Relevé pluviométrique de l'année agricole : pluies totales par saison et pour l'année",
        title_en="Rainfall of the agricultural year: total rainfall by season and station", idx=2,
        dims=["region", "controle", "station", "period", "season", "season_fr", "measure", "measure_fr", "unit"],
        rows_text="(one per station and season of the agricultural year, plus one row per printed normal annual "
                  "rainfall). The agricultural year runs September-August (Automne = September-November, Hiver = "
                  "December-February, Printemps = March-May, Eté = June-August) and is coded in `year` as the year "
                  "it ends (1929-1930 = 1930). The printed annual total of the year (*Année 1929-30*) is a check, "
                  "not a row. The printed normal (*Année 1901-1925*) exists only as a mean: it is stored with "
                  "`season` = `year`, `measure` = `rainfall_mean`, `period` = `1901-1925` and `year` NA, only "
                  "where a value is printed.",
        check_text="Année of the agricultural year = sum of the four seasons, for every line whose four seasons "
                   "are printed and whose Année is printed",
        doc={"table_id": "`rainfall_agricultural_year` = *a) Relevé pluviométrique de l'année agricole*.",
             "source_page": "Printed page number (one page per table).",
             "year": "Year in which the agricultural year (September-August) ends (1928-1929 = 1929, 1929-1930 = 1930); NA for "
                     "the normals.",
             "region": "Natural-region heading as printed in sgt1930 part a) (sgt1929 prints no headings in part a): the sgt1930 names are supplied for the same groups) (e.g. `Kroumirie`, `Mogods`, `Golfe de "
                       "Tunis`, `Région de Dakla`), without roman numerals, in title case with accents restored "
                       "as in the solar-year tables. The part a) regions differ from the part b) regions.",
             "controle": "Empty (part a) has no contrôle headings).",
             "station": "Rain-gauge station exactly as printed.",
             "period": "`1928-1929` / `1929-1930` for the observations of the agricultural year; `1901-1925` for the printed "
                       "normal annual rainfall.",
             "season": "`autumn`, `winter`, `spring`, `summer`, or `year` (normal annual rainfall).",
             "season_fr": "Column heading as printed.",
             "measure": "`rainfall` (total rainfall of the season) or `rainfall_mean` (normal annual rainfall, "
                        "mean of the period).",
             "measure_fr": "Table heading as printed.",
             "unit": "`mm` (millimètres, one decimal).",
             "value": "Value as printed; NA when nothing was printed (`—`).",
             "obs": "`traces` (\"gouttes\": value 0); `no_observation` (\"—\", value NA). Empty otherwise.",
             "flag": "Empty, `not_applicable` (dash printed: see `obs`), `illegible`, `derived_from_totals` "
                     "(sgt1929: damaged digit typed as the printed Année minus the other seasons), "
                     "`total_mismatch` (sgt1930 Menzel-Temime Printemps)."}),
    "meteo_rainfall_monthly": dict(
        title_fr="Relevé pluviométrique : hauteur totale de pluie en millimètres et dixièmes, par station et par mois",
        title_en="Rainfall record: total rainfall in millimetres by station and month (solar year)", idx=0),
    "meteo_rain_days": dict(
        title_fr="Relevé pluviométrique : nombre de jours de pluie, par station et par mois",
        title_en="Rainfall record: number of rainy days by station and month (solar year)", idx=1),
    "meteo_climate": dict(
        title_fr="Données climatologiques essentielles fournies par les principales régions tunisiennes",
        title_en="Essential climatological data of the main Tunisian regions: rainfall, temperatures and winds "
                 "by station", idx=3,
        dims=["region", "station", "note_fr", "measure", "measure_fr", "unit", "date_fr", "text_fr"],
        rows_text="(one per station and measure: rainfall and rainy days of the year; maxima, minima and "
                  "moyenne of the hottest and of the coldest month; absolute (extrême annuelle) maxima and minima "
                  "with their dates; annual mean maxima, minima and moyenne; days of the year by dominant wind "
                  "direction N ... NW and calm; plus one `dominant_wind` row per station). The dominant wind "
                  "(*vent dominant*) is a direction, not a number: its row has `value` NA, flag "
                  "`not_applicable`, and the printed direction in `text_fr` (e.g. `NW`, `SE - SW`).",
        check_text="moyenne = (maxima + minima) / 2 within 0.3 degree (an approximate identity: at 0.1 degree "
                   "eleven sgt1930 cells differ by 0.15-0.3, so the printed moyenne is not exactly the midpoint; in sgt1929 the hottest-month moyenne is printed systematically below the midpoint), for the hottest month, the coldest month "
                   "and the annual mean, where both are printed; wind days N ... NW + calm at most the days of "
                   "the year (sgt1930: they add to exactly 365 at only 17 of the 31 stations: days without observation are "
                   "not counted, so equality is not an identity); printed vent dominant = direction(s) with the most days (calm aside)",
        doc={"table_id": "`climate_essentials` = *c) Données climatologiques essentielles fournies par les "
                         "principales régions tunisiennes*.",
             "source_page": "Printed page of the cell (rainfall and the hottest / coldest month on the left "
                            "page, the rest on the right page).",
             "year": "Calendar year of the observations.",
             "region": "Region heading as printed (vertical, without accents in print: `REGION DES OASIS`), "
                       "typed with accents restored (`Région du Nord`, `Région du Nord-Est`, `Région Centrale`, "
                       "`Sahel`, `Région des Oasis`, `Extrême Sud`, `Sahara`).",
             "station": "Localité as printed, without its footnote marker.",
             "note_fr": "Footnote of the station as printed (missing months), empty otherwise.",
             "measure": "`rainfall`, `rain_days`, `temp_hottest_month_max|min|mean`, "
                        "`temp_coldest_month_max|min|mean`, `temp_absolute_max|min`, `temp_annual_mean_max|min`, "
                        "`temp_annual_mean`, `wind_days_n` ... `wind_days_nw`, `calm_days`, `dominant_wind`.",
             "measure_fr": "Column heading as printed (group : column).",
             "unit": "`mm`, `days`, `degC` (degrees Celsius, one decimal) or `direction`.",
             "date_fr": "For `temp_absolute_max|min`: month(s) of the extreme as printed (`Juil.`, `J. F.` = "
                        "janvier and février, `J. D.` = janvier and décembre); empty otherwise.",
             "text_fr": "For `dominant_wind`: the printed direction; empty otherwise.",
             "value": "Value as printed; NA when a dash is printed and for `dominant_wind`.",
             "obs": "`no_observation` (\"—\" printed, value NA); `traces` (sgt1929 Fort Saint rainfall "
                    "printed \"0\" = gouttes, value 0). Empty otherwise.",
             "flag": "Empty, `not_applicable` (dash printed, or the text row `dominant_wind`), "
                     "`derived_from_totals` (sgt1930 Fort Saint coldest-month moyenne: decimal smudged, "
                     "typed (maxima + minima) / 2), `illegible` (sgt1929 Tabarca annual moyenne printed \"18°\" "
                     "without its decimal), `row_realigned` (sgt1929 Ben-Gardane extrême maxima, printed one "
                     "line low)."}),
    "meteo_means": dict(
        title_fr="Pluies moyennes mensuelles, par saison et annuelles",
        title_en="Mean monthly, seasonal and annual rainfall by station and period", idx=4,
        dims=["station", "period", "level", "month", "month_fr", "measure", "measure_fr", "unit"],
        rows_text="(one per station, period and printed column: twelve months September-August, four seasons, "
                  "the year; for sgt1925 part d, `table_id` `agricultural_rainfall_means`, four seasons and the "
                  "year only, for five five-year periods and the Moyenne générale). These retrospective means exist only as means (the yearly values behind them are "
                  "not printed in the same edition), so every printed cell is stored, the seasons and the year "
                  "included; `year` is NA.",
        check_text="each season = sum of its three months within 1 mm and the Année = sum of the four seasons "
                   "within 2 mm (the means are printed rounded to whole millimetres), where every cell is printed; "
                   "for the five-year agricultural means (sgt1925 part d) also the Moyenne générale = the mean of "
                   "the five periods within 1 mm, column by column",
        doc={"table_id": "`rainfall_means` = *d) Pluies moyennes mensuelles, par saison et annuelles pour les "
                         "périodes : 1926-1930 et 1901-1930*; `agricultural_rainfall_means` = *d) Pluviométrie "
                         "agricole des années 1900-1901 à 1924-1925. Tableaux comparatifs des moyennes saisonnales et "
                         "annuelles calculées pour les cinq périodes quinquennales* (sgt1925).",
             "source_page": "Printed page number (one page per table).",
             "year": "NA (means of a period: see `period`).",
             "station": "Station heading as printed.",
             "period": "Period of the mean as printed (`1926-1930`, `1901-1930`; five-year agricultural periods "
                       "`1900-1901 à 1904-1905` ... `1920-1921 à 1924-1925` with years in full, and `Moyenne "
                       "générale` = the mean of the five).",
             "level": "`month`, `season` or `year`.",
             "month": "Month (English), season (`autumn` = September-November, `winter`, `spring`, `summer`) or "
                      "`year` (agricultural year September-August).",
             "month_fr": "Column heading as printed.",
             "measure": "`rainfall_mean` (mean rainfall over the period).",
             "measure_fr": "Table heading as printed.",
             "unit": "`mm` (whole millimetres).",
             "value": "Mean as printed; 0 for \"gttes\"; NA when a dash is printed.",
             "obs": "`traces` (\"gttes\", gouttes: value 0); `no_observation` (\"—\", value NA).",
             "flag": "Empty, `not_applicable` (dash printed), `derived_from_totals` (sgt1930 p. 290 Sfax "
                     "1926-1930 Hiver, broken type, typed as the sum of its three months), `total_mismatch` "
                     "(sgt1925 part d: identified misprints, see Validation)."}),
    "meteo_temperature_means": dict(
        title_fr="Températures moyennes et extrêmes mensuelles, saisonnales et annuelles de la période 1901-1925 "
                 "(sgt1926); Statistique thermométrique pour la période 1911-1920 (sgt1922)",
        title_en="Mean and extreme temperatures by month, season and year, 1901-1925 and 1911-1920, by station",
        idx=5,
        dims=["station", "period", "level", "month", "month_fr", "measure", "measure_fr", "unit"],
        rows_text="(one per station, printed line and printed column: twelve months, the Année and four seasons; "
                  "five lines per station: mean minima, mean maxima, mean temperature, extreme minima, extreme "
                  "maxima). This retrospective table exists only as means and extremes of the period 1901-1925 "
                  "(the yearly values behind them are not printed), so the means are stored: every printed "
                  "cell, the seasons and the Année included; `year` is NA. sgt1922 part d (1911-1920, p. 248|249) "
                  "prints only the four seasons and the Année (no months): five rows per station and measure, "
                  "`level` season / year",
        check_text="for the three mean lines, each season and the Année = the mean of its three / twelve months "
                   "within 0.015 degC (two-decimal rounding); for the extreme lines, the season / Année = the "
                   "lowest (minima) or highest (maxima) of its months; in every column extreme minima <= mean "
                   "minima <= moyenne <= mean maxima <= extreme maxima; moyenne = (minima + maxima) / 2 within "
                   "0.015; sgt1922 (no months): the Année = the mean of the four seasons within 0.015 (mean "
                   "lines) or their lowest / highest (extremes), plus the same column checks",
        doc={"table_id": "`temperature_means` = *d) Températures moyennes et extrêmes mensuelles, saisonnales et "
                         "annuelles de la période 1901-1925* (sgt1926); `temperature_means_1911_1920` = *d) "
                         "Statistique thermométrique pour la période 1911-1920* (sgt1922).",
             "source_page": "Printed page number (sgt1926: one page per view, five stations per page; sgt1922: "
                            "p. 248 Automne and Hiver, p. 249 Printemps, Eté and Année).",
             "year": "NA (means of a period: see `period`).",
             "station": "Station heading as printed (capitals on the page; typed in title case with accents "
                        "restored).",
             "period": "`1901-1925` (sgt1926) or `1911-1920` (sgt1922).",
             "level": "`month`, `season` or `year`.",
             "month": "Month (English), season (`winter` = December-February, `spring` = March-May, `summer` = "
                      "June-August, `autumn` = September-November) or `year`.",
             "month_fr": "Column heading (Année, Hiver D.J.F., Print. M.A.M., Eté J.J.A., Autom. S.O.N. typed "
                         "in full).",
             "measure": "`temp_mean_min` (mean of the daily minima), `temp_mean_max` (mean of the daily maxima), "
                        "`temp_mean` (mean temperature), `temp_extreme_min` / `temp_extreme_max` (lowest / "
                        "highest temperature observed over the period).",
             "measure_fr": "Line label as printed.",
             "unit": "`degC` (means to two decimals, extremes in whole degrees).",
             "value": "Value as printed (negative extremes printed \"— 4\" stored -4).",
             "obs": "Empty (every cell printed).",
             "flag": "Empty, `derived_from_totals` (broken type typed from the other cells: Thala Maxima Hiver "
                     "= mean of its months, Kairouan Maxima Autom. = 2 x moyenne - minima), `total_mismatch` "
                     "(identified misprint, see Validation; sgt1922 Tunis Eté moyenne)."}),
    "meteo_humidity_means": dict(
        title_fr="Humidité relative. Moyennes et extrêmes mensuelles et annuelles observées durant la période "
                 "1901-1925",
        title_en="Relative humidity: mean and extremes by month, season and year, 1901-1925, by station", idx=6,
        dims=["region", "station", "period", "level", "month", "month_fr", "measure", "measure_fr", "unit"],
        rows_text="(one per station, printed line and printed column: twelve months, the Année and four seasons; "
                  "three lines per station: moyennes, minima, maxima). This retrospective table exists only as "
                  "means and extremes of the period 1901-1925, so the means are stored: every printed cell, "
                  "the seasons and the Année included; `year` is NA",
        check_text="for the moyennes, each season and the Année = the mean of its three / twelve months within "
                   "1 percent (whole-percent rounding); the minima / maxima of a season or the Année = the "
                   "lowest / highest of its months; in every column minima <= moyenne <= maxima",
        doc={"table_id": "`humidity_means` = *Humidité relative. Moyennes et extrêmes mensuelles et annuelles "
                         "observées durant la période 1901-1925* (sgt1928).",
             "source_page": "Printed page number (one page per view).",
             "year": "NA (means of a period: see `period`).",
             "region": "Region heading as printed (capitals on the page, typed in title case), e.g. `Kroumirie`.",
             "station": "Station heading as printed.",
             "period": "`1901-1925`.",
             "level": "`month`, `season` or `year`.",
             "month": "Month (English), season (`winter` = December-February, `spring`, `summer`, `autumn` = "
                      "September-November) or `year`.",
             "month_fr": "Column heading as printed.",
             "measure": "`humidity_mean` (mean relative humidity), `humidity_min` / `humidity_max` (lowest / "
                        "highest relative humidity observed over the period).",
             "measure_fr": "Line label as printed.",
             "unit": "`percent` (relative humidity, whole percent).",
             "value": "Value as printed; NA when a dash is printed.",
             "obs": "`no_observation` (\"—\", value NA). Empty otherwise.",
             "flag": "Empty, `not_applicable` (dash printed: see `obs`)."}),
    "meteo_rain_by_wind": dict(
        title_fr="Station centrale de la Manoubia de Tunis, année 1929 : hauteur de pluie et fréquence des vents "
                 "pluvieux par direction de vent, direction du vent dominant pendant les jours sans pluie",
        title_en="Tunis (Manoubia) central station, 1929: rainfall and rainy-wind frequency by wind direction and "
                 "month, and dominant wind direction on days without rain", idx=7,
        dims=["station", "month", "month_fr", "wind_direction", "measure", "measure_fr", "unit"],
        rows_text="(one per block, month and wind direction: three blocks x 12 months x 8 directions). The printed "
                  "Année line of each block is a check, not a row",
        check_text="Année = sum of the twelve months, for each block and direction",
        doc={"table_id": "`manoubia_rain_by_wind` = *Station centrale de la Manoubia de Tunis, année 1929* "
                         "(sgt1929 p. 284).",
             "source_page": "Printed page number.",
             "year": "Calendar year of the observations (1929).",
             "station": "`Tunis (Manoubia)` (the name used for the station in part c).",
             "month": "Month (English); `month_fr` as printed.",
             "month_fr": "Month as printed.",
             "wind_direction": "Wind direction column as printed (N, NE, E, SE, S, SW, W, NW).",
             "measure": "`rainfall` (height of rain fallen with that wind), `rainy_wind_frequency` (number of "
                        "observations of that rainy wind), `dry_day_dominant_wind` (number of days without rain "
                        "on which that wind was dominant).",
             "measure_fr": "Block heading as printed.",
             "unit": "`mm`, `observations` or `days`.",
             "value": "Value as printed; 0 for a printed \"»\" (nothing) and for \"0\" (in the rainfall block "
                      "the key reads \"gouttes = O\": traces, value 0).",
             "obs": "`nil` (\"»\" printed: nothing); `traces` (\"0\" in the rainfall block, gouttes). Empty "
                    "otherwise.",
             "flag": "Empty or `total_mismatch` (rainfall Juillet SE, see Validation)."}),
}

SURVEY = {
    "sgt1936": "f116-f122 research institutions (extract_research.py). f123-f144 *Relevé pluviométrique - année "
               "1936*, eleven two-page spreads (left page: stations and mm January-September; right page: mm "
               "October-December, Année, then nombre de jours January-December, Année), stations grouped by "
               "region and contrôle; N.B. signes conventionnels: — pas d'observation, × nombre de jours non "
               "observés, O.I. observations incomplètes; \"gttes\" = gouttes. Only part b) (solar year) is "
               "printed. f145 blank.",
    "sgt1935": "f165 (p. 145) Laboratoire de chimie (Sfax), analyses 1935 (not meteorology). f166-f183 *b) Relevé "
               "pluviométrique de l'année 1935*, nine two-page spreads (left page: stations and mm January-November, "
               "December in the binding gutter; right page: Total mm, then nombre de jours January-December, Total), "
               "same signes conventionnels as sgt1936; only part b) printed. The binding gutter hides the decimals "
               "of the November column on most spreads (cells derived from the annual total, flagged "
               "`derived_from_totals`). f184 blank.",
    "sgt1930": "Météorologie at the end of chapter XI Agriculture, printed pages 260-291. f818-f825 (p. 260-267) "
               "*a) Relevé pluviométrique de l'année agricole (1929-1930)*, one table per page: Automne, Hiver, "
               "Printemps, Eté, Année 1929-30, Année 1901-1925 (p. 266 head misprinted \"1901-1905\"), stations "
               "grouped by natural region (Kroumirie ... Extrême Sud), no contrôle headings; transcribed "
               "(meteo_rainfall_season). f826-f843 (p. 268-285) *b) Relevé pluviométrique de l'année 1930*, nine "
               "two-page spreads (left page: stations and Millimètres de pluie January-November; right page: "
               "December and Total, then Nombre de jours January-December and Total), key \"Signes "
               "conventionnels : — pas d'observation; × le nombre de jours manque; O gouttes; O. I. observations "
               "incomplètes\" across the top of the spread; transcribed (meteo_rainfall_monthly, "
               "meteo_rain_days). f844|f845 (p. 286-287) *c) Données climatologiques "
               "essentielles fournies par les principales régions tunisiennes (année 1930)*, one spread: localités "
               "grouped by region, Pluies (millimètres, nombre de jours), Température moyenne du mois le plus chaud "
               "/ le plus froid (moyennes, maxima, minima), Température absolue (maxima, minima, with dates), "
               "nombre de jours au cours de l'année pendant lesquels le vent a soufflé de N, NE, E, SE, S, SW, W, "
               "NW, calme, vent dominant; footnotes (1)-(5) on missing months; transcribed (meteo_climate, "
               "meteo_sgt1930_cd.txt). f846-f849 "
               "(p. 288-291) *Pluies moyennes mensuelles, par saison et annuelles pour les périodes : 1926-1930 et "
               "1901-1930*, two lines (1926-1930, 1901-1930) per station (Tabarka ... Tatahouine), columns "
               "Septembre-Août, Automne, Hiver, Printemps, Eté, Année, 39 stations; transcribed (means only: "
               "meteo_means, meteo_sgt1930_cd.txt).",
    "sgt1929": "Météorologie at the end of the Agriculture chapter, printed pages 256-284 (same volume and ark "
               "as sgt1930). f284-f290 (p. 256-262) *a) Relevé pluviométrique de l'année agricole (1928-1929)*, "
               "one table per page: Automne, Hiver, Printemps, Eté, Année 1928-29, Année 1901-1925; the station "
               "groups are separated by blank lines only (no region headings printed: the sgt1930 region names "
               "are supplied); transcribed (meteo_rainfall_season). f291 blank. f292-f309 (p. 264-281) *b) "
               "Relevé pluviométrique* of 1929, nine two-page spreads (left page: stations and mm "
               "January-November, November at the binding gutter; right page: December, Total, Nombre de jours "
               "January-December, Total), key \"— pas d'observation; × le nombre de jours manque; O gouttes; "
               "O. I. observations incomplètes\" (a bare \"0\" in a mm column = gouttes); transcribed "
               "(meteo_rainfall_monthly, meteo_rain_days). f310|f311 (p. 282-283) *c) Données climatologiques "
               "essentielles fournies par les principales régions tunisiennes (année 1929)*, one spread, same "
               "columns as sgt1930, 30 localités, footnotes (1)-(2); transcribed (meteo_climate, "
               "meteo_sgt1929_cd.txt). f312 (p. 284) *Station centrale de la Manoubia de Tunis, année 1929*: "
               "rainfall (mm) and frequency of rainy winds by wind direction and month, direction of the dominant "
               "wind on days without rain, each with an Année line; transcribed (meteo_rain_by_wind, "
               "meteo_sgt1929_wind.txt). No part d) (means) is printed.",
    "sgt1928": "f806-f835 Météorologie, printed pages 254-283. f806-f812 (p. 254-260) a) relevé pluviométrique de "
               "l'année agricole 1927-1928; f813 blank; f814-f829 (p. 262-277) b) année 1928, eight mm | jours "
               "spreads; f830|f831 (p. 278-279) c) données climatologiques essentielles 1928; f832-f835 (p. "
               "280-283) *Humidité relative. Moyennes et extrêmes mensuelles et annuelles observées durant la "
               "période 1901-1925*, 31 stations under region headings (Kroumirie ... Extrême Sud), three lines "
               "each (Moyennes, Minima, Maxima), columns Janvier-Décembre, Année, Hiver, Printemps, Eté, Automne; "
               "transcribed (meteo_humidity_means, meteo_sgt1928_hum.txt).",
    "sgt1927": "f282-f287 a) relevé pluviométrique de l'année agricole 1926-1927; f288-f303 b) année solaire 1927 "
               "(mm | jours spreads); f304|f305 c) données climatologiques essentielles 1927; f306|f307 d) période "
               "1901-1925, pluies moyennes mensuelles, saisonnières et annuelles (année agricole à partir de "
               "septembre).",
    "sgt1926": "f819-f825 a) année agricole 1925-1926; f826-f839 b) année solaire 1926; f840|f841 c) données "
               "climatologiques essentielles 1926; f842-f845 (p. 278-281) d) *Températures moyennes et extrêmes "
               "mensuelles, saisonnales et annuelles de la période 1901-1925*, five stations per page, 20 "
               "stations, five lines each (Minima, Maxima, Moyennes, Extrêmes Minima, Extrêmes Maxima), columns "
               "J-D, Année, Hiver, Print., Eté, Autom.; transcribed (meteo_temperature_means, "
               "meteo_sgt1926_d.txt).",
    "sgt1925": "f309-f315 a) année agricole 1924-1925; f316-f329 b) année solaire 1925; f330|f331 c) données "
               "climatologiques 1925; f332-f334 (p. 308-310) d) *Pluviométrie agricole des années 1900-1901 à "
               "1924-1925*, comparative tables of the seasonal and annual means of the five five-year periods, 27 "
               "stations, six lines each (five periods and Moyenne générale), columns A, H, P, E, Année; "
               "transcribed (meteo_means, `#d` lines of meteo_sgt1925_cd.txt).",
    "sgt1924": "f1247-f1251 a) année agricole 1923-1924; f1252-f1263 b) année solaire 1924; f1264|f1265 c) données "
               "climatologiques 1924; f1266-f1268 d) moyennes pluviométriques mensuelles, saisonnières et annuelles "
               "de la période décennale 1911-1920.",
    "sgt1923": "f745-f749 a) année agricole 1922-1923 (with the 1901-1910 normal); f750-f759 b) année solaire 1923; "
               "f760|f761 c) données climatologiques essentielles 1923; f762-f764 d) pluviométrie agricole "
               "1900-1901 à 1919-1920 (five-year means).",
    "sgt1922": "f255-f259 a) année agricole 1921-1922; f260-f269 b) année solaire 1922; f270|f271 c) données "
               "climatologiques 1922; f272|f273 d) statistique thermométrique 1911-1920 (seasons and year, 20 stations); "
               "part d transcribed (meteo_temperature_means, `#t` lines of meteo_sgt1922_cd.txt).",
}
VIEWS = {"sgt1922": "255-273", "sgt1923": "745-764", "sgt1924": "1247-1268", "sgt1925": "309-334",
         "sgt1926": "819-845", "sgt1927": "282-307", "sgt1928": "806-835", "sgt1929": "284-312",
         "sgt1930": "818-849", "sgt1935": "166-183", "sgt1936": "123-144"}
PLANNED = [
    ("meteo_rainfall_season", "a) agricultural-year rainfall by season (autumn, winter, spring, summer, year) "
     "per station, sgt1922-sgt1930; `year` = the year the agricultural year (September-August) ends, e.g. "
     "1929-1930 coded 1930; the printed normals stored with `period`"),
    ("meteo_rainfall_monthly", "b) solar-year rainfall in mm per station and month, every edition"),
    ("meteo_rain_days", "b) solar-year number of rainy days per station and month, every edition"),
    ("meteo_climate", "c) données climatologiques essentielles (temperatures, pressure, humidity, wind ... by "
     "region/station and month, with `measure`/`measure_fr` and `unit`), sgt1922-sgt1930"),
    ("meteo_means", "d) retrospective tables that exist only as means (five-year means 1900-1920 / 1900-1925, "
     "decade means 1911-1920, rainfall means 1901-1925), stored with `period`"),
    ("meteo_temperature_means", "d) temperature means and extremes 1901-1925 by station, month, season and "
     "year (sgt1926) and 1911-1920 by station, season and year (sgt1922), stored with `period` and `level` "
     "(means only)"),
    ("meteo_humidity_means", "relative humidity means and extremes 1901-1925 by station, month, season and year "
     "(sgt1928), stored with `period` and `level` (means only)"),
    ("meteo_rain_by_wind", "Tunis (Manoubia) 1929: rainfall, rainy-wind frequency and dry-day dominant wind by "
     "wind direction and month (sgt1929 p. 284)"),
]


def build(write=True):
    secs = []
    for ed in ORDER:
        if (ed < "sgt1915" and ed != "sgt1913") or ed in IN_PROGRESS:
            continue   # transcription still being written: not built yet
        ag, td = [], []
        for p in sorted(TR.glob(f"{PREFIX}_{ed}.txt")) + sorted(TR.glob(f"{PREFIX}_{ed}_*.txt")):
            secs += parse(p, ed)
            if ed in AGMEANS_VIEW_OFFSET:
                ag += parse_agmeans(p, ed)
            if ed in TEMPD:
                td += parse_tempd(p, ed)
        if ag:
            secs.append({"table": "agmeans", "ed": ed, "lines": ag})
        if td:
            secs.append({"table": "tempd", "ed": ed, "lines": td})
    recs = {k: [] for k in TABLES}
    for s in secs:
        if s["table"] == "agmeans":
            recs["meteo_means"] += agmeans_cells(s["lines"], s["ed"])
        if s["table"] == "tempd":
            recs["meteo_temperature_means"] += tempd_cells(s["lines"], s["ed"])
        if s["table"] == "season":
            recs["meteo_rainfall_season"] += season_cells(s)
        if s["table"] == "rain":
            mm, d = rain_cells(s)
            recs["meteo_rainfall_monthly"] += mm
            recs["meteo_rain_days"] += d
        if s["table"] == "climate":
            recs["meteo_climate"] += climate_cells(s)
        if s["table"] == "meteo_summary":
            recs["meteo_climate"] += summary_cells(s)
        if s["table"] == "means":
            recs["meteo_means"] += means_cells(s)
        if s["table"] in MEANS2:
            recs[MEANS2[s["table"]]["out"]] += means2_cells(s)
        if s["table"] == "rainwind":
            recs["meteo_rain_by_wind"] += wind_cells(s)
    # The printed key gives "×" a different meaning by edition: sgt1928 (and sgt1926) "pluie non mesurée"
    # (rain not measured); sgt1929-sgt1936 "nombre de jours non observés / le nombre de jours manque".
    for rows in recs.values():
        for r in rows:
            if r.get("obs") == "days_not_observed" and r["census"] in X_RAIN_NOT_MEASURED:
                r["obs"] = "rain_not_measured"
    res = {}
    for out, spec in TABLES.items():
        rows = recs[out]
        eds = [e for e in ORDER if any(r["census"] == e for r in rows)]
        fails = CHK.fail[out]
        res[out] = dict(rows=len(rows), checks=CHK.n[out], failed=list(fails), editions=eds,
                        flagged=sum(1 for r in rows if r["flag"] and r["flag"] != "not_applicable"),
                        not_applicable=sum(1 for r in rows if r["flag"] == "not_applicable"),
                        overlap_compared=0, overlap_diffs=[])
        if write:
            cols = COMMON + spec.get("dims", DIMS) + ["value", "obs", "flag"]
            write_csv(out, cols, rows)
            write_md(out, spec, rows, cols, eds, fails)
    if write:
        write_validation(OUT / f"{PREFIX}_validation.json", dict(res, _views=VIEWS, _survey=SURVEY,
                                                                   _remaining=REMAINING))
        write_survey(res)
    return res


REMAINING = ("Transcribed: sgt1936 f123-f144 (complete), sgt1935 f166-f183 (complete), sgt1930 f818-f849 "
             "(parts a)-d), complete), sgt1929 f284-f312 (complete), sgt1928 f806-f835 (complete; f832-f835 "
             "humidity means in meteo_humidity_means), sgt1927 f282-f307, sgt1926 f819-f845 (f842-f845 "
             "temperature means in meteo_temperature_means), sgt1925 f309-f334 (parts a)-d), complete; f332-f334 "
             "five-year agricultural means in meteo_means). NOT YET TRANSCRIBED: every Météorologie page of "
             "sgt1924 (f1247-f1268), sgt1923 (f745-f764) and sgt1922 f255-f271 (sgt1922 f272|f273, part d "
             "temperature means 1911-1920, transcribed in meteo_temperature_means).")


def write_md(out, spec, rows, cols, eds, fails):
    views = sorted({(r["census"], r["source_page"], r["gallica_view"]) for r in rows})
    fl = defaultdict(int)
    ob = defaultdict(int)
    for r in rows:
        fl[r["flag"]] += bool(r["flag"])
        ob[r["obs"]] += bool(r["obs"])
    L = [f"# {spec['title_fr']}", "", f"*{spec['title_en']}.*", "",
         f"Source: *Statistique générale de la Tunisie*, *{CHAPTER}*, editions {', '.join(eds)}. {CREDIT}", "",
         "Pages and views: " + "; ".join(f"{e} p. {p}, f{v}" for e, p, v in views) + ".", "",
         f"Transcriptions: `../transcribed/meteo_<edition>.txt`; rebuild with "
         f"`python3 -I data-raw/yearbook_other_chapters/{SCRIPT} build`.", "",
         f"Rows: {len(rows)} " + spec.get("rows_text", "(one per station, month and edition). The printed annual "
         "totals (*Année*) are checks, not rows. Each solar year is printed in one edition only, so no overlap "
         "selection is needed (SPEC_ADDENDUM rule 4 would apply to any year printed twice)."), "",
         "Partial coverage: " + REMAINING, "", "## Columns", ""]
    doc = dict(DOC, **spec.get("doc", {}))
    L += [f"- `{c}`: {doc[c]}" for c in cols]
    L += ["", "## Validation", "",
          "- " + spec.get("check_text", "Annual total = sum of the twelve months, for every line whose twelve "
                          "months are all observed and whose annual total is printed") + f": {CHK.n[out]} checks; passed {CHK.n[out] - len(fails)}; failed "
          f"{len(fails)}."]
    if fails:
        L += ["", "Failed checks (printed values kept; each re-read on a native-resolution crop):", ""]
        L += [f"  - {x}" for x in fails]
        if FAIL_NOTES.get(out):
            L += ["", FAIL_NOTES[out]]
    L += ["", "- Flags: " + (", ".join(f"{k}: {n}" for k, n in sorted(fl.items()) if n) or "none") + ".",
          "- Observation signs: " + (", ".join(f"{k}: {n}" for k, n in sorted(ob.items()) if n) or "none") + ".",
          "", "## Image versus OCR", "",
          "- Every cell typed from native-resolution crops of the page images; the Gallica OCR was not used."]
    if out == "meteo_rainfall_monthly":
        L += ["", "Reading notes: sgt1936 p. 114 Salammbô S.O.S, February: the second digit of \"3?.9 O.I.\" is "
              "damaged (illegible); April printed \"221 O.I.\" without decimal point, stored 22.1; May printed "
              "\"16 O.I.\", stored 16. p. 117 Bir-M'Cherga II, December: first digit overprinted, read 32.8 (confirmed by the "
              "printed annual total 506.4). sgt1935: see the header of `meteo_sgt1935.txt` for the binding-gutter "
              "re-reading (December cells of p. 146-147 and 152-153 read; November decimals derived; November "
              "column of p. 148 printed half a line high and re-aligned); Sedjenane (Gare) December read 208.0 with "
              "its first digit only partly visible (no annual total printed)."]
    (OUT / f"{out}.md").write_text("\n".join(L) + "\n")


def write_survey(res):
    L = ["# Meteorology: survey of every edition", "",
         "Survey of the meteorology pages of the *Statistique générale de la Tunisie*, view by view. Extraction: "
         "`extract_meteo.py`. Agricultural years run September-August and are coded by the year they end "
         "(1921-1922 = 1922).", "", "| edition | ark | views |", "|---|---|---|"]
    L += [f"| {e} | `{EDITIONS[e]}` | {VIEWS[e]} |" for e in ORDER if e in VIEWS]
    L += ["", "## Parts per edition (newest first)", ""]
    L += [f"- **{e}**: {SURVEY[e]}" for e in reversed(ORDER) if e in SURVEY]
    L += ["", "## Table design", ""] + [f"- `{t}`: {d}." for t, d in PLANNED]
    L += ["", "Common columns: census, table_id, gallica_ark, source_page, gallica_view, year, region, controle, "
          "station (as printed), month/season/period, measure, measure_fr, unit, value, obs, flag.", "",
          "## Tables built", "", "| CSV | editions | rows | checks | failed |", "|---|---|---|---|---|"]
    L += [f"| `{o}` | {', '.join(d['editions'])} | {d['rows']} | {d['checks']} | {len(d['failed'])} |"
          for o, d in res.items()]
    L += ["", "## Coverage", "", REMAINING, ""]
    (OUT / f"{PREFIX}_survey.md").write_text("\n".join(L) + "\n")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    res = build(write=(mode == "build"))
    for out, d in res.items():
        print(f"{out}: {d['rows']} rows, {d['checks']} checks, {len(d['failed'])} failed [{' '.join(d['editions'])}]")
        for f in d["failed"]:
            print("   FAIL", f)


if __name__ == "__main__":
    main()
