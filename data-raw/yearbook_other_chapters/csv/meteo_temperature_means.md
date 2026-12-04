# Températures moyennes et extrêmes mensuelles, saisonnales et annuelles de la période 1901-1925

*Mean and extreme temperatures by month, season and year, 1901-1925, by station.*

Source: *Statistique générale de la Tunisie*, *Météorologie*, editions sgt1926. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views: sgt1926 p. 278, f842; sgt1926 p. 279, f843; sgt1926 p. 280, f844; sgt1926 p. 281, f845.

Transcriptions: `../transcribed/meteo_<edition>.txt`; rebuild with `python3 -I data-raw/yearbook_other_chapters/extract_meteo.py build`.

Rows: 1700 (one per station, printed line and printed column: twelve months, the Année and four seasons; five lines per station: mean minima, mean maxima, mean temperature, extreme minima, extreme maxima). This retrospective table exists only as means and extremes of the period 1901-1925 (the yearly values behind them are not printed), so the means are stored: every printed cell, the seasons and the Année included; `year` is NA

Partial coverage: Transcribed: sgt1936 f123-f144 (complete), sgt1935 f166-f183 (complete), sgt1930 f818-f849 (parts a)-d), complete), sgt1929 f284-f312 (complete), sgt1928 f806-f835 (complete; f832-f835 humidity means in meteo_humidity_means), sgt1927 f282-f307, sgt1926 f819-f845 (f842-f845 temperature means in meteo_temperature_means), sgt1925 f309-f334 (parts a)-d), complete; f332-f334 five-year agricultural means in meteo_means). NOT YET TRANSCRIBED: every Météorologie page of sgt1924 (f1247-f1268), sgt1923 (f745-f764) and sgt1922 (f255-f273).

## Columns

- `census`: Source edition (`sgt1936` = *Statistique générale de la Tunisie*, 1936 edition).
- `table_id`: `temperature_means` = *d) Températures moyennes et extrêmes mensuelles, saisonnales et annuelles de la période 1901-1925* (sgt1926).
- `gallica_ark`: Gallica ark of the volume (views are only unique within a volume).
- `source_page`: Printed page number (one page per view, five stations per page).
- `gallica_view`: Gallica view of `source_page`.
- `year`: NA (means of a period: see `period`).
- `station`: Station heading as printed (capitals on the page; typed in title case with accents restored).
- `period`: `1901-1925`.
- `level`: `month`, `season` or `year`.
- `month`: Month (English), season (`winter` = December-February, `spring` = March-May, `summer` = June-August, `autumn` = September-November) or `year`.
- `month_fr`: Column heading (Année, Hiver D.J.F., Print. M.A.M., Eté J.J.A., Autom. S.O.N. typed in full).
- `measure`: `temp_mean_min` (mean of the daily minima), `temp_mean_max` (mean of the daily maxima), `temp_mean` (mean temperature), `temp_extreme_min` / `temp_extreme_max` (lowest / highest temperature observed over the period).
- `measure_fr`: Line label as printed.
- `unit`: `degC` (means to two decimals, extremes in whole degrees).
- `value`: Value as printed (negative extremes printed "— 4" stored -4).
- `obs`: Empty (every cell printed).
- `flag`: Empty, `derived_from_totals` (broken type typed from the other cells: Thala Maxima Hiver = mean of its months, Kairouan Maxima Autom. = 2 x moyenne - minima), `total_mismatch` (identified misprint, see Validation).

## Validation

- for the three mean lines, each season and the Année = the mean of its three / twelve months within 0.015 degC (two-decimal rounding); for the extreme lines, the season / Année = the lowest (minima) or highest (maxima) of its months; in every column extreme minima <= mean minima <= moyenne <= mean maxima <= extreme maxima; moyenne = (minima + maxima) / 2 within 0.015: 2198 checks; passed 2176; failed 22.

