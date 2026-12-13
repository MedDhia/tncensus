# Renseignements généraux : résumé des importations et des exportations par classe de produits (valeur en francs)

*General information: imports and exports by class of products (value in francs).*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1915 (`bc6p06xjjwk`): p. 202, f112; sgt1916 (`bc6p06xk9vb`): p. 184, f104; sgt1917 (`bc6p06xm9zn`): p. 188, f105; sgt1918 (`bc6p06xkhhr`): p. 202, f112; sgt1919 (`bc6p06x1hp2`): p. 228, f125; sgt1920 (`bc6p06xn9c2`): p. 242, f133; sgt1921 (`bc6p06x1hnq`): p. 258, f140; sgt1922 (`bpt6k9105649x`): p. 258, f282; sgt1923 (`bpt6k9105649x`): p. 270, f772; sgt1924 (`bpt6k9105649x`): p. 286, f1276; sgt1925 (`bpt6k9105650k`): p. 320, f344; sgt1926 (`bpt6k9105650k`): p. 290, f854; sgt1927 (`bpt6k91056510`): p. 288, f316; sgt1928 (`bpt6k91056510`): p. 292, f844; sgt1929 (`bpt6k9105652d`): p. 294, f322; sgt1930 (`bpt6k9105652d`): p. 300, f858; sgt1931 (`bc6p06z32h3`): p. 304, f259; sgt1932 (`bc6p06xpg03`): p. 298, f163; sgt1933 (`bc6p06xpt1j`): p. 170, f98; sgt1934 (`bc6p06xk6pp`): p. 166, f96; sgt1935 (`bpt6k9105653t`): p. 166, f186, p. 167, f187.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 240. Years: 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935.

Unit: francs (current values; see footnote on valuation from 1920). value_type: francs.

Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten years; each year is stored once, from the latest edition printing it (1913 from sgt1922, 1914 from sgt1923, 1915 from sgt1924, 1916 from sgt1925, 1917 from sgt1926, 1918-1927 from sgt1927); every other printing of the same cell is compared and the differences listed below.

## Columns

- `census`: edition the value is taken from: the latest edition printing that year (rule 4)
- `table_id`: `general_b` (Renseignements généraux, b) Résumé ... par classe de produits)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: calendar year of the trade
- `product_class`: `animal`, `vegetal`, `mineral`, `manufactures` (the four classes of the customs nomenclature)
- `product_class_fr`: as printed
- `flow`: `import` or `export`
- `flow_fr`: as printed
- `measure`: `value`
- `measure_fr`: valeur
- `unit`: `francs`
- `value`: value in francs as printed
- `flag`: empty, or `total_mismatch` (see notes)

The printed a) table *Mouvement global des importations et des exportations* (importation, exportation, total) is not stored: its import and export lines equal the sums of the four classes and are used as a check (the b) table's class totals, import + export, likewise). Total trade by year = sum of the stored rows.

Footnote (1), printed under the table in every edition (translated): until 1919, to make comparisons with earlier years easier, the price increases resulting from the war were not taken into account in determining values. Since 1920 these increases are included, the value of imports and exports being set by a permanent commission on the basis of valuation rates equivalent to those of Algeria.

1915: the class totals of `vegetal` (91.463.545) and `manufactures` (53.968.433) do not agree with their import and export lines (37.546.533 + 53.877.012 = 91.423.545; 45.087.612 + 8.921.021 = 54.008.633), and the four import lines sum to 200 francs more than the a) Mouvement global import (107.246.504). The c) category table settles it: its vegetal categories sum to 37.546.533 (the printed vegetal import is right, so the vegetal Total is misprinted, 40.000 too high) and its manufactured categories sum to 45.087.412, which with the other three classes gives exactly 107.246.504. The manufactures import cell (45.087.612) is therefore misprinted by 200 francs (flagged `total_mismatch`), and the manufactures Total is a second misprint (40.000 too low; totals are not stored). The three editions printing 1915 (sgt1922-1924) print the same figures; re-read on zoomed crops of f1276 (sgt1924) and on f282, f772.

