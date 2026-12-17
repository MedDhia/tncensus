# Statistique sanitaire de la ville de Tunis : décès par genre de maladie (par mois)

*Health statistics of the city of Tunis: deaths by month and cause.*

Source: *Statistique générale de la Tunisie*, chapter III (health), editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views used: sgt1913 (`bc6p06z339b`): p. 35, f35; sgt1914 (`bc6p06z32vj`): p. 50, f53; sgt1915 (`bc6p06xjjwk`): p. 52, f37; sgt1916 (`bc6p06xk9vb`): p. 53, f38; sgt1917 (`bc6p06xm9zn`): p. 56, f39; sgt1918 (`bc6p06xkhhr`): p. 59, f40; sgt1919 (`bc6p06x1hp2`): p. 59, f40; sgt1920 (`bc6p06xn9c2`): p. 58, f41; sgt1921 (`bc6p06x1hnq`): p. 58, f40; sgt1922 (`bpt6k9105649x`): p. 58, f82; sgt1923 (`bpt6k9105649x`): p. 64, f566; sgt1924 (`bpt6k9105649x`): p. 67, f1057; sgt1925 (`bpt6k9105650k`): p. 67, f91; sgt1926 (`bpt6k9105650k`): p. 76, f640; sgt1927 (`bpt6k91056510`): p. 74, f102; sgt1928 (`bpt6k91056510`): p. 74, f626; sgt1929 (`bpt6k9105652d`): p. 76, f104; sgt1930 (`bpt6k9105652d`): p. 80, f638; sgt1931 (`bc6p06z32h3`): p. 86, f90; sgt1932 (`bc6p06xpg03`): p. 87, f56; sgt1933 (`bc6p06xpt1j`): p. 57, f41; sgt1934 (`bc6p06xk6pp`): p. 53, f39; sgt1935 (`bpt6k9105653t`): p. 50, f70; sgt1936 (`bpt6k91056547`): p. 39, f50; sgt1937 (`bc6p06xjj40`): p. 39, f22; sgt1938 (`bc6p06xkf8q`): p. 38, f22; sgt1939 (`bpt6k9105739w`): p. 40, f46.