Failed checks (printed values kept; each re-read on a native-resolution crop):

  - sgt1926 p.278 (f842) Aïn-Draham mean: mean of months vs aut: cells give 16.773, printed 16.17 (difference -0.603)
  - sgt1926 p.278 (f842) Aïn-Draham aut: moyenne vs (minima + maxima) / 2: cells give 16.77, printed 16.17 (difference -0.60)
  - sgt1926 p.278 (f842) Bizerte max: mean of months vs spr: cells give 19.927, printed 19.89 (difference -0.037)
  - sgt1926 p.278 (f842) Bizerte max: mean of months vs yr: cells give 22.157, printed 22.14 (difference -0.017)
  - sgt1926 p.278 (f842) Bizerte m04: moyenne vs (minima + maxima) / 2: cells give 15.56, printed 15.51 (difference -0.05)
  - sgt1926 p.279 (f843) Le Kef min: mean of months vs win: cells give 3.293, printed 3.32 (difference 0.027)
  - sgt1926 p.279 (f843) Le Kef emin: min of months vs spr: cells give -5, printed -1 (difference 4)
  - sgt1926 p.279 (f843) Le Kef m12: moyenne vs (minima + maxima) / 2: cells give 8.23, printed 8.27 (difference 0.04)
  - sgt1926 p.279 (f843) Thala max: mean of months vs spr: cells give 21.530, printed 19.86 (difference -1.670)
  - sgt1926 p.279 (f843) Thala max: mean of months vs yr: cells give 21.934, printed 21.51 (difference -0.424)
  - sgt1926 p.279 (f843) Thala m05: moyenne vs (minima + maxima) / 2: cells give 19.88, printed 17.38 (difference -2.50)
  - sgt1926 p.279 (f843) Mactar min: mean of months vs win: cells give 3.600, printed 1.93 (difference -1.670)
  - sgt1926 p.279 (f843) Mactar min: mean of months vs yr: cells give 9.392, printed 8.97 (difference -0.422)
  - sgt1926 p.279 (f843) Mactar m12: min 7.79 > mean 6.40
  - sgt1926 p.279 (f843) Mactar m12: moyenne vs (minima + maxima) / 2: cells give 8.90, printed 6.40 (difference -2.50)
  - sgt1926 p.280 (f844) Ben-Gardane mean: mean of months vs aut: cells give 22.167, printed 21.50 (difference -0.667)
  - sgt1926 p.280 (f844) Ben-Gardane mean: mean of months vs yr: cells give 19.420, printed 19.25 (difference -0.170)
  - sgt1926 p.280 (f844) Ben-Gardane m09: moyenne vs (minima + maxima) / 2: cells give 25.84, printed 27.84 (difference 2.00)
  - sgt1926 p.281 (f845) Médenine min: mean of months vs aut: cells give 15.543, printed 15.74 (difference 0.197)
  - sgt1926 p.281 (f845) Médenine max: mean of months vs aut: cells give 28.280, printed 28.34 (difference 0.060)
  - sgt1926 p.281 (f845) Médenine m10: moyenne vs (minima + maxima) / 2: cells give 22.15, printed 22.25 (difference 0.10)
  - sgt1926 p.281 (f845) Médenine aut: moyenne vs (minima + maxima) / 2: cells give 22.04, printed 21.94 (difference -0.10)

Every failure re-read on zoomed native-resolution crops; printed values kept. Identified misprints (flagged `total_mismatch`): p. 278 Aïn-Draham Moyennes Autom. printed 16.17 (months and (minima + maxima) / 2 both give 16.77); p. 279 Thala Maxima Mai printed 29.72 (24.72 restores the Print. 19.86, the Année 21.51 and the midpoint 17.38); Mactar Minima Décembre printed 7.79 (2.79 restores the Hiver 1.93, the Année 8.97 and the midpoint 6.40); p. 280 Ben-Gardane Moyennes Septembre printed 27.84 (25.84 restores the Autom. 21.50, the Année 19.25 and the midpoint). Small printed inconsistencies, cell not identifiable (every digit clear): p. 278 Bizerte Maxima Print. (19.89 vs 19.93) and Année (22.14 vs 22.16), Bizerte Avril moyenne 15.51 vs midpoint 15.56; p. 279 Le Kef Minima Hiver (3.32 vs 3.29), Le Kef Décembre moyenne 8.27 vs midpoint 8.23; p. 281 Médenine Minima Autom. 15.74 (months give 15.54), Maxima Autom. 28.34 (28.28), Octobre moyenne 22.25 vs midpoint 22.15, Autom. moyenne 21.94 vs midpoint 22.04. p. 279 Le Kef Extrêmes Minima Print. printed -1 although Mars is printed -5 (both clear): printed inconsistency.

- Flags: derived_from_totals: 2, total_mismatch: 4.
- Observation signs: none.

## Image versus OCR

- Every cell typed from native-resolution crops of the page images; the Gallica OCR was not used.
