# Pluies moyennes mensuelles, par saison et annuelles

*Mean monthly, seasonal and annual rainfall by station and period.*

Source: *Statistique générale de la Tunisie*, *Météorologie*, editions sgt1923, sgt1924, sgt1925, sgt1927, sgt1930. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views: sgt1923 p. 260, f762; sgt1923 p. 261, f763; sgt1923 p. 262, f764; sgt1924 p. 276, f1266; sgt1924 p. 277, f1267; sgt1924 p. 278, f1268; sgt1925 p. 308, f332; sgt1925 p. 309, f333; sgt1925 p. 310, f334; sgt1927 p. 278, f306; sgt1930 p. 288, f846; sgt1930 p. 289, f847; sgt1930 p. 290, f848; sgt1930 p. 291, f849.

Transcriptions: `../transcribed/meteo_<edition>.txt`; rebuild with `python3 -I data-raw/yearbook_other_chapters/extract_meteo.py build`.

Rows: 4766 (one per station, period and printed column: twelve months September-August, four seasons, the year; for sgt1925 part d, `table_id` `agricultural_rainfall_means`, four seasons and the year only, for five five-year periods and the Moyenne générale). These retrospective means exist only as means (the yearly values behind them are not printed in the same edition), so every printed cell is stored, the seasons and the year included; `year` is NA.

Partial coverage: Transcribed: sgt1936 f123-f144 (complete), sgt1935 f166-f183 (complete), sgt1930 f818-f849 (parts a)-d), complete), sgt1929 f284-f312 (complete), sgt1928 f806-f835 (complete; f832-f835 humidity means in meteo_humidity_means), sgt1927 f282-f307, sgt1926 f819-f845 (f842-f845 temperature means in meteo_temperature_means), sgt1925 f309-f334 (parts a)-d), complete; f332-f334 five-year agricultural means in meteo_means). NOT YET TRANSCRIBED: every Météorologie page of sgt1924 (f1247-f1268), sgt1923 (f745-f764) and sgt1922 f255-f271 (sgt1922 f272|f273, part d temperature means 1911-1920, transcribed in meteo_temperature_means).

## Columns

- `census`: Source edition (`sgt1936` = *Statistique générale de la Tunisie*, 1936 edition).
- `table_id`: `rainfall_means` = *d) Pluies moyennes mensuelles, par saison et annuelles pour les périodes : 1926-1930 et 1901-1930*; `agricultural_rainfall_means` = *d) Pluviométrie agricole des années 1900-1901 à 1924-1925. Tableaux comparatifs des moyennes saisonnales et annuelles calculées pour les cinq périodes quinquennales* (sgt1925).
- `gallica_ark`: Gallica ark of the volume (views are only unique within a volume).
- `source_page`: Printed page number (one page per table).
- `gallica_view`: Gallica view of `source_page`.
- `year`: NA (means of a period: see `period`).
- `station`: Station heading as printed.
- `period`: Period of the mean as printed (`1926-1930`, `1901-1930`; five-year agricultural periods `1900-1901 à 1904-1905` ... `1920-1921 à 1924-1925` with years in full, and `Moyenne générale` = the mean of the five).
- `level`: `month`, `season` or `year`.
- `month`: Month (English), season (`autumn` = September-November, `winter`, `spring`, `summer`) or `year` (agricultural year September-August).
- `month_fr`: Column heading as printed.
- `measure`: `rainfall_mean` (mean rainfall over the period).
- `measure_fr`: Table heading as printed.
- `unit`: `mm` (whole millimetres).
- `value`: Mean as printed; 0 for "gttes"; NA when a dash is printed.
- `obs`: `traces` ("gttes", gouttes: value 0); `no_observation` ("—", value NA).
- `flag`: Empty, `not_applicable` (dash printed), `derived_from_totals` (sgt1930 p. 290 Sfax 1926-1930 Hiver, broken type, typed as the sum of its three months), `total_mismatch` (sgt1925 part d: identified misprints, see Validation).

## Validation

