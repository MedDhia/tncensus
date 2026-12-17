# Statistique sanitaire de la ville de Tunis : décès par genre de maladie et par nationalité

*Health statistics of the city of Tunis: deaths by cause and nationality.*

Source: *Statistique générale de la Tunisie*, chapter III (health), editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views used: sgt1913 (`bc6p06z339b`): p. 35, f35; sgt1914 (`bc6p06z32vj`): p. 51, f54; sgt1915 (`bc6p06xjjwk`): p. 53, f37; sgt1916 (`bc6p06xk9vb`): p. 54, f39; sgt1917 (`bc6p06xm9zn`): p. 57, f39; sgt1918 (`bc6p06xkhhr`): p. 60, f41; sgt1919 (`bc6p06x1hp2`): p. 60, f41; sgt1920 (`bc6p06xn9c2`): p. 59, f41; sgt1921 (`bc6p06x1hnq`): p. 59, f40; sgt1922 (`bpt6k9105649x`): p. 59, f83; sgt1923 (`bpt6k9105649x`): p. 65, f567; sgt1924 (`bpt6k9105649x`): p. 68, f1058; sgt1925 (`bpt6k9105650k`): p. 68, f92; sgt1926 (`bpt6k9105650k`): p. 77, f641; sgt1927 (`bpt6k91056510`): p. 75, f103; sgt1928 (`bpt6k91056510`): p. 75, f627; sgt1929 (`bpt6k9105652d`): p. 77, f105; sgt1930 (`bpt6k9105652d`): p. 81, f639; sgt1931 (`bc6p06z32h3`): p. 87, f91; sgt1932 (`bc6p06xpg03`): p. 88, f57; sgt1933 (`bc6p06xpt1j`): p. 58, f42; sgt1934 (`bc6p06xk6pp`): p. 54, f40; sgt1935 (`bpt6k9105653t`): p. 50, f70; sgt1936 (`bpt6k91056547`): p. 39, f50; sgt1937 (`bc6p06xjj40`): p. 39, f22; sgt1938 (`bc6p06xkf8q`): p. 38, f22; sgt1939 (`bpt6k9105739w`): p. 40, f46.

Transcriptions: `../transcribed/health_pop_<edition>.txt`, section `@tunis_cause_nationality`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_population.py build`. Per-check output: `health_validation.json`.

Rows: 2046. Years: 1913–1939 (26 years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1935, 1936, 1937, 1938, 1939).

Printed once per edition, for the edition's own year; all editions are kept (SPEC_ADDENDUM rule 5).

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to
- `cause`: English code
- `cause_fr`: disease label exactly as printed
- `nationality`: `french`, `tunisian_muslim`, `tunisian_jewish`, `italian`, `anglo_maltese`, `other`; `european` where the table groups the other Europeans; `total` for a printed all-nationality rate
- `nationality_fr`: column or row heading (French)
- `value`: count (integer), except where the notes say otherwise; printed » = 0
- `flag`: empty, or `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected` (see below)

Printed totals (row totals, TOTAUX lines, nationality brackets) and the printed "différence en plus / en moins" columns are not stored; they were used for validation.

c) "Décès par genre de maladie et par nationalité" (in sgt1935–sgt1939 printed before the month × cause table). sgt1939 splits tuberculosis into "Tuberculose de l'appareil respiratoire" and "Autres tuberculoses" and names "Typhus exanthématique", "Paludisme (malaria)". All checks pass.

## Validation

- Checks against printed totals: 557; passed: 532; failed: 25.

Failed checks (printed values kept; every one was re-read on the page image and the printed figures are as transcribed; see the commentary above for the cells involved):

  - sgt1914 tunis_cause_nationality row Affections cholériformes: cells vs row total: cells give 1, printed 0
  - sgt1914 tunis_cause_nationality column french: rows vs TOTAUX: cells give 307, printed 310
  - sgt1914 tunis_cause_nationality column italian: rows vs TOTAUX: cells give 716, printed 713
  - sgt1914 tunis_cause_nationality column other: rows vs TOTAUX: cells give 26, printed 25
  - sgt1915 tunis_cause_nationality row Fièvre typhoïde: cells vs row total: cells give 120, printed 123
  - sgt1915 tunis_cause_nationality column italian: rows vs TOTAUX: cells give 756, printed 759
  - sgt1916 tunis_cause_nationality row Maladies ordinaires: cells vs row total: cells give 3499, printed 3518
  - sgt1916 tunis_cause_nationality row Tuberculose: cells vs row total: cells give 597, printed 577
  - sgt1916 tunis_cause_nationality column total: rows vs TOTAUX: cells give 4573, printed 4574
  - sgt1917 tunis_cause_nationality row Variole: cells vs row total: cells give 34, printed 14
  - sgt1917 tunis_cause_nationality column total: rows vs TOTAUX: cells give 5030, printed 5050
  - sgt1920 tunis_cause_nationality column tunisian_jewish: rows vs TOTAUX: cells give 688, printed 686
  - sgt1920 tunis_cause_nationality column italian: rows vs TOTAUX: cells give 949, printed 951
  - sgt1921 tunis_cause_nationality row Rougeole: cells vs row total: cells give 315, printed 285
  - sgt1921 tunis_cause_nationality column tunisian_muslim: rows vs TOTAUX: cells give 3243, printed 3213
  - sgt1932 tunis_cause_nationality row Maladies ordinaires: cells vs row total: cells give 4414, printed 5414
  - sgt1932 tunis_cause_nationality column total: rows vs TOTAUX: cells give 6143, printed 5143
  - sgt1933 tunis_cause_nationality row Maladies ordinaires: cells vs row total: cells give 4414, printed 5414
  - sgt1933 tunis_cause_nationality row TOTAUX: cells vs row total: cells give 5143, printed 6143
  - sgt1934 tunis_cause_nationality row Maladies ordinaires: cells vs row total: cells give 4414, printed 5414
  - sgt1934 tunis_cause_nationality row Paludisme: cells vs row total: cells give 47, printed 77
  - sgt1934 tunis_cause_nationality row TOTAUX: cells vs row total: cells give 5143, printed 6143
  - sgt1934 tunis_cause_nationality column total: rows vs TOTAUX: cells give 6173, printed 6143
  - sgt1937 tunis_cause_nationality row Maladies ordinaires: cells vs row total: cells give 5341, printed 5340
  - sgt1937 tunis_cause_nationality row TOTAUX: cells vs row total: cells give 6282, printed 6281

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

