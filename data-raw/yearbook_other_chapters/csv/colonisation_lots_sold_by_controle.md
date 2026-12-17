# Ventes avec obligation d'installation : c) Répartition par contrôle civil des lots vendus de 1893 à 1922 (1923)

*Colonisation lots sold since 1893, by contrôle civil and type of lot: number and area.*

Source: *Statistique générale de la Tunisie*, chapter *Colonisation*, editions sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1915 (`bc6p06xjjwk`): p. 334, f178, p. 335, f178; sgt1916 (`bc6p06xk9vb`): p. 344, f184, p. 345, f184; sgt1917 (`bc6p06xm9zn`): p. 360, f191, p. 361, f191; sgt1918 (`bc6p06xkhhr`): p. 334, f178, p. 335, f178; sgt1919 (`bc6p06x1hp2`): p. 376, f199, p. 377, f199; sgt1920 (`bc6p06xn9c2`): p. 406, f215, p. 407, f215; sgt1921 (`bc6p06x1hnq`): p. 420, f221, p. 421, f221; sgt1922 (`bpt6k9105649x`): p. 420, f444, p. 421, f445; sgt1923 (`bpt6k9105649x`): p. 432, f934, p. 433, f935.

Transcriptions: `../transcribed/colonisation_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_colonisation.py build`.

Rows: 1515. Years: 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923.

Units: number of lots and hectares (`unit`); suggested value_type: mixed.

Printed once per edition (SPEC_ADDENDUM rule 5): every edition is kept (`census` = edition); the figures are the state at the edition date and are revised between editions.

## Columns

- `census`: edition the value is taken from (rule 4 tables: the latest edition printing that year)
- `table_id`: transcription section
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures (yearly lists) or the edition year (cumulative recapitulations: state at the edition date, period in `period_fr`)
- `period_fr`: period covered by the cumulative recapitulation, as printed in the title (e.g. `1893-1922`)
- `controle_civil`: contrôle civil as printed (`Territ. milit.` = territoires militaires; a ditto '—' is resolved to the line above; empty for a néant line)
- `lot_type`: `culture` (lots de culture / de colonisation), `suburban`, `urban_industrial`
- `lot_type_fr`: printed lot type
- `measure`: measure code (English)
- `measure_fr`: printed column heading
- `unit`: unit of `value`
- `value`: printed value (» = 0)
- `flag`: empty, or `row_realigned` (printed on the neighbouring line, stored on its own line)

Old layout printed only in sgt1922 and sgt1923 (chapter XIII); from sgt1924 the chapter is reorganised (installation / planting / urban lists, recapitulation by origin of the land) and this table is no longer printed. Printed total lines and total columns are checks only (not stored); » = 0.

f444|f445 (sgt1922) and f934|f935 (sgt1923), cumulative from 1893 to the edition year (`year` = edition year). Lots de culture areas are printed to the hectare (» in the ares column) except a few sgt1923 lines. The TOTAL columns (lots, area) are checked on every line and the TOTAL GÉNÉRAL line on every column. The sgt1923 totals equal the lots créés of its summary table.

