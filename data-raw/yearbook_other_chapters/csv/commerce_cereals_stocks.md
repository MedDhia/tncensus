# Céréales : b) Stoks disponibles ; c) Consommation moyenne

*Cereals: available stocks and average consumption.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1931, sgt1932. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1918 (`bc6p06xkhhr`): p. 300, f161, p. 301, f161; sgt1919 (`bc6p06x1hp2`): p. 344, f183, p. 345, f183; sgt1920 (`bc6p06xn9c2`): p. 372, f198, p. 373, f198; sgt1921 (`bc6p06x1hnq`): p. 386, f204, p. 387, f204; sgt1922 (`bpt6k9105649x`): p. 386, f410, p. 387, f411; sgt1923 (`bpt6k9105649x`): p. 398, f900, p. 399, f901; sgt1924 (`bpt6k9105649x`): p. 414, f1404, p. 415, f1405; sgt1925 (`bpt6k9105650k`): p. 448, f472, p. 449, f473; sgt1926 (`bpt6k9105650k`): p. 418, f982, p. 419, f983; sgt1927 (`bpt6k91056510`): p. 416, f444, p. 417, f445; sgt1931 (`bc6p06z32h3`): p. 432, f342, p. 433, f343; sgt1932 (`bc6p06xpg03`): p. 422, f225, p. 423, f225.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 552. Years: 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931.

Units: thousands of quintals (b), quintals and kilograms per inhabitant (c), as printed; value_type: count (quantity).

Selection (SPEC_ADDENDUM rule 4): b) each edition prints the last ten harvests (sgt1922 1912-1921, sgt1923 1913-1922, ..., sgt1927 1917-1926); each harvest is stored once, from the latest edition printing it (except the 1924 wheat cells passed over, see above); every other printing is compared and differences listed below. c) each edition prints a different ten-year average; all six are stored.

## Columns

- `census`: edition the value is taken from (b: latest edition printing the harvest, rule 4; c: each edition prints its own ten-year period)
- `table_id`: `cereals_stocks` (b) Stoks disponibles) or `cereals_consumption` (c) Consommation moyenne)
- `gallica_ark`: Gallica volume ark
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: b: harvest year (Récolte); c: last year of the averaging period
- `period`: b: harvest year; c: averaging period as printed (e.g. `1912-1921`)
- `product`: `wheat`, `barley`, `oats`, `maize` (c) has no oats line)
- `product_fr`: line heading as printed
- `measure`: `production`, `campaign`, `remaining`, `seed`, `consumption` (b); `avg_consumption_total`, `avg_consumption_per_capita` (c)
- `measure_fr`: column heading (translated column codes in the notes)
- `unit`: `thousand_quintals` (b, printed *1.000 qt*), `quintals` (c total), `kilograms_per_inhabitant` (c per capita)
- `value`: as printed; campaign signed as printed (+ = excess of imports, - = excess of exports)
- `flag`: empty, `not_applicable` (per capita printed », not computed) or `total_mismatch` (see notes)

Cereal stocks available after each harvest and average consumption. Full printed titles: *Céréales : b) Stoks disponibles* (two-page spread) and *c) Consommation moyenne des années 1912 à 1921* (sgt1922; sgt1923 *1913 à 1922*, sgt1924 *1914-1923*, sgt1925 *1915-1924*, sgt1926 *1916 à 1925*, sgt1927 *1917 à 1926*; sgt1925-1927 print the maize line *Maïs et sorgho*). Footnotes (translated): (1) wheat includes flours and semolinas, counted as the corresponding weight of grain; (2) the sign + indicates the excess of imports over exports, the sign -, the excess of exports over imports; (3) seed not included.

Column codes of b) (all in thousands of quintals): `production` = Production; `campaign` = Campagne commerciale consécutive (net trade of the commercial campaign following the harvest, signed); `remaining` = Quantités restant dans le pays; `seed` = Quantités prélevées pour les semences; `consumption` = Quantités restant pour la consommation. The identities production + campaign = remaining and remaining - seed = consumption are checks (all values are stored as printed). The c) totals are checked against the mean of the b) consumption column of the same edition (x 1000).

c) prints a per-capita figure for wheat only; the barley and maize cells are printed » (no figure computed) and are stored as NA with flag `not_applicable` rather than 0.

sgt1923 labels its last harvest *1923* (f901); the sequence runs 1913-1921 then 1923 and sgt1924 prints the same four lines under 1922 (and different ones under 1923), so the label is a misprint and the lines were transcribed as harvest 1922 (stored from sgt1924 under rule 4 in any case).

