# Renseignements généraux : résumé des relations commerciales avec les différents pays (valeur en francs)

*General information: trade with the different countries (value in francs).*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1931, sgt1935, sgt1936, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1922 (`bpt6k9105649x`): p. 266, f290, p. 268, f292; sgt1923 (`bpt6k9105649x`): p. 278, f780, p. 280, f782; sgt1924 (`bpt6k9105649x`): p. 294, f1284, p. 296, f1286; sgt1925 (`bpt6k9105650k`): p. 328, f352, p. 330, f354; sgt1926 (`bpt6k9105650k`): p. 298, f862, p. 300, f864; sgt1927 (`bpt6k91056510`): p. 296, f324, p. 298, f326; sgt1928 (`bpt6k91056510`): p. 300, f852, p. 302, f854, p. 303, f855; sgt1931 (`bc6p06z32h3`): p. 312, f263, p. 313, f263, p. 314, f264, p. 315, f264; sgt1935 (`bpt6k9105653t`): p. 173, f193, p. 174, f194; sgt1936 (`bpt6k91056547`): p. 139, f150, p. 140, f151; sgt1939 (`bpt6k9105739w`): p. 121, f127, p. 122, f128.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 1520. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Unit: francs (current values; see the valuation footnote in `commerce_trade_by_class`). value_type: francs.

Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten years; each year is stored once, from the latest edition printing it legibly (1913 from sgt1922, 1914 from sgt1923, 1915 from sgt1924, 1916 from sgt1925, 1917 from sgt1926, 1918-1927 from sgt1927); every other printing of the same cell is compared and the differences listed below.

## Columns

- `census`: edition the value is taken from: the latest edition printing that year legibly (rule 4; see notes on the gutter)
- `table_id`: `general_e` (Renseignements généraux, e) Résumé des relations commerciales avec les différents pays)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: calendar year of the trade
- `country`: country of provenance (imports) or destination (exports), English
- `country_fr`: country as printed
- `country_code`: short code of the country line (`other` = Autres pays)
- `flow`: `import` or `export`
- `flow_fr`: as printed
- `measure`: `value`
- `measure_fr`: valeur
- `unit`: `francs`
- `value`: value in francs as printed
- `flag`: empty or `total_mismatch` (see notes)

The table prints, for 28 named countries and *Autres pays*, the value of imports from and exports to each country for the last ten years, then (odd view) three printed averages (*Moyenne des années*: two five-year and one ten-year) and a TOTAUX line per flow. Averages and TOTAUX are not stored; they were used as checks (sum of countries = TOTAUX; printed average x number of years = sum of the cells, tolerance one franc per year for rounding). The TOTAUX agree with the TOTAUX of table c) (`commerce_trade_by_category`) wherever both are legible, except 1925 export, printed 846.225.631 here by sgt1925-1927 (the countries add to it) and 846.225.831 in tables a), b) and c). Printed » is stored as 0. Country names are those printed; *Tripoli* is Ottoman, then Italian Tripolitania; *Indes : Comptoirs Anglais* = British India.

Gutter. The fourth year of each even view lies against the binding. sgt1922: the 1916 column loses its last digit on most lines (`?`; f290 legible on 10 lines, f292 only on lines printed »), and on f293 the 1917 export TOTAUX loses a middle digit. sgt1923: the 1917 column of f782 loses the last digit on 6 lines (`?`), and the 1918 column (f781, f783) loses leading digits on the larger values (`?`, a value kept only when its first digit is wholly visible). sgt1924 is legible throughout; so are sgt1925 (the 1919 column at the gutter edge, last digits partly cut but read and checked by the printed 1916-1920 averages), sgt1926 and sgt1927 (the 1921 column of f324 and f326 against the gutter, half-hidden last digits read from their visible part and consistent with the printed 1918-1922 averages). A year is stored from the latest edition printing it legibly; illegible printings are not compared. sgt1922 f293 `other` export 1921: the last digit is damaged type (3 or 5), transcribed `?`; sgt1923 and sgt1924 print 6.910.483.

Every overlapping cell agrees between the six editions (each printing typed from its own image). The TOTAUX failures are therefore in the printed table itself and recur in every edition printing the year: 1918 import (sum of countries 430 below TOTAUX), 1919 export (600.002 below), 1920 import (667.684 below), 1921 import (300 below), 1922 import (687.602 below) and export (618.940 above), 1923 import (2.999.990 above) and export (498 above). Every cell of those columns was re-read on native-resolution crops; the printed averages locate no single cell consistently (for 1923 the sgt1923 1919-1923 averages of `usa`, `egypt` and `turkey` import would explain the 3 million, but the sgt1924 1920-1924 averages agree with the printed 1923 cells), so nothing is flagged. sgt1922 1917 export: the TOTAUX is in the gutter (`?`); sgt1923 and sgt1924 print 125.672.079 and the check passes there.

1924 (sgt1924, reprinted unchanged by sgt1925-1927): the countries exceed TOTAUX import by 906 and fall 23.736 short of TOTAUX export. Both printed averages containing 1924 (1920-1924 and 1915-1924) imply 10.121.094 for `tripoli` export (printed 10.101.094, re-read on a zoomed crop) and 401 less than the printed 1.364.829 for `egypt` import; both corrections go in the direction of the TOTAUX gap, so these two cells are flagged `total_mismatch` (printed value kept) in the four printings, the stored rows coming from sgt1927. The residuals (3.736 export, 505 import) are not located. The later averages containing 1924 (sgt1925 1921-1925 and 1916-1925, sgt1927 1923-1927 and 1918-1927) agree with the printed cells, and the sgt1926 averages of `tripoli` imply sums 30.000 (export) and 6.000 (import) higher over 1922-1926, so the correction rests on the sgt1924 averages and the TOTAUX gap only. 1927 export (sgt1927 only): the countries add to 1.024.232.122, 2.441.360 below TOTAUX (1.026.673.482, which agrees with table a)); every 1927 cell was re-read on f325 and f327 and cross-checked against the Gallica OCR, and the printed 1923-1927 and 1918-1927 averages locate no cell; not resolved, nothing flagged. The other TOTAUX failures of sgt1925-1927 (1918-1924) are those listed above, identical in every printing; 1916, 1917, 1925, 1926 and 1927 import are exact.

