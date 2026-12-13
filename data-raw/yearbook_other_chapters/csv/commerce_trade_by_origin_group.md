# Renseignements généraux : classement des produits par pays de provenance et de destination (valeur en francs)

*General information: products by country group of provenance and destination (value in francs).*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1917 (`bc6p06xm9zn`): p. 194, f108; sgt1918 (`bc6p06xkhhr`): p. 208, f115; sgt1919 (`bc6p06x1hp2`): p. 234, f128; sgt1920 (`bc6p06xn9c2`): p. 248, f136; sgt1921 (`bc6p06x1hnq`): p. 264, f143; sgt1922 (`bpt6k9105649x`): p. 264, f288, p. 265, f289; sgt1923 (`bpt6k9105649x`): p. 276, f778; sgt1924 (`bpt6k9105649x`): p. 292, f1282; sgt1925 (`bpt6k9105650k`): p. 326, f350; sgt1926 (`bpt6k9105650k`): p. 296, f860; sgt1927 (`bpt6k91056510`): p. 294, f322; sgt1928 (`bpt6k91056510`): p. 298, f850, p. 299, f851; sgt1929 (`bpt6k9105652d`): p. 300, f328; sgt1930 (`bpt6k9105652d`): p. 306, f864; sgt1931 (`bc6p06z32h3`): p. 310, f262, p. 311, f262; sgt1932 (`bc6p06xpg03`): p. 304, f166, p. 305, f166; sgt1933 (`bc6p06xpt1j`): p. 176, f101; sgt1934 (`bc6p06xk6pp`): p. 172, f99; sgt1935 (`bpt6k9105653t`): p. 172, f192.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 448. Years: 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935.

Unit: francs (current values). value_type: francs.

Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten years; each year is stored once, from the latest edition printing it legibly (1913 from sgt1922, 1914 from sgt1923, 1915 from sgt1924, 1916 from sgt1925, 1917 from sgt1926, 1918-1927 from sgt1927); every other printing of the same cell is compared and the differences listed below.

## Columns

- `census`: edition the value is taken from: the latest edition printing that year legibly (rule 4; see notes on the gutter)
- `table_id`: `general_d` (Renseignements généraux, d) Classement des produits par pays de provenance et de destination)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: calendar year of the trade
- `product_class`: `animal`, `vegetal`, `mineral`, `manufactures` (the four classes of the customs nomenclature)
- `product_class_fr`: as printed
- `origin_group`: `france_algeria` (France and Algeria) or `foreign_colonies` (foreign countries and French colonies): country group of provenance (imports) or destination (exports)
- `origin_group_fr`: column heading as printed
- `flow`: `import` or `export`
- `flow_fr`: as printed
- `measure`: `value`
- `measure_fr`: valeur
- `unit`: `francs`
- `value`: value in francs as printed
- `flag`: empty, `illegible` (gutter, NA) or `total_mismatch` (see notes)

For each of the four classes of products, the table splits imports and exports between two groups of countries: France and Algeria, and foreign countries with the French colonies. A Récapitulation (sum of the classes) and a TOTAL (imports + exports) close each column; they are not stored and were used as checks, together with the b) class lines (`commerce_trade_by_class`: France-Algérie + Étranger = class line of the same edition).

Gutter: the first five years are on the even view, the last five on the odd view. sgt1922 f289: the 1918 France-Algérie column loses leading digits on `mineral` export and TOTAL (`?`); sgt1923 f779: the 1919 France-Algérie column is cut on every line (all `?`); these are stored from the latest legible printing (9 illegible printed cells, not compared). sgt1925 (1920 Étranger and 1921 France-Algérie columns at the gutter edge), sgt1926 and sgt1927 (1922 Étranger column compressed against the gutter) are legible throughout.

Misprints (printed values kept, flagged `total_mismatch` in each printing carrying them): (i) 1915 `manufactures` import, Étranger 19.776.907 (sgt1922-1924, the editions printing 1915): the classes exceed the Récapitulation by 200 and the c) categories give 45.087.412 for the class, so this cell (not France-Algérie) carries the 200-franc error already seen in the b) class line. (ii) 1918 `animal` import, France-Algérie 5.027.593 (all six editions): the Récapitulation is 1.000.000 higher than the classes and the b) line (8.036.067) implies about 6.030.000. (iii) 1918 `manufactures` import, Étranger 63.477.415 (all six editions): the b) line (112.551.419) less France-Algérie gives 63.747.417 and the Récapitulation 63.747.415 (transposed digits). (iv) 1920 `manufactures` import, France-Algérie: sgt1922 prints 241.075.431, which agrees with the Récapitulation and the b) line; sgt1923-1927 print 241.507.431 (a reprint error, 432.000 too high, which fails both checks in each of the five reprints). The five reprints are passed over (`PASS_OVER`) and the cell is stored from sgt1922 (241.075.431, unflagged; before sgt1925-1927 were added it was stored from sgt1924 with the flag). (v) 1923 `manufactures` import (sgt1923-1927): France-Algérie 452.548.838, 6.000.000 below the Récapitulation and the b) line (implying 458.548.838), and Étranger 95.088.696, 90 above what the Récapitulation and the b) line imply. (vi) 1918 `manufactures` import, France-Algérie: sgt1927 prints 84.804.002 (f322, re-read on the crop: clearly 84) where sgt1922-1926 print 48.804.002; with it the classes exceed the Récapitulation (75.609.140, printed in every edition) by 35.000.000 and the b) class line by 35.729.998, where the earlier printings fail only by the residuals of (ii)-(iii). The sgt1927 printing (flagged) is passed over and the cell is stored from sgt1926 (48.804.002).