Explanation of the failed checks (cells re-read on native-resolution crops of f410-411, f900-901 and f1404-1405; each recurs identically in every printing of the harvest, each typed from its own image). Oats 1916 (360 - 277 = 83, printed remaining 93) and oats 1919 (450 - 318 = 132, printed 148): the campaign figures agree with the a) table (`commerce_cereals_balance`, oats balance 1916-1917 -277.087 and 1919-1920 -317.983 quintals) and remaining - seed = consumption holds (93 - 42 = 51, 148 - 38 = 110), so either the production or the remaining-and-consumption figures are misprinted; the table does not decide which, so nothing is flagged. sgt1923 c) maize total is printed 138.200 quintals while the ten harvests 1913-1922 average 154.700; 138.200 is the sum of the nine harvests 1914-1922 (1.382 thousand quintals) divided by ten, i.e. the 1913 line (165) was left out. sgt1924 (141.900) and sgt1922 (215.600) agree with their columns. The printed value is kept and flagged `total_mismatch`. sgt1925-1927: oats 1916 (sgt1925, sgt1926) and oats 1919 (all three) repeat the failures above. Wheat 1924: sgt1925 prints production 2.710, campaign +135, remaining 2.845, which closes the identity, and +135 (thousand quintals) agrees with the a) 1924-1925 balances of wheat (+35.358), flour (+70.397) and semolina (+2.990 quintals) counted in grain; sgt1926 prints the campaign +531 (digits transposed; 2.710 + 531 = 3.241 against 2.845), and sgt1927 prints +531 and a production whose third digit is broken, read 2.740. The seed and consumption columns agree with the remaining 2.845 in all three. The sgt1926 and sgt1927 campaign and the sgt1927 production are passed over (`PASS_OVER`): the 1924 production is stored from sgt1926 (2.710) and the campaign from sgt1925 (+135). c) sgt1926 maize total 137.500 against the mean of its b) consumption column, 137.700 (the column is in thousands of quintals, so a rounding difference; not flagged); sgt1927 maize total printed 115.800 while the column gives 155.800 (second digit misprinted): flagged `total_mismatch`. sgt1927 barley campaign 1918 is printed with a broken leading 1 ('! 070'), read -1.070 (2.850 - 1.780).

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 993; passed: 961; failed: 32.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1918 1916 oats: production + campaign = remaining: cells give 83, printed 93 (difference 10)
  - sgt1919 1916 oats: production + campaign = remaining: cells give 83, printed 93 (difference 10)
  - sgt1920 1916 oats: production + campaign = remaining: cells give 83, printed 93 (difference 10)
  - sgt1920 1919 oats: production + campaign = remaining: cells give 132, printed 148 (difference 16)
  - sgt1921 1916 oats: production + campaign = remaining: cells give 83, printed 93 (difference 10)
  - sgt1921 1919 oats: production + campaign = remaining: cells give 132, printed 148 (difference 16)
  - sgt1922 1916 oats: production + campaign = remaining: cells give 83, printed 93 (difference 10)
  - sgt1922 1919 oats: production + campaign = remaining: cells give 132, printed 148 (difference 16)
  - sgt1923 1916 oats: production + campaign = remaining: cells give 83, printed 93 (difference 10)
  - sgt1923 1919 oats: production + campaign = remaining: cells give 132, printed 148 (difference 16)
  - sgt1924 1916 oats: production + campaign = remaining: cells give 83, printed 93 (difference 10)
  - sgt1924 1919 oats: production + campaign = remaining: cells give 132, printed 148 (difference 16)
  - sgt1925 1916 oats: production + campaign = remaining: cells give 83, printed 93 (difference 10)
  - sgt1925 1919 oats: production + campaign = remaining: cells give 132, printed 148 (difference 16)
  - sgt1926 1916 oats: production + campaign = remaining: cells give 83, printed 93 (difference 10)
  - sgt1926 1919 oats: production + campaign = remaining: cells give 132, printed 148 (difference 16)
  - sgt1926 1924 wheat: production + campaign = remaining: cells give 3241, printed 2845 (difference -396)
  - sgt1927 1919 oats: production + campaign = remaining: cells give 132, printed 148 (difference 16)
  - sgt1927 1924 wheat: production + campaign = remaining: cells give 3271, printed 2845 (difference -426)
  - sgt1931 1924 wheat: production + campaign = remaining: cells give 3241, printed 2845 (difference -396)
  - sgt1931 1927 oats: production + campaign = remaining: cells give 194, printed 174 (difference -20)
  - sgt1931 1930 maize: remaining - seed = consumption: cells give 217, printed 117 (difference -100)
  - sgt1932 1924 wheat: production + campaign = remaining: cells give 3241, printed 2845 (difference -396)
  - sgt1932 1927 oats: production + campaign = remaining: cells give 194, printed 174 (difference -20)
  - sgt1932 1930 maize: remaining - seed = consumption: cells give 217, printed 117 (difference -100)
  - sgt1918 wheat: average consumption 1908-1917 = mean of the b) consumption column x 1000: cells give 1555900, printed 1556000 (difference 100)
  - sgt1918 barley: average consumption 1908-1917 = mean of the b) consumption column x 1000: cells give 821800, printed 822000 (difference 200)
  - sgt1918 maize: average consumption 1908-1917 = mean of the b) consumption column x 1000: cells give 201400, printed 201000 (difference -400)
  - sgt1921 maize: average consumption 1911-1920 = mean of the b) consumption column x 1000: cells give 211700, printed 255900 (difference 44200)
  - sgt1923 maize: average consumption 1913-1922 = mean of the b) consumption column x 1000: cells give 154700, printed 138200 (difference -16500)
  - sgt1926 maize: average consumption 1916-1925 = mean of the b) consumption column x 1000: cells give 137700, printed 137500 (difference -200)
  - sgt1927 maize: average consumption 1917-1926 = mean of the b) consumption column x 1000: cells give 155800, printed 115800 (difference -40000)

