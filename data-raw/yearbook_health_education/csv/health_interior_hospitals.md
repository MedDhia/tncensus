# Hôpitaux, annexes et infirmeries-dispensaires de l'intérieur : malades et décès

*Hospitals and dispensaries of the interior: beds, patients, patient-days, deaths, consultations.*

Source: *Statistique générale de la Tunisie*, chapter III (health), editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views used: sgt1914 (`bc6p06z32vj`): p. 45, f49; sgt1915 (`bc6p06xjjwk`): p. 48, f35; sgt1916 (`bc6p06xk9vb`): p. 48, f36; sgt1917 (`bc6p06xm9zn`): p. 52, f37; sgt1918 (`bc6p06xkhhr`): p. 54, f38; sgt1919 (`bc6p06x1hp2`): p. 54, f38; sgt1920 (`bc6p06xn9c2`): p. 54, f39; sgt1921 (`bc6p06x1hnq`): p. 54, f38; sgt1922 (`bpt6k9105649x`): p. 54, f78; sgt1923 (`bpt6k9105649x`): p. 60, f562; sgt1924 (`bpt6k9105649x`): p. 63, f1053; sgt1925 (`bpt6k9105650k`): p. 63, f87; sgt1926 (`bpt6k9105650k`): p. 72, f636; sgt1927 (`bpt6k91056510`): p. 70, f98; sgt1928 (`bpt6k91056510`): p. 70, f622; sgt1929 (`bpt6k9105652d`): p. 72, f100; sgt1930 (`bpt6k9105652d`): p. 76, f634; sgt1931 (`bc6p06z32h3`): p. 82, f86; sgt1932 (`bc6p06xpg03`): p. 82, f54; sgt1933 (`bc6p06xpt1j`): p. 51, f38; sgt1934 (`bc6p06xk6pp`): p. 47, f36; sgt1935 (`bpt6k9105653t`): p. 48, f68; sgt1936 (`bpt6k91056547`): p. 37, f48; sgt1937 (`bc6p06xjj40`): p. 37, f21; sgt1938 (`bc6p06xkf8q`): p. 36, f21; sgt1939 (`bpt6k9105739w`): p. 38, f44.