Explanation of the other failed checks (every cell re-read on a native-resolution crop): 1918 (all six editions) a residual of 3.000 on `animal` import and of 2 between `mineral` and `manufactures` import against the b) lines, part of misprints (ii)-(iii), whose exact correct figures the totals do not fix. 1918 Étranger TOTAL: sgt1922 prints 171.239.679 (= Récapitulation import + export), sgt1923-1927 171.239.697 (reprint transposition; totals not stored). 1924 (sgt1924-1927, the same cells in the four printings): the Récapitulation (676.369.187 + 251.574.695 import, 294.041.360 + 288.312.185 export) agrees exactly with table a) and the c) TOTAUX, but the class cells exceed it by 10 (France-Algérie import), 199.910 (Étranger import) and fall 4 short (Étranger export); the France-Algérie TOTAL 970.408.547 is 2.000 below its Récapitulation. The 1924 b) class lines are themselves inconsistent with table a) (see `commerce_trade_by_class`); against them the class cells also differ on `animal` and `vegetal` import (100.000 each) and `vegetal` export (4). The c) categories of the same edition agree with these cells on `animal` export (54.347.670) and come close on `manufactures` (import 604.302.406 against 604.302.386, export 44.630.178 against 44.640.178), so the faulty cells cannot be identified; nothing is flagged. sgt1925, sgt1926 and sgt1927 reprint the 1924 column unchanged (f351, f861, f323 re-read), so the reprints do not settle it. Apart from (vi), sgt1925-1927 fail no check that the earlier editions pass, and 1925-1927 are exact in every check.

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 2351; passed: 2039; failed: 312.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1917 p.194 (f108) by_origin_group 1909.F: classes, export = Récapitulation: cells give 54097240, printed 54958878 (difference 861638)
  - sgt1917 p.194 (f108) by_origin_group 1909.E: classes, export = Récapitulation: cells give 65834247, printed 54207157 (difference -11627090)
  - sgt1917 p.194 (f108) by_origin_group 1909: manufactures export, France-Algérie + Étranger = b) class line: cells give 16783045, printed 6017593 (difference -10765452)
  - sgt1917 p.194 (f108) by_origin_group 1910: animal import, France-Algérie + Étranger = b) class line: cells give 6126348, printed 6156348 (difference 30000)
  - sgt1917 p.195 (f108) by_origin_group 1915.E: classes, import = Récapitulation: cells give 45614812, printed 45614612 (difference -200)
  - sgt1918 p.208 (f115) by_origin_group 1909.F: classes, export = Récapitulation: cells give 54097240, printed 54958878 (difference 861638)
  - sgt1918 p.208 (f115) by_origin_group 1909.E: classes, export = Récapitulation: cells give 65834247, printed 54207157 (difference -11627090)
  - sgt1918 p.208 (f115) by_origin_group 1909: manufactures export, France-Algérie + Étranger = b) class line: cells give 16783045, printed 6017593 (difference -10765452)
  - sgt1918 p.208 (f115) by_origin_group 1910: animal import, France-Algérie + Étranger = b) class line: cells give 6126348, printed 6156348 (difference 30000)
  - sgt1918 p.209 (f115) by_origin_group 1915.E: classes, import = Récapitulation: cells give 45614812, printed 45614612 (difference -200)
  - sgt1918 p.209 (f115) by_origin_group 1918.F: classes, import = Récapitulation: cells give 74609140, printed 75609140 (difference 1000000)
  - sgt1918 p.209 (f115) by_origin_group 1918.E: classes, import = Récapitulation: cells give 131560448, printed 131833448 (difference 273000)
  - sgt1918 p.209 (f115) by_origin_group 1918: animal import, France-Algérie + Étranger = b) class line: cells give 7033067, printed 8036067 (difference 1003000)
  - sgt1918 p.209 (f115) by_origin_group 1918: mineral import, France-Algérie + Étranger = b) class line: cells give 34285833, printed 34285831 (difference -2)
  - sgt1918 p.209 (f115) by_origin_group 1918: manufactures import, France-Algérie + Étranger = b) class line: cells give 112281417, printed 112551419 (difference 270002)
  - sgt1919 p.234 (f128) by_origin_group 1910: animal import, France-Algérie + Étranger = b) class line: cells give 6126348, printed 6156348 (difference 30000)
  - sgt1919 p.235 (f128) by_origin_group 1915.E: classes, import = Récapitulation: cells give 45614812, printed 45614612 (difference -200)
  - sgt1919 p.235 (f128) by_origin_group 1918.F: classes, import = Récapitulation: cells give 74609140, printed 75609140 (difference 1000000)
  - sgt1919 p.235 (f128) by_origin_group 1918.E: classes, import = Récapitulation: cells give 131560448, printed 131833448 (difference 273000)
  - sgt1919 p.235 (f128) by_origin_group 1918: animal import, France-Algérie + Étranger = b) class line: cells give 7033067, printed 8036067 (difference 1003000)
  - sgt1919 p.235 (f128) by_origin_group 1918: mineral import, France-Algérie + Étranger = b) class line: cells give 34285833, printed 34285831 (difference -2)
  - sgt1919 p.235 (f128) by_origin_group 1918: manufactures import, France-Algérie + Étranger = b) class line: cells give 112281417, printed 112551419 (difference 270002)
  - sgt1920 p.248 (f136) by_origin_group 1915.E: classes, import = Récapitulation: cells give 45614812, printed 45614612 (difference -200)
  - sgt1920 p.249 (f136) by_origin_group 1918.F: classes, import = Récapitulation: cells give 74609140, printed 75609140 (difference 1000000)
  - sgt1920 p.249 (f136) by_origin_group 1918.E: classes, import = Récapitulation: cells give 131560448, printed 131833448 (difference 273000)
  - sgt1920 p.249 (f136) by_origin_group 1918: animal import, France-Algérie + Étranger = b) class line: cells give 7033067, printed 8036067 (difference 1003000)
  - sgt1920 p.249 (f136) by_origin_group 1918: mineral import, France-Algérie + Étranger = b) class line: cells give 34285833, printed 34285831 (difference -2)
  - sgt1920 p.249 (f136) by_origin_group 1918: manufactures import, France-Algérie + Étranger = b) class line: cells give 112281417, printed 112551419 (difference 270002)
  - sgt1921 p.264 (f143) by_origin_group 1915.E: classes, import = Récapitulation: cells give 45614812, printed 45614612 (difference -200)
  - sgt1921 p.265 (f143) by_origin_group 1918.F: classes, import = Récapitulation: cells give 74609140, printed 75609140 (difference 1000000)
  - sgt1921 p.265 (f143) by_origin_group 1918.E: classes, import = Récapitulation: cells give 131560448, printed 131833448 (difference 273000)
  - sgt1921 p.265 (f143) by_origin_group 1918: animal import, France-Algérie + Étranger = b) class line: cells give 7033067, printed 8036067 (difference 1003000)
  - sgt1921 p.265 (f143) by_origin_group 1918: mineral import, France-Algérie + Étranger = b) class line: cells give 34285833, printed 34285831 (difference -2)
  - sgt1921 p.265 (f143) by_origin_group 1918: manufactures import, France-Algérie + Étranger = b) class line: cells give 112281417, printed 112551419 (difference 270002)
  - sgt1922 p.264 (f288) by_origin_group 1915.E: classes, import = Récapitulation: cells give 45614812, printed 45614612 (difference -200)
  - sgt1922 p.265 (f289) by_origin_group 1918.F: classes, import = Récapitulation: cells give 74609140, printed 75609140 (difference 1000000)
  - sgt1922 p.265 (f289) by_origin_group 1918.E: classes, import = Récapitulation: cells give 131560448, printed 131833448 (difference 273000)
  - sgt1922 p.265 (f289) by_origin_group 1918: animal import, France-Algérie + Étranger = b) class line: cells give 7033067, printed 8036067 (difference 1003000)
  - sgt1922 p.265 (f289) by_origin_group 1918: mineral import, France-Algérie + Étranger = b) class line: cells give 34285833, printed 34285831 (difference -2)
  - sgt1922 p.265 (f289) by_origin_group 1918: manufactures import, France-Algérie + Étranger = b) class line: cells give 112281417, printed 112551419 (difference 270002)
  - sgt1923 p.276 (f778) by_origin_group 1915.E: classes, import = Récapitulation: cells give 45614812, printed 45614612 (difference -200)
  - sgt1923 p.276 (f778) by_origin_group 1918.F: classes, import = Récapitulation: cells give 74609140, printed 75609140 (difference 1000000)
  - sgt1923 p.276 (f778) by_origin_group 1918.E: classes, import = Récapitulation: cells give 131560448, printed 131833448 (difference 273000)
  - sgt1923 p.276 (f778) by_origin_group 1918.E: Récapitulation import + export = Total: cells give 171239679, printed 171239697 (difference 18)
  - sgt1923 p.276 (f778) by_origin_group 1918: animal import, France-Algérie + Étranger = b) class line: cells give 7033067, printed 8036067 (difference 1003000)
  - sgt1923 p.276 (f778) by_origin_group 1918: mineral import, France-Algérie + Étranger = b) class line: cells give 34285833, printed 34285831 (difference -2)
  - sgt1923 p.276 (f778) by_origin_group 1918: manufactures import, France-Algérie + Étranger = b) class line: cells give 112281417, printed 112551419 (difference 270002)
  - sgt1923 p.277 (f779) by_origin_group 1920.F: classes, import = Récapitulation: cells give 329178447, printed 328746447 (difference -432000)
  - sgt1923 p.277 (f779) by_origin_group 1923.F: classes, import = Récapitulation: cells give 572476490, printed 578476490 (difference 6000000)
  - sgt1923 p.277 (f779) by_origin_group 1923.E: classes, import = Récapitulation: cells give 238982820, printed 238982730 (difference -90)
  - sgt1923 p.277 (f779) by_origin_group 1920: manufactures import, France-Algérie + Étranger = b) class line: cells give 401492263, printed 401060263 (difference -432000)
  - sgt1923 p.277 (f779) by_origin_group 1923: manufactures import, France-Algérie + Étranger = b) class line: cells give 547637534, printed 553637444 (difference 5999910)
  - sgt1924 p.292 (f1282) by_origin_group 1915.E: classes, import = Récapitulation: cells give 45614812, printed 45614612 (difference -200)
  - sgt1924 p.292 (f1282) by_origin_group 1918.F: classes, import = Récapitulation: cells give 74609140, printed 75609140 (difference 1000000)
  - sgt1924 p.292 (f1282) by_origin_group 1918.E: classes, import = Récapitulation: cells give 131560448, printed 131833448 (difference 273000)
  - sgt1924 p.292 (f1282) by_origin_group 1918.E: Récapitulation import + export = Total: cells give 171239679, printed 171239697 (difference 18)
  - sgt1924 p.292 (f1282) by_origin_group 1918: animal import, France-Algérie + Étranger = b) class line: cells give 7033067, printed 8036067 (difference 1003000)
  - sgt1924 p.292 (f1282) by_origin_group 1918: mineral import, France-Algérie + Étranger = b) class line: cells give 34285833, printed 34285831 (difference -2)
  - sgt1924 p.292 (f1282) by_origin_group 1918: manufactures import, France-Algérie + Étranger = b) class line: cells give 112281417, printed 112551419 (difference 270002)
  - sgt1924 p.293 (f1283) by_origin_group 1920.F: classes, import = Récapitulation: cells give 329178447, printed 328746447 (difference -432000)
  - sgt1924 p.293 (f1283) by_origin_group 1923.F: classes, import = Récapitulation: cells give 572476490, printed 578476490 (difference 6000000)
  - sgt1924 p.293 (f1283) by_origin_group 1923.E: classes, import = Récapitulation: cells give 238982820, printed 238982730 (difference -90)
  - sgt1924 p.293 (f1283) by_origin_group 1924.F: classes, import = Récapitulation: cells give 676369197, printed 676369187 (difference -10)
  - sgt1924 p.293 (f1283) by_origin_group 1924.F: Récapitulation import + export = Total: cells give 970410547, printed 970408547 (difference -2000)
  - sgt1924 p.293 (f1283) by_origin_group 1924.E: classes, import = Récapitulation: cells give 251774605, printed 251574695 (difference -199910)
  - sgt1924 p.293 (f1283) by_origin_group 1924.E: classes, export = Récapitulation: cells give 288312181, printed 288312185 (difference 4)
  - sgt1924 p.293 (f1283) by_origin_group 1920: manufactures import, France-Algérie + Étranger = b) class line: cells give 401492263, printed 401060263 (difference -432000)
  - sgt1924 p.293 (f1283) by_origin_group 1923: manufactures import, France-Algérie + Étranger = b) class line: cells give 547637534, printed 553637444 (difference 5999910)
  - sgt1924 p.293 (f1283) by_origin_group 1924: animal import, France-Algérie + Étranger = b) class line: cells give 39641922, printed 39541922 (difference -100000)
  - sgt1924 p.293 (f1283) by_origin_group 1924: animal export, France-Algérie + Étranger = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1924 p.293 (f1283) by_origin_group 1924: vegetal import, France-Algérie + Étranger = b) class line: cells give 190896469, printed 190796469 (difference -100000)
  - sgt1924 p.293 (f1283) by_origin_group 1924: vegetal export, France-Algérie + Étranger = b) class line: cells give 225896478, printed 225896482 (difference 4)
  - sgt1924 p.293 (f1283) by_origin_group 1924: manufactures import, France-Algérie + Étranger = b) class line: cells give 604302386, printed 606302506 (difference 2000120)
  - sgt1924 p.293 (f1283) by_origin_group 1924: manufactures export, France-Algérie + Étranger = b) class line: cells give 44640178, printed 44739278 (difference 99100)
  - sgt1925 p.326 (f350) by_origin_group 1918.F: classes, import = Récapitulation: cells give 74609140, printed 75609140 (difference 1000000)
  - sgt1925 p.326 (f350) by_origin_group 1918.E: classes, import = Récapitulation: cells give 131560448, printed 131833448 (difference 273000)
  - sgt1925 p.326 (f350) by_origin_group 1918.E: Récapitulation import + export = Total: cells give 171239679, printed 171239697 (difference 18)
  - sgt1925 p.326 (f350) by_origin_group 1920.F: classes, import = Récapitulation: cells give 329178447, printed 328746447 (difference -432000)
  - sgt1925 p.326 (f350) by_origin_group 1918: animal import, France-Algérie + Étranger = b) class line: cells give 7033067, printed 8036067 (difference 1003000)
  - sgt1925 p.326 (f350) by_origin_group 1918: mineral import, France-Algérie + Étranger = b) class line: cells give 34285833, printed 34285831 (difference -2)
  - sgt1925 p.326 (f350) by_origin_group 1918: manufactures import, France-Algérie + Étranger = b) class line: cells give 112281417, printed 112551419 (difference 270002)
  - sgt1925 p.326 (f350) by_origin_group 1920: manufactures import, France-Algérie + Étranger = b) class line: cells give 401492263, printed 401060263 (difference -432000)
  - sgt1925 p.327 (f351) by_origin_group 1923.F: classes, import = Récapitulation: cells give 572476490, printed 578476490 (difference 6000000)
  - sgt1925 p.327 (f351) by_origin_group 1923.E: classes, import = Récapitulation: cells give 238982820, printed 238982730 (difference -90)
  - sgt1925 p.327 (f351) by_origin_group 1924.F: classes, import = Récapitulation: cells give 676369197, printed 676369187 (difference -10)
  - sgt1925 p.327 (f351) by_origin_group 1924.F: Récapitulation import + export = Total: cells give 970410547, printed 970408547 (difference -2000)
  - sgt1925 p.327 (f351) by_origin_group 1924.E: classes, import = Récapitulation: cells give 251774605, printed 251574695 (difference -199910)
  - sgt1925 p.327 (f351) by_origin_group 1924.E: classes, export = Récapitulation: cells give 288312181, printed 288312185 (difference 4)
  - sgt1925 p.327 (f351) by_origin_group 1923: manufactures import, France-Algérie + Étranger = b) class line: cells give 547637534, printed 553637444 (difference 5999910)
  - sgt1925 p.327 (f351) by_origin_group 1924: animal import, France-Algérie + Étranger = b) class line: cells give 39641922, printed 39541922 (difference -100000)
  - sgt1925 p.327 (f351) by_origin_group 1924: animal export, France-Algérie + Étranger = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1925 p.327 (f351) by_origin_group 1924: vegetal import, France-Algérie + Étranger = b) class line: cells give 190896469, printed 190796469 (difference -100000)
  - sgt1925 p.327 (f351) by_origin_group 1924: vegetal export, France-Algérie + Étranger = b) class line: cells give 225896478, printed 225896482 (difference 4)
  - sgt1925 p.327 (f351) by_origin_group 1924: manufactures import, France-Algérie + Étranger = b) class line: cells give 604302386, printed 606302506 (difference 2000120)
  - sgt1925 p.327 (f351) by_origin_group 1924: manufactures export, France-Algérie + Étranger = b) class line: cells give 44640178, printed 44739278 (difference 99100)
  - sgt1926 p.296 (f860) by_origin_group 1918.F: classes, import = Récapitulation: cells give 74609140, printed 75609140 (difference 1000000)
  - sgt1926 p.296 (f860) by_origin_group 1918.E: classes, import = Récapitulation: cells give 131560448, printed 131833448 (difference 273000)
  - sgt1926 p.296 (f860) by_origin_group 1918.E: Récapitulation import + export = Total: cells give 171239679, printed 171239697 (difference 18)
  - sgt1926 p.296 (f860) by_origin_group 1920.F: classes, import = Récapitulation: cells give 329178447, printed 328746447 (difference -432000)
  - sgt1926 p.296 (f860) by_origin_group 1918: animal import, France-Algérie + Étranger = b) class line: cells give 7033067, printed 8036067 (difference 1003000)
  - sgt1926 p.296 (f860) by_origin_group 1918: mineral import, France-Algérie + Étranger = b) class line: cells give 34285833, printed 34285831 (difference -2)
  - sgt1926 p.296 (f860) by_origin_group 1918: manufactures import, France-Algérie + Étranger = b) class line: cells give 112281417, printed 112551419 (difference 270002)
  - sgt1926 p.296 (f860) by_origin_group 1920: manufactures import, France-Algérie + Étranger = b) class line: cells give 401492263, printed 401060263 (difference -432000)
  - sgt1926 p.297 (f861) by_origin_group 1923.F: classes, import = Récapitulation: cells give 572476490, printed 578476490 (difference 6000000)
  - sgt1926 p.297 (f861) by_origin_group 1923.E: classes, import = Récapitulation: cells give 238982820, printed 238982730 (difference -90)
  - sgt1926 p.297 (f861) by_origin_group 1924.F: classes, import = Récapitulation: cells give 676369197, printed 676369187 (difference -10)
  - sgt1926 p.297 (f861) by_origin_group 1924.F: Récapitulation import + export = Total: cells give 970410547, printed 970408547 (difference -2000)
  - sgt1926 p.297 (f861) by_origin_group 1924.E: classes, import = Récapitulation: cells give 251774605, printed 251574695 (difference -199910)
  - sgt1926 p.297 (f861) by_origin_group 1924.E: classes, export = Récapitulation: cells give 288312181, printed 288312185 (difference 4)
  - sgt1926 p.297 (f861) by_origin_group 1923: manufactures import, France-Algérie + Étranger = b) class line: cells give 547637534, printed 553637444 (difference 5999910)
  - sgt1926 p.297 (f861) by_origin_group 1924: animal import, France-Algérie + Étranger = b) class line: cells give 39641922, printed 39541922 (difference -100000)
  - sgt1926 p.297 (f861) by_origin_group 1924: animal export, France-Algérie + Étranger = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1926 p.297 (f861) by_origin_group 1924: vegetal import, France-Algérie + Étranger = b) class line: cells give 190896469, printed 190796469 (difference -100000)
  - sgt1926 p.297 (f861) by_origin_group 1924: vegetal export, France-Algérie + Étranger = b) class line: cells give 225896478, printed 225896482 (difference 4)
  - sgt1926 p.297 (f861) by_origin_group 1924: manufactures import, France-Algérie + Étranger = b) class line: cells give 604302386, printed 606302506 (difference 2000120)
  - sgt1926 p.297 (f861) by_origin_group 1924: manufactures export, France-Algérie + Étranger = b) class line: cells give 44640178, printed 44739278 (difference 99100)
  - sgt1927 p.294 (f322) by_origin_group 1918.F: classes, import = Récapitulation: cells give 110609140, printed 75609140 (difference -35000000)
  - sgt1927 p.294 (f322) by_origin_group 1918.E: classes, import = Récapitulation: cells give 131560448, printed 131833448 (difference 273000)
  - sgt1927 p.294 (f322) by_origin_group 1918.E: Récapitulation import + export = Total: cells give 171239679, printed 171239697 (difference 18)
  - sgt1927 p.294 (f322) by_origin_group 1920.F: classes, import = Récapitulation: cells give 329178447, printed 328746447 (difference -432000)
  - sgt1927 p.294 (f322) by_origin_group 1918: animal import, France-Algérie + Étranger = b) class line: cells give 7033067, printed 8036067 (difference 1003000)
  - sgt1927 p.294 (f322) by_origin_group 1918: mineral import, France-Algérie + Étranger = b) class line: cells give 34285833, printed 34285831 (difference -2)
  - sgt1927 p.294 (f322) by_origin_group 1918: manufactures import, France-Algérie + Étranger = b) class line: cells give 148281417, printed 112551419 (difference -35729998)
  - sgt1927 p.294 (f322) by_origin_group 1920: manufactures import, France-Algérie + Étranger = b) class line: cells give 401492263, printed 401060263 (difference -432000)
  - sgt1927 p.295 (f323) by_origin_group 1923.F: classes, import = Récapitulation: cells give 572476490, printed 578476490 (difference 6000000)
  - sgt1927 p.295 (f323) by_origin_group 1923.E: classes, import = Récapitulation: cells give 238982820, printed 238982730 (difference -90)
  - sgt1927 p.295 (f323) by_origin_group 1924.F: classes, import = Récapitulation: cells give 676369197, printed 676369187 (difference -10)
  - sgt1927 p.295 (f323) by_origin_group 1924.F: Récapitulation import + export = Total: cells give 970410547, printed 970408547 (difference -2000)
  - sgt1927 p.295 (f323) by_origin_group 1924.E: classes, import = Récapitulation: cells give 251774605, printed 251574695 (difference -199910)
  - sgt1927 p.295 (f323) by_origin_group 1924.E: classes, export = Récapitulation: cells give 288312181, printed 288312185 (difference 4)
  - sgt1927 p.295 (f323) by_origin_group 1923: manufactures import, France-Algérie + Étranger = b) class line: cells give 547637534, printed 553637444 (difference 5999910)
  - sgt1927 p.295 (f323) by_origin_group 1924: animal import, France-Algérie + Étranger = b) class line: cells give 39641922, printed 39541922 (difference -100000)
  - sgt1927 p.295 (f323) by_origin_group 1924: animal export, France-Algérie + Étranger = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1927 p.295 (f323) by_origin_group 1924: vegetal import, France-Algérie + Étranger = b) class line: cells give 190896469, printed 190796469 (difference -100000)
  - sgt1927 p.295 (f323) by_origin_group 1924: vegetal export, France-Algérie + Étranger = b) class line: cells give 225896478, printed 225896482 (difference 4)
  - sgt1927 p.295 (f323) by_origin_group 1924: manufactures import, France-Algérie + Étranger = b) class line: cells give 604302386, printed 606302506 (difference 2000120)
  - sgt1927 p.295 (f323) by_origin_group 1924: manufactures export, France-Algérie + Étranger = b) class line: cells give 44640178, printed 44739278 (difference 99100)
  - sgt1928 p.298 (f850) by_origin_group 1920.F: classes, import = Récapitulation: cells give 329178447, printed 328746447 (difference -432000)
  - sgt1928 p.298 (f850) by_origin_group 1920.E: classes, export = Récapitulation: cells give 124899538, printed 134899538 (difference 10000000)
  - sgt1928 p.298 (f850) by_origin_group 1923.F: classes, import = Récapitulation: cells give 572476490, printed 578476490 (difference 6000000)
  - sgt1928 p.298 (f850) by_origin_group 1923.E: classes, import = Récapitulation: cells give 238982820, printed 238982730 (difference -90)
  - sgt1928 p.298 (f850) by_origin_group 1920: manufactures import, France-Algérie + Étranger = b) class line: cells give 401492263, printed 401060263 (difference -432000)
  - sgt1928 p.298 (f850) by_origin_group 1920: manufactures export, France-Algérie + Étranger = b) class line: cells give 22883665, printed 32883665 (difference 10000000)
  - sgt1928 p.298 (f850) by_origin_group 1923: manufactures import, France-Algérie + Étranger = b) class line: cells give 547637534, printed 553637444 (difference 5999910)
  - sgt1928 p.299 (f851) by_origin_group 1924.F: classes, import = Récapitulation: cells give 676369197, printed 676369187 (difference -10)
  - sgt1928 p.299 (f851) by_origin_group 1924.F: Récapitulation import + export = Total: cells give 970410547, printed 970408547 (difference -2000)
  - sgt1928 p.299 (f851) by_origin_group 1924.E: classes, import = Récapitulation: cells give 251774605, printed 251574695 (difference -199910)
  - sgt1928 p.299 (f851) by_origin_group 1924.E: classes, export = Récapitulation: cells give 288312181, printed 288312185 (difference 4)
  - sgt1928 p.299 (f851) by_origin_group 1924: animal import, France-Algérie + Étranger = b) class line: cells give 39641922, printed 39541922 (difference -100000)
  - sgt1928 p.299 (f851) by_origin_group 1924: animal export, France-Algérie + Étranger = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1928 p.299 (f851) by_origin_group 1924: vegetal import, France-Algérie + Étranger = b) class line: cells give 190896469, printed 190796469 (difference -100000)
  - sgt1928 p.299 (f851) by_origin_group 1924: vegetal export, France-Algérie + Étranger = b) class line: cells give 225896478, printed 225896482 (difference 4)
  - sgt1928 p.299 (f851) by_origin_group 1924: manufactures import, France-Algérie + Étranger = b) class line: cells give 604302386, printed 606302506 (difference 2000120)
  - sgt1928 p.299 (f851) by_origin_group 1924: manufactures export, France-Algérie + Étranger = b) class line: cells give 44640178, printed 44739278 (difference 99100)
  - sgt1928 p.299 (f851) by_origin_group 1928: animal import, France-Algérie + Étranger = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1928 p.299 (f851) by_origin_group 1928: vegetal import, France-Algérie + Étranger = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1929 p.300 (f328) by_origin_group 1920.F: classes, import = Récapitulation: cells give 329178447, printed 328746447 (difference -432000)
  - sgt1929 p.300 (f328) by_origin_group 1920.E: classes, export = Récapitulation: cells give 124899538, printed 134899538 (difference 10000000)
  - sgt1929 p.300 (f328) by_origin_group 1923.F: classes, import = Récapitulation: cells give 572476490, printed 578476490 (difference 6000000)
  - sgt1929 p.300 (f328) by_origin_group 1923.E: classes, import = Récapitulation: cells give 238982820, printed 238982730 (difference -90)
  - sgt1929 p.300 (f328) by_origin_group 1924.F: classes, import = Récapitulation: cells give 676369197, printed 676369187 (difference -10)
  - sgt1929 p.300 (f328) by_origin_group 1924.F: Récapitulation import + export = Total: cells give 970410547, printed 970408547 (difference -2000)
  - sgt1929 p.300 (f328) by_origin_group 1924.E: classes, import = Récapitulation: cells give 251774605, printed 251574695 (difference -199910)
  - sgt1929 p.300 (f328) by_origin_group 1924.E: classes, export = Récapitulation: cells give 288312181, printed 288312185 (difference 4)
  - sgt1929 p.300 (f328) by_origin_group 1920: manufactures import, France-Algérie + Étranger = b) class line: cells give 401492263, printed 401060263 (difference -432000)
  - sgt1929 p.300 (f328) by_origin_group 1920: manufactures export, France-Algérie + Étranger = b) class line: cells give 22883665, printed 32883665 (difference 10000000)
  - sgt1929 p.300 (f328) by_origin_group 1923: manufactures import, France-Algérie + Étranger = b) class line: cells give 547637534, printed 553637444 (difference 5999910)
  - sgt1929 p.300 (f328) by_origin_group 1924: animal import, France-Algérie + Étranger = b) class line: cells give 39641922, printed 39541922 (difference -100000)
  - sgt1929 p.300 (f328) by_origin_group 1924: animal export, France-Algérie + Étranger = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1929 p.300 (f328) by_origin_group 1924: vegetal import, France-Algérie + Étranger = b) class line: cells give 190896469, printed 190796469 (difference -100000)
  - sgt1929 p.300 (f328) by_origin_group 1924: vegetal export, France-Algérie + Étranger = b) class line: cells give 225896478, printed 225896482 (difference 4)
  - sgt1929 p.300 (f328) by_origin_group 1924: manufactures import, France-Algérie + Étranger = b) class line: cells give 604302386, printed 606302506 (difference 2000120)
  - sgt1929 p.300 (f328) by_origin_group 1924: manufactures export, France-Algérie + Étranger = b) class line: cells give 44640178, printed 44739278 (difference 99100)
  - sgt1929 p.301 (f329) by_origin_group 1928.E: classes, import = Récapitulation: cells give 368311900, printed 460435000 (difference 92123100)
  - sgt1929 p.301 (f329) by_origin_group 1928.E: classes, export = Récapitulation: cells give 423361600, printed 559429000 (difference 136067400)
  - sgt1929 p.301 (f329) by_origin_group 1929.E: classes, import = Récapitulation: cells give 539449600, printed 539449000 (difference -600)
  - sgt1929 p.301 (f329) by_origin_group 1928: animal import, France-Algérie + Étranger = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1929 p.301 (f329) by_origin_group 1928: vegetal import, France-Algérie + Étranger = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1929 p.301 (f329) by_origin_group 1928: mineral import, France-Algérie + Étranger = b) class line: cells give 73626900, printed 165750000 (difference 92123100)
  - sgt1929 p.301 (f329) by_origin_group 1928: mineral export, France-Algérie + Étranger = b) class line: cells give 133152600, printed 269220000 (difference 136067400)
  - sgt1929 p.301 (f329) by_origin_group 1929: manufactures import, France-Algérie + Étranger = b) class line: cells give 1286614600, printed 1286614000 (difference -600)
  - sgt1930 p.306 (f864) by_origin_group 1923.F: classes, import = Récapitulation: cells give 572476490, printed 578476490 (difference 6000000)
  - sgt1930 p.306 (f864) by_origin_group 1923.E: classes, import = Récapitulation: cells give 238982820, printed 238982730 (difference -90)
  - sgt1930 p.306 (f864) by_origin_group 1923.E: Récapitulation import + export = Total: cells give 477690853, printed 477690538 (difference -315)
  - sgt1930 p.306 (f864) by_origin_group 1924.F: classes, import = Récapitulation: cells give 676369197, printed 676369187 (difference -10)
  - sgt1930 p.306 (f864) by_origin_group 1924.F: Récapitulation import + export = Total: cells give 970410547, printed 970408547 (difference -2000)
  - sgt1930 p.306 (f864) by_origin_group 1924.E: classes, import = Récapitulation: cells give 251774605, printed 251574695 (difference -199910)
  - sgt1930 p.306 (f864) by_origin_group 1924.E: classes, export = Récapitulation: cells give 288312181, printed 288312185 (difference 4)
  - sgt1930 p.306 (f864) by_origin_group 1925.E: classes, export = Récapitulation: cells give 394959020, printed 394955020 (difference -4000)
  - sgt1930 p.306 (f864) by_origin_group 1923: manufactures import, France-Algérie + Étranger = b) class line: cells give 547637534, printed 553637444 (difference 5999910)
  - sgt1930 p.306 (f864) by_origin_group 1924: animal import, France-Algérie + Étranger = b) class line: cells give 39641922, printed 39541922 (difference -100000)
  - sgt1930 p.306 (f864) by_origin_group 1924: animal export, France-Algérie + Étranger = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1930 p.306 (f864) by_origin_group 1924: vegetal import, France-Algérie + Étranger = b) class line: cells give 190896469, printed 190796469 (difference -100000)
  - sgt1930 p.306 (f864) by_origin_group 1924: vegetal export, France-Algérie + Étranger = b) class line: cells give 225896478, printed 225896482 (difference 4)
  - sgt1930 p.306 (f864) by_origin_group 1924: manufactures import, France-Algérie + Étranger = b) class line: cells give 604302386, printed 606302506 (difference 2000120)
  - sgt1930 p.306 (f864) by_origin_group 1924: manufactures export, France-Algérie + Étranger = b) class line: cells give 44640178, printed 44739278 (difference 99100)
  - sgt1930 p.306 (f864) by_origin_group 1925: animal export, France-Algérie + Étranger = b) class line: cells give 83765961, printed 83761961 (difference -4000)
  - sgt1930 p.307 (f865) by_origin_group 1928.E: classes, import = Récapitulation: cells give 368311900, printed 460435000 (difference 92123100)
  - sgt1930 p.307 (f865) by_origin_group 1928.E: classes, export = Récapitulation: cells give 423361600, printed 559429000 (difference 136067400)
  - sgt1930 p.307 (f865) by_origin_group 1929.E: classes, import = Récapitulation: cells give 539449600, printed 539449000 (difference -600)
  - sgt1930 p.307 (f865) by_origin_group 1930.F: classes, export = Récapitulation: cells give 637486000, printed 637386000 (difference -100000)
  - sgt1930 p.307 (f865) by_origin_group 1928: animal import, France-Algérie + Étranger = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1930 p.307 (f865) by_origin_group 1928: vegetal import, France-Algérie + Étranger = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1930 p.307 (f865) by_origin_group 1928: mineral import, France-Algérie + Étranger = b) class line: cells give 73626900, printed 165750000 (difference 92123100)
  - sgt1930 p.307 (f865) by_origin_group 1928: mineral export, France-Algérie + Étranger = b) class line: cells give 133152600, printed 269220000 (difference 136067400)
  - sgt1930 p.307 (f865) by_origin_group 1929: manufactures import, France-Algérie + Étranger = b) class line: cells give 1286614600, printed 1286614000 (difference -600)
  - sgt1930 p.307 (f865) by_origin_group 1930: vegetal export, France-Algérie + Étranger = b) class line: cells give 744516000, printed 744616000 (difference 100000)
  - sgt1930 p.307 (f865) by_origin_group 1930: mineral export, France-Algérie + Étranger = b) class line: cells give 228015000, printed 221015000 (difference -7000000)
  - sgt1930 p.307 (f865) by_origin_group 1930: manufactures export, France-Algérie + Étranger = b) class line: cells give 88747000, printed 88647000 (difference -100000)
  - sgt1931 p.310 (f262) by_origin_group 1923.F: classes, import = Récapitulation: cells give 572476490, printed 578476490 (difference 6000000)
  - sgt1931 p.310 (f262) by_origin_group 1923.E: classes, import = Récapitulation: cells give 238982820, printed 238982730 (difference -90)
  - sgt1931 p.310 (f262) by_origin_group 1924.F: classes, import = Récapitulation: cells give 676369197, printed 676369187 (difference -10)
  - sgt1931 p.310 (f262) by_origin_group 1924.F: Récapitulation import + export = Total: cells give 970410547, printed 970408547 (difference -2000)
  - sgt1931 p.310 (f262) by_origin_group 1924.E: classes, import = Récapitulation: cells give 251774605, printed 251574695 (difference -199910)
  - sgt1931 p.310 (f262) by_origin_group 1924.E: classes, export = Récapitulation: cells give 288312181, printed 288312185 (difference 4)
  - sgt1931 p.310 (f262) by_origin_group 1923: manufactures import, France-Algérie + Étranger = b) class line: cells give 547637534, printed 553637444 (difference 5999910)
  - sgt1931 p.310 (f262) by_origin_group 1924: animal import, France-Algérie + Étranger = b) class line: cells give 39641922, printed 39541922 (difference -100000)
  - sgt1931 p.310 (f262) by_origin_group 1924: animal export, France-Algérie + Étranger = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1931 p.310 (f262) by_origin_group 1924: vegetal import, France-Algérie + Étranger = b) class line: cells give 190896469, printed 190796469 (difference -100000)
  - sgt1931 p.310 (f262) by_origin_group 1924: vegetal export, France-Algérie + Étranger = b) class line: cells give 225896478, printed 225896482 (difference 4)
  - sgt1931 p.310 (f262) by_origin_group 1924: manufactures import, France-Algérie + Étranger = b) class line: cells give 604302386, printed 606302506 (difference 2000120)
  - sgt1931 p.310 (f262) by_origin_group 1924: manufactures export, France-Algérie + Étranger = b) class line: cells give 44640178, printed 44739278 (difference 99100)
  - sgt1931 p.311 (f262) by_origin_group 1928.F: classes, import = Récapitulation: cells give 1022123400, printed 1219740000 (difference 197616600)
  - sgt1931 p.311 (f262) by_origin_group 1928.E: classes, import = Récapitulation: cells give 368311900, printed 460435000 (difference 92123100)
  - sgt1931 p.311 (f262) by_origin_group 1928.E: classes, export = Récapitulation: cells give 423361600, printed 559429000 (difference 136067400)
  - sgt1931 p.311 (f262) by_origin_group 1930.F: classes, export = Récapitulation: cells give 637486000, printed 637386000 (difference -100000)
  - sgt1931 p.311 (f262) by_origin_group 1931.E: classes, import = Récapitulation: cells give 467900000, printed 547900000 (difference 80000000)
  - sgt1931 p.311 (f262) by_origin_group 1928: animal import, France-Algérie + Étranger = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1931 p.311 (f262) by_origin_group 1928: vegetal import, France-Algérie + Étranger = b) class line: cells give 154173400, printed 351821000 (difference 197647600)
  - sgt1931 p.311 (f262) by_origin_group 1928: mineral import, France-Algérie + Étranger = b) class line: cells give 73626900, printed 165750000 (difference 92123100)
  - sgt1931 p.311 (f262) by_origin_group 1928: mineral export, France-Algérie + Étranger = b) class line: cells give 133152600, printed 269220000 (difference 136067400)
  - sgt1931 p.311 (f262) by_origin_group 1930: vegetal export, France-Algérie + Étranger = b) class line: cells give 744516000, printed 744616000 (difference 100000)
  - sgt1931 p.311 (f262) by_origin_group 1930: mineral export, France-Algérie + Étranger = b) class line: cells give 228015000, printed 221015000 (difference -7000000)
  - sgt1931 p.311 (f262) by_origin_group 1930: manufactures export, France-Algérie + Étranger = b) class line: cells give 88747000, printed 88647000 (difference -100000)
  - sgt1931 p.311 (f262) by_origin_group 1931: vegetal import, France-Algérie + Étranger = b) class line: cells give 336053000, printed 416053000 (difference 80000000)
  - sgt1932 p.304 (f166) by_origin_group 1923.F: classes, import = Récapitulation: cells give 572476490, printed 578476490 (difference 6000000)
  - sgt1932 p.304 (f166) by_origin_group 1923.E: classes, import = Récapitulation: cells give 238982820, printed 238982730 (difference -90)
  - sgt1932 p.304 (f166) by_origin_group 1923.E: Récapitulation import + export = Total: cells give 477690853, printed 477690538 (difference -315)
  - sgt1932 p.304 (f166) by_origin_group 1924.F: classes, import = Récapitulation: cells give 676369197, printed 676369187 (difference -10)
  - sgt1932 p.304 (f166) by_origin_group 1924.F: Récapitulation import + export = Total: cells give 970410547, printed 970408547 (difference -2000)
  - sgt1932 p.304 (f166) by_origin_group 1924.E: classes, import = Récapitulation: cells give 251774605, printed 251574695 (difference -199910)
  - sgt1932 p.304 (f166) by_origin_group 1924.E: classes, export = Récapitulation: cells give 288312181, printed 288312185 (difference 4)
  - sgt1932 p.304 (f166) by_origin_group 1925.E: classes, export = Récapitulation: cells give 394959020, printed 394955020 (difference -4000)
  - sgt1932 p.304 (f166) by_origin_group 1923: manufactures import, France-Algérie + Étranger = b) class line: cells give 547637534, printed 553637444 (difference 5999910)
  - sgt1932 p.304 (f166) by_origin_group 1924: animal import, France-Algérie + Étranger = b) class line: cells give 39641922, printed 39541922 (difference -100000)
  - sgt1932 p.304 (f166) by_origin_group 1924: animal export, France-Algérie + Étranger = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1932 p.304 (f166) by_origin_group 1924: vegetal import, France-Algérie + Étranger = b) class line: cells give 190896469, printed 190796469 (difference -100000)
  - sgt1932 p.304 (f166) by_origin_group 1924: vegetal export, France-Algérie + Étranger = b) class line: cells give 225896478, printed 225896482 (difference 4)
  - sgt1932 p.304 (f166) by_origin_group 1924: manufactures import, France-Algérie + Étranger = b) class line: cells give 604302386, printed 606302506 (difference 2000120)
  - sgt1932 p.304 (f166) by_origin_group 1924: manufactures export, France-Algérie + Étranger = b) class line: cells give 44640178, printed 44739278 (difference 99100)
  - sgt1932 p.304 (f166) by_origin_group 1925: animal export, France-Algérie + Étranger = b) class line: cells give 83765961, printed 83761961 (difference -4000)
  - sgt1932 p.305 (f166) by_origin_group 1928.E: classes, import = Récapitulation: cells give 368311900, printed 460435000 (difference 92123100)
  - sgt1932 p.305 (f166) by_origin_group 1928.E: classes, export = Récapitulation: cells give 423361600, printed 559429000 (difference 136067400)
  - sgt1932 p.305 (f166) by_origin_group 1929.E: classes, import = Récapitulation: cells give 539449600, printed 539449000 (difference -600)
  - sgt1932 p.305 (f166) by_origin_group 1930.F: classes, export = Récapitulation: cells give 637486000, printed 637386000 (difference -100000)
  - sgt1932 p.305 (f166) by_origin_group 1931.E: classes, import = Récapitulation: cells give 467900000, printed 547900000 (difference 80000000)
  - sgt1932 p.305 (f166) by_origin_group 1932.E: classes, import = Récapitulation: cells give 163373458, printed 458536000 (difference 295162542)
  - sgt1932 p.305 (f166) by_origin_group 1932.E: classes, export = Récapitulation: cells give 170618490, printed 185094000 (difference 14475510)
  - sgt1932 p.305 (f166) by_origin_group 1928: animal import, France-Algérie + Étranger = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1932 p.305 (f166) by_origin_group 1928: vegetal import, France-Algérie + Étranger = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1932 p.305 (f166) by_origin_group 1928: mineral import, France-Algérie + Étranger = b) class line: cells give 73626900, printed 165750000 (difference 92123100)
  - sgt1932 p.305 (f166) by_origin_group 1928: mineral export, France-Algérie + Étranger = b) class line: cells give 133152600, printed 269220000 (difference 136067400)
  - sgt1932 p.305 (f166) by_origin_group 1929: manufactures import, France-Algérie + Étranger = b) class line: cells give 1286614600, printed 1286614000 (difference -600)
  - sgt1932 p.305 (f166) by_origin_group 1930: vegetal export, France-Algérie + Étranger = b) class line: cells give 744516000, printed 744616000 (difference 100000)
  - sgt1932 p.305 (f166) by_origin_group 1930: mineral export, France-Algérie + Étranger = b) class line: cells give 228015000, printed 221015000 (difference -7000000)
  - sgt1932 p.305 (f166) by_origin_group 1930: manufactures export, France-Algérie + Étranger = b) class line: cells give 88747000, printed 88647000 (difference -100000)
  - sgt1932 p.305 (f166) by_origin_group 1931: vegetal import, France-Algérie + Étranger = b) class line: cells give 336053000, printed 416053000 (difference 80000000)
  - sgt1932 p.305 (f166) by_origin_group 1932: vegetal import, France-Algérie + Étranger = b) class line: cells give 183751962, printed 326571000 (difference 142819038)
  - sgt1932 p.305 (f166) by_origin_group 1932: mineral export, France-Algérie + Étranger = b) class line: cells give 107127000, printed 107125000 (difference -2000)
  - sgt1932 p.305 (f166) by_origin_group 1932: manufactures import, France-Algérie + Étranger = b) class line: cells give 989060496, printed 1141404000 (difference 152343504)
  - sgt1932 p.305 (f166) by_origin_group 1932: manufactures export, France-Algérie + Étranger = b) class line: cells give 43946490, printed 58422000 (difference 14475510)
  - sgt1933 p.176 (f101) by_origin_group 1931.E: classes, import = Récapitulation: cells give 467900000, printed 547900000 (difference 80000000)
  - sgt1933 p.176 (f101) by_origin_group 1932.E: classes, import = Récapitulation: cells give 163373458, printed 458536000 (difference 295162542)
  - sgt1933 p.176 (f101) by_origin_group 1932.E: classes, export = Récapitulation: cells give 170618490, printed 185094000 (difference 14475510)
  - sgt1933 p.176 (f101) by_origin_group 1931: vegetal import, France-Algérie + Étranger = b) class line: cells give 336053000, printed 416053000 (difference 80000000)
  - sgt1933 p.176 (f101) by_origin_group 1932: vegetal import, France-Algérie + Étranger = b) class line: cells give 183751962, printed 326571000 (difference 142819038)
  - sgt1933 p.176 (f101) by_origin_group 1932: mineral export, France-Algérie + Étranger = b) class line: cells give 107127000, printed 107125000 (difference -2000)
  - sgt1933 p.176 (f101) by_origin_group 1932: manufactures import, France-Algérie + Étranger = b) class line: cells give 989060496, printed 1141404000 (difference 152343504)
  - sgt1933 p.176 (f101) by_origin_group 1932: manufactures export, France-Algérie + Étranger = b) class line: cells give 43946490, printed 58422000 (difference 14475510)
  - sgt1933 p.176 (f101) by_origin_group 1933: vegetal export, France-Algérie + Étranger = b) class line: cells give 357381000, printed 477381000 (difference 120000000)
  - sgt1933 p.176 (f101) by_origin_group 1933: mineral export, France-Algérie + Étranger = b) class line: cells give 133928000, printed 123928000 (difference -10000000)
  - sgt1934 p.172 (f99) by_origin_group 1932.E: classes, import = Récapitulation: cells give 163373458, printed 458536000 (difference 295162542)
  - sgt1934 p.172 (f99) by_origin_group 1932.E: classes, export = Récapitulation: cells give 170618490, printed 185094000 (difference 14475510)
  - sgt1934 p.172 (f99) by_origin_group 1934.F: classes, import = Récapitulation: cells give 941125000, printed 932041000 (difference -9084000)
  - sgt1934 p.172 (f99) by_origin_group 1934.F: classes, export = Récapitulation: cells give 406901000, printed 416192000 (difference 9291000)
  - sgt1934 p.172 (f99) by_origin_group 1934.F: Récapitulation import + export = Total: cells give 1348233000, printed 1138942000 (difference -209291000)
  - sgt1934 p.172 (f99) by_origin_group 1934.E: classes, import = Récapitulation: cells give 298051000, printed 318231000 (difference 20180000)
  - sgt1934 p.172 (f99) by_origin_group 1932: vegetal import, France-Algérie + Étranger = b) class line: cells give 183751962, printed 326571000 (difference 142819038)
  - sgt1934 p.172 (f99) by_origin_group 1932: mineral export, France-Algérie + Étranger = b) class line: cells give 107127000, printed 107125000 (difference -2000)
  - sgt1934 p.172 (f99) by_origin_group 1932: manufactures import, France-Algérie + Étranger = b) class line: cells give 989060496, printed 1141404000 (difference 152343504)
  - sgt1934 p.172 (f99) by_origin_group 1932: manufactures export, France-Algérie + Étranger = b) class line: cells give 43946490, printed 58422000 (difference 14475510)
  - sgt1934 p.172 (f99) by_origin_group 1933: vegetal export, France-Algérie + Étranger = b) class line: cells give 357381000, printed 477381000 (difference 120000000)
  - sgt1934 p.172 (f99) by_origin_group 1933: mineral export, France-Algérie + Étranger = b) class line: cells give 133928000, printed 123928000 (difference -10000000)
  - sgt1934 p.172 (f99) by_origin_group 1934: animal import, France-Algérie + Étranger = b) class line: cells give 52690000, printed 52090000 (difference -600000)
  - sgt1934 p.172 (f99) by_origin_group 1934: vegetal import, France-Algérie + Étranger = b) class line: cells give 258656000, printed 258756000 (difference 100000)
  - sgt1934 p.172 (f99) by_origin_group 1934: manufactures import, France-Algérie + Étranger = b) class line: cells give 804146000, printed 815742000 (difference 11596000)
  - sgt1935 p.172 (f192) by_origin_group 1934.F: classes, import = Récapitulation: cells give 941125000, printed 932041000 (difference -9084000)
  - sgt1935 p.172 (f192) by_origin_group 1934.F: classes, export = Récapitulation: cells give 406901000, printed 416192000 (difference 9291000)
  - sgt1935 p.172 (f192) by_origin_group 1934.F: Récapitulation import + export = Total: cells give 1348233000, printed 1138942000 (difference -209291000)
  - sgt1935 p.172 (f192) by_origin_group 1934.E: classes, import = Récapitulation: cells give 298051000, printed 318231000 (difference 20180000)
  - sgt1935 p.172 (f192) by_origin_group 1935.F: classes, import = Récapitulation: cells give 840822000, printed 840802000 (difference -20000)
  - sgt1935 p.172 (f192) by_origin_group 1935.F: classes, export = Récapitulation: cells give 479004000, printed 478034000 (difference -970000)
  - sgt1935 p.172 (f192) by_origin_group 1935.F: Récapitulation import + export = Total: cells give 1318836000, printed 1230624000 (difference -88212000)
  - sgt1935 p.172 (f192) by_origin_group 1935.E: classes, import = Récapitulation: cells give 390072000, printed 389822000 (difference -250000)
  - sgt1935 p.172 (f192) by_origin_group 1935.E: classes, export = Récapitulation: cells give 293221000, printed 294221000 (difference 1000000)
  - sgt1935 p.172 (f192) by_origin_group 1935.E: Récapitulation import + export = Total: cells give 684043000, printed 772255000 (difference 88212000)
  - sgt1935 p.172 (f192) by_origin_group 1933: vegetal export, France-Algérie + Étranger = b) class line: cells give 357381000, printed 477381000 (difference 120000000)
  - sgt1935 p.172 (f192) by_origin_group 1933: mineral export, France-Algérie + Étranger = b) class line: cells give 133928000, printed 123928000 (difference -10000000)
  - sgt1935 p.172 (f192) by_origin_group 1934: animal import, France-Algérie + Étranger = b) class line: cells give 52690000, printed 52090000 (difference -600000)
  - sgt1935 p.172 (f192) by_origin_group 1934: vegetal import, France-Algérie + Étranger = b) class line: cells give 258656000, printed 258756000 (difference 100000)
  - sgt1935 p.172 (f192) by_origin_group 1934: manufactures import, France-Algérie + Étranger = b) class line: cells give 804146000, printed 815742000 (difference 11596000)
  - sgt1935 p.172 (f192) by_origin_group 1935: manufactures export, France-Algérie + Étranger = b) class line: cells give 34591000, printed 34621000 (difference 30000)

