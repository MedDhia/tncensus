# Renseignements généraux : droits de douane perçus (importation)

*General information: import duties collected, by category of products.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1917 (`bc6p06xm9zn`): p. 200, f111; sgt1918 (`bc6p06xkhhr`): p. 214, f118; sgt1919 (`bc6p06x1hp2`): p. 258, f140; sgt1920 (`bc6p06xn9c2`): p. 254, f139; sgt1921 (`bc6p06x1hnq`): p. 270, f146; sgt1922 (`bpt6k9105649x`): p. 270, f294; sgt1923 (`bpt6k9105649x`): p. 270, f784; sgt1924 (`bpt6k9105649x`): p. 270, f1288; sgt1925 (`bpt6k9105650k`): p. 332, f356; sgt1926 (`bpt6k9105650k`): p. 302, f866; sgt1927 (`bpt6k91056510`): p. 300, f328; sgt1928 (`bpt6k91056510`): p. 304, f856; sgt1929 (`bpt6k9105652d`): p. 306, f334; sgt1930 (`bpt6k9105652d`): p. 312, f870; sgt1931 (`bc6p06z32h3`): p. 316, f265; sgt1932 (`bc6p06xpg03`): p. 310, f169, p. 311, f169.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 875. Years: 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932.

Unit: francs with centimes (current values). value_type: francs.

Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten years; each year is stored once, from the latest edition printing it legibly (1913 from sgt1922, 1914 from sgt1923, 1915 from sgt1924, 1916 from sgt1925, 1917 from sgt1926, 1918-1927 from sgt1927); every other printing of the same cell is compared and the differences listed below.

## Columns

- `census`: edition the value is taken from: the latest edition printing that year legibly (rule 4; see notes on the gutter)
- `table_id`: `general_f` (Renseignements généraux, f) Droits de douane perçus, importation)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: calendar year in which the duties were collected
- `product_class`: `animal`, `vegetal`, `mineral`, `manufactures` (the four classes of the customs nomenclature)
- `product_class_fr`: as printed
- `product_category`: code of the line (customs nomenclature category; see notes)
- `product_category_fr`: line as printed
- `measure`: `import_duties`
- `measure_fr`: droits de douane perçus (importation)
- `unit`: `francs`
- `value`: duties collected, francs with centimes, as printed
- `flag`: empty, `reprint_corrected` or `total_mismatch` (see notes)

Import duties collected (droits de douane perçus, importation) by line of the customs nomenclature: the 32 categories of table c) (`commerce_trade_by_category`), with *Denrées coloniales* split into Sucres and Autres, *Poteries* and *Verres et cristaux*, *Meubles* and *Ouvrages en bois* printed on separate lines (35 lines). Francs with centimes; printed » stored as 0. The printed TOTAL and the three averages (*Moyenne des années*) are not stored; the TOTAL was used as a check (sum of lines). Total duties by year = sum of the stored rows.

Gutter: sgt1922 f295, the 1917 column loses its leading digits on Sucres, Autres, Tissus and the TOTAL, and on f294 the last digit of the 1916 TOTAL and of *Produits et déchets divers* (`?`); sgt1923 f785, the 1918 column is cut on every line except six short values (`?`). A year is stored from the latest edition printing it legibly (34 illegible printed cells, not compared). sgt1924-1927 print every year legibly (the 1919 centimes of sgt1925 f356 and the 1921 centimes of sgt1927 f328 lie against the gutter but were read on zoomed crops).

Reprint difference: 1923 *Animaux vivants*, sgt1923 prints 33.773 and sgt1924 23.773 (both read on zoomed crops); the sgt1924 figure reduces the 1923 TOTAL gap; sgt1925-1927 print 23.773 as sgt1924, and the cell is stored from sgt1927 (flag `reprint_corrected`). 1922 *Ouvrages en métaux*: sgt1926 prints 853.792,61 (f867, clear on a 3x crop) where sgt1922-1925 and sgt1927 print 853.702,61; with 853.792,61 the 1922 lines exceed the TOTAL by 89,94, with 853.702,61 they fall 0,06 short as in every other printing: a reprint error of sgt1926 alone; the stored value (sgt1927, rule 4) is the correct one. 1926 *Compositions diverses*: sgt1927 prints 874.101,69 (f329; the last sort broken, 0 or 9) where sgt1926 prints 874.101,60; the sgt1926 1926 column adds exactly to the TOTAL (22.440.308,64), the sgt1927 one exceeds it by 0,09. The sgt1927 printing is passed over (`PASS_OVER`) and the cell is stored from sgt1926.