- each season = sum of its three months within 1 mm and the Année = sum of the four seasons within 2 mm (the means are printed rounded to whole millimetres), where every cell is printed; for the five-year agricultural means (sgt1925 part d) also the Moyenne générale = the mean of the five periods within 1 mm, column by column: 1526 checks; passed 1438; failed 88.

Failed checks (printed values kept; each re-read on a native-resolution crop):

  - sgt1923 p.260 (f762) Tabarka Moyenne générale: seasons vs Année: cells give 946, printed 966 (difference 20)
  - sgt1923 p.260 (f762) Tabarka Moyenne générale sum: mean of the 4 periods: cells give 37.2, printed 15 (difference -22.2)
  - sgt1923 p.260 (f762) Tabarka Moyenne générale yr: mean of the 4 periods: cells give 967.8, printed 966 (difference -1.8)
  - sgt1923 p.260 (f762) El-Feïdja Moyenne générale sum: mean of the 4 periods: cells give 47.0, printed 19 (difference -28.0)
  - sgt1923 p.260 (f762) El-Feïdja Moyenne générale yr: mean of the 4 periods: cells give 1236.8, printed 1209 (difference -27.8)
  - sgt1923 p.260 (f762) Bizerte Moyenne générale aut: mean of the 4 periods: cells give 171.8, printed 174 (difference 2.2)
  - sgt1923 p.260 (f762) Bizerte Moyenne générale yr: mean of the 4 periods: cells give 544.2, printed 547 (difference 2.8)
  - sgt1923 p.260 (f762) Saint-Victor 1900-1901 à 1904-1905: seasons vs Année: cells give 421, printed 590 (difference 169)
  - sgt1923 p.260 (f762) Saint-Victor 1905-1906 à 1909-1910: seasons vs Année: cells give 529, printed 754 (difference 225)
  - sgt1923 p.260 (f762) Saint-Victor 1910-1911 à 1914-1915: seasons vs Année: cells give 527, printed 756 (difference 229)
  - sgt1923 p.260 (f762) Saint-Victor Moyenne générale yr: mean of the 4 periods: cells give 615.0, printed 460 (difference -155.0)
  - sgt1923 p.260 (f762) Mateur 1900-1901 à 1904-1905: seasons vs Année: cells give 535, printed 834 (difference 299)
  - sgt1923 p.260 (f762) Mateur Moyenne générale yr: mean of the 4 periods: cells give 647.2, printed 571 (difference -76.2)
  - sgt1923 p.260 (f762) Tunis Moyenne générale win: mean of the 4 periods: cells give 158.2, printed 160 (difference 1.8)
  - sgt1923 p.260 (f762) Tunis Moyenne générale yr: mean of the 4 periods: cells give 400.5, printed 403 (difference 2.5)
  - sgt1923 p.261 (f763) Le Kef Moyenne générale win: mean of the 4 periods: cells give 175.0, printed 150 (difference -25.0)
  - sgt1923 p.261 (f763) Le Kef Moyenne générale sum: mean of the 4 periods: cells give 55.8, printed 57 (difference 1.2)
  - sgt1923 p.261 (f763) Le Kef Moyenne générale yr: mean of the 4 periods: cells give 484.5, printed 461 (difference -23.5)
  - sgt1923 p.261 (f763) Thala 1905-1906 à 1909-1910: seasons vs Année: cells give 329, printed 429 (difference 100)
  - sgt1923 p.261 (f763) Thala Moyenne générale win: mean of the 4 periods: cells give 129.0, printed 124 (difference -5.0)
  - sgt1923 p.261 (f763) Thala Moyenne générale yr: mean of the 4 periods: cells give 466.0, printed 436 (difference -30.0)
  - sgt1923 p.262 (f764) Kairouan Moyenne générale yr: mean of the 4 periods: cells give 291.2, printed 290 (difference -1.2)
  - sgt1923 p.262 (f764) Sousse Moyenne générale sum: mean of the 4 periods: cells give 13.5, printed 11 (difference -2.5)
  - sgt1923 p.262 (f764) Sousse Moyenne générale yr: mean of the 4 periods: cells give 350.2, printed 347 (difference -3.2)
  - sgt1923 p.262 (f764) El-Djem Moyenne générale aut: mean of the 4 periods: cells give 94.5, printed 98 (difference 3.5)
  - sgt1923 p.262 (f764) El-Djem Moyenne générale win: mean of the 4 periods: cells give 94.5, printed 93 (difference -1.5)
  - sgt1923 p.262 (f764) El-Djem Moyenne générale yr: mean of the 4 periods: cells give 258.8, printed 261 (difference 2.2)
  - sgt1923 p.262 (f764) Sfax Moyenne générale win: mean of the 4 periods: cells give 65.8, printed 86 (difference 20.2)
  - sgt1923 p.262 (f764) Sfax Moyenne générale yr: mean of the 4 periods: cells give 205.2, printed 225 (difference 19.8)
  - sgt1923 p.262 (f764) Djerba 1915-1916 à 1919-1920: seasons vs Année: cells give 253, printed 153 (difference -100)
  - sgt1923 p.262 (f764) Djerba Moyenne générale yr: mean of the 4 periods: cells give 217.5, printed 243 (difference 25.5)
  - sgt1923 p.262 (f764) Ben-Gardane Moyenne générale: seasons vs Année: cells give 183, printed 831 (difference 648)
  - sgt1923 p.262 (f764) Ben-Gardane Moyenne générale yr: mean of the 4 periods: cells give 182.8, printed 831 (difference 648.2)
  - sgt1924 p.276 (f1266) Zaouem 1911-1920: seasons vs Année: cells give 428, printed 528 (difference 100)
  - sgt1924 p.278 (f1268) La Fauconnerie 1911-1920: months vs aut: cells give 79, printed 89 (difference 10)
  - sgt1925 p.308 (f332) Tabarka 1920-1921 à 1924-1925: seasons vs Année: cells give 906, printed 966 (difference 60)
  - sgt1925 p.308 (f332) Tabarka Moyenne générale: seasons vs Année: cells give 956, printed 967 (difference 11)
  - sgt1925 p.308 (f332) Aïn-Draham 1920-1921 à 1924-1925: seasons vs Année: cells give 1399, printed 1474 (difference 75)
  - sgt1925 p.308 (f332) Aïn-Draham Moyenne générale: seasons vs Année: cells give 1449, printed 1484 (difference 35)
  - sgt1925 p.308 (f332) Aïn-Draham Moyenne générale win: mean of the 5 periods: cells give 651.2, printed 631 (difference -20.2)
  - sgt1925 p.308 (f332) Bizerte 1920-1921 à 1924-1925: seasons vs Année: cells give 477, printed 428 (difference -49)
  - sgt1925 p.308 (f332) Bizerte Moyenne générale: seasons vs Année: cells give 530, printed 521 (difference -9)
  - sgt1925 p.308 (f332) Saint-Victor 1900-1901 à 1904-1905: seasons vs Année: cells give 421, printed 59 (difference -362)
  - sgt1925 p.308 (f332) Saint-Victor 1905-1906 à 1909-1910: seasons vs Année: cells give 529, printed 754 (difference 225)
  - sgt1925 p.308 (f332) Saint-Victor 1910-1911 à 1914-1915: seasons vs Année: cells give 527, printed 756 (difference 229)
  - sgt1925 p.308 (f332) Saint-Victor 1920-1921 à 1924-1925: seasons vs Année: cells give 441, printed 444 (difference 3)
  - sgt1925 p.308 (f332) Saint-Victor Moyenne générale: seasons vs Année: cells give 456, printed 581 (difference 125)
  - sgt1925 p.308 (f332) Saint-Victor Moyenne générale yr: mean of the 5 periods: cells give 474.6, printed 581 (difference 106.4)
  - sgt1925 p.308 (f332) Chouigui 1910-1911 à 1914-1915: seasons vs Année: cells give 470, printed 433 (difference -37)
  - sgt1925 p.308 (f332) Chouigui 1915-1916 à 1919-1920: seasons vs Année: cells give 436, printed 391 (difference -45)
  - sgt1925 p.308 (f332) Chouigui 1920-1921 à 1924-1925: seasons vs Année: cells give 409, printed 485 (difference 76)
  - sgt1925 p.308 (f332) Tunis Moyenne générale: seasons vs Année: cells give 404, printed 383 (difference -21)
  - sgt1925 p.308 (f332) Tunis Moyenne générale yr: mean of the 5 periods: cells give 403.2, printed 383 (difference -20.2)
  - sgt1925 p.309 (f333) Aïn-el-Asker 1900-1901 à 1904-1905: seasons vs Année: cells give 469, printed 430 (difference -39)
  - sgt1925 p.309 (f333) Aïn-el-Asker 1920-1921 à 1924-1925: seasons vs Année: cells give 411, printed 462 (difference 51)
  - sgt1925 p.309 (f333) Aïn-el-Asker Moyenne générale: seasons vs Année: cells give 449, printed 453 (difference 4)
  - sgt1925 p.309 (f333) Kélibia Moyenne générale: seasons vs Année: cells give 528, printed 521 (difference -7)
  - sgt1925 p.309 (f333) Kélibia Moyenne générale yr: mean of the 5 periods: cells give 528.6, printed 521 (difference -7.6)
  - sgt1925 p.309 (f333) Zaoueur 1920-1921 à 1924-1925: seasons vs Année: cells give 437, printed 385 (difference -52)
  - sgt1925 p.309 (f333) Zaoueur Moyenne générale: seasons vs Année: cells give 466, printed 456 (difference -10)
  - sgt1925 p.309 (f333) Le Thibar 1920-1921 à 1924-1925: seasons vs Année: cells give 740, printed 681 (difference -59)
  - sgt1925 p.309 (f333) Le Thibar Moyenne générale: seasons vs Année: cells give 653, printed 640 (difference -13)
  - sgt1925 p.309 (f333) Le Thibar Moyenne générale win: mean of the 5 periods: cells give 264.4, printed 266 (difference 1.6)
  - sgt1925 p.309 (f333) Le Kef 1920-1921 à 1924-1925: seasons vs Année: cells give 518, printed 521 (difference 3)
  - sgt1925 p.309 (f333) Thala 1905-1906 à 1909-1910: seasons vs Année: cells give 329, printed 429 (difference 100)
  - sgt1925 p.309 (f333) Thala Moyenne générale: seasons vs Année: cells give 444, printed 464 (difference 20)
  - sgt1925 p.309 (f333) Mactar 1920-1921 à 1924-1925: seasons vs Année: cells give 456, printed 463 (difference 7)
  - sgt1925 p.310 (f334) Kairouan 1920-1921 à 1924-1925: seasons vs Année: cells give 277, printed 286 (difference 9)
  - sgt1925 p.310 (f334) Sousse 1920-1921 à 1924-1925: seasons vs Année: cells give 332, printed 311 (difference -21)
  - sgt1925 p.310 (f334) Sousse Moyenne générale: seasons vs Année: cells give 347, printed 344 (difference -3)
  - sgt1925 p.310 (f334) Sousse Moyenne générale yr: mean of the 5 periods: cells give 342.4, printed 344 (difference 1.6)
  - sgt1925 p.310 (f334) El-Djem 1920-1921 à 1924-1925: seasons vs Année: cells give 225, printed 148 (difference -77)
  - sgt1925 p.310 (f334) El-Djem Moyenne générale: seasons vs Année: cells give 259, printed 237 (difference -22)
  - sgt1925 p.310 (f334) El-Djem Moyenne générale win: mean of the 5 periods: cells give 88.6, printed 91 (difference 2.4)
  - sgt1925 p.310 (f334) El-Djem Moyenne générale spr: mean of the 5 periods: cells give 55.8, printed 60 (difference 4.2)
  - sgt1925 p.310 (f334) Gabès 1920-1921 à 1924-1925: seasons vs Année: cells give 141, printed 107 (difference -34)
  - sgt1925 p.310 (f334) Gabès Moyenne générale: seasons vs Année: cells give 180, printed 174 (difference -6)
  - sgt1925 p.310 (f334) Djerba 1915-1916 à 1919-1920: seasons vs Année: cells give 253, printed 153 (difference -100)
  - sgt1925 p.310 (f334) Djerba 1920-1921 à 1924-1925: seasons vs Année: cells give 204, printed 145 (difference -59)
  - sgt1925 p.310 (f334) Djerba Moyenne générale: seasons vs Année: cells give 235, printed 203 (difference -32)
  - sgt1925 p.310 (f334) Ben-Gardane 1920-1921 à 1924-1925: seasons vs Année: cells give 211, printed 219 (difference 8)
  - sgt1925 p.310 (f334) Ben-Gardane Moyenne générale: seasons vs Année: cells give 187, printed 190 (difference 3)
  - sgt1925 p.310 (f334) Gafsa Moyenne générale: seasons vs Année: cells give 145, printed 153 (difference 8)
  - sgt1925 p.310 (f334) Gafsa Moyenne générale spr: mean of the 5 periods: cells give 48.6, printed 39 (difference -9.6)
  - sgt1925 p.310 (f334) Tataouine 1920-1921 à 1924-1925: seasons vs Année: cells give 132, printed 122 (difference -10)
  - sgt1927 p.278 (f306) Thala 1901-1925: months vs aut: cells give 116, printed 119 (difference 3)
  - sgt1930 p.288 (f846) Mabtouha (St-Victor) 1926-1930: months vs win: cells give 239, printed 199 (difference -40)
  - sgt1930 p.290 (f848) Sousse 1926-1930: months vs aut: cells give 104, printed 106 (difference 2)