- Overlapping printings: 2247 cell comparisons with other editions printing the same cell; 24 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1920 / manufactures / france_algeria / import | sgt1923 | 241507431 | sgt1922 | 241075431 |
| 1920 / manufactures / france_algeria / import | sgt1924 | 241507431 | sgt1922 | 241075431 |
| 1920 / manufactures / france_algeria / import | sgt1925 | 241507431 | sgt1922 | 241075431 |
| 1920 / manufactures / france_algeria / import | sgt1926 | 241507431 | sgt1922 | 241075431 |
| 1918 / manufactures / france_algeria / import | sgt1927 | 84804002 | sgt1926 | 48804002 |
| 1920 / manufactures / france_algeria / import | sgt1927 | 241507431 | sgt1922 | 241075431 |
| 1920 / manufactures / france_algeria / import | sgt1928 | 241507431 | sgt1922 | 241075431 |
| 1920 / manufactures / foreign_colonies / export | sgt1928 | 4794383 | sgt1927 | 14794383 |
| 1920 / manufactures / france_algeria / import | sgt1929 | 241507431 | sgt1922 | 241075431 |
| 1920 / manufactures / foreign_colonies / export | sgt1929 | 4794383 | sgt1927 | 14794383 |
| 1928 / mineral / foreign_colonies / import | sgt1929 | 10235900 | sgt1928 | 102359000 |
| 1928 / mineral / foreign_colonies / export | sgt1929 | 15118600 | sgt1928 | 151186000 |
| 1929 / manufactures / foreign_colonies / import | sgt1929 | 239213600 | sgt1931 | 239213000 |
| 1925 / animal / foreign_colonies / export | sgt1930 | 46240384 | sgt1931 | 46236384 |
| 1928 / mineral / foreign_colonies / import | sgt1930 | 10235900 | sgt1928 | 102359000 |
| 1928 / mineral / foreign_colonies / export | sgt1930 | 15118600 | sgt1928 | 151186000 |
| 1929 / manufactures / foreign_colonies / import | sgt1930 | 239213600 | sgt1931 | 239213000 |
| 1928 / vegetal / france_algeria / import | sgt1931 | 21957400 | sgt1932 | 219574000 |
| 1928 / mineral / foreign_colonies / import | sgt1931 | 10235900 | sgt1928 | 102359000 |
| 1928 / mineral / foreign_colonies / export | sgt1931 | 15118600 | sgt1928 | 151186000 |
| 1925 / animal / foreign_colonies / export | sgt1932 | 46240384 | sgt1931 | 46236384 |
| 1928 / mineral / foreign_colonies / import | sgt1932 | 10235900 | sgt1928 | 102359000 |
| 1928 / mineral / foreign_colonies / export | sgt1932 | 15118600 | sgt1928 | 151186000 |
| 1929 / manufactures / foreign_colonies / import | sgt1932 | 239213600 | sgt1931 | 239213000 |