Explanation of the failed checks. (i) Nine failures are the 1915 misprints described above (vegetal Total, manufactures import and Total), repeated in each of the three editions printing 1915; re-read on native-resolution crops of f282, f772 and f1276. (ii) sgt1924, 1924: the four classes sum to 929.943.922 (imports) and 582.452.535 (exports), while the a) table prints 927.943.882 and 582.353.545 (differences 2.000.040 and 98.990). Every class line agrees with its class total, so the b) table is internally consistent; the a) table and the c) category TOTAUX agree with each other, so b) was probably set from a different (provisional) state of the 1924 returns. Every 1924 cell of f1277 was re-read on a zoomed native-resolution crop and stands as transcribed. The c) category table of the same edition differs from b) on manufactures import (604.302.406), manufactures export (44.630.178) and animal export (54.347.670), but the differences (2.000.100, 109.100, -110) do not equal the a) discrepancies, so no single b) cell can be identified as the misprint and nothing is flagged. (iii) sgt1925, sgt1926 and sgt1927 reprint the 1924 column of a) and b) unchanged (the same two failures, 2.000.040 and 98.990, in each; f345, f855 and f317 re-read on native crops), and their c) tables reprint the same 1924 category cells, so the later editions do not settle the 1924 discrepancy; the stored 1924 rows (from sgt1927) are as printed, nothing flagged. Every other year of sgt1925-1927 (1916-1923, 1925-1927) passes both checks, and the 1916-1924 cells agree with every earlier printing (no overlap difference).

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 1577; passed: 1496; failed: 81.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1936 p.136 (f147) general 1883: Total = import + export: cells give 44792898, printed 44792878 (difference -20)
  - sgt1936 p.136 (f147) general 1903: Total = import + export: cells give 155011420, printed 155011520 (difference 100)
  - sgt1936 p.136 (f147) general 1921: Total = import + export: cells give 1394594041, printed 1395594041 (difference 1000000)
  - sgt1937 p.118 (f62) general 1883: Total = import + export: cells give 44792898, printed 44792878 (difference -20)
  - sgt1937 p.118 (f62) general 1903: Total = import + export: cells give 155011420, printed 155011520 (difference 100)
  - sgt1937 p.118 (f62) general 1921: Total = import + export: cells give 1394594041, printed 1395594041 (difference 1000000)
  - sgt1938 p.120 (f63) general 1903: Total = import + export: cells give 155011420, printed 155011520 (difference 100)
  - sgt1938 p.120 (f63) general 1921: Total = import + export: cells give 1394594041, printed 1395594041 (difference 1000000)
  - sgt1939 p.118 (f124) general 1921: Total = import + export: cells give 1394594041, printed 1395594041 (difference 1000000)
  - sgt1914 p.192 (f167) by_class 1914: manufactures Total = import + export: cells give 65365279, printed 65096864 (difference -268415)
  - sgt1914 p.192 (f167) by_class 1914: sum of classes, import = a) Mouvement global import: cells give 132989305, printed 132720890 (difference -268415)
  - sgt1915 p.202 (f112) by_class 1908: vegetal Total = import + export: cells give 71711922, printed 71714922 (difference 3000)
  - sgt1915 p.202 (f112) by_class 1908: sum of classes, import = a) Mouvement global import: cells give 123025142, printed 123028142 (difference 3000)
  - sgt1915 p.203 (f112) by_class 1909: manufactures Total = import + export: cells give 60193558, printed 60017593 (difference -175965)
  - sgt1916 p.184 (f104) by_class 1909: manufactures Total = import + export: cells give 60193558, printed 60017593 (difference -175965)
  - sgt1917 p.188 (f105) by_class 1909: manufactures Total = import + export: cells give 60193558, printed 60017593 (difference -175965)
  - sgt1917 p.188 (f105) by_class 1910: animal Total = import + export: cells give 23830267, printed 23800267 (difference -30000)
  - sgt1917 p.188 (f105) by_class 1910: sum of classes, import = a) Mouvement global import: cells give 105527298, printed 105497298 (difference -30000)
  - sgt1917 p.189 (f105) by_class 1915: vegetal Total = import + export: cells give 91423545, printed 91463545 (difference 40000)
  - sgt1917 p.189 (f105) by_class 1915: manufactures Total = import + export: cells give 54008633, printed 53968433 (difference -40200)
  - sgt1917 p.189 (f105) by_class 1915: sum of classes, import = a) Mouvement global import: cells give 107246704, printed 107246504 (difference -200)
  - sgt1918 p.202 (f112) by_class 1909: manufactures Total = import + export: cells give 60193558, printed 60017593 (difference -175965)
  - sgt1918 p.202 (f112) by_class 1910: animal Total = import + export: cells give 23830267, printed 23800267 (difference -30000)
  - sgt1918 p.202 (f112) by_class 1910: sum of classes, import = a) Mouvement global import: cells give 105527298, printed 105497298 (difference -30000)
  - sgt1918 p.203 (f112) by_class 1915: vegetal Total = import + export: cells give 91423545, printed 91463545 (difference 40000)
  - sgt1918 p.203 (f112) by_class 1915: manufactures Total = import + export: cells give 54008633, printed 53968433 (difference -40200)
  - sgt1918 p.203 (f112) by_class 1915: sum of classes, import = a) Mouvement global import: cells give 107246704, printed 107246504 (difference -200)
  - sgt1919 p.228 (f125) by_class 1910: animal Total = import + export: cells give 23830267, printed 23800267 (difference -30000)
  - sgt1919 p.228 (f125) by_class 1910: sum of classes, import = a) Mouvement global import: cells give 105527298, printed 105497298 (difference -30000)
  - sgt1919 p.229 (f125) by_class 1915: vegetal Total = import + export: cells give 91423545, printed 91463545 (difference 40000)
  - sgt1919 p.229 (f125) by_class 1915: manufactures Total = import + export: cells give 54008633, printed 53968433 (difference -40200)
  - sgt1919 p.229 (f125) by_class 1915: sum of classes, import = a) Mouvement global import: cells give 107246704, printed 107246504 (difference -200)
  - sgt1920 p.243 (f133) by_class 1915: vegetal Total = import + export: cells give 91423545, printed 91463545 (difference 40000)
  - sgt1920 p.243 (f133) by_class 1915: manufactures Total = import + export: cells give 54008633, printed 53968433 (difference -40200)
  - sgt1920 p.243 (f133) by_class 1915: sum of classes, import = a) Mouvement global import: cells give 107246704, printed 107246504 (difference -200)
  - sgt1921 p.259 (f140) by_class 1915: vegetal Total = import + export: cells give 91423545, printed 91463545 (difference 40000)
  - sgt1921 p.259 (f140) by_class 1915: manufactures Total = import + export: cells give 54008633, printed 53968433 (difference -40200)
  - sgt1921 p.259 (f140) by_class 1915: sum of classes, import = a) Mouvement global import: cells give 107246704, printed 107246504 (difference -200)
  - sgt1922 p.258 (f282) by_class 1915: vegetal Total = import + export: cells give 91423545, printed 91463545 (difference 40000)
  - sgt1922 p.258 (f282) by_class 1915: manufactures Total = import + export: cells give 54008633, printed 53968433 (difference -40200)
  - sgt1922 p.258 (f282) by_class 1915: sum of classes, import = a) Mouvement global import: cells give 107246704, printed 107246504 (difference -200)
  - sgt1923 p.270 (f772) by_class 1915: vegetal Total = import + export: cells give 91423545, printed 91463545 (difference 40000)
  - sgt1923 p.270 (f772) by_class 1915: manufactures Total = import + export: cells give 54008633, printed 53968433 (difference -40200)
  - sgt1923 p.270 (f772) by_class 1915: sum of classes, import = a) Mouvement global import: cells give 107246704, printed 107246504 (difference -200)
  - sgt1924 p.286 (f1276) by_class 1915: vegetal Total = import + export: cells give 91423545, printed 91463545 (difference 40000)
  - sgt1924 p.286 (f1276) by_class 1915: manufactures Total = import + export: cells give 54008633, printed 53968433 (difference -40200)
  - sgt1924 p.286 (f1276) by_class 1915: sum of classes, import = a) Mouvement global import: cells give 107246704, printed 107246504 (difference -200)
  - sgt1924 p.287 (f1277) by_class 1924: sum of classes, import = a) Mouvement global import: cells give 929943922, printed 927943882 (difference -2000040)
  - sgt1924 p.287 (f1277) by_class 1924: sum of classes, export = a) Mouvement global export: cells give 582452535, printed 582353545 (difference -98990)
  - sgt1925 p.321 (f345) by_class 1924: sum of classes, import = a) Mouvement global import: cells give 929943922, printed 927943882 (difference -2000040)
  - sgt1925 p.321 (f345) by_class 1924: sum of classes, export = a) Mouvement global export: cells give 582452535, printed 582353545 (difference -98990)
  - sgt1926 p.291 (f855) by_class 1924: sum of classes, import = a) Mouvement global import: cells give 929943922, printed 927943882 (difference -2000040)
  - sgt1926 p.291 (f855) by_class 1924: sum of classes, export = a) Mouvement global export: cells give 582452535, printed 582353545 (difference -98990)
  - sgt1927 p.289 (f317) by_class 1924: sum of classes, import = a) Mouvement global import: cells give 929943922, printed 927943882 (difference -2000040)
  - sgt1927 p.289 (f317) by_class 1924: sum of classes, export = a) Mouvement global export: cells give 582452535, printed 582353545 (difference -98990)
  - sgt1928 p.293 (f845) by_class 1924: sum of classes, import = a) Mouvement global import: cells give 929943922, printed 927943882 (difference -2000040)
  - sgt1928 p.293 (f845) by_class 1924: sum of classes, export = a) Mouvement global export: cells give 582452535, printed 582353545 (difference -98990)
  - sgt1929 p.295 (f323) by_class 1924: sum of classes, import = a) Mouvement global import: cells give 929943922, printed 927943882 (difference -2000040)
  - sgt1929 p.295 (f323) by_class 1924: sum of classes, export = a) Mouvement global export: cells give 582452535, printed 582353545 (difference -98990)
  - sgt1930 p.301 (f859) by_class 1924: sum of classes, import = a) Mouvement global import: cells give 929943922, printed 927943882 (difference -2000040)
  - sgt1930 p.301 (f859) by_class 1924: sum of classes, export = a) Mouvement global export: cells give 582452535, printed 582353545 (difference -98990)
  - sgt1930 p.301 (f859) by_class 1930: sum of classes, export = a) Mouvement global export: cells give 1120233000, printed 1127233000 (difference 7000000)
  - sgt1931 p.304 (f259) by_class 1924: sum of classes, import = a) Mouvement global import: cells give 929943922, printed 927943882 (difference -2000040)
  - sgt1931 p.304 (f259) by_class 1924: sum of classes, export = a) Mouvement global export: cells give 582452535, printed 582353545 (difference -98990)
  - sgt1931 p.305 (f259) by_class 1930: sum of classes, export = a) Mouvement global export: cells give 1120233000, printed 1127233000 (difference 7000000)
  - sgt1931 p.305 (f259) by_class 1931: sum of classes, import = a) Mouvement global import: cells give 1872524000, printed 1872524 (difference -1870651476)
  - sgt1931 p.305 (f259) by_class 1931: sum of classes, export = a) Mouvement global export: cells give 835872000, printed 835872 (difference -835036128)
  - sgt1932 p.298 (f163) by_class 1924: sum of classes, import = a) Mouvement global import: cells give 929943922, printed 927943882 (difference -2000040)
  - sgt1932 p.298 (f163) by_class 1924: sum of classes, export = a) Mouvement global export: cells give 582452535, printed 582353545 (difference -98990)
  - sgt1932 p.299 (f163) by_class 1929: animal Total = import + export: cells give 217063000, printed 217063 (difference -216845937)
  - sgt1932 p.299 (f163) by_class 1930: sum of classes, export = a) Mouvement global export: cells give 1120233000, printed 1127233000 (difference 7000000)
  - sgt1932 p.299 (f163) by_class 1932: sum of classes, export = a) Mouvement global export: cells give 861031000, printed 861033000 (difference 2000)
  - sgt1933 p.170 (f98) by_class 1924: sum of classes, import = a) Mouvement global import: cells give 929943922, printed 927943882 (difference -2000040)
  - sgt1933 p.170 (f98) by_class 1924: sum of classes, export = a) Mouvement global export: cells give 582452535, printed 582353545 (difference -98990)
  - sgt1933 p.171 (f98) by_class 1930: sum of classes, export = a) Mouvement global export: cells give 1120233000, printed 1127233000 (difference 7000000)
  - sgt1933 p.171 (f98) by_class 1932: sum of classes, export = a) Mouvement global export: cells give 861031000, printed 861033000 (difference 2000)
  - sgt1934 p.167 (f96) by_class 1930: sum of classes, export = a) Mouvement global export: cells give 1120233000, printed 1127233000 (difference 7000000)
  - sgt1934 p.167 (f96) by_class 1932: sum of classes, export = a) Mouvement global export: cells give 861031000, printed 861033000 (difference 2000)
  - sgt1935 p.167 (f187) by_class 1930: sum of classes, export = a) Mouvement global export: cells give 1120233000, printed 1127233000 (difference 7000000)
  - sgt1935 p.167 (f187) by_class 1932: sum of classes, export = a) Mouvement global export: cells give 861031000, printed 861033000 (difference 2000)
  - sgt1935 p.167 (f187) by_class 1935: sum of classes, import = a) Mouvement global import: cells give 1230894000, printed 1230624000 (difference -270000)

