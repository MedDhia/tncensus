# Céréales : b) Stoks disponibles ; c) Consommation moyenne

*Cereals: available stocks and average consumption.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1914 (`bc6p06z32vj`): p. 232, f188, p. 233, f189; sgt1915 (`bc6p06xjjwk`): p. 292, f157, p. 293, f157; sgt1916 (`bc6p06xk9vb`): p. 304, f164, p. 305, f164; sgt1917 (`bc6p06xm9zn`): p. 316, f169, p. 317, f169; sgt1918 (`bc6p06xkhhr`): p. 300, f161, p. 301, f161; sgt1919 (`bc6p06x1hp2`): p. 344, f183, p. 345, f183; sgt1920 (`bc6p06xn9c2`): p. 372, f198, p. 373, f198; sgt1921 (`bc6p06x1hnq`): p. 386, f204, p. 387, f204; sgt1922 (`bpt6k9105649x`): p. 386, f410, p. 387, f411; sgt1923 (`bpt6k9105649x`): p. 398, f900, p. 399, f901; sgt1924 (`bpt6k9105649x`): p. 414, f1404, p. 415, f1405; sgt1925 (`bpt6k9105650k`): p. 448, f472, p. 449, f473; sgt1926 (`bpt6k9105650k`): p. 418, f982, p. 419, f983; sgt1927 (`bpt6k91056510`): p. 416, f444, p. 417, f445; sgt1928 (`bpt6k91056510`): p. 420, f972, p. 421, f973; sgt1929 (`bpt6k9105652d`): p. 422, f450, p. 423, f451; sgt1930 (`bpt6k9105652d`): p. 428, f986, p. 429, f987; sgt1931 (`bc6p06z32h3`): p. 432, f342, p. 433, f343; sgt1932 (`bc6p06xpg03`): p. 422, f225, p. 423, f225.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 874. Years: 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931.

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

