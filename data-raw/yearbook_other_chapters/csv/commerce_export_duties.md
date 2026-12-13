# Droits de sortie perçus (exportation)

*Export duties collected, by product.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1917 (`bc6p06xm9zn`): p. 202, f112; sgt1918 (`bc6p06xkhhr`): p. 216, f119; sgt1919 (`bc6p06x1hp2`): p. 260, f141; sgt1920 (`bc6p06xn9c2`): p. 256, f140; sgt1921 (`bc6p06x1hnq`): p. 272, f147; sgt1922 (`bpt6k9105649x`): p. 272, f296; sgt1923 (`bpt6k9105649x`): p. 272, f786; sgt1924 (`bpt6k9105649x`): p. 272, f1290; sgt1925 (`bpt6k9105650k`): p. 334, f358; sgt1926 (`bpt6k9105650k`): p. 304, f868; sgt1927 (`bpt6k91056510`): p. 302, f330; sgt1928 (`bpt6k91056510`): p. 306, f858; sgt1929 (`bpt6k9105652d`): p. 308, f336; sgt1930 (`bpt6k9105652d`): p. 314, f872; sgt1931 (`bc6p06z32h3`): p. 318, f266; sgt1932 (`bc6p06xpg03`): p. 312, f170, p. 313, f170.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 1173. Years: 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932.

Unit: francs with centimes (current values). value_type: francs.

Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten years; each year is stored once, from the latest edition printing it legibly (1913 from sgt1922, 1914 from sgt1923, 1915 from sgt1924, 1916 from sgt1925, 1917 from sgt1926, 1918-1927 from sgt1927); every other printing of the same cell is compared and the differences listed below.

## Columns

- `census`: edition the value is taken from: the latest edition printing that year legibly (rule 4; see notes on the gutter)
- `table_id`: `export_duties` (Droits de sortie perçus, exportation)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: calendar year in which the duties were collected
- `product_group_fr`: group heading as printed (empty when the line stands alone)
- `product`: code of the line
- `product_fr`: line as printed (in the edition the value is taken from)
- `measure`: `export_duties`
- `measure_fr`: droits de sortie perçus (exportation)
- `unit`: `francs`
- `value`: duties collected, francs with centimes, as printed
- `flag`: empty

Export duties collected (droits de sortie perçus, exportation) by product line, including the duties on parcel post (Colis postaux) and the exit tax on young horses. Francs with centimes; printed » stored as 0. The TOTAL and the three averages (*Moyenne des années*) are not stored; the TOTAL was used as a check. Total export duties by year = sum of the stored rows.

Lines: sgt1922 and sgt1923 print 26 lines; sgt1924 prints 40, adding 14 lines (poultry, salted and canned meat, eggs, condensed milk pure and sweetened, potatoes, pulses, fresh and dried fruit, charcoal, other common wood, fresh vegetables, fodder) that are » in every year before 1924, and renames *Beurres et fromages* to *Beurre, fromages et graisses*. sgt1925 prints 42 lines (adding *Essences résineuses* and *Autres produits*), sgt1926 44 (adding *Autres produits et dépouilles d'animaux* and *Denrées coloniales*), sgt1927 59 (adding *Porcelets*, *Volailles et pigeons morts*, *Thon salé*, *Thon à l'huile*, *Boutargues*, *Poissons secs, salés ou fumés*, *Poissons conservés ou marinés*, *Langoustes*, *Dattes degla*, *Dattes autres*, *Piment*, *Sel marin* and three *Colis postaux* lines: Dattes degla, Dattes autres, Autres produits); each added line is printed » for the years before its first figure. Under rule 4 each year comes with the line set of the edition it is taken from: 1913 and 1914 have the 26 lines of sgt1922-1923, 1915 the 40 of sgt1924, 1916 the 42 of sgt1925, 1917 the 44 of sgt1926 and 1918-1927 the 59 of sgt1927 (a line absent from an edition is absent, not zero, for the years taken from it). The animal lines refer to the decrees of 12 June and 28 August 1920 (duties on beasts of burden exported to foreign countries).

