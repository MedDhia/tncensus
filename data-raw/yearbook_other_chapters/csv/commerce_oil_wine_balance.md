# Huile d'olive ; Vins : a) Importation et exportation par campagne commerciale ; b) Stoks disponibles ; c) Consommation moyenne

*Olive oil and wine: imports and exports by commercial campaign, available stocks and average consumption.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1916 (`bc6p06xk9vb`): p. 306, f165, p. 307, f165, p. 308, f166, p. 309, f166; sgt1917 (`bc6p06xm9zn`): p. 318, f170, p. 319, f170, p. 320, f171, p. 321, f171; sgt1918 (`bc6p06xkhhr`): p. 302, f162, p. 303, f162, p. 304, f163, p. 305, f163; sgt1919 (`bc6p06x1hp2`): p. 346, f184, p. 347, f184, p. 348, f185, p. 349, f185; sgt1920 (`bc6p06xn9c2`): p. 374, f199, p. 375, f199, p. 376, f200, p. 377, f200; sgt1921 (`bc6p06x1hnq`): p. 388, f205, p. 389, f205, p. 390, f206, p. 391, f206; sgt1922 (`bpt6k9105649x`): p. 388, f412, p. 389, f413, p. 390, f414, p. 391, f415; sgt1923 (`bpt6k9105649x`): p. 400, f902, p. 401, f903, p. 402, f904, p. 403, f905; sgt1924 (`bpt6k9105649x`): p. 416, f1406, p. 417, f1407, p. 418, f1408, p. 419, f1409; sgt1925 (`bpt6k9105650k`): p. 450, f474, p. 451, f475, p. 452, f476, p. 453, f477; sgt1926 (`bpt6k9105650k`): p. 420, f984, p. 421, f985, p. 422, f986, p. 423, f987; sgt1927 (`bpt6k91056510`): p. 418, f446, p. 419, f447, p. 420, f448, p. 421, f449; sgt1928 (`bpt6k91056510`): p. 422, f974, p. 423, f975, p. 424, f976, p. 425, f977; sgt1929 (`bpt6k9105652d`): p. 424, f452, p. 425, f453, p. 426, f454, p. 427, f455; sgt1930 (`bpt6k9105652d`): p. 430, f988, p. 431, f989, p. 432, f990, p. 433, f991; sgt1931 (`bc6p06z32h3`): p. 434, f344, p. 435, f344, p. 436, f345, p. 437, f345; sgt1932 (`bc6p06xpg03`): p. 424, f226, p. 425, f226, p. 426, f227, p. 427, f227.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 388. Years: 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931.

Units as printed (see `unit`); value_type: count (quantity).

Selection (SPEC_ADDENDUM rule 4): a) and b) each edition prints the last ten campaigns or harvests; each is stored once, from the latest edition printing it; every other printing is compared and differences listed below. c) each edition prints a different ten-year average; all are stored (one per edition).

## Columns

- `census`: edition the value is taken from (a, b: latest edition printing the campaign or harvest, rule 4; c: each edition prints its own ten-year average)
- `table_id`: `oil_wine_trade` (a) Importation et exportation par campagne commerciale), `oil_wine_stocks` (b) Stoks disponibles) or `oil_wine_consumption` (c) Consommation moyenne)
- `gallica_ark`: Gallica volume ark
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: a: first year of the campaign; b: harvest year; c: last year of the averaging period
- `period`: a: commercial campaign (e.g. `1912-1913`); b: harvest year (Récolte); c: averaging period as printed
- `product`: `olive_oil` or `wine`
- `product_fr`: line heading as printed
- `measure`: `import`, `export`, `balance` (a); `production`, `campaign`, `remaining` (b); `avg_consumption_total`, `avg_consumption_per_capita` (c)
- `measure_fr`: line or column heading as printed
- `unit`: `thousand_quintals` (oil a, b), `thousand_hectolitres` (wine a, b), `kilograms`, `hectolitres`, `kilograms_per_inhabitant`, `litres_per_inhabitant` (c), as printed
- `value`: as printed; balance and campaign signed (+ = excess of imports, - = excess of exports)
- `flag`: empty or `row_realigned` (see notes)

