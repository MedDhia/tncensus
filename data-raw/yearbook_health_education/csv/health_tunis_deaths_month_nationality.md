# Statistique sanitaire de la ville de Tunis : décès par nationalité (par mois)

*Health statistics of the city of Tunis: deaths by month and nationality.*

Source: *Statistique générale de la Tunisie*, chapter III (health), editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views used: sgt1913 (`bc6p06z339b`): p. 35, f35; sgt1914 (`bc6p06z32vj`): p. 50, f53; sgt1915 (`bc6p06xjjwk`): p. 52, f37; sgt1916 (`bc6p06xk9vb`): p. 53, f38; sgt1917 (`bc6p06xm9zn`): p. 56, f39; sgt1918 (`bc6p06xkhhr`): p. 59, f40; sgt1919 (`bc6p06x1hp2`): p. 59, f40; sgt1920 (`bc6p06xn9c2`): p. 58, f41; sgt1921 (`bc6p06x1hnq`): p. 58, f40; sgt1922 (`bpt6k9105649x`): p. 58, f82; sgt1923 (`bpt6k9105649x`): p. 64, f566; sgt1924 (`bpt6k9105649x`): p. 67, f1057; sgt1925 (`bpt6k9105650k`): p. 67, f91; sgt1926 (`bpt6k9105650k`): p. 76, f640; sgt1927 (`bpt6k91056510`): p. 74, f102; sgt1928 (`bpt6k91056510`): p. 74, f626; sgt1929 (`bpt6k9105652d`): p. 76, f104; sgt1930 (`bpt6k9105652d`): p. 80, f638; sgt1931 (`bc6p06z32h3`): p. 86, f90; sgt1932 (`bc6p06xpg03`): p. 87, f56; sgt1933 (`bc6p06xpt1j`): p. 57, f41; sgt1934 (`bc6p06xk6pp`): p. 53, f39; sgt1935 (`bpt6k9105653t`): p. 49, f69; sgt1936 (`bpt6k91056547`): p. 38, f49; sgt1937 (`bc6p06xjj40`): p. 38, f22; sgt1938 (`bc6p06xkf8q`): p. 37, f21; sgt1939 (`bpt6k9105739w`): p. 39, f45.

