# Consommation : animaux abattus

*Consumption: animals slaughtered, by commune.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1931, sgt1932, sgt1934, sgt1935, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1918 (`bc6p06xkhhr`): p. 296, f159, p. 297, f159; sgt1919 (`bc6p06x1hp2`): p. 340, f181, p. 341, f181; sgt1920 (`bc6p06xn9c2`): p. 368, f196, p. 369, f196; sgt1921 (`bc6p06x1hnq`): p. 380, f201, p. 381, f201, p. 382, f202, p. 383, f202; sgt1922 (`bpt6k9105649x`): p. 380, f404, p. 381, f405, p. 382, f406, p. 383, f407; sgt1923 (`bpt6k9105649x`): p. 392, f894, p. 393, f895, p. 394, f896, p. 395, f897; sgt1924 (`bpt6k9105649x`): p. 408, f1398, p. 409, f1399, p. 410, f1400, p. 411, f1401; sgt1925 (`bpt6k9105650k`): p. 442, f466, p. 443, f467, p. 444, f468, p. 445, f469; sgt1926 (`bpt6k9105650k`): p. 412, f976, p. 413, f977, p. 414, f978, p. 415, f979; sgt1927 (`bpt6k91056510`): p. 410, f438, p. 411, f439, p. 412, f440, p. 413, f441; sgt1931 (`bc6p06z32h3`): p. 426, f339, p. 427, f339, p. 428, f340, p. 429, f340; sgt1932 (`bc6p06xpg03`): p. 416, f222, p. 417, f222; sgt1934 (`bc6p06xk6pp`): p. 252, f139, p. 253, f139; sgt1935 (`bpt6k9105653t`): p. 252, f272, p. 253, f273; sgt1937 (`bc6p06xjj40`): p. 124, f65, p. 125, f65; sgt1938 (`bc6p06xkf8q`): p. 126, f66, p. 127, f66; sgt1939 (`bpt6k9105739w`): p. 124, f130, p. 125, f131.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 5076. Years: 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1931, 1932, 1933, 1935, 1936, 1938, 1939.

Unit: head (number of animals), as printed. value_type: count.

Selection: each edition prints a single year; no overlap.

## Columns

- `census`: edition (each prints one year; no overlap)
- `table_id`: `slaughter` (Consommation : animaux abattus)
- `gallica_ark`: Gallica volume ark
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: reference year of the edition (not printed: 1922 to 1927)
- `commune`: commune as printed in that edition
- `species`: `cattle`, `calves`, `sheep`, `goats`, `pigs`, `horses` (sgt1924-1927), `camels`, `other`
- `species_fr`: column heading as printed
- `measure`: `animals_slaughtered`
- `measure_fr`: animaux abattus
- `unit`: `head`
- `value`: number of animals as printed (» stored as 0); empty when the slaughter dues were farmed out or not yet instituted
- `flag`: empty, `not_applicable`, `row_realigned` or `total_mismatch` (see notes)

Animals slaughtered, by commune and species, one year per edition (the reference year, not printed). The table runs over two spreads (A reporter / Report); the TOTAUX column and line and the A reporter / Report lines are not stored, they were used as checks. Footnote (1) in sgt1922 and sgt1923 (translated): animals slaughtered outside the centres constituted as communes are not included.