Transcriptions: `../transcribed/health_pop_<edition>.txt`, section `@interior`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_population.py build`. Per-check output: `health_validation.json`.

Rows: 9252. Years: 1914–1939.

Printed once per edition, for the edition's own year; all editions are kept (SPEC_ADDENDUM rule 5).

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to
- `hospital`: hospital or infirmary-dispensary, as printed
- `measure`: what is counted (see below)
- `population`: `european`, `indigenous`, or `all` (column not split)
- `sex_age`: `male` (Hommes), `female` (Femmes), `child` (Enfants), `total` (only where the parts are not printed)
- `column_fr`: column heading (French)
- `value`: count (integer), except where the notes say otherwise; printed » = 0
- `flag`: empty, or `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected` (see below)

Printed totals (row totals, TOTAUX lines, nationality brackets) and the printed "différence en plus / en moins" columns are not stored; they were used for validation.

"Renseignements généraux" of the hospitals and infirmaries-dispensaries of the interior (and from sgt1936 the regional hospital of Sfax; sgt1939 also lists the Hôpital civil français, Sadiki, Ernest-Conseil and Manouba hospitals of Tunis and the Sfax regional hospital, kept as printed). Columns stored: Nombre de lits (`beds`), Malades hospitalisés européens / indigènes by men, women, children (`patients`), Nombre de journées d'hospitalisation (`patient_days`), Décès européens / indigènes by men, women, children (`deaths`), Nombre de consultations (`consultations`; not printed in sgt1927–sgt1930), and the Prix de la journée (`cost_per_patient_day`, francs as printed, with `table_id` = `interior_cost`, `population` = `all`). The Total columns and TOTAL row are not stored. Hospital names as printed (Kef (Le) / Le Kef, Mactar / Maktar, Médenine et annexes, Menzel-Temime …).

Prix de la journée (`cost_per_patient_day`): the price of a patient-day printed in its own column of the same table, in every edition (sgt1922–sgt1939; sgt1939 heads it "Prix de revient de la journée d'hospitalisation" and also gives it for the Tunis hospitals, Sadiki and Ernest-Conseil with three decimals). It is stored here rather than in `health_hospital_day_cost`, which holds the Tunis hospitals' own "Prix moyen de la journée" tables (expenditure and staff-days by year): this column is one cell per hospital and edition, printed beside the patient-days of this table. Printed in small type, often in whole francs ("15 »" = 15). Cells printed » (no price given) and the blank cells of sgt1936 (prices are printed only for 12 of 28 rows) are not stored. Read on the native-resolution images (column crops magnified ×3–6; the small-type 1 and 4 were told apart on magnified crops and by the comparison below). Check: the printed TOTAL price (sgt1922 6,43, sgt1923 8,74, sgt1924 9,42; sgt1925–sgt1930 print » and sgt1935–sgt1939 nothing) is the plain mean of the hospitals' prices in sgt1924 (9,42); sgt1923 gives 8,79 (16 prices summing to 140,66; 8,74 would need 139,84) and sgt1922 8,49 (14 prices; nor does the days-weighted mean, 7,16, or the expenditure / days of `health_hospital_finance`, 10,37, give 6,43); every price was re-read and is as printed, so the two TOTAL cells are kept as printed misprints or computed on another basis (TOTAL is not stored). Comparison with `health_hospital_finance` (sgt1922–sgt1930): of 133 prices, 42 equal expenditure / patient-days of this table to within 0,06 franc (e.g. sgt1926 Sousse 13,85 vs 228.047 / 16.517 = 13,81; sgt1927 Kairouan 20,60 = 20,60); the others are far from it, many being round tariffs (4, 6, 15 francs, Médenine 4 against 100+ francs spent per day), so the column is a tariff or partial cost in many rows, not a derived ratio. Rows that repeat the previous edition (sgt1929 Bizerte = sgt1928, 25,95; sgt1930 Medjez-el-Bab = sgt1929, 19,20) repeat their price too. sgt1935 Djerba is printed 0,27 (kept as printed). sgt1930 Enfidaville is printed 6 in the price column with no decimal part.

Printed » = 0; cells printed 0 (sgt1936) are 0. sgt1935 prints no TOTAL row; its Médenine patient days are printed 2.294,5. sgt1936: the Médenine indigenous-deaths total is blank (the 80 printed between Médenine and Sfax belongs to Sfax). In sgt1939 the Tunis hospital rows repeat figures of the hospital tables (e.g. Sadiki 1.532 / 1.953 / 606 = its 1939 admissions). Footnote (sgt1939): the 520 beds of the Hôpital civil français, printed "(a) 520", exclude (a) the 280 beds for soldiers.

The 92 failed checks are listed below (two are the price TOTAL checks explained above). Every page was re-read on the image; the inconsistencies are in the print. They are concentrated in sgt1923 (TOTAL row whose men + women + children do not match its own totals), sgt1928, sgt1929 and above all sgt1936, whose table is visibly garbled (e.g. Sousse Europeans printed » » » 349, Monastir 69 / 199 / 81 / 8, Tabarka indigenous men 308 with a total of 0, consultations summing to 495.367 against 627.741). Cells are stored as printed and not flagged, because the faulty cell cannot be identified.

## Validation

- Checks against printed totals: 2820; passed: 2646; failed: 174.

Failed checks (printed values kept; every one was re-read on the page image and the printed figures are as transcribed; see the commentary above for the cells involved):

  - sgt1915 interior Medjez-el-Bab din: m+f+c vs total: cells give 1, printed 3
  - sgt1916 interior Béja ind: m+f+c vs total: cells give 200, printed 209
  - sgt1916 interior Kairouan din: m+f+c vs total: cells give 23, printed 24
  - sgt1917 interior TOTAUX din: m+f+c vs total: cells give 314, printed 214
  - sgt1917 interior column beds: rows vs TOTAL: cells give 344, printed 338
  - sgt1917 interior column ind_c: rows vs TOTAL: cells give 192, printed 212
  - sgt1917 interior column ind_t: rows vs TOTAL: cells give 2509, printed 2529
  - sgt1917 interior column cost_per_day: rows vs TOTAL: cells give 37.741, printed 0
  - sgt1917 interior column din_m: rows vs TOTAL: cells give 149, printed 249
  - sgt1917 interior column consultations: rows vs TOTAL: cells give 116557, printed 125458
  - sgt1918 interior Médenine et annexes din: m+f+c vs total: cells give 153, printed 143
  - sgt1918 interior column cost_per_day: rows vs TOTAL: cells give 31.94, printed 0
  - sgt1918 interior column din_t: rows vs TOTAL: cells give 287, printed 297
  - sgt1919 interior Djerba ind: m+f+c vs total: cells give 71, printed 81
  - sgt1919 interior Mactar ind: m+f+c vs total: cells give 64, printed 63
  - sgt1919 interior Médenine et annexes ind: m+f+c vs total: cells give 91, printed 89
  - sgt1919 interior TOTAL eur: m+f+c vs total: cells give 327, printed 329
  - sgt1919 interior TOTAL ind: m+f+c vs total: cells give 2254, printed 2253
  - sgt1919 interior column beds: rows vs TOTAL: cells give 366, printed 346
  - sgt1919 interior column eur_t: rows vs TOTAL: cells give 327, printed 329
  - sgt1919 interior column ind_f: rows vs TOTAL: cells give 541, printed 549
  - sgt1919 interior column patient_days: rows vs TOTAL: cells give 36269, printed 36219
  - sgt1919 interior column consultations: rows vs TOTAL: cells give 78926, printed 75921
  - sgt1920 interior TOTAL ind: m+f+c vs total: cells give 2891, printed 2888
  - sgt1920 interior column ind_f: rows vs TOTAL: cells give 711, printed 721
  - sgt1920 interior column ind_t: rows vs TOTAL: cells give 2881, printed 2888
  - sgt1920 interior column consultations: rows vs TOTAL: cells give 88562, printed 88561
  - sgt1922 interior column beds: rows vs TOTAL: cells give 435, printed 438
  - sgt1922 interior column patient_days: rows vs TOTAL: cells give 68184, printed 65884
  - sgt1922 interior cost per day: mean of hospital prices vs TOTAL: cells give 8.49, printed 6.43
  - sgt1923 interior Béja eur: m+f+c vs total: cells give 68, printed 62
  - sgt1923 interior Tozeur eur: m+f+c vs total: cells give 6, printed 4
  - sgt1923 interior TOTAL eur: m+f+c vs total: cells give 532, printed 472
  - sgt1923 interior TOTAL ind: m+f+c vs total: cells give 3751, printed 3444
  - sgt1923 interior TOTAL din: m+f+c vs total: cells give 207, printed 195
  - sgt1923 interior column beds: rows vs TOTAL: cells give 494, printed 457
  - sgt1923 interior column eur_f: rows vs TOTAL: cells give 215, printed 275
  - sgt1923 interior column eur_c: rows vs TOTAL: cells give 76, printed 73
  - sgt1923 interior column eur_t: rows vs TOTAL: cells give 467, printed 472
  - sgt1923 interior column ind_m: rows vs TOTAL: cells give 2291, printed 2331
  - sgt1923 interior column ind_f: rows vs TOTAL: cells give 792, printed 1009
  - sgt1923 interior column ind_t: rows vs TOTAL: cells give 3494, printed 3444
  - sgt1923 interior column patient_days: rows vs TOTAL: cells give 78465, printed 77455
  - sgt1923 interior column din_m: rows vs TOTAL: cells give 171, printed 168
  - sgt1923 interior column din_t: rows vs TOTAL: cells give 210, printed 195
  - sgt1923 interior column consultations: rows vs TOTAL: cells give 157634, printed 157594
  - sgt1923 interior cost per day: mean of hospital prices vs TOTAL: cells give 8.79, printed 8.74
  - sgt1924 interior column patient_days: rows vs TOTAL: cells give 90099, printed 90100
  - sgt1924 interior column consultations: rows vs TOTAL: cells give 144642, printed 143742
  - sgt1926 interior column patient_days: rows vs TOTAL: cells give 105279, printed 105289
  - sgt1926 interior column consultations: rows vs TOTAL: cells give 171296, printed 172295
  - sgt1927 interior Kairouan ind: m+f+c vs total: cells give 426, printed 425
  - sgt1927 interior column ind_t: rows vs TOTAL: cells give 5440, printed 5441
  - sgt1928 interior Béja deu: m+f+c vs total: cells give 5, printed 6
  - sgt1928 interior Monastir din: m+f+c vs total: cells give 11, printed 8
  - sgt1928 interior Gabès eur: m+f+c vs total: cells give 5, printed 10
  - sgt1928 interior TOTAL eur: m+f+c vs total: cells give 941, printed 977
  - sgt1928 interior TOTAL ind: m+f+c vs total: cells give 4994, printed 4584
  - sgt1928 interior column beds: rows vs TOTAL: cells give 673, printed 732
  - sgt1928 interior column eur_f: rows vs TOTAL: cells give 479, printed 448
  - sgt1928 interior column ind_m: rows vs TOTAL: cells give 3141, printed 3151
  - sgt1928 interior column ind_t: rows vs TOTAL: cells give 4984, printed 4584
  - sgt1928 interior column patient_days: rows vs TOTAL: cells give 107355, printed 107385
  - sgt1928 interior column deu_f: rows vs TOTAL: cells give 25, printed 26
  - sgt1928 interior column din_c: rows vs TOTAL: cells give 22, printed 19
  - sgt1929 interior Béja ind: m+f+c vs total: cells give 459, printed 479
  - sgt1929 interior TOTAL eur: m+f+c vs total: cells give 948, printed 1160
  - sgt1929 interior column eur_t: rows vs TOTAL: cells give 948, printed 1160
  - sgt1929 interior column ind_f: rows vs TOTAL: cells give 1326, printed 1226
  - sgt1929 interior column ind_t: rows vs TOTAL: cells give 5277, printed 5157
  - sgt1930 interior Téboursouk ind: m+f+c vs total: cells give 41, printed 40
  - sgt1930 interior Grombalia ind: m+f+c vs total: cells give 167, printed 171
  - sgt1930 interior Maktar ind: m+f+c vs total: cells give 103, printed 106
  - sgt1930 interior Sousse ind: m+f+c vs total: cells give 750, printed 734
  - sgt1930 interior Monastir eur: m+f+c vs total: cells give 6, printed 0
  - sgt1930 interior TOTAL deu: m+f+c vs total: cells give 41, printed 40
  - sgt1930 interior column eur_t: rows vs TOTAL: cells give 868, printed 874
  - sgt1930 interior column ind_t: rows vs TOTAL: cells give 5068, printed 5078
  - sgt1930 interior column deu_t: rows vs TOTAL: cells give 41, printed 40
  - sgt1931 interior Souk-el-Arba ind: m+f+c vs total: cells give 921, printed 932
  - sgt1931 interior Souk-el-Khemis eur: m+f+c vs total: cells give 70, printed 60
  - sgt1932 interior Nabeul ind: m+f+c vs total: cells give 136, printed 139
  - sgt1932 interior Le Kef ind: m+f+c vs total: cells give 731, printed 431
  - sgt1932 interior Mahdia ind: m+f+c vs total: cells give 236, printed 230
  - sgt1932 interior Kairouan ind: m+f+c vs total: cells give 458, printed 464
  - sgt1932 interior Djerba ind: m+f+c vs total: cells give 179, printed 117
  - sgt1932 interior Souk-el-Khemis eur: m+f+c vs total: cells give 70, printed 60
  - sgt1933 interior Nabeul ind: m+f+c vs total: cells give 136, printed 139
  - sgt1933 interior Le Kef ind: m+f+c vs total: cells give 731, printed 131
  - sgt1933 interior Mahdia ind: m+f+c vs total: cells give 236, printed 230
  - sgt1933 interior Kairouan ind: m+f+c vs total: cells give 458, printed 464
  - sgt1933 interior Kairouan din: m+f+c vs total: cells give 35, printed 36
  - sgt1933 interior Djerba ind: m+f+c vs total: cells give 179, printed 117
  - sgt1933 interior Souk-el-Khemis eur: m+f+c vs total: cells give 70, printed 60
  - sgt1934 interior Téboursouk ind: m+f+c vs total: cells give 61, printed 66
  - sgt1934 interior Nabeul ind: m+f+c vs total: cells give 129, printed 126
  - sgt1934 interior Zaghouan eur: m+f+c vs total: cells give 2, printed 0
  - sgt1934 interior Le Kef ind: m+f+c vs total: cells give 857, printed 852
  - sgt1934 interior Kairouan ind: m+f+c vs total: cells give 434, printed 425
  - sgt1934 interior Tozeur ind: m+f+c vs total: cells give 0, printed 188
  - sgt1934 interior Souk-el-Khemis din: m+f+c vs total: cells give 30, printed 25
  - sgt1934 interior Monastir ind: m+f+c vs total: cells give 614, printed 564
  - sgt1935 interior Souk-el-Khémis din: m+f+c vs total: cells give 26, printed 20
  - sgt1935 interior Nabeul ind: m+f+c vs total: cells give 252, printed 257
  - sgt1935 interior Maktar ind: m+f+c vs total: cells give 138, printed 139
  - sgt1935 interior Téboursouk din: m+f+c vs total: cells give 4, printed 9
  - sgt1935 interior Djerba ind: m+f+c vs total: cells give 160, printed 100
  - sgt1936 interior Bizerte din: m+f+c vs total: cells give 8, printed 9
  - sgt1936 interior Souk-el-Khemis ind: m+f+c vs total: cells give 360, printed 668
  - sgt1936 interior Tabarka ind: m+f+c vs total: cells give 308, printed 0
  - sgt1936 interior Tébourba din: m+f+c vs total: cells give 1, printed 0
  - sgt1936 interior Zaghouan deu: m+f+c vs total: cells give 1, printed 0
  - sgt1936 interior Maktar ind: m+f+c vs total: cells give 187, printed 197
  - sgt1936 interior Le Kef deu: m+f+c vs total: cells give 1, printed 2
  - sgt1936 interior Téboursouk eur: m+f+c vs total: cells give 0, printed 2
  - sgt1936 interior Enfidaville eur: m+f+c vs total: cells give 62, printed 0
  - sgt1936 interior Enfidaville deu: m+f+c vs total: cells give 2, printed 0
  - sgt1936 interior Kairouan eur: m+f+c vs total: cells give 18, printed 76
  - sgt1936 interior Kairouan deu: m+f+c vs total: cells give 3, printed 4
  - sgt1936 interior Mahdia eur: m+f+c vs total: cells give 3, printed 4
  - sgt1936 interior Mahdia deu: m+f+c vs total: cells give 1, printed 2
  - sgt1936 interior Monastir eur: m+f+c vs total: cells give 349, printed 8
  - sgt1936 interior Monastir ind: m+f+c vs total: cells give 704, printed 699
  - sgt1936 interior Monastir deu: m+f+c vs total: cells give 9, printed 13
  - sgt1936 interior Sousse eur: m+f+c vs total: cells give 0, printed 349
  - sgt1936 interior Sousse ind: m+f+c vs total: cells give 1241, printed 1341
  - sgt1936 interior Sousse deu: m+f+c vs total: cells give 4, printed 0
  - sgt1936 interior Thala eur: m+f+c vs total: cells give 2, printed 0
  - sgt1936 interior Gabès eur: m+f+c vs total: cells give 0, printed 2
  - sgt1936 interior Djerba ind: m+f+c vs total: cells give 76, printed 98
  - sgt1936 interior Gafsa ind: m+f+c vs total: cells give 22, printed 0
  - sgt1936 interior Hôpital Régional de Sfax eur: m+f+c vs total: cells give 396, printed 395
  - sgt1936 interior TOTAL din: m+f+c vs total: cells give 620, printed 588
  - sgt1936 interior column eur_m: rows vs TOTAL: cells give 485, printed 487
  - sgt1936 interior column eur_t: rows vs TOTAL: cells give 1495, printed 1491
  - sgt1936 interior column ind_f: rows vs TOTAL: cells give 2913, printed 2908
  - sgt1936 interior column ind_t: rows vs TOTAL: cells give 10419, printed 10309
  - sgt1936 interior column din_m: rows vs TOTAL: cells give 366, printed 350
  - sgt1936 interior column din_f: rows vs TOTAL: cells give 151, printed 179
  - sgt1936 interior column din_t: rows vs TOTAL: cells give 585, printed 588
  - sgt1936 interior column consultations: rows vs TOTAL: cells give 495367, printed 627741
  - sgt1937 interior Souk-el-Arba din: m+f+c vs total: cells give 68, printed 70
  - sgt1937 interior Souk-el-Khemis ind: m+f+c vs total: cells give 642, printed 612
  - sgt1937 interior Kairouan din: m+f+c vs total: cells give 70, printed 75
  - sgt1937 interior Djerba eur: m+f+c vs total: cells give 8, printed 7
  - sgt1937 interior Hôp. Rég. Sfax din: m+f+c vs total: cells give 144, printed 140
  - sgt1937 interior Hôp. Civil Français eur: m+f+c vs total: cells give 5027, printed 5035
  - sgt1937 interior column beds: rows vs TOTAL: cells give 2264, printed 2266
  - sgt1937 interior column eur_m: rows vs TOTAL: cells give 2059, printed 2062
  - sgt1937 interior column eur_t: rows vs TOTAL: cells give 6771, printed 6767
  - sgt1937 interior column ind_f: rows vs TOTAL: cells give 5956, printed 5926
  - sgt1937 interior column patient_days: rows vs TOTAL: cells give 560170, printed 660168
  - sgt1937 interior column cost_per_day: rows vs TOTAL: cells give 612.074, printed 0
  - sgt1937 interior column din_f: rows vs TOTAL: cells give 327, printed 332
  - sgt1937 interior column din_t: rows vs TOTAL: cells give 1661, printed 1663
  - sgt1937 interior column consultations: rows vs TOTAL: cells give 1463105, printed 1463102
  - sgt1938 interior Souk-el-Khemis ind: m+f+c vs total: cells give 773, printed 873
  - sgt1938 interior Grombalia ind: m+f+c vs total: cells give 164, printed 166
  - sgt1938 interior Monastir ind: m+f+c vs total: cells give 618, printed 631
  - sgt1938 interior Hôp. Rég. Sfax eur: m+f+c vs total: cells give 400, printed 700
  - sgt1938 interior Hôp. Rég. Sfax din: m+f+c vs total: cells give 128, printed 125
  - sgt1938 interior TOTAUX ind: m+f+c vs total: cells give 20271, printed 27873
  - sgt1938 interior TOTAUX din: m+f+c vs total: cells give 1629, printed 1628
  - sgt1938 interior column eur_m: rows vs TOTAL: cells give 2245, printed 2545
  - sgt1938 interior column ind_m: rows vs TOTAL: cells give 11304, printed 11404
  - sgt1938 interior column ind_t: rows vs TOTAL: cells give 20286, printed 27873
  - sgt1938 interior column patient_days: rows vs TOTAL: cells give 606781, printed 606651
  - sgt1938 interior column cost_per_day: rows vs TOTAL: cells give 718.999, printed 0
  - sgt1938 interior column deu_m: rows vs TOTAL: cells give 189, printed 187
  - sgt1938 interior column deu_c: rows vs TOTAL: cells give 103, printed 105
  - sgt1938 interior column din_m: rows vs TOTAL: cells give 1081, printed 1078
  - sgt1938 interior column din_t: rows vs TOTAL: cells give 1629, printed 1628
  - sgt1938 interior column consultations: rows vs TOTAL: cells give 1357708, printed 1357908
  - sgt1939 interior column consultations: rows vs TOTAL: cells give 1183091, printed 1183491

- Flagged cells: none.
