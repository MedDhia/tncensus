# Enseignements supérieur, secondaire et spécial : établissements à personnalité civile

*Higher, secondary and special education: establishments with civil personality (classes, pupils by nationality and sex), sgt1922–sgt1936.*

Source: *Statistique générale de la Tunisie*, chapter "Instruction publique et beaux-arts" (VII; VI in sgt1936 and sgt1939), editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views used: sgt1913 (`bc6p06z339b`): p. 40, f40; sgt1914 (`bc6p06z32vj`): p. 85, f88; sgt1915 (`bc6p06xjjwk`): p. 84, f53; sgt1916 (`bc6p06xk9vb`): p. 84, f54; sgt1917 (`bc6p06xm9zn`): p. 88, f55; sgt1918 (`bc6p06xkhhr`): p. 93, f57; sgt1919 (`bc6p06x1hp2`): p. 93, f57; sgt1920 (`bc6p06xn9c2`): p. 93, f58; sgt1921 (`bc6p06x1hnq`): p. 93, f57; sgt1922 (`bpt6k9105649x`): p. 93, f117; sgt1923 (`bpt6k9105649x`): p. 99, f601; sgt1924 (`bpt6k9105649x`): p. 101, f1091; sgt1925 (`bpt6k9105650k`): p. 103, f127; sgt1926 (`bpt6k9105650k`): p. 113, f677; sgt1927 (`bpt6k91056510`): p. 111, f139; sgt1928 (`bpt6k91056510`): p. 111, f663; sgt1929 (`bpt6k9105652d`): p. 113, f141; sgt1930 (`bpt6k9105652d`): p. 117, f675; sgt1931 (`bc6p06z32h3`): p. 123, f125; sgt1932 (`bc6p06xpg03`): p. 123, f74; sgt1933 (`bc6p06xpt1j`): p. 93, f59; sgt1934 (`bc6p06xk6pp`): p. 89, f57; sgt1935 (`bpt6k9105653t`): p. 83, f103; sgt1936 (`bpt6k91056547`): p. 61, f72; sgt1937 (`bc6p06xjj40`): p. 61, f33; sgt1938 (`bc6p06xkf8q`): p. 60, f33.

Transcriptions: `../transcribed/education_sum_<edition>.txt`; rebuild with `python3 data-raw/yearbook_health_education/extract_education_summary.py build`. Per-check output: `education_summary_validation.json`.

Rows: 3462. Years: 1913–1938.