Olive oil and wine: imports and exports by commercial campaign, stocks available after each harvest, and average consumption. Printed titles: *Huile d'olive (1)* and *Vins*, each with *a) Importation et exportation par campagne commerciale*, *b) Stoks disponibles* and *c) Consommation moyenne des années 1912 à 1921* (sgt1922; each later edition one year later, sgt1927 1917 à 1926). Footnotes (translated): olive oil (1) not including oils and *grignons* (pomace); wine a) (1) exports include those of the Navy; the sign + indicates the excess of imports over exports, the sign -, the excess of exports over imports; olive oil b) (1) the harvest considered is the one beginning at the end of the year and continuing into the first months of the next; wine c) (2) Muslims and Jews not included (per capita figure).

a) and b) are printed in thousands of quintals (oil) and thousands of hectolitres (wine); the balance line (a) and the campaign column (b) are stored signed as printed and also used as checks (balance = import - export; production + campaign = remaining; b) campaign of harvest Y = a) balance of campaign Y-(Y+1)). The c) totals are checked against the mean of the b) *remaining* column of the same edition (1.000 quintals = 100.000 kg; 1.000 hl = 1.000 hl). The three printed averages of a) (*Moyenne des années*) were transcribed as checks (tolerance 1) and are not stored. Printed » = 0. sgt1922 prints the oil per capita figure as *7,046* (kilograms, decimal comma); sgt1923 and sgt1924 print 7; sgt1925-1927 again print three decimals (7,364, 8,214, 7,443).

Explanation of the failed checks (cells re-read on native-resolution crops of f412-415, f902-905, f1406-1409, f474-477, f984-987 and f446-449; each line typed separately from its own edition's images). Olive oil 1919: production 165, campaign - 20, remaining printed 135 (165 - 20 = 145), identically in all six editions; the campaign agrees with a) (1919-1920 export 20) and the printed c) totals (14.590.000, 14.530.000, 14.680.000 kg) agree with the remaining column as printed (135), so the production figure (or the remaining figure from which consumption was computed) is misprinted; the table does not decide which, nothing flagged. Wine 1916: production 450, campaign - 212, remaining printed 288 (450 - 212 = 238), in all six editions; sgt1923 and sgt1924 c) totals agree with 288, so the same remark applies. sgt1922 wine c) total printed 218.800 hl while the ten remaining figures 1912-1921 average 226.000 (221.000 with 238 for 1916): not explained by any single cell, kept as printed. Failed average checks (three, all sgt1923 olive oil): the import average 1913-14/1917-18 is printed 1 and the ten-campaign import average 0, while the campaigns (1, 6, 4, 1, », all re-read, and printed identically in sgt1922 and sgt1924) average 2,4 and 1,2; the balance average 1913-14/1917-18 (printed - 128) equals the printed export average 129 minus that import average 1, so the printer averaged a different import figure; the yearly cells stand. No figure is flagged since averages are not stored.

Wine b), sgt1925-1927: the five figure lines of the first page are printed one row out of step with the harvest labels. sgt1925 f476 prints, against the labels 1915-1919, the lines of the harvests 1919, 1915, 1916, 1917 and 1918; sgt1926 f986 prints the 1915-1918 lines against the labels 1916-1919 (the 1919 line is not printed); sgt1927 f448 prints the 1916-1918 lines against 1917-1919. The harvests are fixed by sgt1922-1924 and by the wine production of the agriculture chapter (125.000, 450.000, 432.200, 608.106 and 444.157 hl for 1915-1919), and the realigned campaign column then agrees with a) in every edition. These printings are stored under their true harvest, flagged `row_realigned`; c) was checked against the remaining column as printed.