Both failures re-read on zoomed native-resolution crops; printed values kept. sgt1930 p. 288 Mabtouha (St-Victor) 1926-1930: Décembre 84, Janvier 113, Février 42 give 239, Hiver printed 199, and the printed Année 423 = 110 + 199 + 111 + 3 agrees with the Hiver: one of the three month cells is misprinted (likely Janvier 113 for 73), not identifiable with certainty. p. 290 Sousse 1926-1930: Septembre 64, Octobre 15, Novembre 25 give 104, Automne printed 106 (the Année 257 agrees with 106): a printed inconsistency beyond rounding. sgt1925 p. 308-310 (f332-f334, part d, five-year agricultural means 1900-1901 à 1924-1925): every failing line was re-read on zoomed native-resolution crops by the transcribing agent (digits clear; printed values kept; list in the header of `meteo_sgt1925_cd.txt`). The printed Année column is evidently computed from the yearly totals and the Moyenne générale Année is the mean of the printed period Années (e.g. Thala 1905-10 Année 429 with seasons adding to 329, Djerba 1915-20 153 vs 253, yet both Moyenne générale Années equal the mean of the printed Années), so a disagreement between seasons and Année does not by itself identify the misprinted cell; these are left unflagged. Flagged `total_mismatch` only where one cell contradicts both its line and the mean of the five periods: Saint-Victor (Mabtouha) Année column 59, 754, 756, 444 and Moyenne générale 581 (seasons 421, 529, 527, 441, 456; only 1915-20 agrees: misprinted column); Aïn-Draham Moyenne générale Hiver 631 (periods give 651.2, which also restores the Année 1484 within the 1915-25 pattern); Gafsa Moyenne générale Printemps 39 (periods give 48.6, restoring the Année 153); Tunis Moyenne générale Année 383 (seasons 404, mean of the period Années 403.2); Kélibia Moyenne générale Année 521 (528, 528.6). Small differences of the Moyenne générale against the mean of the periods (Le Thibar Hiver 1.6, Sousse Année 1.6, El-Djem Hiver 2.4 and Printemps 4.2) are printed inconsistencies, cell not identifiable. sgt1927 (1901-1925 means): Thala October mean 32, but the printed running total from September is 71 (36 + 32 = 68); the months add to 445 against an Année of 448 and Automne fails.

- Flags: derived_from_totals: 2, not_applicable: 5, total_mismatch: 9.
- Observation signs: no_observation: 5, traces: 16.

## Image versus OCR

- Every cell typed from native-resolution crops of the page images; the Gallica OCR was not used.