Columns: sgt1922 and sgt1923 print seven species (bœufs ou vaches, veaux, moutons, chèvres, porcs, chameaux, autres); sgt1924 adds *chevaux, mulets* and prints *moutons, agneaux* and *chèvres, chevreaux*. Communes as printed in each edition (sgt1924 writes *Ariana (L')*, *El-Hamma*, *Le Kef*, *La Marsa*, *Zazhouan* [sic] ...; sgt1923 prints Souk-el-Arba before Soliman). sgt1925-1927 print the eight species of sgt1924 under the same headings; their commune lists change slightly (sgt1925 reorders a few communes; sgt1926 drops Le Kram, prints *Kalaa-Kebira* and *Zaghouan*, and gives figures for Medjez-el-Bab; sgt1927 adds Sbeïtla and drops Aïn-Draham, Le Kram and Le Krib). No English translation or harmonisation of commune names is attempted. Footnotes of sgt1926-1927 (translated): Aïn-Draham, dues levied at 6 francs per kilogram of meat slaughtered; the total could not be given by the commune (sgt1926 Aïn-Draham, sgt1927 Bardo: TOTAUX cell », not stored); Bizerte, the *autres* column includes young bulls and heifers, the *porcs* column wild boars. sgt1925 Tunis *autres* is printed *205 (ânes)* (donkeys).

Not applicable: sgt1923 Ksour-Essaf and Medjez-el-Bab (*Droits affermés*: slaughter dues farmed out) and Maharès (*Taxe instituée en 1924*); sgt1924 Medjez-el-Bab (*Droits d'abatage affermés*): stored empty with `not_applicable`. sgt1924 Souk-el-Arba total printed *10.358 et 829 kig. viande foraine* (829 kg of meat brought in from outside; not stored).

sgt1924: the bœufs of Tunis and Tozeur are printed 228 and 37.622, evidently interchanged (the two row totals, 231.499 and 7.977, agree only with the swap); stored realigned, flagged `row_realigned`.

Explanation of the failed checks (every cell concerned re-read on native-resolution crops). sgt1922: Bizerte prints total 23.799 for lines summing to 27.399, and the A reporter line prints chèvres 68.683 and total 246.632 where the lines give 67.783 and 245.732; the TOTAUX line agrees with the lines (the Report line repeats the misprinted A reporter, hence the second-spread failures of 900). Totals only, nothing stored is affected. sgt1923: Sfax pigs printed 203; the Sfax total (62.067) and the pigs TOTAUX (5.670) both need 208, so the cell is flagged `total_mismatch` (printed value kept). The moutons TOTAUX (379.833) and the grand total (668.683) are 10 below the lines; no single cell could be located (the moutons column lies against the binding but every figure is legible). sgt1924: several lines do not add to their printed totals (Ferryville +6, Foum-Tatahouine -11, Souk-el-Arba -7, Teboursouk +9) and the A reporter / TOTAUX lines differ from the column sums (moutons, chameaux, total on the first spread; bœufs 18.009 lower, veaux 100 lower, chèvres and porcs slightly higher on the second). The printed TOTAUX line is consistent with itself (the species add to 704.508 within one unit), so it was evidently set from different figures than the lines; the cells stand as printed and nothing is flagged. sgt1925 (every row concerned re-read on 2x zooms of f466-469): Bizerte prints total 26.909 for species summing to 14.697 (the moutons 1.350 are clear; a dropped figure of about 13.562 would close it but cannot be located); Gafsa 9.970 for 9.976, Soliman 4.980 for 5.090, Souk-el-Khemis 6.550 for 6.546; the A reporter moutons (110.969) exceed the first-spread lines by 365, an excess not carried into the TOTAUX moutons (429.315, 365 below the lines + Report); TOTAUX bœufs 60.031 and grand total 702.509 differ from the lines by +100 and -100. sgt1926 (re-read on zoomed crops of f976-979): row totals differ from their species at Ben-Gardane (+800), Béja (+4.000), Djemmal (+30), Feriana (+14), Kalaa-Kebira (-3), Le Krib (-1) and Menzel-bou-Zelfa (+1); A reporter moutons +31; TOTAUX veaux +1 and grand total -4.809. Sidi-bou-Saïd bœufs: first digit a broken sort, read 385, which closes both the row and the column. sgt1927 (re-read on 1.6-3x crops of f438-441, the Gallica OCR agreeing): row totals differ at Ariana (-2), Bizerte (-20), El-Djem (+1), Gafsa (-1.000), Kalaa-Kebira (+100), Le Kef (+3), Maharès (-1), Mahdia (-10), Mateur (+30), Maxula-Radès (-2) and Sousse (-4); the A reporter line differs from the first-spread columns (bœufs -101, veaux -2, chèvres -101, total +90) and its moutons 122.593 are carried as 122.595; the TOTAUX line differs from lines + Report on bœufs (+96), veaux (+5), moutons (-22), chèvres (+402), porcs (-102) and the grand total (+2.850). In all three editions the printed table carries several errors per column, so no single cell is located and nothing is flagged; totals are not stored.

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 873; passed: 771; failed: 102.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1918 f159 Tébourba: total = sum of species: cells give 3133, printed 3138 (difference 5)
  - sgt1918 f159 Totaux pigs = lines: cells give 8248, printed 8253 (difference 5)
  - sgt1919 f181 Totaux goats = lines: cells give 146403, printed 126403 (difference -20000)
  - sgt1921 f202 Totaux total = lines + Report: cells give 698293, printed 699293 (difference 1000)
  - sgt1922 f404 Bizerte: total = sum of species: cells give 27399, printed 23799 (difference -3600)
  - sgt1922 f404 A reporter goats = lines: cells give 67783, printed 68683 (difference 900)
  - sgt1922 f404 A reporter total = lines: cells give 242132, printed 246632 (difference 4500)
  - sgt1922 f406 Totaux goats = lines + Report: cells give 175007, printed 174107 (difference -900)
  - sgt1922 f406 Totaux total = lines + Report: cells give 775487, printed 774587 (difference -900)
  - sgt1923 f896 Sfax: total = sum of species: cells give 62062, printed 62067 (difference 5)
  - sgt1923 f896 Totaux sheep = lines + Report: cells give 379843, printed 379833 (difference -10)
  - sgt1923 f896 Totaux pigs = lines + Report: cells give 5665, printed 5670 (difference 5)
  - sgt1923 f896 Totaux total = lines + Report: cells give 668693, printed 668683 (difference -10)
  - sgt1924 f1398 Ferryville: total = sum of species: cells give 5803, printed 5797 (difference -6)
  - sgt1924 f1398 Foum-Tatahouine: total = sum of species: cells give 13574, printed 13585 (difference 11)
  - sgt1924 f1398 A reporter sheep = lines: cells give 133590, printed 133600 (difference 10)
  - sgt1924 f1398 A reporter camels = lines: cells give 876, printed 877 (difference 1)
  - sgt1924 f1398 A reporter total = lines: cells give 239261, printed 239267 (difference 6)
  - sgt1924 f1400 Souk-el-Arba: total = sum of species: cells give 10351, printed 10358 (difference 7)
  - sgt1924 f1400 Teboursouk: total = sum of species: cells give 8476, printed 8467 (difference -9)
  - sgt1924 f1400 Totaux cattle = lines + Report: cells give 71362, printed 53353 (difference -18009)
  - sgt1924 f1400 Totaux calves = lines + Report: cells give 8997, printed 8897 (difference -100)
  - sgt1924 f1400 Totaux goats = lines + Report: cells give 184916, printed 184926 (difference 10)
  - sgt1924 f1400 Totaux pigs = lines + Report: cells give 5053, printed 5056 (difference 3)
  - sgt1924 f1400 Totaux total = lines + Report: cells give 722603, printed 704508 (difference -18095)
  - sgt1925 f466 Bizerte: total = sum of species: cells give 14697, printed 26909 (difference 12212)
  - sgt1925 f466 Gafsa: total = sum of species: cells give 9976, printed 9970 (difference -6)
  - sgt1925 f466 A reporter sheep = lines: cells give 110604, printed 110969 (difference 365)
  - sgt1925 f468 Soliman: total = sum of species: cells give 5090, printed 4980 (difference -110)
  - sgt1925 f468 Souk-el-Khemis: total = sum of species: cells give 6546, printed 6550 (difference 4)
  - sgt1925 f468 Totaux cattle = lines + Report: cells give 59931, printed 60031 (difference 100)
  - sgt1925 f468 Totaux sheep = lines + Report: cells give 429680, printed 429315 (difference -365)
  - sgt1925 f468 Totaux total = lines + Report: cells give 702609, printed 702509 (difference -100)
  - sgt1926 f976 Ben-Gardane: total = sum of species: cells give 12318, printed 13118 (difference 800)
  - sgt1926 f976 Béja: total = sum of species: cells give 21511, printed 25511 (difference 4000)
  - sgt1926 f976 Djemmal: total = sum of species: cells give 9551, printed 9581 (difference 30)
  - sgt1926 f976 Feriana: total = sum of species: cells give 1701, printed 1715 (difference 14)
  - sgt1926 f976 Kalaa-Kebira: total = sum of species: cells give 4170, printed 4167 (difference -3)
  - sgt1926 f976 Le Krib: total = sum of species: cells give 2035, printed 2034 (difference -1)
  - sgt1926 f976 A reporter sheep = lines: cells give 116246, printed 116277 (difference 31)
  - sgt1926 f978 Menzel-bou-Zelfa: total = sum of species: cells give 5664, printed 5665 (difference 1)
  - sgt1926 f978 Totaux calves = lines + Report: cells give 3274, printed 3275 (difference 1)
  - sgt1926 f978 Totaux total = lines + Report: cells give 674992, printed 670183 (difference -4809)
  - sgt1927 f438 Ariana (L'): total = sum of species: cells give 1635, printed 1633 (difference -2)
  - sgt1927 f438 Bizerte: total = sum of species: cells give 19811, printed 19791 (difference -20)
  - sgt1927 f438 El-Djem: total = sum of species: cells give 4000, printed 4001 (difference 1)
  - sgt1927 f438 Gafsa: total = sum of species: cells give 9374, printed 8374 (difference -1000)
  - sgt1927 f438 Kalaa-Kebira: total = sum of species: cells give 4870, printed 4970 (difference 100)
  - sgt1927 f438 Le Kef: total = sum of species: cells give 17853, printed 17856 (difference 3)
  - sgt1927 f438 Maharès: total = sum of species: cells give 252, printed 251 (difference -1)
  - sgt1927 f438 Mahdia: total = sum of species: cells give 4659, printed 4649 (difference -10)
  - sgt1927 f438 A reporter cattle = lines: cells give 12431, printed 12330 (difference -101)
  - sgt1927 f438 A reporter calves = lines: cells give 1331, printed 1329 (difference -2)
  - sgt1927 f438 A reporter goats = lines: cells give 81362, printed 81261 (difference -101)
  - sgt1927 f438 A reporter total = lines: cells give 217590, printed 217680 (difference 90)
  - sgt1927 f440 Mateur: total = sum of species: cells give 11104, printed 11134 (difference 30)
  - sgt1927 f440 Maxula-Radès: total = sum of species: cells give 1351, printed 1349 (difference -2)
  - sgt1927 f440 Sousse: total = sum of species: cells give 28996, printed 28992 (difference -4)
  - sgt1927 f440 Totaux cattle = lines + Report: cells give 49323, printed 49419 (difference 96)
  - sgt1927 f440 Totaux calves = lines + Report: cells give 6455, printed 6460 (difference 5)
  - sgt1927 f440 Totaux sheep = lines + Report: cells give 385351, printed 385329 (difference -22)
  - sgt1927 f440 Totaux goats = lines + Report: cells give 235915, printed 236317 (difference 402)
  - sgt1927 f440 Totaux pigs = lines + Report: cells give 7517, printed 7415 (difference -102)
  - sgt1927 f440 Totaux total = lines + Report: cells give 685286, printed 688136 (difference 2850)
  - sgt1931 f340 Menzel-Temime: total = sum of species: cells give 10246, printed 10247 (difference 1)
  - sgt1931 f340 Souk-el-Khemis: total = sum of species: cells give 8053, printed 8047 (difference -6)
  - sgt1931 f340 Total cattle = lines: cells give 57914, printed 77345 (difference 19431)
  - sgt1931 f340 Total calves = lines: cells give 5765, printed 7788 (difference 2023)
  - sgt1931 f340 Total sheep = lines: cells give 344016, printed 473362 (difference 129346)
  - sgt1931 f340 Total goats = lines: cells give 75257, printed 177486 (difference 102229)
  - sgt1931 f340 Total pigs = lines: cells give 6828, printed 9054 (difference 2226)
  - sgt1931 f340 Total horses = lines: cells give 1396, printed 1455 (difference 59)
  - sgt1931 f340 Total camels = lines: cells give 584, printed 1230 (difference 646)
  - sgt1931 f340 Total other = lines: cells give 179, printed 3399 (difference 3220)
  - sgt1931 f340 Total total = lines: cells give 491934, printed 751119 (difference 259185)
  - sgt1932 f222 Ghardimaou: total = sum of species: cells give 4108, printed 4109 (difference 1)
  - sgt1932 f222 Hammam-Lif: total = sum of species: cells give 5202, printed 5302 (difference 100)
  - sgt1932 f222 Sfax: total = sum of species: cells give 79821, printed 79824 (difference 3)
  - sgt1932 f222 Thala: total = sum of species: cells give 8058, printed 7958 (difference -100)
  - sgt1932 f222 Tunis: total = sum of species: cells give 594722, printed 325729 (difference -268993)
  - sgt1932 f222 Totaux cattle = lines: cells give 88054, printed 62945 (difference -25109)
  - sgt1932 f222 Totaux calves = lines: cells give 13939, printed 13767 (difference -172)
  - sgt1932 f222 Totaux sheep = lines: cells give 607703, printed 300937 (difference -306766)
  - sgt1932 f222 Totaux goats = lines: cells give 420355, printed 205562 (difference -214793)
  - sgt1932 f222 Totaux pigs = lines: cells give 9609, printed 7102 (difference -2507)
  - sgt1932 f222 Totaux horses = lines: cells give 958, printed 898 (difference -60)
  - sgt1932 f222 Totaux camels = lines: cells give 1329, printed 539 (difference -790)
  - sgt1932 f222 Totaux other = lines: cells give 5072, printed 854 (difference -4218)
  - sgt1932 f222 Totaux total = lines: cells give 878030, printed 592154 (difference -285876)
  - sgt1933 f141 Totaux sheep = lines: cells give 728239, printed 782011 (difference 53772)
  - sgt1934 f139 Totaux sheep = lines: cells give 728239, printed 782011 (difference 53772)
  - sgt1935 f272 Totaux sheep = lines: cells give 297470, printed 328056 (difference 30586)
  - sgt1936 f153 Bizerte: total = sum of species: cells give 32277, printed 32272 (difference -5)
  - sgt1936 f153 Sfax: total = sum of species: cells give 73896, printed 73897 (difference 1)
  - sgt1936 f153 Totaux cattle = lines: cells give 89399, printed 89595 (difference 196)
  - sgt1936 f153 Totaux sheep = lines: cells give 802800, printed 835967 (difference 33167)
  - sgt1937 f65 Bizerte: total = sum of species: cells give 32277, printed 32272 (difference -5)
  - sgt1937 f65 Sfax: total = sum of species: cells give 73896, printed 73897 (difference 1)
  - sgt1937 f65 Totaux cattle = lines: cells give 89399, printed 89595 (difference 196)
  - sgt1937 f65 Totaux sheep = lines: cells give 802800, printed 835967 (difference 33167)
  - sgt1938 f66 Totaux cattle = lines: cells give 90564, printed 94221 (difference 3657)
  - sgt1939 f130 Totaux cattle = lines: cells give 140779, printed 158448 (difference 17669)

- Overlapping printings: 96 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: not_applicable: 52, row_realigned: 2, total_mismatch: 1.

  - sgt1923 p.392 1923 Ksour-Essaf / cattle / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.392 1923 Ksour-Essaf / calves / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.392 1923 Ksour-Essaf / sheep / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.393 1923 Ksour-Essaf / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.393 1923 Ksour-Essaf / pigs / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.393 1923 Ksour-Essaf / camels / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.393 1923 Ksour-Essaf / other / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.392 1923 Maharès / cattle / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.392 1923 Maharès / calves / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.392 1923 Maharès / sheep / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.393 1923 Maharès / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.393 1923 Maharès / pigs / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.393 1923 Maharès / camels / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.393 1923 Maharès / other / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.394 1923 Medjez-el-Bab / cattle / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.394 1923 Medjez-el-Bab / calves / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.394 1923 Medjez-el-Bab / sheep / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.395 1923 Medjez-el-Bab / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.395 1923 Medjez-el-Bab / pigs / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.395 1923 Medjez-el-Bab / camels / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.395 1923 Medjez-el-Bab / other / animals_slaughtered / head = NA (not_applicable)
  - sgt1923 p.395 1923 Sfax / pigs / animals_slaughtered / head = 203 (total_mismatch)
  - sgt1924 p.410 1924 Medjez-el-Bab / cattle / animals_slaughtered / head = NA (not_applicable)
  - sgt1924 p.410 1924 Medjez-el-Bab / calves / animals_slaughtered / head = NA (not_applicable)
  - sgt1924 p.410 1924 Medjez-el-Bab / sheep / animals_slaughtered / head = NA (not_applicable)
  - sgt1924 p.411 1924 Medjez-el-Bab / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1924 p.411 1924 Medjez-el-Bab / pigs / animals_slaughtered / head = NA (not_applicable)
  - sgt1924 p.411 1924 Medjez-el-Bab / horses / animals_slaughtered / head = NA (not_applicable)
  - sgt1924 p.411 1924 Medjez-el-Bab / camels / animals_slaughtered / head = NA (not_applicable)
  - sgt1924 p.411 1924 Medjez-el-Bab / other / animals_slaughtered / head = NA (not_applicable)
  - sgt1924 p.410 1924 Tunis / cattle / animals_slaughtered / head = 37622 (row_realigned)
  - sgt1924 p.410 1924 Tozeur / cattle / animals_slaughtered / head = 228 (row_realigned)
  - sgt1931 p.427 1931 Krib (Le) / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1931 p.429 1931 Menzel-bou-Zelfa / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1931 p.429 1931 Tunis / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1932 p.416 1932 Marsa (La) / cattle / animals_slaughtered / head = NA (not_applicable)
  - sgt1932 p.416 1932 Marsa (La) / calves / animals_slaughtered / head = NA (not_applicable)
  - sgt1932 p.416 1932 Marsa (La) / sheep / animals_slaughtered / head = NA (not_applicable)
  - sgt1932 p.417 1932 Marsa (La) / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1932 p.417 1932 Marsa (La) / pigs / animals_slaughtered / head = NA (not_applicable)
  - sgt1932 p.417 1932 Marsa (La) / horses / animals_slaughtered / head = NA (not_applicable)
  - sgt1932 p.417 1932 Marsa (La) / camels / animals_slaughtered / head = NA (not_applicable)
  - sgt1932 p.417 1932 Marsa (La) / other / animals_slaughtered / head = NA (not_applicable)
  - sgt1934 p.253 1933 Tunis / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1934 p.253 1933 Autres communes / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1935 p.253 1935 Tunis / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1935 p.253 1935 Autres communes / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1937 p.125 1936 Tunis / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1937 p.125 1936 Autres communes / goats / animals_slaughtered / head = NA (not_applicable)
  - sgt1938 p.126 1938 Kairouan / calves / animals_slaughtered / head = NA (not_applicable)
  - sgt1938 p.126 1938 Sfax / calves / animals_slaughtered / head = NA (not_applicable)
  - sgt1938 p.126 1938 Autres communes / calves / animals_slaughtered / head = NA (not_applicable)
  - sgt1939 p.124 1939 Bizerte / calves / animals_slaughtered / head = NA (not_applicable)
  - sgt1939 p.124 1939 Kairouan / calves / animals_slaughtered / head = NA (not_applicable)
  - sgt1939 p.124 1939 Sfax / calves / animals_slaughtered / head = NA (not_applicable)

## Image versus OCR

- Read cell by cell on the page images (27 printings): sgt1918 f159, sgt1919 f181, sgt1920 f196, sgt1921 f201, sgt1921 f202, sgt1922 f404, sgt1922 f406, sgt1923 f894, sgt1923 f896, sgt1924 f1398, sgt1924 f1400, sgt1925 f466, sgt1925 f468, sgt1926 f976, sgt1926 f978, sgt1927 f438, sgt1927 f440, sgt1931 f339, sgt1931 f340, sgt1932 f222, sgt1933 f141, sgt1934 f139, sgt1935 f272, sgt1936 f153, sgt1937 f65, sgt1938 f66, sgt1939 f130.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