Every failed check below was re-read on a native-resolution crop: the printed values are kept. sgt1923 Thala prints the line TOTAL area 1.446,89 for 1.353 + 82,23 + 10,66 = 1.445,89; the column totals agree with the lines, so the faulty figure is the printed line total (check only, not stored; sgt1922's Thala line adds up).

Survey of the whole chapter in every edition: `colonisation_survey.md`.

## Validation

- Checks against printed totals and identities: 423; passed: 323; failed: 100.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1915 p.334 (f178) soldcc Béja et annexe de Medjez-el-Bab: tot_n = cult_n + sub_n + urb_n: cells give 415, printed 430 (difference 15)
  - sgt1915 p.334 (f178) soldcc Béja et annexe de Medjez-el-Bab: tot_ha = cult_ha + sub_ha + urb_ha: cells give 27542.28, printed 28070.28 (difference 528.00)
  - sgt1915 p.334 (f178) soldcc Bizerte: tot_n = cult_n + sub_n + urb_n: cells give 176, printed 191 (difference 15)
  - sgt1915 p.334 (f178) soldcc Bizerte: tot_ha = cult_ha + sub_ha + urb_ha: cells give 6163.69, printed 6759.69 (difference 596.00)
  - sgt1915 p.334 (f178) soldcc Grombalia: tot_n = cult_n + sub_n + urb_n: cells give 104, printed 113 (difference 9)
  - sgt1915 p.334 (f178) soldcc Grombalia: tot_ha = cult_ha + sub_ha + urb_ha: cells give 6473.69, printed 6277.69 (difference -196.00)
  - sgt1915 p.334 (f178) soldcc Kairouan: tot_n = cult_n + sub_n + urb_n: cells give 84, printed 86 (difference 2)
  - sgt1915 p.334 (f178) soldcc Kairouan: tot_ha = cult_ha + sub_ha + urb_ha: cells give 7497.86, printed 15589.86 (difference 8092.00)
  - sgt1915 p.334 (f178) soldcc Le Kef et annexe de Téboursouk: tot_n = cult_n + sub_n + urb_n: cells give 117, printed 120 (difference 3)
  - sgt1915 p.334 (f178) soldcc Le Kef et annexe de Téboursouk: tot_ha = cult_ha + sub_ha + urb_ha: cells give 7894.87, printed 8067.87 (difference 173.00)
  - sgt1915 p.334 (f178) soldcc Sfax: tot_n = cult_n + sub_n + urb_n: cells give 69, printed 70 (difference 1)
  - sgt1915 p.334 (f178) soldcc Sfax: tot_ha = cult_ha + sub_ha + urb_ha: cells give 21.76, printed 22.76 (difference 1.00)
  - sgt1915 p.334 (f178) soldcc Souk-el-Arba et annexe de Tabarca: tot_n = cult_n + sub_n + urb_n: cells give 409, printed 422 (difference 13)
  - sgt1915 p.334 (f178) soldcc Souk-el-Arba et annexe de Tabarca: tot_ha = cult_ha + sub_ha + urb_ha: cells give 9872.58, printed 10080.58 (difference 208.00)
  - sgt1915 p.334 (f178) soldcc Sousse: tot_n = cult_n + sub_n + urb_n: cells give 52, printed 55 (difference 3)
  - sgt1915 p.334 (f178) soldcc Sousse: tot_ha = cult_ha + sub_ha + urb_ha: cells give 3940.00, printed 3943.00 (difference 3.00)
  - sgt1915 p.334 (f178) soldcc Thala: tot_n = cult_n + sub_n + urb_n: cells give 69, printed 70 (difference 1)
  - sgt1915 p.334 (f178) soldcc Thala: tot_ha = cult_ha + sub_ha + urb_ha: cells give 1355.89, printed 1356.89 (difference 1.00)
  - sgt1915 p.334 (f178) soldcc Tunis et annexe de Zaghouan: tot_n = cult_n + sub_n + urb_n: cells give 964, printed 983 (difference 19)
  - sgt1915 p.334 (f178) soldcc Tunis et annexe de Zaghouan: tot_ha = cult_ha + sub_ha + urb_ha: cells give 30240.67, printed 31290.67 (difference 1050.00)
  - sgt1915 p.334 (f178) soldcc cult_ha: TOTAL = sum of the lines: cells give 101159, printed 100859 (difference -300)
  - sgt1915 p.334 (f178) soldcc urb_ha: TOTAL = sum of the lines: cells give 218.55, printed 215.55 (difference -3.00)
  - sgt1916 p.344 (f184) soldcc Béja et annexe de Medjez-el-Bab: tot_n = cult_n + sub_n + urb_n: cells give 432, printed 449 (difference 17)
  - sgt1916 p.344 (f184) soldcc Béja et annexe de Medjez-el-Bab: tot_ha = cult_ha + sub_ha + urb_ha: cells give 26252.77, printed 28275.77 (difference 2023.00)
  - sgt1916 p.344 (f184) soldcc Bizerte: tot_n = cult_n + sub_n + urb_n: cells give 194, printed 211 (difference 17)
  - sgt1916 p.344 (f184) soldcc Bizerte: tot_ha = cult_ha + sub_ha + urb_ha: cells give 5670.54, printed 6924.54 (difference 1254.00)
  - sgt1916 p.344 (f184) soldcc Grombalia: tot_n = cult_n + sub_n + urb_n: cells give 108, printed 117 (difference 9)
  - sgt1916 p.344 (f184) soldcc Grombalia: tot_ha = cult_ha + sub_ha + urb_ha: cells give 6171.07, printed 6278.07 (difference 107.00)
  - sgt1916 p.344 (f184) soldcc Kairouan: tot_n = cult_n + sub_n + urb_n: cells give 157, printed 159 (difference 2)
  - sgt1916 p.344 (f184) soldcc Kairouan: tot_ha = cult_ha + sub_ha + urb_ha: cells give 7505, printed 15597 (difference 8092)
  - sgt1916 p.344 (f184) soldcc Le Kef et annexe de Téboursouk: tot_n = cult_n + sub_n + urb_n: cells give 185, printed 190 (difference 5)
  - sgt1916 p.344 (f184) soldcc Le Kef et annexe de Téboursouk: tot_ha = cult_ha + sub_ha + urb_ha: cells give 6883.97, printed 8073.97 (difference 1190.00)
  - sgt1916 p.344 (f184) soldcc Sfax: tot_n = cult_n + sub_n + urb_n: cells give 227, printed 228 (difference 1)
  - sgt1916 p.344 (f184) soldcc Sfax: tot_ha = cult_ha + sub_ha + urb_ha: cells give 141.15, printed 142.15 (difference 1.00)
  - sgt1916 p.344 (f184) soldcc Souk-el-Arba et annexe de Tabarka: tot_n = cult_n + sub_n + urb_n: cells give 563, printed 576 (difference 13)
  - sgt1916 p.344 (f184) soldcc Souk-el-Arba et annexe de Tabarka: tot_ha = cult_ha + sub_ha + urb_ha: cells give 9907.90, printed 10115.90 (difference 208.00)
  - sgt1916 p.344 (f184) soldcc Sousse: tot_n = cult_n + sub_n + urb_n: cells give 54, printed 57 (difference 3)
  - sgt1916 p.344 (f184) soldcc Sousse: tot_ha = cult_ha + sub_ha + urb_ha: cells give 3940.03, printed 3943.03 (difference 3.00)
  - sgt1916 p.344 (f184) soldcc Thala: tot_n = cult_n + sub_n + urb_n: cells give 131, printed 132 (difference 1)
  - sgt1916 p.344 (f184) soldcc Thala: tot_ha = cult_ha + sub_ha + urb_ha: cells give 1405.10, printed 1406.10 (difference 1.00)
  - sgt1916 p.344 (f184) soldcc Tunis et annexe de Zaghouan: tot_n = cult_n + sub_n + urb_n: cells give 998, printed 1018 (difference 20)
  - sgt1916 p.344 (f184) soldcc Tunis et annexe de Zaghouan: tot_ha = cult_ha + sub_ha + urb_ha: cells give 29803.22, printed 31401.22 (difference 1598.00)
  - sgt1917 p.360 (f191) soldcc Béja et annexe de Medjez-el-Bab: tot_n = cult_n + sub_n + urb_n: cells give 434, printed 451 (difference 17)
  - sgt1917 p.360 (f191) soldcc Béja et annexe de Medjez-el-Bab: tot_ha = cult_ha + sub_ha + urb_ha: cells give 26712.97, printed 28298.97 (difference 1586.00)
  - sgt1917 p.360 (f191) soldcc Bizerte: tot_n = cult_n + sub_n + urb_n: cells give 198, printed 216 (difference 18)
  - sgt1917 p.360 (f191) soldcc Bizerte: tot_ha = cult_ha + sub_ha + urb_ha: cells give 5674.54, printed 7114.54 (difference 1440.00)
  - sgt1917 p.360 (f191) soldcc Grombalia: tot_n = cult_n + sub_n + urb_n: cells give 108, printed 118 (difference 10)
  - sgt1917 p.360 (f191) soldcc Grombalia: tot_ha = cult_ha + sub_ha + urb_ha: cells give 6171.07, printed 6280.07 (difference 109.00)
  - sgt1917 p.360 (f191) soldcc Kairouan: tot_n = cult_n + sub_n + urb_n: cells give 157, printed 159 (difference 2)
  - sgt1917 p.360 (f191) soldcc Kairouan: tot_ha = cult_ha + sub_ha + urb_ha: cells give 7505, printed 15597 (difference 8092)
  - sgt1917 p.360 (f191) soldcc Le Kef et annexe de Téboursouk: tot_n = cult_n + sub_n + urb_n: cells give 185, printed 195 (difference 10)
  - sgt1917 p.360 (f191) soldcc Le Kef et annexe de Téboursouk: tot_ha = cult_ha + sub_ha + urb_ha: cells give 6883.97, printed 8079.97 (difference 1196.00)
  - sgt1917 p.360 (f191) soldcc Sfax: tot_n = cult_n + sub_n + urb_n: cells give 231, printed 232 (difference 1)
  - sgt1917 p.360 (f191) soldcc Sfax: tot_ha = cult_ha + sub_ha + urb_ha: cells give 143.06, printed 144.06 (difference 1.00)
  - sgt1917 p.360 (f191) soldcc Souk-el-Arba et annexe de Tabarka: tot_n = cult_n + sub_n + urb_n: cells give 567, printed 586 (difference 19)
  - sgt1917 p.360 (f191) soldcc Souk-el-Arba et annexe de Tabarka: tot_ha = cult_ha + sub_ha + urb_ha: cells give 9908.26, printed 10116.26 (difference 208.00)
  - sgt1917 p.360 (f191) soldcc Sousse: tot_n = cult_n + sub_n + urb_n: cells give 54, printed 57 (difference 3)
  - sgt1917 p.360 (f191) soldcc Sousse: tot_ha = cult_ha + sub_ha + urb_ha: cells give 3940.03, printed 3943.03 (difference 3.00)
  - sgt1917 p.360 (f191) soldcc Thala: tot_n = cult_n + sub_n + urb_n: cells give 144, printed 145 (difference 1)
  - sgt1917 p.360 (f191) soldcc Thala: tot_ha = cult_ha + sub_ha + urb_ha: cells give 1407.55, printed 1408.55 (difference 1.00)
  - sgt1917 p.360 (f191) soldcc Tunis et annexe de Zaghouan: tot_n = cult_n + sub_n + urb_n: cells give 1005, printed 1025 (difference 20)
  - sgt1917 p.360 (f191) soldcc Tunis et annexe de Zaghouan: tot_ha = cult_ha + sub_ha + urb_ha: cells give 29936.69, printed 31534.69 (difference 1598.00)
  - sgt1917 p.360 (f191) soldcc iso_n: TOTAL = sum of the lines: cells give 98, printed 92 (difference -6)
  - sgt1917 p.360 (f191) soldcc soc_ha: TOTAL = sum of the lines: cells give 10274, printed 9674 (difference -600)
  - sgt1917 p.360 (f191) soldcc tot_n: TOTAL = sum of the lines: cells give 4490, printed 4484 (difference -6)
  - sgt1918 p.334 (f178) soldcc Béja et annexe de Medjez-el-Bab: tot_n = cult_n + sub_n + urb_n: cells give 444, printed 461 (difference 17)
  - sgt1918 p.334 (f178) soldcc Béja et annexe de Medjez-el-Bab: tot_ha = cult_ha + sub_ha + urb_ha: cells give 27417.17, printed 29002.47 (difference 1585.30)
  - sgt1918 p.334 (f178) soldcc Bizerte: tot_n = cult_n + sub_n + urb_n: cells give 202, printed 220 (difference 18)
  - sgt1918 p.334 (f178) soldcc Bizerte: tot_ha = cult_ha + sub_ha + urb_ha: cells give 5687.16, printed 7127.16 (difference 1440.00)
  - sgt1918 p.334 (f178) soldcc Grombalia: tot_n = cult_n + sub_n + urb_n: cells give 111, printed 118 (difference 7)
  - sgt1918 p.334 (f178) soldcc Grombalia: tot_ha = cult_ha + sub_ha + urb_ha: cells give 6171.07, printed 6280.07 (difference 109.00)
  - sgt1918 p.334 (f178) soldcc Kairouan: tot_n = cult_n + sub_n + urb_n: cells give 157, printed 159 (difference 2)
  - sgt1918 p.334 (f178) soldcc Kairouan: tot_ha = cult_ha + sub_ha + urb_ha: cells give 7505, printed 15597 (difference 8092)
  - sgt1918 p.334 (f178) soldcc Le Kef et annexe de Téboursouk: tot_n = cult_n + sub_n + urb_n: cells give 185, printed 195 (difference 10)
  - sgt1918 p.334 (f178) soldcc Le Kef et annexe de Téboursouk: tot_ha = cult_ha + sub_ha + urb_ha: cells give 6883.97, printed 8079.97 (difference 1196.00)
  - sgt1918 p.334 (f178) soldcc Sfax: tot_n = cult_n + sub_n + urb_n: cells give 233, printed 234 (difference 1)
  - sgt1918 p.334 (f178) soldcc Sfax: tot_ha = cult_ha + sub_ha + urb_ha: cells give 144.37, printed 145.37 (difference 1.00)
  - sgt1918 p.334 (f178) soldcc Souk-el-Arba et annexe de Tabarka: tot_n = cult_n + sub_n + urb_n: cells give 573, printed 586 (difference 13)
  - sgt1918 p.334 (f178) soldcc Souk-el-Arba et annexe de Tabarka: tot_ha = cult_ha + sub_ha + urb_ha: cells give 10005.74, printed 10213.74 (difference 208.00)
  - sgt1918 p.334 (f178) soldcc Sousse: tot_n = cult_n + sub_n + urb_n: cells give 54, printed 57 (difference 3)
  - sgt1918 p.334 (f178) soldcc Sousse: tot_ha = cult_ha + sub_ha + urb_ha: cells give 3940.03, printed 3943.03 (difference 3.00)
  - sgt1918 p.334 (f178) soldcc Thala: tot_n = cult_n + sub_n + urb_n: cells give 151, printed 152 (difference 1)
  - sgt1918 p.334 (f178) soldcc Thala: tot_ha = cult_ha + sub_ha + urb_ha: cells give 1429.22, printed 1430.22 (difference 1.00)
  - sgt1918 p.334 (f178) soldcc Tunis et annexe de Zaghouan: tot_n = cult_n + sub_n + urb_n: cells give 1021, printed 1041 (difference 20)
  - sgt1918 p.334 (f178) soldcc Tunis et annexe de Zaghouan: tot_ha = cult_ha + sub_ha + urb_ha: cells give 30051.56, printed 31649.56 (difference 1598.00)
  - sgt1918 p.334 (f178) soldcc sub_p: TOTAL = sum of the lines: cells give 321934, printed 321679 (difference -255)
  - sgt1918 p.334 (f178) soldcc urb_n: TOTAL = sum of the lines: cells give 2544, printed 2541 (difference -3)
  - sgt1918 p.334 (f178) soldcc urb_p: TOTAL = sum of the lines: cells give 845157, printed 845127 (difference -30)
  - sgt1918 p.334 (f178) soldcc iso_n: TOTAL = sum of the lines: cells give 122, printed 92 (difference -30)
  - sgt1918 p.334 (f178) soldcc iso_p: TOTAL = sum of the lines: cells give 840809, printed 840509 (difference -300)
  - sgt1918 p.334 (f178) soldcc tot_ha: TOTAL = sum of the lines: cells give 114306.64, printed 114307.34 (difference 0.70)
  - sgt1918 p.334 (f178) soldcc tot_p: TOTAL = sum of the lines: cells give 17429703, printed 17497703 (difference 68000)
  - sgt1919 p.376 (f199) soldcc Béja: tot_n = cult_n + sub_n + urb_n: cells give 172, printed 173 (difference 1)
  - sgt1919 p.376 (f199) soldcc Béja: tot_ha = cult_ha + sub_ha + urb_ha: cells give 7744.60, printed 8779.60 (difference 1035.00)
  - sgt1919 p.376 (f199) soldcc Kairouan: tot_n = cult_n + sub_n + urb_n: cells give 159, printed 160 (difference 1)
  - sgt1919 p.376 (f199) soldcc Kairouan: tot_ha = cult_ha + sub_ha + urb_ha: cells give 7506.37, printed 15597.37 (difference 8091.00)
  - sgt1919 p.376 (f199) soldcc Tunis: tot_n = cult_n + sub_n + urb_n: cells give 1004, printed 1005 (difference 1)
  - sgt1919 p.376 (f199) soldcc Tunis: tot_ha = cult_ha + sub_ha + urb_ha: cells give 29759.84, printed 30307.84 (difference 548.00)
  - sgt1923 p.432 (f934) soldcc Thala: tot_ha = cult_ha + sub_ha + urb_ha: cells give 1445.89, printed 1446.89 (difference 1.00)
  - sgt1923 p.432 (f934) soldcc tot_ha: TOTAL = sum of the lines: cells give 177732.87, printed 177731.87 (difference -1.00)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: none.

## Image versus OCR

- Read cell by cell on the page images (6 printings): sgt1918 f178, sgt1919 f199, sgt1920 f215, sgt1921 f221, sgt1922 f444, sgt1923 f934.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (3 printings): sgt1915 f178, sgt1916 f184, sgt1917 f191.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