Printed once per edition, for the edition's own year; all editions are kept (SPEC_ADDENDUM rule 5).

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number; pages without a printed number are inferred from the next page. For the two-page spreads (population, primary-education and first-degree totals) the boys' block is given the left-hand page and the girls' block and total columns the right-hand page (the printed fold falls near the boys' TOTAUX, so one or two boys' columns may in fact sit on the right-hand page)
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to (31 December of that year for pupils; the school year's examinations)
- `locality`: locality as printed
- `establishment`: establishment as printed
- `measure`: what is counted (see below)
- `measure_fr`: as printed
- `sex`: `male`, `female`; `total` where the cell is not split by sex (empty in the comparative table for items that are not pupils)
- `sex_fr`: column heading as printed (Aspirants / Aspirantes in the examination table, Garçons / Filles elsewhere)
- `nationality`: `french`, `muslim`, `jewish`, `italian`, `maltese`, `other` (Divers); `total` where not split
- `nationality_fr`: column heading as printed (masculine for boys, feminine for girls)
- `value`: count (integer); printed » = 0; empty where the cell is not printed (`not_applicable`)
- `flag`: empty, or `ocr_corrected`, `derived_from_totals`, `total_mismatch`, `not_applicable`, `reprint_corrected` (see below)

Printed totals (TOTAUX, Totaux généraux, subtotals, A reporter) are not stored unless stated; they were used for validation.

Table a) "Établissements à personnalité civile" (Lycée Carnot, Collège Sadiki, Collège Alaoui, Écoles normales d'instituteurs and d'institutrices, École professionnelle Émile-Loubet, Lycée Armand-Fallières, Petit Lycée Jules-Ferry; all in Tunis), sgt1922–sgt1936. Measures: `classes` (Nombre de classes), `pupils` by sex and nationality, and `pupils_total_previous_year` (the printed "Totaux généraux de l'année précédente", stored with `year` = the previous year: it is the only source for 1921 and 1934, and for the other years it is compared with the previous edition's own total, see the cross-checks). The edition's own row totals and the Totaux line are not stored. From sgt1939 the table is replaced by the secondary, higher-primary and technical establishments (`education_secondary_establishments_sgt1939.csv`).

The pupils include the primary (elementary) classes of these establishments (Petit Collège Sadiki, écoles d'application, Petit Lycée), which the total of primary education reprints (see `education_primary_totals.csv`). sgt1935: the classes cell of the École normale d'institutrices reads "14 classes et 3 ateliers" (14 stored).

Failed checks: sgt1922 Petit Lycée Jules-Ferry girls' TOTAUX printed 592 for 502 (the cells, the TOTAUX GÉNÉRAUX 502 and the column total 1.411 all give 502); sgt1935 previous-year column: the eight cells sum to 6.985 against the printed 6.935.

## Footnotes printed under the table

- (1) Ces établissements, créés au 1er janvier 1915, comprennent : le premier, les classes secondaires ; le deuxième, les classes élémentaires de l'ancienne École Jules Ferry. (sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931)

## Validation

- Checks against printed totals: 1461; passed: 1331; failed: 130.

Failed checks (every cell involved was re-read on a native-resolution crop; the printed figures are as transcribed; see the commentary above):

  - sgt1913 Ecole normale d'institutrices girls: nationalities vs TOTAUX: cells give 280, printed 290
  - sgt1913 Ecole normale d'institutrices: all cells vs TOTAUX GÉNÉRAUX: cells give 305, printed 315
  - sgt1914 Lycée Carnot : Grand Lycée: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 726, printed 1126
  - sgt1914 Lycée Carnot : Grand Lycée: all cells vs TOTAUX GÉNÉRAUX: cells give 726, printed 1126
  - sgt1914 Lycée Carnot : Petit Lycée: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 400, printed 0
  - sgt1914 Lycée Carnot : Petit Lycée: all cells vs TOTAUX GÉNÉRAUX: cells give 400, printed 0
  - sgt1914 Collège Sadiki : Grand Collège: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 118, printed 393
  - sgt1914 Collège Sadiki : Grand Collège: all cells vs TOTAUX GÉNÉRAUX: cells give 118, printed 393
  - sgt1914 Collège Sadiki : Petit Collège: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 275, printed 0
  - sgt1914 Collège Sadiki : Petit Collège: all cells vs TOTAUX GÉNÉRAUX: cells give 275, printed 0
  - sgt1914 Ecole Normale d'Instituteurs : Elèves-maîtres: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 15, printed 173
  - sgt1914 Ecole Normale d'Instituteurs : Elèves-maîtres: all cells vs TOTAUX GÉNÉRAUX: cells give 15, printed 173
  - sgt1914 Ecole Normale d'Instituteurs : Elèves-mouderres: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 15, printed 0
  - sgt1914 Ecole Normale d'Instituteurs : Elèves-mouderres: all cells vs TOTAUX GÉNÉRAUX: cells give 15, printed 0
  - sgt1914 Ecole Normale d'Instituteurs : Ecole d'application: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 143, printed 0
  - sgt1914 Ecole Normale d'Instituteurs : Ecole d'application: all cells vs TOTAUX GÉNÉRAUX: cells give 143, printed 0
  - sgt1914 Ecole Jules Ferry : Cours secondaires: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 477, printed 841
  - sgt1914 Ecole Jules Ferry : Cours secondaires: all cells vs TOTAUX GÉNÉRAUX: cells give 477, printed 841
  - sgt1914 Ecole Jules Ferry : Classes élémentaires: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 364, printed 0
  - sgt1914 Ecole Jules Ferry : Classes élémentaires: all cells vs TOTAUX GÉNÉRAUX: cells give 364, printed 0
  - sgt1914 Ecole Normale d'Institutrices : Elèves-maîtresses: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 17, printed 293
  - sgt1914 Ecole Normale d'Institutrices : Elèves-maîtresses: all cells vs TOTAUX GÉNÉRAUX: cells give 17, printed 293
  - sgt1914 Ecole Normale d'Institutrices : Ecole d'application: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 276, printed 0
  - sgt1914 Ecole Normale d'Institutrices : Ecole d'application: all cells vs TOTAUX GÉNÉRAUX: cells give 276, printed 0
  - sgt1915 Lycée Carnot : Grand Lycée: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 735, printed 1124
  - sgt1915 Lycée Carnot : Grand Lycée: all cells vs TOTAUX GÉNÉRAUX: cells give 735, printed 1124
  - sgt1915 Lycée Carnot : Petit Lycée: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 389, printed 0
  - sgt1915 Lycée Carnot : Petit Lycée: all cells vs TOTAUX GÉNÉRAUX: cells give 389, printed 0
  - sgt1915 Collège Sadiki : Grand Collège: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 125, printed 378
  - sgt1915 Collège Sadiki : Grand Collège: all cells vs TOTAUX GÉNÉRAUX: cells give 125, printed 378
  - sgt1915 Collège Sadiki : Petit Collège: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 253, printed 0
  - sgt1915 Collège Sadiki : Petit Collège: all cells vs TOTAUX GÉNÉRAUX: cells give 253, printed 0
  - sgt1915 Ecole Normale d'Instituteurs : Elèves-maîtres: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 12, printed 167
  - sgt1915 Ecole Normale d'Instituteurs : Elèves-maîtres: all cells vs TOTAUX GÉNÉRAUX: cells give 12, printed 167
  - sgt1915 Ecole Normale d'Instituteurs : Elèves-mouderres: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 23, printed 0
  - sgt1915 Ecole Normale d'Instituteurs : Elèves-mouderres: all cells vs TOTAUX GÉNÉRAUX: cells give 23, printed 0
  - sgt1915 Ecole Normale d'Instituteurs : Ecole d'application: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 132, printed 0
  - sgt1915 Ecole Normale d'Instituteurs : Ecole d'application: all cells vs TOTAUX GÉNÉRAUX: cells give 132, printed 0
  - sgt1915 Ecole Normale d'Institutrices : Elèves-maîtresses: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 24, printed 280
  - sgt1915 Ecole Normale d'Institutrices : Elèves-maîtresses: all cells vs TOTAUX GÉNÉRAUX: cells give 24, printed 280
  - sgt1915 Ecole Normale d'Institutrices : Ecole d'application: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 262, printed 0
  - sgt1915 Ecole Normale d'Institutrices : Ecole d'application: all cells vs TOTAUX GÉNÉRAUX: cells give 262, printed 0
  - sgt1915 TOTAUX GÉNÉRAUX column vs Totaux: cells give 3425, printed 3431
  - sgt1916 Lycée Carnot : Grand Lycée: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 772, printed 1213
  - sgt1916 Lycée Carnot : Grand Lycée: all cells vs TOTAUX GÉNÉRAUX: cells give 772, printed 1213
  - sgt1916 Lycée Carnot : Petit Lycée: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 441, printed 0
  - sgt1916 Lycée Carnot : Petit Lycée: all cells vs TOTAUX GÉNÉRAUX: cells give 441, printed 0
  - sgt1916 Collège Sadiki : Grand Collège: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 125, printed 401
  - sgt1916 Collège Sadiki : Grand Collège: all cells vs TOTAUX GÉNÉRAUX: cells give 125, printed 401
  - sgt1916 Collège Sadiki : Petit Collège: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 276, printed 0
  - sgt1916 Collège Sadiki : Petit Collège: all cells vs TOTAUX GÉNÉRAUX: cells give 276, printed 0
  - sgt1916 Ecole Normale d'Instituteurs : Elèves-maîtres: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 25, printed 183
  - sgt1916 Ecole Normale d'Instituteurs : Elèves-maîtres: all cells vs TOTAUX GÉNÉRAUX: cells give 25, printed 183
  - sgt1916 Ecole Normale d'Instituteurs : Elèves-mouderres: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 16, printed 0
  - sgt1916 Ecole Normale d'Instituteurs : Elèves-mouderres: all cells vs TOTAUX GÉNÉRAUX: cells give 16, printed 0
  - sgt1916 Ecole Normale d'Instituteurs : Ecole d'application: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 142, printed 0
  - sgt1916 Ecole Normale d'Instituteurs : Ecole d'application: all cells vs TOTAUX GÉNÉRAUX: cells give 142, printed 0
  - sgt1916 Ecole Normale d'Institutrices : Elèves-maîtresses: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 24, printed 282
  - sgt1916 Ecole Normale d'Institutrices : Elèves-maîtresses: all cells vs TOTAUX GÉNÉRAUX: cells give 24, printed 282
  - sgt1916 Ecole Normale d'Institutrices : Ecole d'application boys: nationalities vs TOTAUX: cells give 56, printed 25
  - sgt1916 Ecole Normale d'Institutrices : Ecole d'application girls: nationalities vs TOTAUX: cells give 232, printed 233
  - sgt1916 Ecole Normale d'Institutrices : Ecole d'application: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 258, printed 0
  - sgt1916 Ecole Normale d'Institutrices : Ecole d'application: all cells vs TOTAUX GÉNÉRAUX: cells give 288, printed 0
  - sgt1916 male column 0 vs Totaux: cells give 1161, printed 1131
  - sgt1916 male column 4 vs Totaux: cells give 40, printed 39
  - sgt1916 female column 4 vs Totaux: cells give 14, printed 15
  - sgt1917 Lycée Carnot : Grand Lycée: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 777, printed 1247
  - sgt1917 Lycée Carnot : Grand Lycée: all cells vs TOTAUX GÉNÉRAUX: cells give 777, printed 1247
  - sgt1917 Lycée Carnot : Petit Lycée: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 470, printed 0
  - sgt1917 Lycée Carnot : Petit Lycée: all cells vs TOTAUX GÉNÉRAUX: cells give 470, printed 0
  - sgt1917 Collège Sadiki : Grand Collège: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 119, printed 372
  - sgt1917 Collège Sadiki : Grand Collège: all cells vs TOTAUX GÉNÉRAUX: cells give 119, printed 372
  - sgt1917 Collège Sadiki : Petit Collège: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 253, printed 0
  - sgt1917 Collège Sadiki : Petit Collège: all cells vs TOTAUX GÉNÉRAUX: cells give 253, printed 0
  - sgt1917 Ecole Normale d'Instituteurs : Elèves-maîtres: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 36, printed 197
  - sgt1917 Ecole Normale d'Instituteurs : Elèves-maîtres: all cells vs TOTAUX GÉNÉRAUX: cells give 36, printed 197
  - sgt1917 Ecole Normale d'Instituteurs : Elèves-mouderres: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 10, printed 0
  - sgt1917 Ecole Normale d'Instituteurs : Elèves-mouderres: all cells vs TOTAUX GÉNÉRAUX: cells give 10, printed 0
  - sgt1917 Ecole Normale d'Instituteurs : Ecole d'application: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 151, printed 0
  - sgt1917 Ecole Normale d'Instituteurs : Ecole d'application: all cells vs TOTAUX GÉNÉRAUX: cells give 151, printed 0
  - sgt1917 Lycée Armand-Fallières girls: nationalities vs TOTAUX: cells give 542, printed 540
  - sgt1917 Lycée Armand-Fallières: all cells vs TOTAUX GÉNÉRAUX: cells give 542, printed 540
  - sgt1917 Ecole Normale d'Institutrices : Elèves-maîtresses: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 32, printed 281
  - sgt1917 Ecole Normale d'Institutrices : Elèves-maîtresses: all cells vs TOTAUX GÉNÉRAUX: cells give 32, printed 281
  - sgt1917 Ecole Normale d'Institutrices : Ecole d'application: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 249, printed 0
  - sgt1917 Ecole Normale d'Institutrices : Ecole d'application: all cells vs TOTAUX GÉNÉRAUX: cells give 249, printed 0
  - sgt1917 female column 1 vs Totaux: cells give 104, printed 102
  - sgt1918 Lycée Carnot : Grand Lycée: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 764, printed 1239
  - sgt1918 Lycée Carnot : Grand Lycée: all cells vs TOTAUX GÉNÉRAUX: cells give 764, printed 1239
  - sgt1918 Lycée Carnot : Petit Lycée: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 475, printed 0
  - sgt1918 Lycée Carnot : Petit Lycée: all cells vs TOTAUX GÉNÉRAUX: cells give 475, printed 0
  - sgt1918 Collège Sadiki : Grand Collège: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 109, printed 357
  - sgt1918 Collège Sadiki : Grand Collège: all cells vs TOTAUX GÉNÉRAUX: cells give 109, printed 357
  - sgt1918 Collège Sadiki : Petit Collège: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 248, printed 0
  - sgt1918 Collège Sadiki : Petit Collège: all cells vs TOTAUX GÉNÉRAUX: cells give 248, printed 0
  - sgt1918 Ecole Normale d'Instituteurs : Elèves-maîtres: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 27, printed 169
  - sgt1918 Ecole Normale d'Instituteurs : Elèves-maîtres: all cells vs TOTAUX GÉNÉRAUX: cells give 27, printed 169
  - sgt1918 Ecole Normale d'Instituteurs : Elèves-mouderres: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 5, printed 0
  - sgt1918 Ecole Normale d'Instituteurs : Elèves-mouderres: all cells vs TOTAUX GÉNÉRAUX: cells give 5, printed 0
  - sgt1918 Ecole Normale d'Instituteurs : Ecole d'application: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 137, printed 0
  - sgt1918 Ecole Normale d'Instituteurs : Ecole d'application: all cells vs TOTAUX GÉNÉRAUX: cells give 137, printed 0
  - sgt1918 Ecole Normale d'Institutrices : Elèves-maîtresses: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 36, printed 307
  - sgt1918 Ecole Normale d'Institutrices : Elèves-maîtresses: all cells vs TOTAUX GÉNÉRAUX: cells give 36, printed 307
  - sgt1918 Ecole Normale d'Institutrices : Ecole d'application: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 271, printed 0
  - sgt1918 Ecole Normale d'Institutrices : Ecole d'application: all cells vs TOTAUX GÉNÉRAUX: cells give 271, printed 0
  - sgt1920 male column 1 vs Totaux: cells give 832, printed 736
  - sgt1920 male column 6 vs Totaux: cells give 2764, printed 2668
  - sgt1920 TOTAUX GÉNÉRAUX column vs Totaux: cells give 4074, printed 3978
  - sgt1921 male column 2 vs Totaux: cells give 454, printed 455
  - sgt1921 male column 3 vs Totaux: cells give 135, printed 137
  - sgt1921 male column 4 vs Totaux: cells give 55, printed 53
  - sgt1921 male column 5 vs Totaux: cells give 24, printed 23
  - sgt1922 Petit Lycée Jules-Ferry (1) girls: nationalities vs TOTAUX: cells give 502, printed 592
  - sgt1922 Petit Lycée Jules-Ferry (1): boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 592, printed 502
  - sgt1922 female column 6 vs Totaux: cells give 1501, printed 1411
  - sgt1933 male column 4 vs Totaux: cells give 12, printed 16
  - sgt1933 male column 5 vs Totaux: cells give 63, printed 59
  - sgt1934 Lycée Carnot girls: nationalities vs TOTAUX: cells give 5, printed 4
  - sgt1934 Lycée Carnot: boys + girls TOTAUX vs TOTAUX GÉNÉRAUX: cells give 2245, printed 2246
  - sgt1934 École Normale d'Instituteurs boys: nationalities vs TOTAUX: cells give 336, printed 335
  - sgt1934 École Normale d'Instituteurs: all cells vs TOTAUX GÉNÉRAUX: cells give 336, printed 335
  - sgt1934 male column 2 vs Totaux: cells give 631, printed 630
  - sgt1934 female column 6 vs Totaux: cells give 2191, printed 2192
  - sgt1935 previous-year column vs Totaux: cells give 6985, printed 6935
  - sgt1938 Collège de Sfax boys: nationalities vs TOTAUX: cells give 392, printed 362
  - sgt1938 Collège de Sfax: all cells vs TOTAUX GÉNÉRAUX: cells give 448, printed 418
  - sgt1938 Lycée Armand-Fallières, Tunis girls: nationalities vs TOTAUX: cells give 895, printed 892
  - sgt1938 Lycée Armand-Fallières, Tunis: all cells vs TOTAUX GÉNÉRAUX: cells give 895, printed 892
  - sgt1938 male column 0 vs Totaux: cells give 3853, printed 3823
  - sgt1938 female column 2 vs Totaux: cells give 752, printed 749

- Flagged cells: none.

## Cross-checks with other tables of the chapter

- 474 comparisons; equal: 471; different: 3.
  - sgt1934 previous-year Totaux vs population table: cells give 6685, printed 6985
  - sgt1935 'École Normale d'Institutrices' previous-year total vs sgt1934 total: cells give 682, printed 632
  - sgt1937 Totaux boys column 1 vs population table, établissements à personnalité civile: cells give 1743, printed 1748