- Overlapping printings: 1920 cell comparisons with other editions printing the same cell; 5 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| cereals_stocks / 1924 / wheat / campaign | sgt1926 | 531 | sgt1925 | 135 |
| cereals_stocks / 1924 / wheat / production | sgt1927 | 2740 | sgt1932 | 2710 |
| cereals_stocks / 1924 / wheat / campaign | sgt1927 | 531 | sgt1925 | 135 |
| cereals_stocks / 1924 / wheat / campaign | sgt1931 | 531 | sgt1925 | 135 |
| cereals_stocks / 1924 / wheat / campaign | sgt1932 | 531 | sgt1925 | 135 |

- Flagged cells: not_applicable: 22, total_mismatch: 2.

  - sgt1918 p.301 1917 1908-1917 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1918 p.301 1917 1908-1917 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1919 p.345 1918 1909-1918 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1919 p.345 1918 1909-1918 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1920 p.373 1919 1910-1919 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1920 p.373 1919 1910-1919 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1921 p.387 1920 1911-1920 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1921 p.387 1920 1911-1920 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1922 p.387 1921 1912-1921 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1922 p.387 1921 1912-1921 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1923 p.399 1922 1913-1922 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1923 p.399 1922 1913-1922 / maize / avg_consumption_total / quintals = 138200 (total_mismatch)
  - sgt1923 p.399 1922 1913-1922 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1924 p.415 1923 1914-1923 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1924 p.415 1923 1914-1923 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1925 p.449 1924 1915-1924 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1925 p.449 1924 1915-1924 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1926 p.419 1925 1916-1925 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1926 p.419 1925 1916-1925 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1927 p.417 1926 1917-1926 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1927 p.417 1926 1917-1926 / maize / avg_consumption_total / quintals = 115800 (total_mismatch)
  - sgt1927 p.417 1926 1917-1926 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1932 p.423 1931 1912-1931 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1932 p.423 1931 1912-1931 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)

## Image versus OCR

- Read cell by cell on the page images (36 printings): sgt1918 f161, sgt1918 f161, sgt1918 f161, sgt1919 f183, sgt1919 f183, sgt1919 f183, sgt1920 f198, sgt1920 f198, sgt1920 f198, sgt1921 f204, sgt1921 f204, sgt1921 f204, sgt1922 f410, sgt1922 f411, sgt1922 f411, sgt1923 f900, sgt1923 f901, sgt1923 f901, sgt1924 f1404, sgt1924 f1405, sgt1924 f1405, sgt1925 f472, sgt1925 f473, sgt1925 f473, sgt1926 f982, sgt1926 f983, sgt1926 f983, sgt1927 f444, sgt1927 f445, sgt1927 f445, sgt1931 f342, sgt1931 f343, sgt1931 f343, sgt1932 f225, sgt1932 f225, sgt1932 f225.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