Explanation of the failed checks (every cell of the failing columns re-read on native-resolution crops; the same figures in every edition printing the year): 1918, the lines sum to 20.00 less than the TOTAL (6.181.022,80; sgt1922 and sgt1924-1927, sgt1923 being illegible); 1922, 0.06 less than the TOTAL (17.637.371,81; every edition except sgt1926, see above); neither is located. 1923: sgt1923 lines exceed the TOTAL (24.371.783,13) by 19.005, sgt1924-1927 (with Animaux vivants 23.773) by 9.005. The sgt1924 1920-1924 printed averages agree with the printed 1923 lines (within rounding) and the TOTAL average equals the mean of the printed TOTALs, so the residual 9.005 cannot be assigned to a line; nothing flagged. sgt1926 1922 (89,94) and sgt1927 1926 (0,09): the two reprint differences above. sgt1927 1927: the lines exceed the TOTAL by 300; *Meubles* is printed 156.491,51 (clear on a 2x crop) while the TOTAL and the printed 1923-1927 average (128.759,85) both imply 156.191,51: the cell is flagged `total_mismatch` (printed value kept). The printed 1923-1927 average of *Tissus* (2.363.331,38) is 10.000 below its cells while every TOTAL passes: an average misprint (averages not stored).

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 198; passed: 139; failed: 59.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.134 (f127) customs_duties 1913.F: sum of lines = TOTAL: cells give 1432574.32, printed 1432274.32 (difference -300.00)
  - sgt1913 p.134 (f127) customs_duties medicinal_plants: 1913.F + 1913.E = 1913: cells give 2834.15, printed 2534.15 (difference -300.00)
  - sgt1914 p.196 (f170) customs_duties 1914: sum of lines = TOTAL: cells give 6227765.58, printed 7447569.67 (difference 1219804.09)
  - sgt1915 p.242 (f132) customs_duties 1915: sum of lines = TOTAL: cells give 4817862.92, printed 4818965.92 (difference 1103.00)
  - sgt1917 p.200 (f111) customs_duties 1910: sum of lines = TOTAL: cells give 4134716.21, printed 4134686.21 (difference -30.00)
  - sgt1917 p.201 (f111) customs_duties 1912: sum of lines = TOTAL: cells give 7838784.68, printed 7847784.68 (difference 9000.00)
  - sgt1918 p.214 (f118) customs_duties 1910: sum of lines = TOTAL: cells give 4134716.21, printed 4134686.21 (difference -30.00)
  - sgt1918 p.214 (f118) customs_duties 1912: sum of lines = TOTAL: cells give 7838784.68, printed 7847784.68 (difference 9000.00)
  - sgt1918 p.215 (f118) customs_duties 1918: sum of lines = TOTAL: cells give 6181002.80, printed 6181022.80 (difference 20.00)
  - sgt1919 p.258 (f140) customs_duties 1910: sum of lines = TOTAL: cells give 4134716.21, printed 4134686.21 (difference -30.00)
  - sgt1919 p.258 (f140) customs_duties 1912: sum of lines = TOTAL: cells give 7838784.68, printed 7847784.68 (difference 9000.00)
  - sgt1919 p.259 (f140) customs_duties 1918: sum of lines = TOTAL: cells give 6181302.80, printed 6181022.80 (difference -280.00)
  - sgt1920 p.254 (f139) customs_duties 1912: sum of lines = TOTAL: cells give 7838814.68, printed 7847784.68 (difference 8970.00)
  - sgt1920 p.255 (f139) customs_duties 1918: sum of lines = TOTAL: cells give 6181002.80, printed 6181022.80 (difference 20.00)
  - sgt1921 p.270 (f146) customs_duties 1912: sum of lines = TOTAL: cells give 7838784.98, printed 7847784.68 (difference 8999.70)
  - sgt1921 p.271 (f146) customs_duties 1918: sum of lines = TOTAL: cells give 6181002.80, printed 6181022.80 (difference 20.00)
  - sgt1922 p.271 (f295) customs_duties 1918: sum of lines = TOTAL: cells give 6181002.80, printed 6181022.80 (difference 20.00)
  - sgt1922 p.271 (f295) customs_duties 1922: sum of lines = TOTAL: cells give 17637371.75, printed 17637371.81 (difference 0.06)
  - sgt1923 p.271 (f785) customs_duties 1922: sum of lines = TOTAL: cells give 17637371.75, printed 17637371.81 (difference 0.06)
  - sgt1923 p.271 (f785) customs_duties 1923: sum of lines = TOTAL: cells give 24390788.13, printed 24371783.13 (difference -19005.00)
  - sgt1924 p.270 (f1288) customs_duties 1918: sum of lines = TOTAL: cells give 6181002.80, printed 6181022.80 (difference 20.00)
  - sgt1924 p.271 (f1289) customs_duties 1922: sum of lines = TOTAL: cells give 17637371.75, printed 17637371.81 (difference 0.06)
  - sgt1924 p.271 (f1289) customs_duties 1923: sum of lines = TOTAL: cells give 24380788.13, printed 24371783.13 (difference -9005.00)
  - sgt1925 p.332 (f356) customs_duties 1918: sum of lines = TOTAL: cells give 6181002.80, printed 6181022.80 (difference 20.00)
  - sgt1925 p.333 (f357) customs_duties 1922: sum of lines = TOTAL: cells give 17637371.75, printed 17637371.81 (difference 0.06)
  - sgt1925 p.333 (f357) customs_duties 1923: sum of lines = TOTAL: cells give 24380788.13, printed 24371783.13 (difference -9005.00)
  - sgt1926 p.302 (f866) customs_duties 1918: sum of lines = TOTAL: cells give 6181002.80, printed 6181022.80 (difference 20.00)
  - sgt1926 p.303 (f867) customs_duties 1922: sum of lines = TOTAL: cells give 17637461.75, printed 17637371.81 (difference -89.94)
  - sgt1926 p.303 (f867) customs_duties 1923: sum of lines = TOTAL: cells give 24380788.13, printed 24371783.13 (difference -9005.00)
  - sgt1927 p.300 (f328) customs_duties 1918: sum of lines = TOTAL: cells give 6181002.80, printed 6181022.80 (difference 20.00)
  - sgt1927 p.301 (f329) customs_duties 1922: sum of lines = TOTAL: cells give 17637371.75, printed 17637371.81 (difference 0.06)
  - sgt1927 p.301 (f329) customs_duties 1923: sum of lines = TOTAL: cells give 24380788.13, printed 24371783.13 (difference -9005.00)
  - sgt1927 p.301 (f329) customs_duties 1926: sum of lines = TOTAL: cells give 22440308.73, printed 22440308.64 (difference -0.09)
  - sgt1927 p.301 (f329) customs_duties 1927: sum of lines = TOTAL: cells give 47217829.60, printed 47217529.60 (difference -300.00)
  - sgt1928 p.304 (f856) customs_duties 1922: sum of lines = TOTAL: cells give 17637371.75, printed 17637371.81 (difference 0.06)
  - sgt1928 p.305 (f857) customs_duties 1923: sum of lines = TOTAL: cells give 24380788.13, printed 24371783.13 (difference -9005.00)
  - sgt1928 p.305 (f857) customs_duties 1927: sum of lines = TOTAL: cells give 47217829.60, printed 47217529.60 (difference -300.00)
  - sgt1928 p.305 (f857) customs_duties 1928: sum of lines = TOTAL: cells give 40767826, printed 40767827 (difference 1)
  - sgt1929 p.306 (f334) customs_duties 1922: sum of lines = TOTAL: cells give 17637371.75, printed 17637371.81 (difference 0.06)
  - sgt1929 p.306 (f334) customs_duties 1923: sum of lines = TOTAL: cells give 24380788.13, printed 24371783.13 (difference -9005.00)
  - sgt1929 p.307 (f335) customs_duties 1927: sum of lines = TOTAL: cells give 47217829.60, printed 47217529.60 (difference -300.00)
  - sgt1929 p.307 (f335) customs_duties 1928: sum of lines = TOTAL: cells give 40767826, printed 40767827 (difference 1)
  - sgt1930 p.312 (f870) customs_duties 1922: sum of lines = TOTAL: cells give 17637371.75, printed 17637371.81 (difference 0.06)
  - sgt1930 p.312 (f870) customs_duties 1923: sum of lines = TOTAL: cells give 24380788.13, printed 24371783.13 (difference -9005.00)
  - sgt1930 p.313 (f871) customs_duties 1927: sum of lines = TOTAL: cells give 47217829.60, printed 47217529.60 (difference -300.00)
  - sgt1930 p.313 (f871) customs_duties 1928: sum of lines = TOTAL: cells give 40767826, printed 40767827 (difference 1)
  - sgt1930 p.313 (f871) customs_duties 1930: sum of lines = TOTAL: cells give 53103890, printed 53103910 (difference 20)
  - sgt1931 p.316 (f265) customs_duties 1922: sum of lines = TOTAL: cells give 17637371.75, printed 17637371.81 (difference 0.06)
  - sgt1931 p.316 (f265) customs_duties 1923: sum of lines = TOTAL: cells give 24380788.13, printed 24371783.13 (difference -9005.00)
  - sgt1931 p.317 (f265) customs_duties 1927: sum of lines = TOTAL: cells give 47217829.60, printed 47217529.60 (difference -300.00)
  - sgt1931 p.317 (f265) customs_duties 1928: sum of lines = TOTAL: cells give 40767826, printed 40767827 (difference 1)
  - sgt1931 p.317 (f265) customs_duties 1930: sum of lines = TOTAL: cells give 53103890, printed 53103910 (difference 20)
  - sgt1931 p.317 (f265) customs_duties 1931: sum of lines = TOTAL: cells give 71193405, printed 71293405 (difference 100000)
  - sgt1932 p.310 (f169) customs_duties 1923: sum of lines = TOTAL: cells give 24380788.13, printed 24371783.13 (difference -9005.00)
  - sgt1932 p.311 (f169) customs_duties 1927: sum of lines = TOTAL: cells give 47217829.60, printed 47217529.60 (difference -300.00)
  - sgt1932 p.311 (f169) customs_duties 1928: sum of lines = TOTAL: cells give 40767826, printed 40767827 (difference 1)
  - sgt1932 p.311 (f169) customs_duties 1930: sum of lines = TOTAL: cells give 53103890, printed 53103910 (difference 20)
  - sgt1932 p.311 (f169) customs_duties 1931: sum of lines = TOTAL: cells give 71193405, printed 71293405 (difference 100000)
  - sgt1932 p.311 (f169) customs_duties 1932: sum of lines = TOTAL: cells give 58488116, printed 58548116 (difference 60000)