Olive oil b) 1922: sgt1927 f447 prints the production 480 (re-read on a zoomed crop) where sgt1923-1926 print 180; 480 - 137 = 343 against the printed remaining 43, while 180 - 137 = 43. The sgt1927 printing is taken as a misprint and passed over: the 1922 production is stored from sgt1926 (180).

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 1360; passed: 1321; failed: 39.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1917 wine balance: printed average 1907-1908/1911-1912 = mean of the campaigns: cells give -149.8, printed -148 (difference 1.8)
  - sgt1917 wine balance: printed average 1907-1908/1916-1917 = mean of the campaigns: cells give -131.1, printed -130 (difference 1.1)
  - sgt1917 wine export: printed average 1907-1908/1911-1912 = mean of the campaigns: cells give 151, printed 149 (difference -2)
  - sgt1917 wine export: printed average 1907-1908/1916-1917 = mean of the campaigns: cells give 132.1, printed 131 (difference -1.1)
  - sgt1917 wine export: printed average 1912-1913/1916-1917 = mean of the campaigns: cells give 113.2, printed 112 (difference -1.2)
  - sgt1923 olive_oil balance: printed average 1913-1914/1917-1918 = mean of the campaigns: cells give -126.8, printed -128 (difference -1.2)
  - sgt1923 olive_oil import: printed average 1913-1914/1917-1918 = mean of the campaigns: cells give 2.4, printed 1 (difference -1.4)
  - sgt1923 olive_oil import: printed average 1913-1914/1922-1923 = mean of the campaigns: cells give 1.2, printed 0 (difference -1.2)
  - sgt1928 wine balance: printed average 1918-1919/1927-1928 = mean of the campaigns: cells give -316.8, printed -371 (difference -54.2)
  - sgt1928 wine balance: printed average 1923-1924/1927-1928 = mean of the campaigns: cells give -461.2, printed -402 (difference 59.2)
  - sgt1928 wine export: printed average 1918-1919/1927-1928 = mean of the campaigns: cells give 317.1, printed 371 (difference 53.9)
  - sgt1928 wine export: printed average 1923-1924/1927-1928 = mean of the campaigns: cells give 461.8, printed 402 (difference -59.8)
  - sgt1931 wine balance: printed average 1921-1922/1930-1931 = mean of the campaigns: cells give -433.1, printed -432 (difference 1.1)
  - sgt1920 olive_oil 1919: production + campaign = remaining: cells give 145, printed 135 (difference -10)
  - sgt1921 olive_oil 1919: production + campaign = remaining: cells give 145, printed 135 (difference -10)
  - sgt1921 wine 1916: production + campaign = remaining: cells give 238, printed 288 (difference 50)
  - sgt1922 olive_oil 1919: production + campaign = remaining: cells give 145, printed 135 (difference -10)
  - sgt1922 wine 1916: production + campaign = remaining: cells give 238, printed 288 (difference 50)
  - sgt1923 olive_oil 1919: production + campaign = remaining: cells give 145, printed 135 (difference -10)
  - sgt1923 wine 1916: production + campaign = remaining: cells give 238, printed 288 (difference 50)
  - sgt1924 olive_oil 1919: production + campaign = remaining: cells give 145, printed 135 (difference -10)
  - sgt1924 wine 1916: production + campaign = remaining: cells give 238, printed 288 (difference 50)
  - sgt1925 olive_oil 1919: production + campaign = remaining: cells give 145, printed 135 (difference -10)
  - sgt1925 wine 1916: production + campaign = remaining: cells give 238, printed 288 (difference 50)
  - sgt1926 olive_oil 1919: production + campaign = remaining: cells give 145, printed 135 (difference -10)
  - sgt1926 wine 1916: production + campaign = remaining: cells give 238, printed 288 (difference 50)
  - sgt1927 olive_oil 1919: production + campaign = remaining: cells give 145, printed 135 (difference -10)
  - sgt1927 olive_oil 1922: production + campaign = remaining: cells give 343, printed 43 (difference -300)
  - sgt1927 wine 1916: production + campaign = remaining: cells give 238, printed 288 (difference 50)
  - sgt1928 olive_oil 1919: production + campaign = remaining: cells give 145, printed 135 (difference -10)
  - sgt1930 wine 1929: b) campaign = a) balance 1929-1930: cells give -519, printed 519 (difference 1038)
  - sgt1930 wine 1929: production + campaign = remaining: cells give 1598, printed 560 (difference -1038)
  - sgt1917 wine: average consumption 1907-1916 = mean of the b) remaining column, in hectolitres: cells give 189600, printed 189000 (difference -600)
  - sgt1921 wine: average consumption 1911-1920 = mean of the b) remaining column, in hectolitres: cells give 240500, printed 235000 (difference -5500)
  - sgt1922 wine: average consumption 1912-1921 = mean of the b) remaining column, in hectolitres: cells give 226000, printed 218800 (difference -7200)
  - sgt1929 olive_oil: average consumption 1919-1928 = mean of the b) remaining column, in kilograms: cells give 15760000, printed 15600000 (difference -160000)
  - sgt1930 wine: average consumption 1920-1929 = mean of the b) remaining column, in hectolitres: cells give 350100, printed 420100 (difference 70000)
  - sgt1931 olive_oil: average consumption 1921-1930 = mean of the b) remaining column, in kilograms: cells give 13890000, printed 15860000 (difference 1970000)
  - sgt1932 wine: average consumption 1922-1931 = mean of the b) remaining column, in hectolitres: cells give 376500, printed 576500 (difference 200000)