Transcriptions: `../transcribed/health_pop_<edition>.txt`, section `@tunis_month_cause`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_population.py build`. Per-check output: `health_validation.json`.

Rows: 4056. Years: 1913–1939 (26 years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1935, 1936, 1937, 1938, 1939).

Printed once per edition, for the edition's own year; all editions are kept (SPEC_ADDENDUM rule 5).

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to
- `month`: `january` … `december`; `carried_over_1_january` for patients carried over (Rabta 1935)
- `month_fr`: as printed
- `cause`: English code
- `cause_fr`: disease label exactly as printed
- `value`: count (integer), except where the notes say otherwise; printed » = 0
- `flag`: empty, or `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected` (see below)

Printed totals (row totals, TOTAUX lines, nationality brackets) and the printed "différence en plus / en moins" columns are not stored; they were used for validation.

b) "Décès par genre de maladie": deaths by month × cause (Maladies ordinaires and 12 epidemic diseases). In sgt1939 the tuberculosis column is "Tuberculose pulmonaire" and "Maladies ordinaires" (5.956) appears to include the 134 "Autres tuberculoses" that the cause × nationality table shows separately (5.827 + 134 = 5.961; the remaining 5 are the measles gap below).

Identified misprints (`total_mismatch`): sgt1925 July diphtheria printed » (the row 608 and the column 17 each need 1); sgt1928 October tuberculosis 59 (row 490 and column 613 need 51). Other failures: sgt1922 September and October rows off by −1 / +1 (columns agree); sgt1939 measles column sums to 117 against a printed 112 (the cause × nationality table also prints 112), so the TOTAUX row sums to 6.951 against 6.956.

## Validation

- Checks against printed totals: 715; passed: 662; failed: 53.

Failed checks (printed values kept; every one was re-read on the page image and the printed figures are as transcribed; see the commentary above for the cells involved):

  - sgt1914 tunis_month_cause row Mai: cells vs row total: cells give 352, printed 357
  - sgt1914 tunis_month_cause row Août: cells vs row total: cells give 283, printed 300
  - sgt1914 tunis_month_cause row TOTAUX: cells vs row total: cells give 4297, printed 4227
  - sgt1914 tunis_month_cause column Scarlatine: rows vs TOTAUX: cells give 22, printed 27
  - sgt1914 tunis_month_cause column Tuberculose: rows vs TOTAUX: cells give 785, printed 802
  - sgt1914 tunis_month_cause column TOTAUX: rows vs TOTAUX: cells give 4297, printed 4227
  - sgt1915 tunis_month_cause row Avril: cells vs row total: cells give 381, printed 391
  - sgt1915 tunis_month_cause row Septembre: cells vs row total: cells give 357, printed 537
  - sgt1915 tunis_month_cause column Fièvre typhoïde: rows vs TOTAUX: cells give 113, printed 123
  - sgt1915 tunis_month_cause column TOTAUX: rows vs TOTAUX: cells give 5159, printed 4979
  - sgt1917 tunis_month_cause row Janvier: cells vs row total: cells give 553, printed 533
  - sgt1917 tunis_month_cause column TOTAUX: rows vs TOTAUX: cells give 5030, printed 5050
  - sgt1918 tunis_month_cause row Janvier: cells vs row total: cells give 499, printed 501
  - sgt1918 tunis_month_cause row Février: cells vs row total: cells give 393, printed 401
  - sgt1918 tunis_month_cause row Mars: cells vs row total: cells give 505, printed 507
  - sgt1918 tunis_month_cause row Avril: cells vs row total: cells give 440, printed 441
  - sgt1918 tunis_month_cause row Mai: cells vs row total: cells give 377, printed 378
  - sgt1918 tunis_month_cause row Juin: cells vs row total: cells give 409, printed 416
  - sgt1918 tunis_month_cause row Août: cells vs row total: cells give 449, printed 459
  - sgt1918 tunis_month_cause row Septembre: cells vs row total: cells give 475, printed 561
  - sgt1918 tunis_month_cause row Octobre: cells vs row total: cells give 451, printed 526
  - sgt1918 tunis_month_cause row Novembre: cells vs row total: cells give 517, printed 584
  - sgt1918 tunis_month_cause row Décembre: cells vs row total: cells give 461, printed 515
  - sgt1918 tunis_month_cause row TOTAUX: cells vs row total: cells give 5435, printed 5745
  - sgt1918 tunis_month_cause column Tuberculose: rows vs TOTAUX: cells give 802, printed 805
  - sgt1920 tunis_month_cause row Mars: cells vs row total: cells give 410, printed 419
  - sgt1920 tunis_month_cause column Maladies ordinaires: rows vs TOTAUX: cells give 4230, printed 4239
  - sgt1922 tunis_month_cause row Septembre: cells vs row total: cells give 378, printed 379
  - sgt1922 tunis_month_cause row Octobre: cells vs row total: cells give 380, printed 379
  - sgt1925 tunis_month_cause row Juillet: cells vs row total: cells give 607, printed 608
  - sgt1925 tunis_month_cause column Diphtérie: rows vs TOTAUX: cells give 16, printed 17
  - sgt1928 tunis_month_cause row Octobre: cells vs row total: cells give 498, printed 490
  - sgt1928 tunis_month_cause column Tuberculose: rows vs TOTAUX: cells give 621, printed 613
  - sgt1932 tunis_month_cause row Février: cells vs row total: cells give 499, printed 500
  - sgt1932 tunis_month_cause row Mars: cells vs row total: cells give 449, printed 448
  - sgt1932 tunis_month_cause row Novembre: cells vs row total: cells give 447, printed 477
  - sgt1932 tunis_month_cause row TOTAUX: cells vs row total: cells give 5144, printed 5143
  - sgt1932 tunis_month_cause column Maladies ordinaires: rows vs TOTAUX: cells give 4413, printed 4414
  - sgt1932 tunis_month_cause column TOTAUX: rows vs TOTAUX: cells give 5173, printed 5143
  - sgt1933 tunis_month_cause row Février: cells vs row total: cells give 499, printed 500
  - sgt1933 tunis_month_cause row Mars: cells vs row total: cells give 449, printed 448
  - sgt1933 tunis_month_cause row Novembre: cells vs row total: cells give 447, printed 477
  - sgt1933 tunis_month_cause row TOTAUX: cells vs row total: cells give 5144, printed 5143
  - sgt1933 tunis_month_cause column Maladies ordinaires: rows vs TOTAUX: cells give 4413, printed 4414
  - sgt1933 tunis_month_cause column TOTAUX: rows vs TOTAUX: cells give 5173, printed 5143
  - sgt1934 tunis_month_cause row Février: cells vs row total: cells give 499, printed 500
  - sgt1934 tunis_month_cause row Mars: cells vs row total: cells give 449, printed 448
  - sgt1934 tunis_month_cause row Novembre: cells vs row total: cells give 447, printed 477
  - sgt1934 tunis_month_cause row TOTAUX: cells vs row total: cells give 5144, printed 5143
  - sgt1934 tunis_month_cause column Maladies ordinaires: rows vs TOTAUX: cells give 4413, printed 4414
  - sgt1934 tunis_month_cause column TOTAUX: rows vs TOTAUX: cells give 5173, printed 5143
  - sgt1939 tunis_month_cause row TOTAUX: cells vs row total: cells give 6951, printed 6956
  - sgt1939 tunis_month_cause column Rougeole: rows vs TOTAUX: cells give 117, printed 112

- Flagged cells: total_mismatch: 2.

  - sgt1925 1925 july / Juillet / diphtheria / Diphtérie = 0 (total_mismatch)
  - sgt1928 1928 october / Octobre / tuberculosis / Tuberculose = 59 (total_mismatch)

## Cross-checks

- Deaths by month vs deaths by cause and the natality table, per nationality and edition (printed totals and sums of cells): 1220 comparisons, 1165 equal.
  - sgt1914 french: deaths by month sum of cells 310 vs deaths by cause sum of cells 307
  - sgt1914 tunisian_muslim: deaths by month printed TOTAUX 2658 vs deaths by cause printed TOTAUX 2669
  - sgt1914 tunisian_muslim: deaths by month sum of cells 2661 vs deaths by cause sum of cells 2669
  - sgt1914 tunisian_jewish: deaths by month printed TOTAUX 477 vs deaths by cause printed TOTAUX 467
  - sgt1914 tunisian_jewish: deaths by month sum of cells 477 vs deaths by cause sum of cells 467
  - sgt1914 italian: deaths by month sum of cells 713 vs deaths by cause sum of cells 716
  - sgt1914 other: deaths by month printed TOTAUX 26 vs deaths by cause printed TOTAUX 25
  - sgt1914 Janvier: month x cause total 371 vs month x nationality total 372
  - sgt1914 Février: month x cause total 379 vs month x nationality total 370
  - sgt1914 Avril: month x cause total 410 vs month x nationality total 411
  - sgt1914 Juin: month x cause total 348 vs month x nationality total 349
  - sgt1914 Juillet: month x cause total 365 vs month x nationality total 371
  - sgt1914 Septembre: month x cause total 316 vs month x nationality total 314
  - sgt1914 Octobre: month x cause total 272 vs month x nationality total 274
  - sgt1914 TOTAUX: month x cause total 4227 vs month x nationality total 4297
  - sgt1914 Diphtérie: month x cause TOTAUX 25 vs cause x nationality total 24
  - sgt1914 Tuberculose: month x cause TOTAUX 802 vs cause x nationality total 803
  - sgt1915 french: deaths by month sum of cells 435 vs deaths by cause sum of cells 385
  - sgt1915 italian: deaths by month sum of cells 754 vs deaths by cause sum of cells 756
  - sgt1915 total: deaths by month sum of printed row totals 4976 vs deaths by cause sum of printed row totals 4979
  - sgt1915 Juillet: month x cause total 518 vs month x nationality total 515
  - sgt1915 Septembre: month x cause total 537 vs month x nationality total 357
  - sgt1916 total: deaths by month sum of printed row totals 4574 vs deaths by cause sum of printed row totals 4573
  - sgt1916 Variole: month x cause TOTAUX 110 vs cause x nationality total 109
  - sgt1917 italian: deaths by month sum of cells 701 vs deaths by cause sum of cells 698
  - sgt1917 Variole: month x cause TOTAUX 34 vs cause x nationality total 14
  - sgt1918 Grippe: month x cause TOTAUX 0 vs cause x nationality total 310
  - sgt1920 tunisian_jewish: deaths by month sum of cells 686 vs deaths by cause sum of cells 688
  - sgt1920 italian: deaths by month sum of cells 951 vs deaths by cause sum of cells 949
  - sgt1921 tunisian_muslim: deaths by month sum of cells 3213 vs deaths by cause sum of cells 3243
  - sgt1921 tunisian_jewish: deaths by month sum of cells 622 vs deaths by cause sum of cells 619
  - sgt1922 total: deaths by month sum of printed row totals 4607 vs deaths by cause sum of printed row totals 4599
  - sgt1922 Janvier: month x cause total 491 vs month x nationality total 499
  - sgt1932 other: deaths by month sum of cells 44 vs deaths by cause sum of cells 42
  - sgt1932 total: deaths by month sum of printed row totals 5043 vs deaths by cause sum of printed row totals 6143
  - sgt1932 Août: month x cause total 379 vs month x nationality total 279
  - sgt1932 Novembre: month x cause total 477 vs month x nationality total 447
  - sgt1932 Maladies ordinaires: month x cause TOTAUX 4414 vs cause x nationality total 5414
  - sgt1932 Typhus: month x cause TOTAUX 1 vs cause x nationality total 0
  - sgt1933 other: deaths by month sum of cells 44 vs deaths by cause sum of cells 42
  - sgt1933 total: deaths by month printed TOTAUX 5143 vs deaths by cause printed TOTAUX 6143
  - sgt1933 total: deaths by month sum of printed row totals 5043 vs deaths by cause sum of printed row totals 6143
  - sgt1933 Août: month x cause total 379 vs month x nationality total 279
  - sgt1933 Novembre: month x cause total 477 vs month x nationality total 447
  - sgt1933 Maladies ordinaires: month x cause TOTAUX 4414 vs cause x nationality total 5414
  - sgt1933 Typhus: month x cause TOTAUX 1 vs cause x nationality total 0
  - sgt1934 other: deaths by month sum of cells 44 vs deaths by cause sum of cells 42
  - sgt1934 total: deaths by month printed TOTAUX 5143 vs deaths by cause printed TOTAUX 6143
  - sgt1934 total: deaths by month sum of printed row totals 5043 vs deaths by cause sum of printed row totals 6173
  - sgt1934 Août: month x cause total 379 vs month x nationality total 279
  - sgt1934 Novembre: month x cause total 477 vs month x nationality total 447
  - sgt1934 Maladies ordinaires: month x cause TOTAUX 4414 vs cause x nationality total 5414
  - sgt1934 Typhus: month x cause TOTAUX 1 vs cause x nationality total 0
  - sgt1934 Paludisme: month x cause TOTAUX 47 vs cause x nationality total 77
  - sgt1939 Maladies ordinaires: month x cause TOTAUX 5956 vs cause x nationality total 5827

The three differences are explained by two printing errors: sgt1922 January printed 499 instead of 491 in the month × nationality table (so its row totals sum to 4.607), and in sgt1939 the month × cause table counts the 134 "Autres tuberculoses" under "Maladies ordinaires" (see that file's notes). Every nationality total of deaths by month equals the one of deaths by cause and the "Nombre de décès" of the natality table, in all 12 editions.