Failed average checks (averages are not stored and were never used to change a cell). Every year of every failing average window is printed identically by two or more editions, except the 1924 cells discussed above, so the failures are misprinted or miscomputed averages: (i) round-number slips in one average only (e.g. sgt1922 `algeria` export 1913-1922, 1.000.000; sgt1923 `turkey` export 1914-1923, 300.000, `russia` export 1919-1923, 20.000; sgt1924 `usa` import 1915-1919, 10.000.000, `france` export 1915-1924, 50.000.000, `belgium` export 1915-1924, 7.000.000, `morocco` export, `india` and `romania` import 1920-1924 and 1915-1924, 500.000; TOTAUX import 1915-1919 and 1915-1924, 5.000.000); (ii) small differences of a few francs to a few thousand francs (rounding or copying slips); (iii) averages computed on a different state of the figures: sgt1922 `switzerland` export 1918-1922 and 1913-1922 omit the 1922 value (308.315, confirmed by sgt1923-1924 and the sgt1923 1919-1923 average), `china` export omits 1921 (32); sgt1924 `usa` export 1920-1924 and 1915-1924 omit 1924 (7.187.353); sgt1924 `bulgaria` import 1920-1924 repeats the sgt1923 1919-1923 average (172.237) and `russia` export prints the 1915-1919 average (27.432) in the 1920-1924 column. (iv) sgt1922 `algeria` import 1918-1922 and 1913-1922 both imply 11.560.684 for 1918 (printed 11.650.684 in sgt1922 and sgt1924, a possible transposition), but correcting it would widen the 1918 TOTAUX gap, so the cell is not flagged. sgt1925-1927 (the cells of every failing window are printed identically by at least two editions, and the printed averages of sgt1926 were re-read on crops of f863 and f865): (i) round slips in one average: sgt1925 `austria` export 1916-1925 (10.000.000 on the ten-year sum), `austria` import 1916-1925 (2.000.000), `russia` import 1916-1920 (25.000); sgt1926 `england` export 1922-1926 (50.000.000), `germany` import 1917-1926 (200.000), `japan` import 1917-1926 (10.000), `greece` import 1922-1926 (100); sgt1927 `sweden` import 1923-1927 (printed 10.056.851 for 6.036.851), `norway` export 1923-1927 (1.000). (ii) small differences: sgt1926 `belgium` export 1922-1926 (202), `china` export 1922-1926 (printed 2 for five nil years); sgt1927 `egypt` export (483-486), `sweden` export (178-577), `tripoli` import 1918-1927 (54). (iii) both windows containing the same years agree with each other but not with the cells: sgt1926 `brazil` import 1917-1921 and 1917-1926 (540.000 more), `malta` import 1922-1926 and 1917-1926 (1.000.000 more), `tripoli` export and import 1922-1926 and 1917-1926 (30.000 and 6.000 more); the TOTAUX of those years show no matching gap and the cells are reprinted identically by sgt1927 (and the earlier editions), so the averages were computed on other figures; sgt1927 `bulgaria` import 1923-1927 and 1918-1927 omit the 1927 value (977.835; the 1927 import column adds exactly to TOTAUX).

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 1472; passed: 1249; failed: 223.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1922 p.269 (f293) by_country 1918: sum of countries, import = TOTAUX import: cells give 207442158, printed 207442588 (difference 430)
  - sgt1922 p.269 (f293) by_country 1919: sum of countries, export = TOTAUX export: cells give 201428869, printed 202028871 (difference 600002)
  - sgt1922 p.269 (f293) by_country 1920: sum of countries, import = TOTAUX import: cells give 634894868, printed 635562552 (difference 667684)
  - sgt1922 p.269 (f293) by_country 1921: sum of countries, import = TOTAUX import: cells give 721699855, printed 721700155 (difference 300)
  - sgt1922 p.269 (f293) by_country 1922: sum of countries, import = TOTAUX import: cells give 855689500, printed 856377102 (difference 687602)
  - sgt1922 p.269 (f293) by_country 1922: sum of countries, export = TOTAUX export: cells give 445298584, printed 444679644 (difference -618940)
  - sgt1922 p.269 (f293) by_country average 1913-1922 algeria.import: printed average x 10 = sum of years: cells give 221561844, printed 221471840 (difference -90004)
  - sgt1922 p.269 (f293) by_country average 1913-1922 algeria.export: printed average x 10 = sum of years: cells give 119603832, printed 118603810 (difference -1000022)
  - sgt1922 p.269 (f293) by_country average 1913-1922 switzerland.export: printed average x 10 = sum of years: cells give 3590888, printed 3282570 (difference -308318)
  - sgt1922 p.269 (f293) by_country average 1913-1922 china.export: printed average x 10 = sum of years: cells give 32, printed 0 (difference -32)
  - sgt1922 p.269 (f293) by_country average 1918-1922 algeria.import: printed average x 5 = sum of years: cells give 151981684, printed 151891680 (difference -90004)
  - sgt1922 p.269 (f293) by_country average 1918-1922 algeria.export: printed average x 5 = sum of years: cells give 91094233, printed 91094210 (difference -23)
  - sgt1922 p.269 (f293) by_country average 1918-1922 egypt.import: printed average x 5 = sum of years: cells give 16220469, printed 16220560 (difference 91)
  - sgt1922 p.269 (f293) by_country average 1918-1922 morocco.import: printed average x 5 = sum of years: cells give 17256719, printed 17256710 (difference -9)
  - sgt1922 p.269 (f293) by_country average 1918-1922 switzerland.export: printed average x 5 = sum of years: cells give 3562977, printed 3254660 (difference -308317)
  - sgt1922 p.269 (f293) by_country average 1918-1922 china.export: printed average x 5 = sum of years: cells give 32, printed 0 (difference -32)
  - sgt1922 p.269 (f293) by_country average 1918-1922 india.export: printed average x 5 = sum of years: cells give 354880, printed 353980 (difference -900)
  - sgt1922 p.269 (f293) by_country average 1918-1922 norway.import: printed average x 5 = sum of years: cells give 4397934, printed 4397680 (difference -254)
  - sgt1922 p.269 (f293) by_country average 1918-1922 austria.import: printed average x 5 = sum of years: cells give 10908540, printed 10908840 (difference 300)
  - sgt1922 p.269 (f293) by_country average 1918-1922 turkey.export: printed average x 5 = sum of years: cells give 1540269, printed 1540260 (difference -9)
  - sgt1923 p.281 (f783) by_country 1919: sum of countries, export = TOTAUX export: cells give 201428869, printed 202028871 (difference 600002)
  - sgt1923 p.281 (f783) by_country 1920: sum of countries, import = TOTAUX import: cells give 634894868, printed 635562552 (difference 667684)
  - sgt1923 p.281 (f783) by_country 1921: sum of countries, import = TOTAUX import: cells give 721699855, printed 721700155 (difference 300)
  - sgt1923 p.281 (f783) by_country 1922: sum of countries, import = TOTAUX import: cells give 855689500, printed 856377102 (difference 687602)
  - sgt1923 p.281 (f783) by_country 1922: sum of countries, export = TOTAUX export: cells give 445298584, printed 444679644 (difference -618940)
  - sgt1923 p.281 (f783) by_country 1923: sum of countries, import = TOTAUX import: cells give 820459210, printed 817459220 (difference -2999990)
  - sgt1923 p.281 (f783) by_country 1923: sum of countries, export = TOTAUX export: cells give 554014882, printed 554014384 (difference -498)
  - sgt1923 p.281 (f783) by_country average 1914-1918 sweden.export: printed average x 5 = sum of years: cells give 490681, printed 490580 (difference -101)
  - sgt1923 p.281 (f783) by_country average 1914-1918 japan.import: printed average x 5 = sum of years: cells give 319727, printed 319545 (difference -182)
  - sgt1923 p.281 (f783) by_country average 1914-1923 usa.export: printed average x 10 = sum of years: cells give 23820936, printed 23820430 (difference -506)
  - sgt1923 p.281 (f783) by_country average 1914-1923 sweden.export: printed average x 10 = sum of years: cells give 1296622, printed 1296520 (difference -102)
  - sgt1923 p.281 (f783) by_country average 1914-1923 russia.import: printed average x 10 = sum of years: cells give 3100779, printed 3107790 (difference 7011)
  - sgt1923 p.281 (f783) by_country average 1914-1923 turkey.export: printed average x 10 = sum of years: cells give 3817000, printed 3517000 (difference -300000)
  - sgt1923 p.281 (f783) by_country average 1914-1923 denmark.import: printed average x 10 = sum of years: cells give 382685, printed 382590 (difference -95)
  - sgt1923 p.281 (f783) by_country average 1914-1923 japan.import: printed average x 10 = sum of years: cells give 23088152, printed 23087970 (difference -182)
  - sgt1923 p.281 (f783) by_country average 1919-1923 england.import: printed average x 5 = sum of years: cells give 345313894, printed 345303890 (difference -10004)
  - sgt1923 p.281 (f783) by_country average 1919-1923 england.export: printed average x 5 = sum of years: cells give 196620855, printed 196620505 (difference -350)
  - sgt1923 p.281 (f783) by_country average 1919-1923 usa.import: printed average x 5 = sum of years: cells give 290729771, printed 287729770 (difference -3000001)
  - sgt1923 p.281 (f783) by_country average 1919-1923 usa.export: printed average x 5 = sum of years: cells give 21514312, printed 21513810 (difference -502)
  - sgt1923 p.281 (f783) by_country average 1919-1923 egypt.import: printed average x 5 = sum of years: cells give 13999063, printed 12999060 (difference -1000003)
  - sgt1923 p.281 (f783) by_country average 1919-1923 morocco.import: printed average x 5 = sum of years: cells give 18711471, printed 18711670 (difference 199)
  - sgt1923 p.281 (f783) by_country average 1919-1923 greece.import: printed average x 5 = sum of years: cells give 3749480, printed 3749490 (difference 10)
  - sgt1923 p.281 (f783) by_country average 1919-1923 russia.export: printed average x 5 = sum of years: cells give 137160, printed 117160 (difference -20000)
  - sgt1923 p.281 (f783) by_country average 1919-1923 turkey.import: printed average x 5 = sum of years: cells give 5133678, printed 6133665 (difference 999987)
  - sgt1923 p.281 (f783) by_country average 1919-1923 denmark.import: printed average x 5 = sum of years: cells give 348573, printed 348480 (difference -93)
  - sgt1924 p.296 (f1286) by_country 1918: sum of countries, import = TOTAUX import: cells give 207442158, printed 207442588 (difference 430)
  - sgt1924 p.297 (f1287) by_country 1919: sum of countries, export = TOTAUX export: cells give 201428869, printed 202028871 (difference 600002)
  - sgt1924 p.297 (f1287) by_country 1920: sum of countries, import = TOTAUX import: cells give 634894868, printed 635562552 (difference 667684)
  - sgt1924 p.297 (f1287) by_country 1921: sum of countries, import = TOTAUX import: cells give 721699855, printed 721700155 (difference 300)
  - sgt1924 p.297 (f1287) by_country 1922: sum of countries, import = TOTAUX import: cells give 855689500, printed 856377102 (difference 687602)
  - sgt1924 p.297 (f1287) by_country 1922: sum of countries, export = TOTAUX export: cells give 445298584, printed 444679644 (difference -618940)
  - sgt1924 p.297 (f1287) by_country 1923: sum of countries, import = TOTAUX import: cells give 820459210, printed 817459220 (difference -2999990)
  - sgt1924 p.297 (f1287) by_country 1923: sum of countries, export = TOTAUX export: cells give 554014882, printed 554014384 (difference -498)
  - sgt1924 p.297 (f1287) by_country 1924: sum of countries, import = TOTAUX import: cells give 927944788, printed 927943882 (difference -906)
  - sgt1924 p.297 (f1287) by_country 1924: sum of countries, export = TOTAUX export: cells give 582329809, printed 582353545 (difference 23736)
  - sgt1924 p.297 (f1287) by_country average 1915-1919 italy.export: printed average x 5 = sum of years: cells give 71212189, printed 71210190 (difference -1999)
  - sgt1924 p.297 (f1287) by_country average 1915-1919 usa.import: printed average x 5 = sum of years: cells give 56710620, printed 66710620 (difference 10000000)
  - sgt1924 p.297 (f1287) by_country average 1915-1919 greece.import: printed average x 5 = sum of years: cells give 3475034, printed 3468035 (difference -6999)
  - sgt1924 p.297 (f1287) by_country average 1915-1919 india.import: printed average x 5 = sum of years: cells give 14484350, printed 14484370 (difference 20)
  - sgt1924 p.297 (f1287) by_country average 1915-1919 russia.export: printed average x 5 = sum of years: cells give 137160, printed 0 (difference -137160)
  - sgt1924 p.297 (f1287) by_country average 1915-1919 Total.import: printed average x 5 = sum of years: cells give 876747115, printed 871747115 (difference -5000000)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 france.export: printed average x 10 = sum of years: cells give 1634219781, printed 1684219780 (difference 49999999)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 italy.export: printed average x 10 = sum of years: cells give 533663362, printed 533663660 (difference 298)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 tripoli.export: printed average x 10 = sum of years: cells give 57100279, printed 57120280 (difference 20001)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 usa.export: printed average x 10 = sum of years: cells give 30327738, printed 23140380 (difference -7187358)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 egypt.import: printed average x 10 = sum of years: cells give 33501501, printed 33501100 (difference -401)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 egypt.export: printed average x 10 = sum of years: cells give 47048929, printed 47048830 (difference -99)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 morocco.export: printed average x 10 = sum of years: cells give 1718613, printed 2218610 (difference 499997)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 greece.import: printed average x 10 = sum of years: cells give 8424964, printed 8417960 (difference -7004)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 brazil.import: printed average x 10 = sum of years: cells give 51887307, printed 51886300 (difference -1007)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 india.import: printed average x 10 = sum of years: cells give 37970108, printed 38470130 (difference 500022)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 bulgaria.import: printed average x 10 = sum of years: cells give 1079562, printed 861180 (difference -218382)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 norway.export: printed average x 10 = sum of years: cells give 726386, printed 726370 (difference -16)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 austria.import: printed average x 10 = sum of years: cells give 16068190, printed 16068290 (difference 100)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 belgium.export: printed average x 10 = sum of years: cells give 123623427, printed 116623420 (difference -7000007)
  - sgt1924 p.297 (f1287) by_country average 1915-1924 Total.import: printed average x 10 = sum of years: cells give 4835790026, printed 4830790020 (difference -5000006)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 algeria.export: printed average x 5 = sum of years: cells give 115747715, printed 115747515 (difference -200)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 england.export: printed average x 5 = sum of years: cells give 225427970, printed 225407970 (difference -20000)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 tripoli.export: printed average x 5 = sum of years: cells give 41514843, printed 41534840 (difference 19997)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 usa.export: printed average x 5 = sum of years: cells give 28517283, printed 21329930 (difference -7187353)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 egypt.import: printed average x 5 = sum of years: cells give 11618746, printed 11618345 (difference -401)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 morocco.export: printed average x 5 = sum of years: cells give 845695, printed 1345695 (difference 500000)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 brazil.import: printed average x 5 = sum of years: cells give 35396761, printed 35399760 (difference 2999)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 india.import: printed average x 5 = sum of years: cells give 23485758, printed 23985760 (difference 500002)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 bulgaria.import: printed average x 5 = sum of years: cells give 1079562, printed 861185 (difference -218377)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 norway.export: printed average x 5 = sum of years: cells give 569079, printed 569070 (difference -9)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 austria.import: printed average x 5 = sum of years: cells give 15547498, printed 15547600 (difference 102)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 russia.export: printed average x 5 = sum of years: cells give 0, printed 137160 (difference 137160)
  - sgt1924 p.297 (f1287) by_country average 1920-1924 romania.import: printed average x 5 = sum of years: cells give 37993993, printed 37493990 (difference -500003)
  - sgt1925 p.330 (f354) by_country 1918: sum of countries, import = TOTAUX import: cells give 207442158, printed 207442588 (difference 430)
  - sgt1925 p.330 (f354) by_country 1919: sum of countries, export = TOTAUX export: cells give 201428869, printed 202028871 (difference 600002)
  - sgt1925 p.331 (f355) by_country 1920: sum of countries, import = TOTAUX import: cells give 634894868, printed 635562552 (difference 667684)
  - sgt1925 p.331 (f355) by_country 1921: sum of countries, import = TOTAUX import: cells give 721699855, printed 721700155 (difference 300)
  - sgt1925 p.331 (f355) by_country 1922: sum of countries, import = TOTAUX import: cells give 855689500, printed 856377102 (difference 687602)
  - sgt1925 p.331 (f355) by_country 1922: sum of countries, export = TOTAUX export: cells give 445298584, printed 444679644 (difference -618940)
  - sgt1925 p.331 (f355) by_country 1923: sum of countries, import = TOTAUX import: cells give 820459210, printed 817459220 (difference -2999990)
  - sgt1925 p.331 (f355) by_country 1923: sum of countries, export = TOTAUX export: cells give 554014882, printed 554014384 (difference -498)
  - sgt1925 p.331 (f355) by_country 1924: sum of countries, import = TOTAUX import: cells give 927944788, printed 927943882 (difference -906)
  - sgt1925 p.331 (f355) by_country 1924: sum of countries, export = TOTAUX export: cells give 582329809, printed 582353545 (difference 23736)
  - sgt1925 p.331 (f355) by_country average 1916-1920 russia.import: printed average x 5 = sum of years: cells give 119314, printed 144310 (difference 24996)
  - sgt1925 p.331 (f355) by_country average 1916-1925 austria.import: printed average x 10 = sum of years: cells give 18092401, printed 16092400 (difference -2000001)
  - sgt1925 p.331 (f355) by_country average 1916-1925 austria.export: printed average x 10 = sum of years: cells give 1020254, printed 11020250 (difference 9999996)
  - sgt1926 p.300 (f864) by_country 1918: sum of countries, import = TOTAUX import: cells give 207442158, printed 207442588 (difference 430)
  - sgt1926 p.300 (f864) by_country 1919: sum of countries, export = TOTAUX export: cells give 201428869, printed 202028871 (difference 600002)
  - sgt1926 p.300 (f864) by_country 1920: sum of countries, import = TOTAUX import: cells give 634894868, printed 635562552 (difference 667684)
  - sgt1926 p.301 (f865) by_country 1921: sum of countries, import = TOTAUX import: cells give 721699855, printed 721700155 (difference 300)
  - sgt1926 p.301 (f865) by_country 1922: sum of countries, import = TOTAUX import: cells give 855689500, printed 856377102 (difference 687602)
  - sgt1926 p.301 (f865) by_country 1922: sum of countries, export = TOTAUX export: cells give 445298584, printed 444679644 (difference -618940)
  - sgt1926 p.301 (f865) by_country 1923: sum of countries, import = TOTAUX import: cells give 820459210, printed 817459220 (difference -2999990)
  - sgt1926 p.301 (f865) by_country 1923: sum of countries, export = TOTAUX export: cells give 554014882, printed 554014384 (difference -498)
  - sgt1926 p.301 (f865) by_country 1924: sum of countries, import = TOTAUX import: cells give 927944788, printed 927943882 (difference -906)
  - sgt1926 p.301 (f865) by_country 1924: sum of countries, export = TOTAUX export: cells give 582329809, printed 582353545 (difference 23736)
  - sgt1926 p.301 (f865) by_country average 1917-1921 brazil.import: printed average x 5 = sum of years: cells give 25846939, printed 26386940 (difference 540001)
  - sgt1926 p.301 (f865) by_country average 1917-1926 tripoli.import: printed average x 10 = sum of years: cells give 59436671, printed 59442670 (difference 5999)
  - sgt1926 p.301 (f865) by_country average 1917-1926 tripoli.export: printed average x 10 = sum of years: cells give 84798335, printed 84828330 (difference 29995)
  - sgt1926 p.301 (f865) by_country average 1917-1926 malta.import: printed average x 10 = sum of years: cells give 11499172, printed 12499170 (difference 999998)
  - sgt1926 p.301 (f865) by_country average 1917-1926 brazil.import: printed average x 10 = sum of years: cells give 71464572, printed 72004570 (difference 539998)
  - sgt1926 p.301 (f865) by_country average 1917-1926 germany.import: printed average x 10 = sum of years: cells give 28666279, printed 28466280 (difference -199999)
  - sgt1926 p.301 (f865) by_country average 1917-1926 japan.import: printed average x 10 = sum of years: cells give 23504316, printed 23514310 (difference 9994)
  - sgt1926 p.301 (f865) by_country average 1922-1926 england.export: printed average x 5 = sum of years: cells give 244812535, printed 294812535 (difference 50000000)
  - sgt1926 p.301 (f865) by_country average 1922-1926 tripoli.import: printed average x 5 = sum of years: cells give 32894343, printed 32900345 (difference 6002)
  - sgt1926 p.301 (f865) by_country average 1922-1926 tripoli.export: printed average x 5 = sum of years: cells give 61619331, printed 61649330 (difference 29999)
  - sgt1926 p.301 (f865) by_country average 1922-1926 malta.import: printed average x 5 = sum of years: cells give 5903887, printed 6903885 (difference 999998)
  - sgt1926 p.301 (f865) by_country average 1922-1926 greece.import: printed average x 5 = sum of years: cells give 3144375, printed 3144475 (difference 100)
  - sgt1926 p.301 (f865) by_country average 1922-1926 china.export: printed average x 5 = sum of years: cells give 0, printed 10 (difference 10)
  - sgt1926 p.301 (f865) by_country average 1922-1926 belgium.export: printed average x 5 = sum of years: cells give 173882267, printed 173882065 (difference -202)
  - sgt1927 p.298 (f326) by_country 1918: sum of countries, import = TOTAUX import: cells give 207442158, printed 207442588 (difference 430)
  - sgt1927 p.298 (f326) by_country 1919: sum of countries, export = TOTAUX export: cells give 201428869, printed 202028871 (difference 600002)
  - sgt1927 p.298 (f326) by_country 1920: sum of countries, import = TOTAUX import: cells give 634894868, printed 635562552 (difference 667684)
  - sgt1927 p.298 (f326) by_country 1921: sum of countries, import = TOTAUX import: cells give 721699855, printed 721700155 (difference 300)
  - sgt1927 p.299 (f327) by_country 1922: sum of countries, import = TOTAUX import: cells give 855689500, printed 856377102 (difference 687602)
  - sgt1927 p.299 (f327) by_country 1922: sum of countries, export = TOTAUX export: cells give 445298584, printed 444679644 (difference -618940)
  - sgt1927 p.299 (f327) by_country 1923: sum of countries, import = TOTAUX import: cells give 820459210, printed 817459220 (difference -2999990)
  - sgt1927 p.299 (f327) by_country 1923: sum of countries, export = TOTAUX export: cells give 554014882, printed 554014384 (difference -498)
  - sgt1927 p.299 (f327) by_country 1924: sum of countries, import = TOTAUX import: cells give 927944788, printed 927943882 (difference -906)
  - sgt1927 p.299 (f327) by_country 1924: sum of countries, export = TOTAUX export: cells give 582329809, printed 582353545 (difference 23736)
  - sgt1927 p.299 (f327) by_country 1927: sum of countries, export = TOTAUX export: cells give 1024232122, printed 1026673482 (difference 2441360)
  - sgt1927 p.299 (f327) by_country average 1918-1922 sweden.export: printed average x 5 = sum of years: cells give 763987, printed 764165 (difference 178)
  - sgt1927 p.299 (f327) by_country average 1918-1927 tripoli.import: printed average x 10 = sum of years: cells give 67632884, printed 67632830 (difference -54)
  - sgt1927 p.299 (f327) by_country average 1918-1927 egypt.export: printed average x 10 = sum of years: cells give 89763004, printed 89763490 (difference 486)
  - sgt1927 p.299 (f327) by_country average 1918-1927 bulgaria.import: printed average x 10 = sum of years: cells give 3994147, printed 3016310 (difference -977837)
  - sgt1927 p.299 (f327) by_country average 1918-1927 sweden.export: printed average x 10 = sum of years: cells give 4219563, printed 4220140 (difference 577)
  - sgt1927 p.299 (f327) by_country average 1923-1927 egypt.export: printed average x 5 = sum of years: cells give 68609417, printed 68609900 (difference 483)
  - sgt1927 p.299 (f327) by_country average 1923-1927 bulgaria.import: printed average x 5 = sum of years: cells give 3563999, printed 2586165 (difference -977834)
  - sgt1927 p.299 (f327) by_country average 1923-1927 sweden.import: printed average x 5 = sum of years: cells give 30184257, printed 50284255 (difference 20099998)
  - sgt1927 p.299 (f327) by_country average 1923-1927 norway.export: printed average x 5 = sum of years: cells give 2407004, printed 2406005 (difference -999)
  - sgt1928 p.302 (f854) by_country 1919: sum of countries, export = TOTAUX export: cells give 201428869, printed 202028871 (difference 600002)
  - sgt1928 p.302 (f854) by_country 1920: sum of countries, import = TOTAUX import: cells give 634894868, printed 635562552 (difference 667684)
  - sgt1928 p.302 (f854) by_country 1921: sum of countries, import = TOTAUX import: cells give 721699855, printed 721700155 (difference 300)
  - sgt1928 p.302 (f854) by_country 1922: sum of countries, import = TOTAUX import: cells give 855689500, printed 856377102 (difference 687602)
  - sgt1928 p.302 (f854) by_country 1922: sum of countries, export = TOTAUX export: cells give 445298584, printed 444679644 (difference -618940)
  - sgt1928 p.303 (f855) by_country 1923: sum of countries, import = TOTAUX import: cells give 820459210, printed 817459220 (difference -2999990)
  - sgt1928 p.303 (f855) by_country 1923: sum of countries, export = TOTAUX export: cells give 554014882, printed 554014384 (difference -498)
  - sgt1928 p.303 (f855) by_country 1924: sum of countries, import = TOTAUX import: cells give 927944788, printed 927943882 (difference -906)
  - sgt1928 p.303 (f855) by_country 1924: sum of countries, export = TOTAUX export: cells give 582329809, printed 582353545 (difference 23736)
  - sgt1928 p.303 (f855) by_country 1927: sum of countries, export = TOTAUX export: cells give 1024232122, printed 1026673482 (difference 2441360)
  - sgt1928 p.303 (f855) by_country 1928: sum of countries, import = TOTAUX import: cells give 1680175090, printed 1680175000 (difference -90)
  - sgt1928 p.303 (f855) by_country average 1919-1923 sweden.export: printed average x 5 = sum of years: cells give 805941, printed 1517950 (difference 712009)
  - sgt1928 p.303 (f855) by_country average 1919-1923 germany.import: printed average x 5 = sum of years: cells give 20318350, printed 20318340 (difference -10)
  - sgt1928 p.303 (f855) by_country average 1919-1923 romania.import: printed average x 5 = sum of years: cells give 31989908, printed 21532385 (difference -10457523)
  - sgt1928 p.303 (f855) by_country average 1919-1928 france.export: printed average x 10 = sum of years: cells give 3370292498, printed 3370296500 (difference 4002)
  - sgt1928 p.303 (f855) by_country average 1919-1928 india.export: printed average x 10 = sum of years: cells give 2802025, printed 1302020 (difference -1500005)
  - sgt1928 p.303 (f855) by_country average 1919-1928 sweden.export: printed average x 10 = sum of years: cells give 5134563, printed 5846570 (difference 712007)
  - sgt1928 p.303 (f855) by_country average 1919-1928 belgium.import: printed average x 10 = sum of years: cells give 214206187, printed 214206100 (difference -87)
  - sgt1928 p.303 (f855) by_country average 1919-1928 romania.import: printed average x 10 = sum of years: cells give 131621424, printed 121163900 (difference -10457524)
  - sgt1928 p.303 (f855) by_country average 1919-1928 Total.import: printed average x 10 = sum of years: cells give 10143210668, printed 10142910670 (difference -299998)
  - sgt1928 p.303 (f855) by_country average 1924-1928 usa.import: printed average x 5 = sum of years: cells give 270140429, printed 2700140430 (difference 2430000001)
  - sgt1928 p.303 (f855) by_country average 1924-1928 india.export: printed average x 5 = sum of years: cells give 2447145, printed 947145 (difference -1500000)
  - sgt1928 p.303 (f855) by_country average 1924-1928 belgium.import: printed average x 5 = sum of years: cells give 139470588, printed 139470495 (difference -93)
  - sgt1928 p.303 (f855) by_country average 1924-1928 Total.import: printed average x 5 = sum of years: cells give 6826350617, printed 6826050615 (difference -300002)
  - sgt1931 p.314 (f264) by_country 1922: sum of countries, import = TOTAUX import: cells give 855689500, printed 856377102 (difference 687602)
  - sgt1931 p.314 (f264) by_country 1922: sum of countries, export = TOTAUX export: cells give 445298584, printed 444679644 (difference -618940)
  - sgt1931 p.314 (f264) by_country 1923: sum of countries, import = TOTAUX import: cells give 820459210, printed 817459220 (difference -2999990)
  - sgt1931 p.314 (f264) by_country 1923: sum of countries, export = TOTAUX export: cells give 554014882, printed 554014384 (difference -498)
  - sgt1931 p.314 (f264) by_country 1924: sum of countries, import = TOTAUX import: cells give 927944788, printed 927943882 (difference -906)
  - sgt1931 p.314 (f264) by_country 1924: sum of countries, export = TOTAUX export: cells give 582329809, printed 582353545 (difference 23736)
  - sgt1931 p.315 (f264) by_country 1927: sum of countries, export = TOTAUX export: cells give 1024232122, printed 1026673482 (difference 2441360)
  - sgt1931 p.315 (f264) by_country 1928: sum of countries, import = TOTAUX import: cells give 1680075000, printed 1680175000 (difference 100000)
  - sgt1931 p.315 (f264) by_country 1928: sum of countries, export = TOTAUX export: cells give 1207499500, printed 1233352000 (difference 25852500)
  - sgt1931 p.315 (f264) by_country 1929: sum of countries, import = TOTAUX import: cells give 1917915100, printed 1984455000 (difference 66539900)
  - sgt1931 p.315 (f264) by_country 1930: sum of countries, import = TOTAUX import: cells give 2080335000, printed 2107455000 (difference 27120000)
  - sgt1931 p.315 (f264) by_country 1930: sum of countries, export = TOTAUX export: cells give 1132361000, printed 1127233000 (difference -5128000)
  - sgt1931 p.315 (f264) by_country 1931: sum of countries, import = TOTAUX import: cells give 1872453000, printed 1872524000 (difference 71000)
  - sgt1931 p.315 (f264) by_country average 1922-1926 spain.export: printed average x 5 = sum of years: cells give 37830042, printed 38230040 (difference 399998)
  - sgt1931 p.315 (f264) by_country average 1922-1926 usa.import: printed average x 5 = sum of years: cells give 221029478, printed 220029475 (difference -1000003)
  - sgt1931 p.315 (f264) by_country average 1922-1926 greece.export: printed average x 5 = sum of years: cells give 35525542, printed 37525540 (difference 1999998)
  - sgt1931 p.315 (f264) by_country average 1922-1926 brazil.import: printed average x 5 = sum of years: cells give 45617633, printed 40617630 (difference -5000003)
  - sgt1931 p.315 (f264) by_country average 1922-1926 belgium.import: printed average x 5 = sum of years: cells give 120356541, printed 114356540 (difference -6000001)
  - sgt1931 p.315 (f264) by_country average 1922-1926 Total.export: printed average x 5 = sum of years: cells give 3696998099, printed 3696998300 (difference 201)
  - sgt1931 p.315 (f264) by_country average 1922-1931 france.import: printed average x 10 = sum of years: cells give 8943686243, printed 8943786240 (difference 99997)
  - sgt1931 p.315 (f264) by_country average 1922-1931 spain.export: printed average x 10 = sum of years: cells give 109098027, printed 109498020 (difference 399993)
  - sgt1931 p.315 (f264) by_country average 1922-1931 malta.export: printed average x 10 = sum of years: cells give 261135608, printed 261135620 (difference 12)
  - sgt1931 p.315 (f264) by_country average 1922-1931 switzerland.export: printed average x 10 = sum of years: cells give 4336565, printed 5336560 (difference 999995)
  - sgt1931 p.315 (f264) by_country average 1922-1931 china.import: printed average x 10 = sum of years: cells give 211563322, printed 179022320 (difference -32541002)
  - sgt1931 p.315 (f264) by_country average 1922-1931 netherlands.import: printed average x 10 = sum of years: cells give 69006296, printed 69006320 (difference 24)
  - sgt1931 p.315 (f264) by_country average 1922-1931 netherlands.export: printed average x 10 = sum of years: cells give 269052592, printed 268752590 (difference -300002)
  - sgt1931 p.315 (f264) by_country average 1922-1931 sweden.export: printed average x 10 = sum of years: cells give 6686321, printed 6676320 (difference -10001)
  - sgt1931 p.315 (f264) by_country average 1922-1931 germany.import: printed average x 10 = sum of years: cells give 130592139, printed 134592140 (difference 4000001)
  - sgt1931 p.315 (f264) by_country average 1922-1931 turkey.import: printed average x 10 = sum of years: cells give 43949995, printed 44000990 (difference 50995)
  - sgt1931 p.315 (f264) by_country average 1922-1931 denmark.import: printed average x 10 = sum of years: cells give 24934917, printed 24944910 (difference 9993)
  - sgt1931 p.315 (f264) by_country average 1922-1931 belgium.import: printed average x 10 = sum of years: cells give 297423246, printed 291423240 (difference -6000006)
  - sgt1931 p.315 (f264) by_country average 1922-1931 japan.export: printed average x 10 = sum of years: cells give 2635068, printed 2634060 (difference -1008)
  - sgt1931 p.315 (f264) by_country average 1922-1931 romania.import: printed average x 10 = sum of years: cells give 224392091, printed 224363090 (difference -29001)
  - sgt1931 p.315 (f264) by_country average 1922-1931 other.import: printed average x 10 = sum of years: cells give 553542721, printed 620161620 (difference 66618899)
  - sgt1931 p.315 (f264) by_country average 1922-1931 other.export: printed average x 10 = sum of years: cells give 109641622, printed 135494120 (difference 25852498)
  - sgt1931 p.315 (f264) by_country average 1922-1931 Total.import: printed average x 10 = sum of years: cells give 14464620939, printed 14464630940 (difference 10001)
  - sgt1931 p.315 (f264) by_country average 1922-1931 Total.export: printed average x 10 = sum of years: cells give 9328571581, printed 9328571780 (difference 199)
  - sgt1931 p.315 (f264) by_country average 1927-1931 china.import: printed average x 5 = sum of years: cells give 149673271, printed 117132270 (difference -32541001)
  - sgt1931 p.315 (f264) by_country average 1927-1931 norway.export: printed average x 5 = sum of years: cells give 5694611, printed 5694110 (difference -501)
  - sgt1931 p.315 (f264) by_country average 1927-1931 turkey.import: printed average x 5 = sum of years: cells give 32066248, printed 32117245 (difference 50997)
  - sgt1931 p.315 (f264) by_country average 1927-1931 romania.import: printed average x 5 = sum of years: cells give 189619791, printed 189740790 (difference 120999)
  - sgt1931 p.315 (f264) by_country average 1927-1931 other.import: printed average x 5 = sum of years: cells give 349185112, printed 415804010 (difference 66618898)
  - sgt1931 p.315 (f264) by_country average 1927-1931 other.export: printed average x 5 = sum of years: cells give 61156973, printed 87009370 (difference 25852397)
  - sgt1931 p.315 (f264) by_country average 1927-1931 Total.import: printed average x 5 = sum of years: cells give 9416238439, printed 9416248440 (difference 10001)
  - sgt1931 p.315 (f264) by_country average 1927-1931 Total.export: printed average x 5 = sum of years: cells give 5631573482, printed 5630573480 (difference -1000002)
  - sgt1935 p.174 (f194) by_country 1934: sum of countries, import = TOTAUX import: cells give 1250067000, printed 1250272000 (difference 205000)
  - sgt1935 p.174 (f194) by_country 1934: sum of countries, export = TOTAUX export: cells give 674949000, printed 674297000 (difference -652000)
  - sgt1935 p.174 (f194) by_country 1935: sum of countries, import = TOTAUX import: cells give 1169249000, printed 389822000 (difference -779427000)
  - sgt1935 p.174 (f194) by_country 1935: sum of countries, export = TOTAUX export: cells give 769332000, printed 294221000 (difference -475111000)
  - sgt1936 p.140 (f151) by_country 1934: sum of countries, export = TOTAUX export: cells give 695591000, printed 674297000 (difference -21294000)
  - sgt1936 p.140 (f151) by_country 1936: sum of countries, import = TOTAUX import: cells give 1012608000, printed 1013608000 (difference 1000000)
  - sgt1936 p.140 (f151) by_country 1936: sum of countries, export = TOTAUX export: cells give 805378273, printed 840616000 (difference 35237727)
  - sgt1939 p.122 (f128) by_country 1937: sum of countries, import = TOTAUX import: cells give 1306312000, printed 1324312000 (difference 18000000)