- Overlapping printings: 4831 cell comparisons with other editions printing the same cell; 18 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1914 / colonial_sugar | sgt1914 | 0 | sgt1923 | 128426.31 |
| 1914 / colonial_other | sgt1914 | 128426.31 | sgt1923 | 1219804.09 |
| 1915 / dyes_tannins | sgt1915 | 178.94 | sgt1924 | 278.94 |
| 1915 / vegetal_misc | sgt1915 | 51775.80 | sgt1924 | 24442.83 |
| 1915 / beverages | sgt1915 | 24442.83 | sgt1924 | 51775.80 |
| 1915 / pottery | sgt1915 | 37701.84 | sgt1924 | 37704.84 |
| 1915 / furniture | sgt1915 | 6503.46 | sgt1924 | 7503.46 |
| 1912 / live_animals | sgt1920 | 2940.90 | sgt1921 | 2910.90 |
| 1912 / fruits_seeds | sgt1917 | 222848.11 | sgt1921 | 222848.41 |
| 1912 / fruits_seeds | sgt1918 | 222848.11 | sgt1921 | 222848.41 |
| 1912 / fruits_seeds | sgt1919 | 222848.11 | sgt1921 | 222848.41 |
| 1912 / fruits_seeds | sgt1920 | 222848.11 | sgt1921 | 222848.41 |
| 1917 / fibres | sgt1919 | 1295.95 | sgt1926 | 4948.81 |
| 1917 / dyes_tannins | sgt1919 | 4948.81 | sgt1926 | 1295.95 |
| 1918 / glass | sgt1919 | 16477.77 | sgt1927 | 16177.77 |
| 1922 / metal_goods | sgt1926 | 853792.61 | sgt1931 | 853702.61 |
| 1923 / live_animals | sgt1923 | 33773 | sgt1932 | 23773 |
| 1926 / compositions | sgt1927 | 874101.69 | sgt1932 | 874101.60 |

- Flagged cells: reprint_corrected: 1.

  - sgt1932 p.310 1923 animal / live_animals / import_duties / francs = 23773 (reprint_corrected)

## Image versus OCR

- Read cell by cell on the page images (36 printings): sgt1913 f127, sgt1914 f170, sgt1915 f132, sgt1916 f107, sgt1917 f111, sgt1917 f111, sgt1918 f118, sgt1918 f118, sgt1919 f140, sgt1919 f140, sgt1920 f139, sgt1920 f139, sgt1921 f146, sgt1921 f146, sgt1922 f294, sgt1922 f295, sgt1923 f784, sgt1923 f785, sgt1924 f1288, sgt1924 f1289, sgt1925 f356, sgt1925 f357, sgt1926 f866, sgt1926 f867, sgt1927 f328, sgt1927 f329, sgt1928 f856, sgt1928 f857, sgt1929 f334, sgt1929 f335, sgt1930 f870, sgt1930 f871, sgt1931 f265, sgt1931 f265, sgt1932 f169, sgt1932 f169.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