Transcriptions: `../transcribed/health_pop_<edition>.txt`, section `@tunis_month_nationality`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_population.py build`. Per-check output: `health_validation.json`.

Rows: 1944. Years: 1913–1939 (26 years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1935, 1936, 1937, 1938, 1939).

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
- `nationality`: `french`, `tunisian_muslim`, `tunisian_jewish`, `italian`, `anglo_maltese`, `other`; `european` where the table groups the other Europeans; `total` for a printed all-nationality rate
- `nationality_fr`: column or row heading (French)
- `value`: count (integer), except where the notes say otherwise; printed » = 0
- `flag`: empty, or `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected` (see below)

Printed totals (row totals, TOTAUX lines, nationality brackets) and the printed "différence en plus / en moins" columns are not stored; they were used for validation.

"Statistique sanitaire de la ville de Tunis", a) "Décès par nationalité": deaths in the city of Tunis by month and nationality (Français, Musulmans, Israélites tunisiens, Italiens, Anglo-Maltais, Autres). TOTAUX row and column not stored. sgt1922: January is printed 499 against cells summing to 491 (the month × cause table also gives 491; the printed TOTAUX 4.599 is consistent with 491).

## Validation

- Checks against printed totals: 540; passed: 506; failed: 34.

Failed checks (printed values kept; every one was re-read on the page image and the printed figures are as transcribed; see the commentary above for the cells involved):

  - sgt1914 tunis_month_nationality row Mars: cells vs row total: cells give 479, printed 477
  - sgt1914 tunis_month_nationality row Septembre: cells vs row total: cells give 315, printed 314
  - sgt1914 tunis_month_nationality column tunisian_muslim: rows vs TOTAUX: cells give 2661, printed 2658
  - sgt1915 tunis_month_nationality row Janvier: cells vs row total: cells give 443, printed 413
  - sgt1915 tunis_month_nationality row Février: cells vs row total: cells give 453, printed 433
  - sgt1915 tunis_month_nationality row Mars: cells vs row total: cells give 465, printed 464
  - sgt1915 tunis_month_nationality row Juillet: cells vs row total: cells give 518, printed 515
  - sgt1915 tunis_month_nationality row Septembre: cells vs row total: cells give 354, printed 357
  - sgt1915 tunis_month_nationality row Novembre: cells vs row total: cells give 377, printed 380
  - sgt1915 tunis_month_nationality column french: rows vs TOTAUX: cells give 435, printed 385
  - sgt1915 tunis_month_nationality column italian: rows vs TOTAUX: cells give 754, printed 759
  - sgt1915 tunis_month_nationality column total: rows vs TOTAUX: cells give 4976, printed 4979
  - sgt1917 tunis_month_nationality row Janvier: cells vs row total: cells give 553, printed 533
  - sgt1917 tunis_month_nationality row Février: cells vs row total: cells give 452, printed 449
  - sgt1917 tunis_month_nationality column italian: rows vs TOTAUX: cells give 701, printed 698
  - sgt1917 tunis_month_nationality column total: rows vs TOTAUX: cells give 5030, printed 5050
  - sgt1921 tunis_month_nationality row Février: cells vs row total: cells give 450, printed 447
  - sgt1921 tunis_month_nationality column tunisian_jewish: rows vs TOTAUX: cells give 622, printed 619
  - sgt1922 tunis_month_nationality row Janvier: cells vs row total: cells give 491, printed 499
  - sgt1922 tunis_month_nationality column total: rows vs TOTAUX: cells give 4607, printed 4599
  - sgt1932 tunis_month_nationality row Février: cells vs row total: cells give 502, printed 500
  - sgt1932 tunis_month_nationality row Août: cells vs row total: cells give 379, printed 279
  - sgt1932 tunis_month_nationality column other: rows vs TOTAUX: cells give 44, printed 42
  - sgt1932 tunis_month_nationality column total: rows vs TOTAUX: cells give 5043, printed 5143
  - sgt1933 tunis_month_nationality row Février: cells vs row total: cells give 502, printed 500
  - sgt1933 tunis_month_nationality row Août: cells vs row total: cells give 379, printed 279
  - sgt1933 tunis_month_nationality column other: rows vs TOTAUX: cells give 44, printed 42
  - sgt1933 tunis_month_nationality column total: rows vs TOTAUX: cells give 5043, printed 5143
  - sgt1934 tunis_month_nationality row Février: cells vs row total: cells give 502, printed 500
  - sgt1934 tunis_month_nationality row Août: cells vs row total: cells give 379, printed 279
  - sgt1934 tunis_month_nationality column other: rows vs TOTAUX: cells give 44, printed 42
  - sgt1934 tunis_month_nationality column total: rows vs TOTAUX: cells give 5043, printed 5143
  - sgt1937 tunis_month_nationality row Avril: cells vs row total: cells give 479, printed 478
  - sgt1937 tunis_month_nationality row TOTAUX: cells vs row total: cells give 6282, printed 6281

- Flagged cells: none.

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


## Comparison with the état civil (contrôle civil of Tunis)

Muslim and Jewish deaths in the city of Tunis (sum of this table's monthly cells) against deaths recorded in the contrôle civil of Tunis (`../../yearbook_demography/csv/vital_*_births_deaths.csv`). The contrôle covers more than the city (banlieue and rural cheikhats), so equality is not expected.

| population | year | city of Tunis | contrôle civil of Tunis | city / contrôle |
|---|---|---:|---:|---:|
| muslim | 1913 | 2870 | 3847 | 0.75 |
| muslim | 1914 | 2661 | 4190 | 0.64 |
| muslim | 1915 | 3091 | 4453 | 0.69 |
| muslim | 1916 | 2809 | 4399 | 0.64 |
| muslim | 1917 | 3141 | 3730 | 0.84 |
| muslim | 1918 | 3583 | 4449 | 0.81 |
| muslim | 1919 | 3297 | 4012 | 0.82 |
| muslim | 1920 | 3528 | 4125 | 0.86 |
| muslim | 1921 | 3213 | 3887 | 0.83 |
| muslim | 1922 | 2705 | 3594 | 0.75 |
| muslim | 1923 | 3315 | 3399 | 0.98 |
| muslim | 1924 | 3319 | 3961 | 0.84 |
| muslim | 1925 | 3911 | 4600 | 0.85 |
| muslim | 1926 | 3087 | 3668 | 0.84 |
| muslim | 1927 | 3380 | 3964 | 0.85 |
| muslim | 1928 | 3078 | 3675 | 0.84 |
| muslim | 1929 | 3247 | 3817 | 0.85 |
| muslim | 1930 | 3195 | 3711 | 0.86 |
| muslim | 1931 | 3195 | 3828 | 0.83 |
| muslim | 1932 | 3000 | 3626 | 0.83 |
| muslim | 1933 | 6000 | 3901 | 1.54 |
| muslim | 1935 | 3391 | 4022 | 0.84 |
| muslim | 1936 | 3758 | 4140 | 0.91 |
| muslim | 1937 | 3919 | 4314 | 0.91 |
| muslim | 1938 | 3947 | 4206 | 0.94 |
| muslim | 1939 | 4435 | 5406 | 0.82 |
| jewish | 1913 | 608 | 561 | 1.08 |
| jewish | 1914 | 477 | 569 | 0.84 |
| jewish | 1915 | 555 | 585 | 0.95 |
| jewish | 1916 | 592 | 676 | 0.88 |
| jewish | 1917 | 647 | 655 | 0.99 |
| jewish | 1918 | 687 | 695 | 0.99 |
| jewish | 1919 | 647 | 657 | 0.98 |
| jewish | 1920 | 686 | 655 | 1.05 |
| jewish | 1921 | 622 | 603 | 1.03 |
| jewish | 1922 | 541 | 565 | 0.96 |
| jewish | 1923 | 615 | 618 | 1.00 |
| jewish | 1924 | 630 | 777 | 0.81 |
| jewish | 1925 | 652 | 718 | 0.91 |
| jewish | 1926 | 611 | 587 | 1.04 |
| jewish | 1927 | 643 | 606 | 1.06 |
| jewish | 1928 | 531 | 540 | 0.98 |
| jewish | 1929 | 586 | 571 | 1.03 |
| jewish | 1930 | 593 | 492 | 1.21 |
| jewish | 1931 | 593 | 571 | 1.04 |
| jewish | 1932 | 489 | 486 | 1.01 |
| jewish | 1933 | 978 | 551 | 1.77 |
| jewish | 1935 | 528 | 502 | 1.05 |
| jewish | 1936 | 618 | 498 | 1.24 |
| jewish | 1937 | 571 | 538 | 1.06 |
| jewish | 1938 | 527 | 507 | 1.04 |
| jewish | 1939 | 623 | 800 | 0.78 |