- Flagged cells: total_mismatch: 10.

  - sgt1924 p.292 1915 manufactures / foreign_colonies / import / value / francs = 19776907 (total_mismatch)
  - sgt1927 p.294 1918 animal / france_algeria / import / value / francs = 5027593 (total_mismatch)
  - sgt1927 p.294 1918 manufactures / foreign_colonies / import / value / francs = 63477415 (total_mismatch)
  - sgt1932 p.304 1923 manufactures / foreign_colonies / import / value / francs = 95088696 (total_mismatch)
  - sgt1932 p.304 1923 manufactures / france_algeria / import / value / francs = 452548838 (total_mismatch)
  - sgt1932 p.305 1930 manufactures / france_algeria / export / value / francs = 60390000 (total_mismatch)
  - sgt1933 p.176 1931 vegetal / foreign_colonies / import / value / francs = 108930000 (total_mismatch)
  - sgt1934 p.172 1932 vegetal / foreign_colonies / import / value / francs = 142962 (total_mismatch)
  - sgt1934 p.172 1932 manufactures / foreign_colonies / export / value / francs = 14490 (total_mismatch)
  - sgt1934 p.172 1932 manufactures / foreign_colonies / import / value / francs = 152496 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (35 printings): sgt1917 f108, sgt1917 f108, sgt1918 f115, sgt1918 f115, sgt1919 f128, sgt1919 f128, sgt1920 f136, sgt1920 f136, sgt1921 f143, sgt1921 f143, sgt1922 f288, sgt1922 f289, sgt1923 f778, sgt1923 f779, sgt1924 f1282, sgt1924 f1283, sgt1925 f350, sgt1925 f351, sgt1926 f860, sgt1926 f861, sgt1927 f322, sgt1927 f323, sgt1928 f850, sgt1928 f851, sgt1929 f328, sgt1929 f329, sgt1930 f864, sgt1930 f865, sgt1931 f262, sgt1931 f262, sgt1932 f166, sgt1932 f166, sgt1933 f101, sgt1934 f99, sgt1935 f192.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