- Overlapping printings: 1727 cell comparisons with other editions printing the same cell; 14 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| oil_wine_stocks / wine / 1916 / remaining | sgt1917 | 238 | sgt1927 | 288 |
| oil_wine_stocks / wine / 1916 / remaining | sgt1918 | 238 | sgt1927 | 288 |
| oil_wine_stocks / wine / 1916 / remaining | sgt1919 | 238 | sgt1927 | 288 |
| oil_wine_stocks / wine / 1916 / remaining | sgt1920 | 238 | sgt1927 | 288 |
| oil_wine_stocks / olive_oil / 1919 / remaining | sgt1920 | 135 | sgt1929 | 145 |
| oil_wine_stocks / olive_oil / 1919 / remaining | sgt1921 | 135 | sgt1929 | 145 |
| oil_wine_stocks / olive_oil / 1919 / remaining | sgt1922 | 135 | sgt1929 | 145 |
| oil_wine_stocks / olive_oil / 1919 / remaining | sgt1923 | 135 | sgt1929 | 145 |
| oil_wine_stocks / olive_oil / 1919 / remaining | sgt1924 | 135 | sgt1929 | 145 |
| oil_wine_stocks / olive_oil / 1919 / remaining | sgt1925 | 135 | sgt1929 | 145 |
| oil_wine_stocks / olive_oil / 1919 / remaining | sgt1926 | 135 | sgt1929 | 145 |
| oil_wine_stocks / olive_oil / 1919 / remaining | sgt1927 | 135 | sgt1929 | 145 |
| oil_wine_stocks / olive_oil / 1919 / remaining | sgt1928 | 135 | sgt1929 | 145 |
| oil_wine_stocks / wine / 1929 / campaign | sgt1930 | 519 | sgt1932 | -519 |

- Flagged cells: row_realigned: 15.

  - sgt1926 p.422 1915 1915 / wine / production / thousand_hectolitres = 125 (row_realigned)
  - sgt1926 p.422 1915 1915 / wine / campaign / thousand_hectolitres = -82 (row_realigned)
  - sgt1926 p.422 1915 1915 / wine / remaining / thousand_hectolitres = 43 (row_realigned)
  - sgt1927 p.420 1916 1916 / wine / production / thousand_hectolitres = 450 (row_realigned)
  - sgt1927 p.420 1916 1916 / wine / campaign / thousand_hectolitres = -212 (row_realigned)
  - sgt1927 p.420 1916 1916 / wine / remaining / thousand_hectolitres = 288 (row_realigned)
  - sgt1928 p.424 1917 1917 / wine / production / thousand_hectolitres = 432 (row_realigned)
  - sgt1928 p.424 1917 1917 / wine / campaign / thousand_hectolitres = -188 (row_realigned)
  - sgt1928 p.424 1917 1917 / wine / remaining / thousand_hectolitres = 244 (row_realigned)
  - sgt1929 p.426 1918 1918 / wine / production / thousand_hectolitres = 608 (row_realigned)
  - sgt1929 p.426 1918 1918 / wine / campaign / thousand_hectolitres = -206 (row_realigned)
  - sgt1929 p.426 1918 1918 / wine / remaining / thousand_hectolitres = 402 (row_realigned)
  - sgt1925 p.452 1919 1919 / wine / production / thousand_hectolitres = 444 (row_realigned)
  - sgt1925 p.452 1919 1919 / wine / campaign / thousand_hectolitres = -152 (row_realigned)
  - sgt1925 p.452 1919 1919 / wine / remaining / thousand_hectolitres = 292 (row_realigned)