Gutter: sgt1922 f296, the last digits of the 1916 TOTAL (`?`); sgt1923 f786, the 1917 column loses its centimes on every non-zero line (`?`), and f787 the 1918 column loses leading digits on five lines and the TOTAL (`?`). Illegible printings (20 cells) are not compared; sgt1924 is legible throughout, as are sgt1925-1927 (the 1919 centimes of sgt1925 f358, the 1920 column of sgt1926 f868, where *Poissons frais* and *Huiles de grignons* lose the right half of their last digit, read 0, and the 1921 centimes of sgt1927 f330 lie against the gutter; each column adds to its TOTAL).

*Autres produits*: sgt1925 and sgt1926 print 1,62 (1925) and 2,82 (1926) on a line *Autres produits* set below the *Colis postaux* brace (coded `other_products`). sgt1927 prints two lines, *Autres produits* (`other_products`, 232,23 in 1927 and » before) and *Colis postaux : Autres produits* (`parcels_other`), and carries the 1,62 and 2,82 on the parcel-post line; the TOTALs are unchanged. The overlap differences on `other_products` 1925 and 1926 are this reattribution; rule 4 keeps the sgt1927 lines (1,62 and 2,82 under `parcels_other`, 0 under `other_products`).

Explanation of the failed checks (cells re-read on native-resolution crops; the same figures in every edition printing the year): 1918, the lines exceed the TOTAL (707.645,24) by 0,05 (sgt1922, sgt1924-1927; sgt1923 illegible); 1922, they fall 3,00 short of the TOTAL (3.412.803,27; all six editions); neither is located. 1924 (sgt1924-1926): the lines sum to 2.056.475,22 against a TOTAL of 2.056.675,96 (200,74 short); the printed 1920-1924 averages are themselves inconsistent on several lines (e.g. camels, large hides, dried fruit, fodder) and do not locate the gap; nothing flagged. sgt1927 prints *Ouvrages de sparterie* 1924 as 24.613,02 (re-read on a 3x crop) where sgt1924-1926 print 24.616,02, widening the gap to 203,74: a lone outlier against three identical printings, passed over (`PASS_OVER`); the cell is stored from sgt1926. 1926 (sgt1926 and sgt1927): the lines exceed the TOTAL (7.616.420,77) by 0,09 in sgt1926 and 0,10 in sgt1927, whose *Olives fraîches* reads 158,96 against 158,95; neither printing closes the column, so rule 4 keeps the sgt1927 cell; not located. 1925 and 1927 are exact.

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 179; passed: 130; failed: 49.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1915 p.243 (f132) export_duties 1915: sum of lines = TOTAL: cells give 679980.15, printed 679880.15 (difference -100.00)
  - sgt1917 p.202 (f112) export_duties 1908: sum of lines = TOTAL: cells give 1024454.67, printed 1024464.67 (difference 10.00)
  - sgt1918 p.217 (f119) export_duties 1918: sum of lines = TOTAL: cells give 707645.29, printed 707645.24 (difference -0.05)
  - sgt1919 p.261 (f141) export_duties 1918: sum of lines = TOTAL: cells give 707645.29, printed 707645.24 (difference -0.05)
  - sgt1920 p.257 (f140) export_duties 1918: sum of lines = TOTAL: cells give 707645.29, printed 707645.24 (difference -0.05)
  - sgt1921 p.272 (f147) export_duties 1912: sum of lines = TOTAL: cells give 1124753.21, printed 1124453.21 (difference -300.00)
  - sgt1921 p.273 (f147) export_duties 1918: sum of lines = TOTAL: cells give 707645.29, printed 707645.24 (difference -0.05)
  - sgt1922 p.273 (f297) export_duties 1918: sum of lines = TOTAL: cells give 707645.29, printed 707645.24 (difference -0.05)
  - sgt1922 p.273 (f297) export_duties 1922: sum of lines = TOTAL: cells give 3412800.27, printed 3412803.27 (difference 3.00)
  - sgt1923 p.273 (f787) export_duties 1922: sum of lines = TOTAL: cells give 3412800.27, printed 3412803.27 (difference 3.00)
  - sgt1924 p.272 (f1290) export_duties 1918: sum of lines = TOTAL: cells give 707645.29, printed 707645.24 (difference -0.05)
  - sgt1924 p.273 (f1291) export_duties 1922: sum of lines = TOTAL: cells give 3412800.27, printed 3412803.27 (difference 3.00)
  - sgt1924 p.273 (f1291) export_duties 1924: sum of lines = TOTAL: cells give 2056475.22, printed 2056675.96 (difference 200.74)
  - sgt1925 p.334 (f358) export_duties 1918: sum of lines = TOTAL: cells give 707645.29, printed 707645.24 (difference -0.05)
  - sgt1925 p.335 (f359) export_duties 1922: sum of lines = TOTAL: cells give 3412800.27, printed 3412803.27 (difference 3.00)
  - sgt1925 p.335 (f359) export_duties 1924: sum of lines = TOTAL: cells give 2056475.22, printed 2056675.96 (difference 200.74)
  - sgt1926 p.304 (f868) export_duties 1918: sum of lines = TOTAL: cells give 707645.29, printed 707645.24 (difference -0.05)
  - sgt1926 p.305 (f869) export_duties 1922: sum of lines = TOTAL: cells give 3412800.27, printed 3412803.27 (difference 3.00)
  - sgt1926 p.305 (f869) export_duties 1924: sum of lines = TOTAL: cells give 2056475.22, printed 2056675.96 (difference 200.74)
  - sgt1926 p.305 (f869) export_duties 1926: sum of lines = TOTAL: cells give 7616420.86, printed 7616420.77 (difference -0.09)
  - sgt1927 p.302 (f330) export_duties 1918: sum of lines = TOTAL: cells give 707645.29, printed 707645.24 (difference -0.05)
  - sgt1927 p.303 (f331) export_duties 1922: sum of lines = TOTAL: cells give 3412800.27, printed 3412803.27 (difference 3.00)
  - sgt1927 p.303 (f331) export_duties 1924: sum of lines = TOTAL: cells give 2056472.22, printed 2056675.96 (difference 203.74)
  - sgt1927 p.303 (f331) export_duties 1926: sum of lines = TOTAL: cells give 7616420.87, printed 7616420.77 (difference -0.10)
  - sgt1928 p.306 (f858) export_duties 1922: sum of lines = TOTAL: cells give 3412800.27, printed 3412803.27 (difference 3.00)
  - sgt1928 p.307 (f859) export_duties 1924: sum of lines = TOTAL: cells give 2056472.22, printed 2056675.96 (difference 203.74)
  - sgt1928 p.307 (f859) export_duties 1926: sum of lines = TOTAL: cells give 7616420.87, printed 7616420.77 (difference -0.10)
  - sgt1929 p.308 (f336) export_duties 1922: sum of lines = TOTAL: cells give 3412800.27, printed 3412803.27 (difference 3.00)
  - sgt1929 p.309 (f337) export_duties 1924: sum of lines = TOTAL: cells give 2056472.22, printed 2056675.96 (difference 203.74)
  - sgt1929 p.309 (f337) export_duties 1926: sum of lines = TOTAL: cells give 7616420.87, printed 7616420.77 (difference -0.10)
  - sgt1929 p.309 (f337) export_duties 1928: sum of lines = TOTAL: cells give 7599949, printed 7600119 (difference 170)
  - sgt1929 p.309 (f337) export_duties 1929: sum of lines = TOTAL: cells give 19603989, printed 19603655 (difference -334)
  - sgt1930 p.314 (f872) export_duties 1922: sum of lines = TOTAL: cells give 3412800.27, printed 3412803.27 (difference 3.00)
  - sgt1930 p.314 (f872) export_duties 1924: sum of lines = TOTAL: cells give 2056472.22, printed 2056675.96 (difference 203.74)
  - sgt1930 p.315 (f873) export_duties 1926: sum of lines = TOTAL: cells give 7616420.87, printed 7616420.77 (difference -0.10)
  - sgt1930 p.315 (f873) export_duties 1929: sum of lines = TOTAL: cells give 19603659, printed 19603655 (difference -4)
  - sgt1930 p.315 (f873) export_duties 1930: sum of lines = TOTAL: cells give 13639472, printed 13640670 (difference 1198)
  - sgt1931 p.318 (f266) export_duties 1922: sum of lines = TOTAL: cells give 3412800.27, printed 3412803.27 (difference 3.00)
  - sgt1931 p.318 (f266) export_duties 1924: sum of lines = TOTAL: cells give 2056472.22, printed 2056675.96 (difference 203.74)
  - sgt1931 p.319 (f266) export_duties 1926: sum of lines = TOTAL: cells give 7616420.87, printed 7616420.77 (difference -0.10)
  - sgt1931 p.319 (f266) export_duties 1928: sum of lines = TOTAL: cells give 7599952, printed 7630119 (difference 30167)
  - sgt1931 p.319 (f266) export_duties 1929: sum of lines = TOTAL: cells give 19603959, printed 19603655 (difference -304)
  - sgt1931 p.319 (f266) export_duties 1930: sum of lines = TOTAL: cells give 13639477, printed 13640670 (difference 1193)
  - sgt1931 p.319 (f266) export_duties 1931: sum of lines = TOTAL: cells give 7328111, printed 7287115 (difference -40996)
  - sgt1932 p.312 (f170) export_duties 1924: sum of lines = TOTAL: cells give 2056475.22, printed 2056675.96 (difference 200.74)
  - sgt1932 p.312 (f170) export_duties 1926: sum of lines = TOTAL: cells give 7616420.87, printed 7616420.77 (difference -0.10)
  - sgt1932 p.313 (f170) export_duties 1929: sum of lines = TOTAL: cells give 19603649, printed 19603655 (difference 6)
  - sgt1932 p.313 (f170) export_duties 1930: sum of lines = TOTAL: cells give 13639312, printed 13640670 (difference 1358)
  - sgt1932 p.313 (f170) export_duties 1932: sum of lines = TOTAL: cells give 8539718, printed 8553955 (difference 14237)