- Overlapping printings: 3585 cell comparisons with other editions printing the same cell; 10 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1928 / france / import | sgt1928 | 1068363000 | sgt1931 | 1068263000 |
| 1928 / belgium / import | sgt1928 | 28983090 | sgt1931 | 28983000 |
| 1934 / italy / import | sgt1935 | 54632000 | sgt1936 | 54638000 |
| 1935 / usa / import | sgt1935 | 50531000 | sgt1936 | 50530000 |
| 1935 / india / import | sgt1935 | 5319000 | sgt1936 | 11880000 |
| 1934 / other / import | sgt1935 | 45121000 | sgt1936 | 43631000 |
| 1935 / other / import | sgt1935 | 5306000 | sgt1936 | 59419000 |
| 1934 / other / export | sgt1935 | 3018000 | sgt1936 | 23660000 |
| 1935 / other / export | sgt1935 | 4153000 | sgt1936 | 7074000 |
| 1928 / other / export | sgt1931 | 2872500 | sgt1928 | 28725000 |

- Flagged cells: total_mismatch: 3.

  - sgt1931 p.312 1924 Tripoli (Libya) / tripoli / export / value / francs = 10101094 (total_mismatch)
  - sgt1931 p.312 1924 Egypt / egypt / import / value / francs = 1364829 (total_mismatch)
  - sgt1931 p.315 1929 Other countries / other / import / value / francs = 7402100 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (38 printings): sgt1922 f290, sgt1922 f291, sgt1922 f292, sgt1922 f293, sgt1923 f780, sgt1923 f781, sgt1923 f782, sgt1923 f783, sgt1924 f1284, sgt1924 f1285, sgt1924 f1286, sgt1924 f1287, sgt1925 f352, sgt1925 f353, sgt1925 f354, sgt1925 f355, sgt1926 f862, sgt1926 f863, sgt1926 f864, sgt1926 f865, sgt1927 f324, sgt1927 f325, sgt1927 f326, sgt1927 f327, sgt1928 f852, sgt1928 f853, sgt1928 f854, sgt1928 f855, sgt1931 f263, sgt1931 f263, sgt1931 f264, sgt1931 f264, sgt1935 f193, sgt1935 f194, sgt1936 f150, sgt1936 f151, sgt1939 f127, sgt1939 f128.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