- Overlapping printings: 1456 cell comparisons with other editions printing the same cell; 11 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1914 / animal / import | sgt1914 | 7432618 | sgt1923 | 7199562 |
| 1914 / vegetal / export | sgt1914 | 22500263 | sgt1923 | 32500293 |
| 1914 / manufactures / import | sgt1914 | 53720890 | sgt1923 | 53452475 |
| 1908 / vegetal / import | sgt1915 | 38073567 | sgt1917 | 38076567 |
| 1910 / vegetal / import | sgt1915 | 32582063 | sgt1919 | 32612063 |
| 1910 / vegetal / import | sgt1916 | 32582063 | sgt1919 | 32612063 |
| 1915 / vegetal / import | sgt1915 | 37586533 | sgt1924 | 37546533 |
| 1915 / vegetal / import | sgt1916 | 37586533 | sgt1924 | 37546533 |
| 1915 / manufactures / import | sgt1915 | 45047412 | sgt1924 | 45087612 |
| 1915 / manufactures / import | sgt1916 | 45047412 | sgt1924 | 45087612 |
| 1929 / vegetal / export | sgt1932 |  | sgt1935 | 944932000 |

- Flagged cells: total_mismatch: 3.

  - sgt1924 p.286 1915 manufactures / import / value / francs = 45087612 (total_mismatch)
  - sgt1935 p.167 1930 mineral / export / value / francs = 221015000 (total_mismatch)
  - sgt1935 p.167 1932 mineral / export / value / francs = 107125000 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (44 printings): sgt1913 f123, sgt1914 f167, sgt1915 f112, sgt1915 f112, sgt1916 f104, sgt1916 f104, sgt1917 f105, sgt1917 f105, sgt1918 f112, sgt1918 f112, sgt1919 f125, sgt1919 f125, sgt1920 f133, sgt1920 f133, sgt1921 f140, sgt1921 f140, sgt1922 f282, sgt1922 f283, sgt1923 f772, sgt1923 f773, sgt1924 f1276, sgt1924 f1277, sgt1925 f344, sgt1925 f345, sgt1926 f854, sgt1926 f855, sgt1927 f316, sgt1927 f317, sgt1928 f844, sgt1928 f845, sgt1929 f322, sgt1929 f323, sgt1930 f858, sgt1930 f859, sgt1931 f259, sgt1931 f259, sgt1932 f163, sgt1932 f163, sgt1933 f98, sgt1933 f98, sgt1934 f96, sgt1934 f96, sgt1935 f186, sgt1935 f187.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