- Overlapping printings: 5197 cell comparisons with other editions printing the same cell; 55 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1914 / hides_large | sgt1914 | 23081.94 | sgt1923 | 25276.62 |
| 1914 / hides_sheep | sgt1914 | 19637.80 | sgt1923 | 23748.40 |
| 1914 / hides_goat | sgt1914 | 10985.59 | sgt1923 | 12340.06 |
| 1914 / octopus | sgt1914 | 4.20 | sgt1923 | 12335.52 |
| 1914 / fresh_fish | sgt1914 | 5171.02 | sgt1923 | 7084.96 |
| 1914 / sponges_washed | sgt1914 | 55.80 | sgt1923 | 20686.53 |
| 1914 / sponges_unwashed | sgt1914 | 101.40 | sgt1923 | 729.23 |
| 1914 / olives_fresh | sgt1914 | 0 | sgt1923 | 33.28 |
| 1914 / olive_oil | sgt1914 | 38678.51 | sgt1923 | 962804.69 |
| 1914 / pomace_oil | sgt1914 | 0 | sgt1923 | 27292.82 |
| 1914 / pomace | sgt1914 | 0 | sgt1923 | 463.11 |
| 1914 / rags | sgt1914 | 6799.90 | sgt1923 | 10984.01 |
| 1914 / parcels_sponges | sgt1914 | 0.60 | sgt1923 | 135.95 |
| 1914 / parcels_olive_oil | sgt1914 | 1357.18 | sgt1923 | 2710.65 |
| 1914 / horse_tax | sgt1914 | 2375 | sgt1923 | 3875 |
| 1915 / octopus | sgt1915 | 7906.90 | sgt1924 | 7806.90 |
| 1912 / sponges_unwashed | sgt1917 | 1126.77 | sgt1921 | 1426.77 |
| 1912 / sponges_unwashed | sgt1918 | 1126.77 | sgt1921 | 1426.77 |
| 1912 / sponges_unwashed | sgt1919 | 1126.77 | sgt1921 | 1426.77 |
| 1912 / sponges_unwashed | sgt1920 | 1126.77 | sgt1921 | 1426.77 |
| 1924 / basketry | sgt1928 | 24613.02 | sgt1932 | 24616.02 |
| 1924 / basketry | sgt1929 | 24613.02 | sgt1932 | 24616.02 |
| 1924 / basketry | sgt1930 | 24613.02 | sgt1932 | 24616.02 |
| 1924 / basketry | sgt1931 | 24613.02 | sgt1932 | 24616.02 |
| 1925 / other_products | sgt1925 | 1.62 | sgt1932 | 0 |
| 1925 / other_products | sgt1926 | 1.62 | sgt1932 | 0 |
| 1926 / olives_fresh | sgt1926 | 158.95 | sgt1932 | 158.96 |
| 1926 / other_products | sgt1926 | 2.82 | sgt1932 | 0 |
| 1928 / tuna_oil | sgt1931 | 60254 | sgt1932 | 60251 |
| 1928 / parcels_dates_other | sgt1929 | 9596 | sgt1932 | 9766 |
| 1928 / parcels_dates_other | sgt1931 | 9596 | sgt1932 | 9766 |
| 1929 / lobster | sgt1929 | 2253 | sgt1932 | 2233 |
| 1929 / lobster | sgt1930 | 2253 | sgt1932 | 2233 |
| 1929 / lobster | sgt1931 | 2253 | sgt1932 | 2233 |
| 1929 / sponges_washed | sgt1930 | 22411 | sgt1932 | 22441 |
| 1929 / sponges_washed | sgt1931 | 22411 | sgt1932 | 22441 |
| 1929 / parcels_dates_other | sgt1929 | 2429 | sgt1932 | 2129 |
| 1929 / parcels_dates_other | sgt1931 | 2429 | sgt1932 | 2129 |
| 1929 / parcels_other | sgt1929 | 1087 | sgt1932 | 1067 |
| 1929 / parcels_other | sgt1930 | 1087 | sgt1932 | 1067 |
| 1929 / parcels_other | sgt1931 | 1087 | sgt1932 | 1067 |
| 1930 / hides_large | sgt1931 | 179259 | sgt1932 | 179279 |
| 1930 / octopus | sgt1931 | 25696 | sgt1932 | 25668 |
| 1930 / tuna_oil | sgt1931 | 92561 | sgt1932 | 92564 |
| 1930 / cellulose_pulp | sgt1930 | 1390 | sgt1932 | 1290 |
| 1930 / cellulose_pulp | sgt1931 | 1390 | sgt1932 | 1290 |
| 1930 / parcels_other | sgt1930 | 562 | sgt1932 | 502 |
| 1930 / parcels_other | sgt1931 | 562 | sgt1932 | 502 |
| 1931 / octopus | sgt1931 | 18611 | sgt1932 | 28612 |
| 1931 / tuna_oil | sgt1931 | 156972 | sgt1932 | 162972 |
| 1931 / fresh_fish | sgt1931 | 7689 | sgt1932 | 7693 |
| 1931 / dates_other | sgt1931 | 201772 | sgt1932 | 204772 |
| 1931 / olive_oil | sgt1931 | 2565396 | sgt1932 | 2505396 |
| 1931 / parcels_dates_other | sgt1931 | 1290 | sgt1932 | 1299 |
| 1924 / basketry | sgt1927 | 24613.02 | sgt1932 | 24616.02 |

- Flagged cells: none.

## Image versus OCR

- Read cell by cell on the page images (36 printings): sgt1913 f127, sgt1914 f170, sgt1915 f132, sgt1916 f107, sgt1917 f112, sgt1917 f112, sgt1918 f119, sgt1918 f119, sgt1919 f141, sgt1919 f141, sgt1920 f140, sgt1920 f140, sgt1921 f147, sgt1921 f147, sgt1922 f296, sgt1922 f297, sgt1923 f786, sgt1923 f787, sgt1924 f1290, sgt1924 f1291, sgt1925 f358, sgt1925 f359, sgt1926 f868, sgt1926 f869, sgt1927 f330, sgt1927 f331, sgt1928 f858, sgt1928 f859, sgt1929 f336, sgt1929 f337, sgt1930 f872, sgt1930 f873, sgt1931 f266, sgt1931 f266, sgt1932 f170, sgt1932 f170.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