- Checks against printed totals and identities: 1521; passed: 1458; failed: 63.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1914 1912 oats: production - seed + surplus_grain + surplus_flour = consumption: cells give -20, printed 0 (difference 20)
  - sgt1915 1908 maize: production - seed + surplus_grain + surplus_flour = remaining: cells give -12, printed 0 (difference 12)
  - sgt1915 1908 oats: production - seed + surplus_grain + surplus_flour = remaining: cells give -215, printed 0 (difference 215)
  - sgt1915 1909 oats: production - seed + surplus_grain + surplus_flour = remaining: cells give 354, printed 364 (difference 10)
  - sgt1915 1910 barley: production - seed + surplus_grain + surplus_flour = remaining: cells give -192, printed 0 (difference 192)
  - sgt1915 1912 barley: production - seed + surplus_grain + surplus_flour = remaining: cells give -1060, printed 0 (difference 1060)
  - sgt1915 1912 oats: production - seed + surplus_grain + surplus_flour = remaining: cells give -291, printed 0 (difference 291)
  - sgt1915 1914 barley: production - seed + surplus_grain + surplus_flour = remaining: cells give -175, printed 0 (difference 175)
  - sgt1915 1914 maize: production - seed + surplus_grain + surplus_flour = remaining: cells give -197, printed 123 (difference 320)
  - sgt1915 1914 oats: production - seed + surplus_grain + surplus_flour = remaining: cells give -276, printed 0 (difference 276)
  - sgt1915 1915 barley: production - seed + surplus_grain + surplus_flour = remaining: cells give 2152, printed 1567 (difference -585)
  - sgt1917 1916 oats: production + campaign = remaining: cells give 83, printed 93 (difference 10)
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
  - sgt1928 1919 oats: production + campaign = remaining: cells give 132, printed 148 (difference 16)
  - sgt1928 1924 wheat: production + campaign = remaining: cells give 3241, printed 2845 (difference -396)
  - sgt1928 1927 oats: production + campaign = remaining: cells give 194, printed 174 (difference -20)
  - sgt1929 1919 oats: production + campaign = remaining: cells give 132, printed 148 (difference 16)
  - sgt1929 1924 wheat: production + campaign = remaining: cells give 3241, printed 2845 (difference -396)
  - sgt1929 1927 oats: production + campaign = remaining: cells give 194, printed 174 (difference -20)
  - sgt1930 1924 wheat: production + campaign = remaining: cells give 3241, printed 2845 (difference -396)
  - sgt1930 1927 oats: production + campaign = remaining: cells give 194, printed 174 (difference -20)
  - sgt1931 1924 wheat: production + campaign = remaining: cells give 3241, printed 2845 (difference -396)
  - sgt1931 1927 oats: production + campaign = remaining: cells give 194, printed 174 (difference -20)
  - sgt1931 1930 maize: remaining - seed = consumption: cells give 217, printed 117 (difference -100)
  - sgt1932 1924 wheat: production + campaign = remaining: cells give 3241, printed 2845 (difference -396)
  - sgt1932 1927 oats: production + campaign = remaining: cells give 194, printed 174 (difference -20)
  - sgt1932 1930 maize: remaining - seed = consumption: cells give 217, printed 117 (difference -100)
  - sgt1914 oats: average consumption 1904-1909 = mean of the b) consumption column: cells give 75, printed 93 (difference 18)
  - sgt1914 oats: average consumption 1909-1914 = mean of the b) consumption column: cells give 98, printed 163 (difference 65)
  - sgt1914 oats: average consumption 1904-1914 = mean of the b) consumption column: cells give 86, printed 128 (difference 42)
  - sgt1915 wheat: average consumption 1909-1914 = mean of the b) consumption column: cells give 1370, printed 1553 (difference 183)
  - sgt1915 barley: average consumption 1909-1914 = mean of the b) consumption column: cells give 1161, printed 918 (difference -243)
  - sgt1915 oats: average consumption 1909-1914 = mean of the b) consumption column: cells give 131, printed 0 (difference -131)
  - sgt1915 maize: average consumption 1909-1914 = mean of the b) consumption column: cells give 130, printed 180 (difference 50)
  - sgt1915 olive_oil: average consumption 1909-1914 = mean of the b) consumption column: cells give 209, printed 159 (difference -50)
  - sgt1917 wheat: average consumption 1907-1916 = mean of the b) consumption column x 1000: cells give 1553700, printed 1553000 (difference -700)
  - sgt1917 barley: average consumption 1907-1916 = mean of the b) consumption column x 1000: cells give 808500, printed 808000 (difference -500)
  - sgt1918 wheat: average consumption 1908-1917 = mean of the b) consumption column x 1000: cells give 1555900, printed 1556000 (difference 100)
  - sgt1918 barley: average consumption 1908-1917 = mean of the b) consumption column x 1000: cells give 821800, printed 822000 (difference 200)
  - sgt1918 maize: average consumption 1908-1917 = mean of the b) consumption column x 1000: cells give 201400, printed 201000 (difference -400)
  - sgt1921 maize: average consumption 1911-1920 = mean of the b) consumption column x 1000: cells give 211700, printed 255900 (difference 44200)
  - sgt1923 maize: average consumption 1913-1922 = mean of the b) consumption column x 1000: cells give 154700, printed 138200 (difference -16500)
  - sgt1926 maize: average consumption 1916-1925 = mean of the b) consumption column x 1000: cells give 137700, printed 137500 (difference -200)
  - sgt1927 maize: average consumption 1917-1926 = mean of the b) consumption column x 1000: cells give 155800, printed 115800 (difference -40000)
  - sgt1929 wheat: average consumption 1919-1928 = mean of the b) consumption column x 1000: cells give 1753700, printed 1681700 (difference -72000)