## Image versus OCR

- Read cell by cell on the page images (174 printings): sgt1916 f165, sgt1916 f165, sgt1916 f165, sgt1916 f165, sgt1916 f165, sgt1916 f165, sgt1916 f165, sgt1916 f166, sgt1916 f166, sgt1916 f166, sgt1916 f166, sgt1916 f166, sgt1916 f166, sgt1916 f166, sgt1917 f170, sgt1917 f170, sgt1917 f170, sgt1917 f170, sgt1917 f170, sgt1917 f171, sgt1917 f171, sgt1917 f171, sgt1917 f171, sgt1917 f171, sgt1918 f162, sgt1918 f162, sgt1918 f162, sgt1918 f162, sgt1918 f162, sgt1918 f163, sgt1918 f163, sgt1918 f163, sgt1918 f163, sgt1918 f163, sgt1919 f184, sgt1919 f184, sgt1919 f184, sgt1919 f184, sgt1919 f184, sgt1919 f185, sgt1919 f185, sgt1919 f185, sgt1919 f185, sgt1919 f185, sgt1920 f199, sgt1920 f199, sgt1920 f199, sgt1920 f199, sgt1920 f199, sgt1920 f200, sgt1920 f200, sgt1920 f200, sgt1920 f200, sgt1920 f200, sgt1921 f205, sgt1921 f205, sgt1921 f205, sgt1921 f205, sgt1921 f205, sgt1921 f206, sgt1921 f206, sgt1921 f206, sgt1921 f206, sgt1921 f206, sgt1922 f412, sgt1922 f413, sgt1922 f412, sgt1922 f413, sgt1922 f413, sgt1922 f414, sgt1922 f415, sgt1922 f414, sgt1922 f415, sgt1922 f415, sgt1923 f902, sgt1923 f903, sgt1923 f902, sgt1923 f903, sgt1923 f903, sgt1923 f904, sgt1923 f905, sgt1923 f904, sgt1923 f905, sgt1923 f905, sgt1924 f1406, sgt1924 f1407, sgt1924 f1406, sgt1924 f1407, sgt1924 f1407, sgt1924 f1408, sgt1924 f1409, sgt1924 f1408, sgt1924 f1409, sgt1924 f1409, sgt1925 f474, sgt1925 f475, sgt1925 f474, sgt1925 f475, sgt1925 f475, sgt1925 f476, sgt1925 f477, sgt1925 f476, sgt1925 f477, sgt1925 f477, sgt1926 f984, sgt1926 f985, sgt1926 f984, sgt1926 f985, sgt1926 f985, sgt1926 f986, sgt1926 f987, sgt1926 f986, sgt1926 f987, sgt1926 f987, sgt1927 f446, sgt1927 f447, sgt1927 f446, sgt1927 f447, sgt1927 f447, sgt1927 f448, sgt1927 f449, sgt1927 f448, sgt1927 f449, sgt1927 f449, sgt1928 f974, sgt1928 f975, sgt1928 f974, sgt1928 f975, sgt1928 f975, sgt1928 f976, sgt1928 f977, sgt1928 f976, sgt1928 f977, sgt1928 f977, sgt1929 f452, sgt1929 f453, sgt1929 f452, sgt1929 f453, sgt1929 f453, sgt1929 f454, sgt1929 f455, sgt1929 f454, sgt1929 f455, sgt1929 f455, sgt1930 f988, sgt1930 f989, sgt1930 f988, sgt1930 f989, sgt1930 f989, sgt1930 f990, sgt1930 f991, sgt1930 f990, sgt1930 f991, sgt1930 f991, sgt1931 f344, sgt1931 f344, sgt1931 f344, sgt1931 f344, sgt1931 f344, sgt1931 f345, sgt1931 f345, sgt1931 f345, sgt1931 f345, sgt1931 f345, sgt1932 f226, sgt1932 f226, sgt1932 f226, sgt1932 f226, sgt1932 f226, sgt1932 f227, sgt1932 f227, sgt1932 f227, sgt1932 f227, sgt1932 f227.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