- Overlapping printings: 3184 cell comparisons with other editions printing the same cell; 195 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| cereals_stocks / 1906 / wheat / seed | sgt1914 | 0 | sgt1916 | 337 |
| cereals_stocks / 1906 / wheat / surplus_grain | sgt1914 | -64 | sgt1915 | 202 |
| cereals_stocks / 1906 / wheat / surplus_flour | sgt1914 | 211 | sgt1915 | 216 |
| cereals_stocks / 1906 / wheat / consumption | sgt1914 | 1530 | sgt1916 | 1320 |
| cereals_stocks / 1906 / barley / seed | sgt1914 | 0 | sgt1916 | 283 |
| cereals_stocks / 1906 / barley / surplus_grain | sgt1914 | -751 | sgt1915 | 168 |
| cereals_stocks / 1906 / barley / consumption | sgt1914 | 1072 | sgt1916 | 789 |
| cereals_stocks / 1906 / oats / seed | sgt1914 | 28 | sgt1916 | 31 |
| cereals_stocks / 1906 / oats / surplus_grain | sgt1914 | -307 | sgt1915 | -216 |
| cereals_stocks / 1906 / oats / consumption | sgt1914 | 40 | sgt1916 | 37 |
| cereals_stocks / 1906 / maize / seed | sgt1914 | 5 | sgt1916 | 13 |
| cereals_stocks / 1906 / maize / seed | sgt1915 | 50 | sgt1916 | 13 |
| cereals_stocks / 1906 / maize / surplus_grain | sgt1914 | 9 | sgt1915 | 81 |
| cereals_stocks / 1906 / maize / consumption | sgt1914 | 84 | sgt1916 | 78 |
| cereals_stocks / 1907 / wheat / seed | sgt1914 | 0 | sgt1917 | 325 |
| cereals_stocks / 1907 / wheat / surplus_grain | sgt1914 | -105 | sgt1915 | -63 |
| cereals_stocks / 1907 / wheat / surplus_flour | sgt1914 | 191 | sgt1915 | 158 |
| cereals_stocks / 1907 / wheat / consumption | sgt1914 | 1866 | sgt1917 | 1494 |
| cereals_stocks / 1907 / barley / seed | sgt1914 | 0 | sgt1917 | 272 |
| cereals_stocks / 1907 / barley / surplus_grain | sgt1914 | -764 | sgt1915 | -751 |
| cereals_stocks / 1907 / barley / consumption | sgt1914 | 1246 | sgt1917 | 974 |
| cereals_stocks / 1907 / oats / seed | sgt1914 | 28 | sgt1917 | 32 |
| cereals_stocks / 1907 / oats / surplus_grain | sgt1914 | -416 | sgt1915 | -308 |
| cereals_stocks / 1907 / oats / consumption | sgt1914 | 111 | sgt1917 | 107 |
| cereals_stocks / 1907 / maize / seed | sgt1914 | 4 | sgt1917 | 7 |
| cereals_stocks / 1907 / maize / seed | sgt1915 | 45 | sgt1917 | 7 |
| cereals_stocks / 1907 / maize / surplus_grain | sgt1914 | -2 | sgt1915 | 86 |
| cereals_stocks / 1907 / maize / consumption | sgt1914 | 57 | sgt1917 | 56 |
| cereals_stocks / 1908 / wheat / seed | sgt1914 | 0 | sgt1918 | 300 |
| cereals_stocks / 1908 / wheat / surplus_grain | sgt1914 | 276 | sgt1915 | -104 |
| cereals_stocks / 1908 / wheat / surplus_flour | sgt1914 | 373 | sgt1915 | 143 |
| cereals_stocks / 1908 / wheat / consumption | sgt1914 | 1649 | sgt1918 | 1250 |
| cereals_stocks / 1908 / barley / production | sgt1915 | 1401 | sgt1918 | 1101 |
| cereals_stocks / 1908 / barley / seed | sgt1914 | 0 | sgt1918 | 280 |
| cereals_stocks / 1908 / barley / surplus_grain | sgt1914 | 45 | sgt1915 | -663 |
| cereals_stocks / 1908 / barley / consumption | sgt1914 | 1146 | sgt1918 | 785 |
| cereals_stocks / 1908 / oats / production | sgt1914 | 0 | sgt1918 | 469 |
| cereals_stocks / 1908 / oats / production | sgt1915 | 252 | sgt1918 | 469 |
| cereals_stocks / 1908 / oats / seed | sgt1914 | 0 | sgt1918 | 51 |
| cereals_stocks / 1908 / oats / surplus_grain | sgt1914 | 0 | sgt1915 | -416 |
| cereals_stocks / 1908 / oats / consumption | sgt1914 | 0 | sgt1918 | 25 |
| cereals_stocks / 1908 / maize / seed | sgt1914 | 5 | sgt1918 | 8 |
| cereals_stocks / 1908 / maize / seed | sgt1915 | 50 | sgt1918 | 8 |
| cereals_stocks / 1908 / maize / surplus_grain | sgt1914 | 173 | sgt1915 | 0 |
| cereals_stocks / 1908 / maize / consumption | sgt1914 | 206 | sgt1918 | 202 |
| cereals_stocks / 1909 / wheat / seed | sgt1914 | 0 | sgt1919 | 364 |
| cereals_stocks / 1909 / wheat / surplus_grain | sgt1914 | -114 | sgt1915 | 276 |
| cereals_stocks / 1909 / wheat / surplus_flour | sgt1914 | 225 | sgt1915 | 280 |
| cereals_stocks / 1909 / wheat / consumption | sgt1914 | 1861 | sgt1919 | 1441 |
| cereals_stocks / 1909 / barley / seed | sgt1914 | 0 | sgt1919 | 317 |
| cereals_stocks / 1909 / barley / surplus_grain | sgt1914 | -792 | sgt1915 | -136 |
| cereals_stocks / 1909 / barley / consumption | sgt1914 | 1208 | sgt1919 | 891 |
| cereals_stocks / 1909 / oats / seed | sgt1914 | 37 | sgt1919 | 42 |
| cereals_stocks / 1909 / oats / surplus_grain | sgt1914 | -361 | sgt1915 | -394 |
| cereals_stocks / 1909 / oats / consumption | sgt1914 | 392 | sgt1919 | 388 |
| cereals_stocks / 1909 / maize / seed | sgt1914 | 5 | sgt1919 | 8 |
| cereals_stocks / 1909 / maize / seed | sgt1915 | 50 | sgt1919 | 8 |
| cereals_stocks / 1909 / maize / surplus_grain | sgt1914 | 1 | sgt1915 | 173 |
| cereals_stocks / 1909 / maize / consumption | sgt1914 | 59 | sgt1919 | 58 |
| cereals_stocks / 1910 / wheat / seed | sgt1914 | 0 | sgt1920 | 421 |
| cereals_stocks / 1910 / wheat / surplus_grain | sgt1914 | 10 | sgt1915 | -114 |
| cereals_stocks / 1910 / wheat / surplus_flour | sgt1914 | 207 | sgt1915 | 169 |
| cereals_stocks / 1910 / wheat / consumption | sgt1914 | 1317 | sgt1920 | 1216 |
| cereals_stocks / 1910 / barley / seed | sgt1914 | 0 | sgt1920 | 300 |
| cereals_stocks / 1910 / barley / surplus_grain | sgt1914 | -144 | sgt1915 | -792 |
| cereals_stocks / 1910 / barley / consumption | sgt1914 | 756 | sgt1920 | 568 |
| cereals_stocks / 1910 / oats / production | sgt1914 | 0 | sgt1920 | 489 |
| cereals_stocks / 1910 / oats / seed | sgt1914 | 0 | sgt1920 | 62 |
| cereals_stocks / 1910 / oats / surplus_grain | sgt1914 | 0 | sgt1915 | -360 |
| cereals_stocks / 1910 / oats / consumption | sgt1914 | 0 | sgt1920 | 19 |
| cereals_stocks / 1910 / maize / seed | sgt1914 | 5 | sgt1920 | 8 |
| cereals_stocks / 1910 / maize / seed | sgt1915 | 50 | sgt1920 | 8 |
| cereals_stocks / 1910 / maize / surplus_grain | sgt1914 | 148 | sgt1915 | 10 |
| cereals_stocks / 1910 / maize / consumption | sgt1914 | 205 | sgt1920 | 233 |
| cereals_stocks / 1911 / wheat / seed | sgt1914 | 0 | sgt1921 | 422 |
| cereals_stocks / 1911 / wheat / surplus_grain | sgt1914 | -618 | sgt1915 | -617 |
| cereals_stocks / 1911 / wheat / surplus_flour | sgt1914 | 260 | sgt1915 | 195 |
| cereals_stocks / 1911 / wheat / consumption | sgt1914 | 1992 | sgt1921 | 1492 |
| cereals_stocks / 1911 / barley / seed | sgt1914 | 0 | sgt1921 | 298 |
| cereals_stocks / 1911 / barley / surplus_grain | sgt1914 | -1386 | sgt1915 | -145 |
| cereals_stocks / 1911 / barley / consumption | sgt1914 | 1514 | sgt1921 | 966 |
| cereals_stocks / 1911 / oats / production | sgt1914 | 675 | sgt1921 | 702 |
| cereals_stocks / 1911 / oats / production | sgt1915 | 675 | sgt1921 | 702 |
| cereals_stocks / 1911 / oats / seed | sgt1914 | 37 | sgt1921 | 42 |
| cereals_stocks / 1911 / oats / surplus_grain | sgt1914 | -605 | sgt1915 | -457 |
| cereals_stocks / 1911 / oats / consumption | sgt1914 | 33 | sgt1921 | 10 |
| cereals_stocks / 1911 / maize / seed | sgt1914 | 4 | sgt1921 | 7 |
| cereals_stocks / 1911 / maize / seed | sgt1915 | 45 | sgt1921 | 7 |
| cereals_stocks / 1911 / maize / surplus_grain | sgt1914 | 19 | sgt1915 | 148 |
| cereals_stocks / 1911 / maize / consumption | sgt1914 | 84 | sgt1921 | 55 |
| cereals_stocks / 1912 / wheat / seed | sgt1914 | 0 | sgt1922 | 455 |
| cereals_stocks / 1912 / wheat / surplus_grain | sgt1914 | 396 | sgt1915 | 195 |
| cereals_stocks / 1912 / wheat / surplus_flour | sgt1914 | 237 | sgt1915 | -617 |
| cereals_stocks / 1912 / wheat / consumption | sgt1914 | 1683 | sgt1922 | 2587 |
| cereals_stocks / 1912 / barley / seed | sgt1914 | 0 | sgt1922 | 344 |
| cereals_stocks / 1912 / barley / surplus_grain | sgt1914 | -49 | sgt1915 | -1386 |
| cereals_stocks / 1912 / barley / consumption | sgt1914 | 621 | sgt1922 | 406 |
| cereals_stocks / 1912 / oats / seed | sgt1914 | 41 | sgt1922 | 46 |
| cereals_stocks / 1912 / oats / surplus_grain | sgt1914 | -339 | sgt1915 | -605 |
| cereals_stocks / 1912 / oats / consumption | sgt1914 | 0 | sgt1922 | 9 |
| cereals_stocks / 1912 / maize / seed | sgt1914 | 2 | sgt1922 | 4 |
| cereals_stocks / 1912 / maize / seed | sgt1915 | 25 | sgt1922 | 4 |
| cereals_stocks / 1912 / maize / surplus_grain | sgt1914 | 223 | sgt1915 | 20 |
| cereals_stocks / 1912 / maize / consumption | sgt1914 | 286 | sgt1922 | 816 |
| cereals_stocks / 1913 / wheat / seed | sgt1914 | 0 | sgt1923 | 300 |
| cereals_stocks / 1913 / wheat / surplus_grain | sgt1914 | 242 | sgt1915 | 396 |
| cereals_stocks / 1913 / wheat / surplus_flour | sgt1914 | 188 | sgt1915 | 178 |
| cereals_stocks / 1913 / wheat / consumption | sgt1914 | 2650 | sgt1923 | 2247 |
| cereals_stocks / 1913 / barley / seed | sgt1914 | 0 | sgt1923 | 198 |
| cereals_stocks / 1913 / barley / surplus_grain | sgt1914 | -597 | sgt1915 | -49 |
| cereals_stocks / 1913 / barley / consumption | sgt1914 | 1453 | sgt1923 | 1053 |
| cereals_stocks / 1913 / oats / production | sgt1914 | 420 | sgt1923 | 524 |
| cereals_stocks / 1913 / oats / production | sgt1915 | 420 | sgt1923 | 524 |
| cereals_stocks / 1913 / oats / seed | sgt1914 | 30 | sgt1923 | 34 |
| cereals_stocks / 1913 / oats / surplus_grain | sgt1914 | -325 | sgt1915 | -339 |
| cereals_stocks / 1913 / oats / consumption | sgt1914 | 65 | sgt1923 | 30 |
| cereals_stocks / 1913 / maize / seed | sgt1914 | 4 | sgt1923 | 7 |
| cereals_stocks / 1913 / maize / seed | sgt1915 | 45 | sgt1923 | 7 |
| cereals_stocks / 1913 / maize / surplus_grain | sgt1914 | 160 | sgt1915 | 223 |
| cereals_stocks / 1913 / maize / consumption | sgt1914 | 186 | sgt1923 | 165 |
| cereals_consumption / 1904-1909 / wheat / avg_consumption_total | sgt1914 | 1824 | sgt1915 | 1286 |
| cereals_consumption / 1904-1909 / wheat / avg_consumption_per_capita | sgt1914 | 101.6 | sgt1915 | 66.3 |
| cereals_consumption / 1904-1909 / barley / avg_consumption_total | sgt1914 | 1151 | sgt1915 | 842 |
| cereals_consumption / 1904-1909 / barley / avg_consumption_per_capita | sgt1914 | 63.9 | sgt1915 | 43.4 |
| cereals_consumption / 1904-1909 / oats / avg_consumption_total | sgt1914 | 93 | sgt1915 | 112 |
| cereals_consumption / 1904-1909 / oats / avg_consumption_per_capita | sgt1914 | 5.2 | sgt1915 | 5.7 |
| cereals_consumption / 1904-1909 / maize / avg_consumption_total | sgt1914 | 127 | sgt1915 | 98 |
| cereals_consumption / 1904-1909 / maize / avg_consumption_per_capita | sgt1914 | 7.0 | sgt1915 | 5.0 |
| cereals_consumption / 1909-1914 / wheat / avg_consumption_total | sgt1914 | 1901 | sgt1915 | 1553 |
| cereals_consumption / 1909-1914 / wheat / avg_consumption_per_capita | sgt1914 | 97.5 | sgt1915 | 80.0 |
| cereals_consumption / 1909-1914 / barley / avg_consumption_total | sgt1914 | 1110 | sgt1915 | 918 |
| cereals_consumption / 1909-1914 / barley / avg_consumption_per_capita | sgt1914 | 57.0 | sgt1915 | 47.8 |
| cereals_consumption / 1909-1914 / oats / avg_consumption_total | sgt1914 | 163 | sgt1915 | 0 |
| cereals_consumption / 1909-1914 / oats / avg_consumption_per_capita | sgt1914 | 8.5 | sgt1915 | 0 |
| cereals_consumption / 1909-1914 / maize / avg_consumption_total | sgt1914 | 164 | sgt1915 | 180 |
| cereals_consumption / 1909-1914 / maize / avg_consumption_per_capita | sgt1914 | 8.4 | sgt1915 | 9.2 |
| cereals_consumption / 1904-1914 / wheat / avg_consumption_total | sgt1914 | 1862 | sgt1915 | 1419 |
| cereals_consumption / 1904-1914 / wheat / avg_consumption_per_capita | sgt1914 | 99.5 | sgt1915 | 73.1 |
| cereals_consumption / 1904-1914 / barley / avg_consumption_total | sgt1914 | 1131 | sgt1915 | 880 |
| cereals_consumption / 1904-1914 / barley / avg_consumption_per_capita | sgt1914 | 60.4 | sgt1915 | 45.4 |
| cereals_consumption / 1904-1914 / oats / avg_consumption_total | sgt1914 | 128 | sgt1915 | 51 |
| cereals_consumption / 1904-1914 / oats / avg_consumption_per_capita | sgt1914 | 6.6 | sgt1915 | 2.8 |
| cereals_consumption / 1904-1914 / maize / avg_consumption_total | sgt1914 | 145 | sgt1915 | 139 |
| cereals_consumption / 1904-1914 / maize / avg_consumption_per_capita | sgt1914 | 7.7 | sgt1915 | 7.1 |
| cereals_stocks / 1906 / wheat / remaining | sgt1915 | 1464 | sgt1916 | 1657 |
| cereals_stocks / 1906 / barley / remaining | sgt1915 | 1708 | sgt1916 | 1072 |
| cereals_stocks / 1906 / oats / remaining | sgt1915 | 128 | sgt1916 | 68 |
| cereals_stocks / 1906 / maize / remaining | sgt1915 | 111 | sgt1916 | 91 |
| cereals_stocks / 1907 / wheat / remaining | sgt1915 | 1550 | sgt1917 | 1819 |
| cereals_stocks / 1907 / barley / remaining | sgt1915 | 987 | sgt1917 | 1246 |
| cereals_stocks / 1907 / oats / remaining | sgt1915 | 215 | sgt1917 | 139 |
| cereals_stocks / 1907 / maize / remaining | sgt1915 | 104 | sgt1917 | 63 |
| cereals_stocks / 1908 / wheat / remaining | sgt1915 | 739 | sgt1918 | 1550 |
| cereals_stocks / 1908 / barley / remaining | sgt1915 | 458 | sgt1918 | 1065 |
| cereals_stocks / 1908 / oats / remaining | sgt1915 | 0 | sgt1918 | 76 |
| cereals_stocks / 1908 / maize / remaining | sgt1915 | 0 | sgt1918 | 210 |
| cereals_stocks / 1909 / wheat / remaining | sgt1915 | 1942 | sgt1919 | 1805 |
| cereals_stocks / 1909 / barley / remaining | sgt1915 | 1547 | sgt1919 | 1208 |
| cereals_stocks / 1909 / oats / remaining | sgt1915 | 364 | sgt1919 | 430 |
| cereals_stocks / 1909 / maize / remaining | sgt1915 | 186 | sgt1919 | 66 |
| cereals_stocks / 1910 / wheat / remaining | sgt1915 | 734 | sgt1920 | 1637 |
| cereals_stocks / 1910 / barley / remaining | sgt1915 | 0 | sgt1920 | 868 |
| cereals_stocks / 1910 / oats / remaining | sgt1915 | 67 | sgt1920 | 81 |
| cereals_stocks / 1910 / maize / remaining | sgt1915 | 22 | sgt1920 | 241 |
| cereals_stocks / 1911 / wheat / remaining | sgt1915 | 1506 | sgt1921 | 1914 |
| cereals_stocks / 1911 / barley / remaining | sgt1915 | 2457 | sgt1921 | 1264 |
| cereals_stocks / 1911 / oats / remaining | sgt1915 | 176 | sgt1921 | 52 |
| cereals_stocks / 1911 / maize / remaining | sgt1915 | 172 | sgt1921 | 62 |
| cereals_stocks / 1912 / wheat / remaining | sgt1915 | 173 | sgt1922 | 3042 |
| cereals_stocks / 1912 / barley / remaining | sgt1915 | 0 | sgt1922 | 750 |
| cereals_stocks / 1912 / oats / remaining | sgt1915 | 0 | sgt1922 | 55 |
| cereals_stocks / 1912 / maize / remaining | sgt1915 | 60 | sgt1922 | 820 |
| cereals_stocks / 1913 / wheat / remaining | sgt1915 | 2494 | sgt1923 | 2547 |
| cereals_stocks / 1913 / barley / remaining | sgt1915 | 1803 | sgt1923 | 1251 |
| cereals_stocks / 1913 / oats / remaining | sgt1915 | 47 | sgt1923 | 64 |
| cereals_stocks / 1913 / maize / remaining | sgt1915 | 208 | sgt1923 | 172 |
| cereals_stocks / 1914 / wheat / remaining | sgt1915 | 578 | sgt1924 | 1220 |
| cereals_stocks / 1914 / barley / remaining | sgt1915 | 0 | sgt1924 | 903 |
| cereals_stocks / 1914 / oats / production | sgt1915 | 100 | sgt1924 | 149 |
| cereals_stocks / 1914 / oats / remaining | sgt1915 | 0 | sgt1924 | 69 |
| cereals_stocks / 1914 / maize / seed | sgt1915 | 57 | sgt1924 | 9 |
| cereals_stocks / 1914 / maize / remaining | sgt1915 | 123 | sgt1924 | 339 |
| cereals_stocks / 1915 / wheat / production | sgt1915 | 3000 | sgt1925 | 2250 |
| cereals_stocks / 1915 / wheat / seed | sgt1915 | 360 | sgt1925 | 447 |
| cereals_stocks / 1915 / wheat / remaining | sgt1915 | 3007 | sgt1925 | 2191 |
| cereals_stocks / 1915 / barley / production | sgt1915 | 2500 | sgt1925 | 2300 |
| cereals_stocks / 1915 / barley / seed | sgt1915 | 250 | sgt1925 | 312 |
| cereals_stocks / 1915 / barley / remaining | sgt1915 | 1567 | sgt1925 | 1413 |
| cereals_stocks / 1915 / oats / production | sgt1915 | 500 | sgt1925 | 640 |
| cereals_stocks / 1915 / oats / seed | sgt1915 | 45 | sgt1925 | 56 |
| cereals_stocks / 1915 / oats / remaining | sgt1915 | 300 | sgt1925 | 95 |
| cereals_stocks / 1915 / maize / seed | sgt1915 | 45 | sgt1925 | 6 |
| cereals_stocks / 1915 / maize / remaining | sgt1915 | 338 | sgt1925 | 60 |
| cereals_stocks / 1924 / wheat / campaign | sgt1925 | 135 | sgt1930 | 531 |
| cereals_stocks / 1924 / wheat / production | sgt1927 | 2740 | sgt1932 | 2710 |

- Flagged cells: not_applicable: 30, total_mismatch: 2.

  - sgt1917 p.317 1916 1907-1916 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1917 p.317 1916 1907-1916 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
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
  - sgt1928 p.421 1927 1918-1927 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1928 p.421 1927 1918-1927 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1929 p.423 1928 1919-1928 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1929 p.423 1928 1919-1928 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1930 p.429 1929 1920-1929 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1930 p.429 1929 1920-1929 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1932 p.423 1931 1912-1931 / barley / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)
  - sgt1932 p.423 1931 1912-1931 / maize / avg_consumption_per_capita / kilograms_per_inhabitant = NA (not_applicable)

## Image versus OCR

- Read cell by cell on the page images (63 printings): sgt1914 f188, sgt1914 f189, sgt1914 f189, sgt1914 f189, sgt1914 f189, sgt1915 f157, sgt1915 f157, sgt1915 f157, sgt1915 f157, sgt1915 f157, sgt1916 f164, sgt1916 f164, sgt1916 f164, sgt1916 f164, sgt1916 f164, sgt1917 f169, sgt1917 f169, sgt1917 f169, sgt1918 f161, sgt1918 f161, sgt1918 f161, sgt1919 f183, sgt1919 f183, sgt1919 f183, sgt1920 f198, sgt1920 f198, sgt1920 f198, sgt1921 f204, sgt1921 f204, sgt1921 f204, sgt1922 f410, sgt1922 f411, sgt1922 f411, sgt1923 f900, sgt1923 f901, sgt1923 f901, sgt1924 f1404, sgt1924 f1405, sgt1924 f1405, sgt1925 f472, sgt1925 f473, sgt1925 f473, sgt1926 f982, sgt1926 f983, sgt1926 f983, sgt1927 f444, sgt1927 f445, sgt1927 f445, sgt1928 f972, sgt1928 f973, sgt1928 f973, sgt1929 f450, sgt1929 f451, sgt1929 f451, sgt1930 f986, sgt1930 f987, sgt1930 f987, sgt1931 f342, sgt1931 f343, sgt1931 f343, sgt1932 f225, sgt1932 f225, sgt1932 f225.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
