# Renseignements généraux : résumé des importations et des exportations par catégorie de produits (valeur en francs)

*General information: imports and exports by category of products (value in francs).*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1917 (`bc6p06xm9zn`): p. 190, f106, p. 192, f107; sgt1918 (`bc6p06xkhhr`): p. 204, f113, p. 206, f114; sgt1919 (`bc6p06x1hp2`): p. 230, f126, p. 232, f127; sgt1920 (`bc6p06xn9c2`): p. 244, f134, p. 246, f135; sgt1921 (`bc6p06x1hnq`): p. 260, f141, p. 262, f142; sgt1922 (`bpt6k9105649x`): p. 260, f284, p. 262, f286; sgt1923 (`bpt6k9105649x`): p. 272, f774, p. 274, f776; sgt1924 (`bpt6k9105649x`): p. 288, f1278, p. 290, f1280; sgt1925 (`bpt6k9105650k`): p. 322, f346, p. 324, f348; sgt1926 (`bpt6k9105650k`): p. 292, f856, p. 294, f858; sgt1927 (`bpt6k91056510`): p. 290, f318, p. 292, f320; sgt1928 (`bpt6k91056510`): p. 294, f846, p. 296, f848; sgt1929 (`bpt6k9105652d`): p. 296, f324, p. 298, f326; sgt1930 (`bpt6k9105652d`): p. 302, f860, p. 304, f862; sgt1931 (`bc6p06z32h3`): p. 306, f260, p. 308, f261; sgt1932 (`bc6p06xpg03`): p. 300, f164, p. 302, f165; sgt1933 (`bc6p06xpt1j`): p. 172, f99, p. 174, f100; sgt1934 (`bc6p06xk6pp`): p. 168, f97, p. 170, f98; sgt1935 (`bpt6k9105653t`): p. 168, f188, p. 169, f189, p. 170, f190, p. 171, f191.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 1792. Years: 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935.

Unit: francs (current values). value_type: francs.

Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten years; each year is stored once, from the latest edition printing it legibly (1913 from sgt1922, 1914 from sgt1923, 1915 from sgt1924, 1916 from sgt1925, 1917 from sgt1926, 1918-1927 from sgt1927); every other printing of the same cell is compared and the differences listed below.

## Columns

- `census`: edition the value is taken from: the latest edition printing that year legibly (rule 4; see notes on the gutter)
- `table_id`: `general_c` (Renseignements généraux, c) Résumé ... par catégorie de produits)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: calendar year of the trade
- `product_class`: `animal`, `vegetal`, `mineral`, `manufactures` (the four classes of the customs nomenclature)
- `product_class_fr`: as printed
- `product_category`: code of the category of the customs nomenclature (32 categories)
- `product_category_fr`: category as printed
- `flow`: `import` or `export`
- `flow_fr`: as printed
- `measure`: `value`
- `measure_fr`: valeur
- `unit`: `francs`
- `value`: value in francs as printed
- `flag`: empty, or `total_mismatch` (see notes)

The table prints, for each of the 32 categories of the customs nomenclature (5 animal, 10 vegetal, 2 mineral, 15 manufactured), the import and export values of the last ten years, followed on the odd view by three five-year averages (*Moyenne des années*). The averages and the TOTAUX lines are not stored; they were used as checks. The sum of the categories of each class is checked against the class line of table b) (`commerce_trade_by_class`) of the same edition. The same footnote on valuation (war price rises taken into account from 1920 only) applies.

Gutter. Each spread prints the first four years on the even view and the rest on the odd view; the fourth year sits against the binding. sgt1923: the 1917 column (f774, f776) loses part of its last digit but every value is readable; the 1918 column (f775, f777) loses the leading digit(s) on 25 category lines and both TOTAUX, transcribed `?` (a value is transcribed only where its first digit is wholly visible). sgt1924: the 1918 column (f1278, f1280) loses its last three digits on every line (all `?` except `arms` export, printed », i.e. nil), and the 1919 column of f1279 loses the leading digit on 11 lines (`?`). sgt1925: the 1919 column (f346, f348) loses its last digit on most lines (`?` unless the whole number is visible). sgt1926 (1920 column at the gutter edge) and sgt1927 (1921 column, digits compressed) are legible throughout. A year is stored from the latest edition printing it legibly: 1913-1917 from sgt1922-1926 in turn (each legible in the edition concerned), 1918-1927 from sgt1927. Illegible printings are not compared (144 printed cells).

sgt1924 f1280: the two lines of *Produits chimiques* are labelled Exportation / Importation (inverted relative to every other category and to the other editions); the figures are in the usual order (import first, identical to sgt1922-1923 for the years in common, and the class checks pass), so they are stored as import / export. sgt1925-1927 label them in the usual order.

Misprints identified (printed values kept, flagged `total_mismatch` in every printing that carries them): (i) `beverages` import 1918, printed 2.604.952 in sgt1922, sgt1923 and sgt1925-1927: the vegetal class line (52.569.271) and TOTAUX (207.442.588) are 1.000.000 lower than the categories, and the printed 1918-1922 average (3.419.698) implies 1.604.952. (ii) `vegetal_misc` export 1919, printed 2.780.995 in sgt1922-1924, sgt1926 and sgt1927 (sgt1925: gutter, `?`): the class line and TOTAUX are 9.000 higher and the 1918-1922 average (3.746.430) implies 2.789.995. (iii) `pottery_glass` export 1916, printed 140.527 in sgt1922-1925: the manufactures line and TOTAUX are 36.000 lower, and the 1913-1917 average (148.564) implies 104.527. (iv) `yarns` export 1918, printed 36.258 (sgt1922, sgt1923, sgt1925-1927): the manufactures line and TOTAUX are 6.000 lower and the 1918-1922 average (368.325) implies 30.258. sgt1925-1927 reprint the four cells and fail the same checks by the same amounts (f346-349, f856-859 and f318-321 re-read); (i), (ii) and (iv) are stored from sgt1927, (iii) from sgt1925, all with the flag. No later printing corrects any of them.

The sgt1923 and sgt1924 lines of this table were re-typed in full from the page images (f774-777, f1278-1281), independently of the sgt1922 transcription; every legible cell agrees with the earlier transcription, the only changes being legibility judgments in the gutter columns (sgt1923 1918: eight cells whose leading digit is only partly visible now `?`; sgt1924 1918 `arms` export now read as nil).

Explanation of the other failed checks (each cell re-read on a native-resolution crop): 1913 export (sgt1922): the categories sum to 300 francs less than TOTAUX and the manufactures line (178.663.605 and 12.717.715, both agreeing with tables a) and b)); the averages do not single out a cell, nothing flagged. 1915 manufactures import (all editions): the categories give 45.087.412 against the b) line 45.087.612; TOTAUX (107.246.504) agrees with the categories, so the 200-franc error is in table b) (see `commerce_trade_by_class`, where this cell is already flagged). 1923 animal import (sgt1923-1927): categories 2.000 below the b) class line and TOTAUX; the sgt1923 1919-1923 average of `live_animals` import (11.877.863) implies 16.934.116 for the printed 16.932.116, but the sgt1924 1920-1924 average (12.637.641) agrees with the printed cell, so nothing is flagged; sgt1925-1927 reprint the same cells. 1924 (sgt1924-1927, identical in the four printings): the categories sum to 927.943.822 (import) and 582.343.545 (export) against TOTAUX 927.943.882 and 582.353.545 (differences 60 and 10.000); the averages locate no cell. The b) class lines for 1924 disagree much more (manufactures import 606.302.506 against 604.302.406 here, export 44.739.278 against 44.630.178, animal export 54.347.560 against 54.347.670): TOTAUX of this table agree with table a), so the 1924 errors are mostly in table b). sgt1925, sgt1926 and sgt1927 reprint the 1924 category cells, TOTAUX and b) class lines unchanged, so the reprints do not settle these errors; nothing is flagged. 1925 vegetal export (sgt1925-1927, the same cells in the three printings): the categories sum to 2.000 less than the vegetal class line (412.120.313) and TOTAUX (846.225.831, which agrees with table a)); the sgt1927 1923-1927 averages agree with the printed category cells, so no cell is located. 1926 animal export (sgt1926, sgt1927): the categories exceed the animal class line (103.237.343) and TOTAUX by 50; the sgt1927 averages agree with the cells, not located. Every cell of these columns was re-read on native-resolution crops (f347, f349, f857, f859, f319, f321) and stands as printed. The sgt1925-1927 printings of 1916-1924 agree cell for cell with the earlier editions (no overlap difference).

Printed averages also disagree, without any failing total, for `fibres` import 1913-1917 (sgt1922: 222.643 printed, cells give 262.644) and `colonial_goods` export 1918-1922 (1.019.121 printed, cells give 1.018.521): averages are not stored and were not used to change any cell.

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 1955; passed: 1683; failed: 272.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1914 p.198 (f171) by_category 1914: categories of class animal, import = b) class line: cells give 7199562, printed 7432618 (difference 233056)
  - sgt1914 p.198 (f171) by_category 1914: categories of class manufactures, import = b) class line: cells give 53452475, printed 53720890 (difference 268415)
  - sgt1914 p.198 (f171) by_category 1914: sum of categories, export = TOTAUX export: cells give 106623111, printed 106623141 (difference 30)
  - sgt1914 p.198 (f171) by_category 1914: categories of class vegetal, export = b) class line: cells give 32500263, printed 22500263 (difference -10000000)
  - sgt1915 p.204 (f113) by_category 1915: categories of class vegetal, import = b) class line: cells give 37546533, printed 37586533 (difference 40000)
  - sgt1915 p.204 (f113) by_category 1915: categories of class manufactures, import = b) class line: cells give 45087412, printed 45047412 (difference -40000)
  - sgt1917 p.192 (f107) by_category 1910: categories of class animal, import = b) class line: cells give 6126348, printed 6156348 (difference 30000)
  - sgt1917 p.192 (f107) by_category 1911: sum of categories, export = TOTAUX export: cells give 143660813, printed 143660814 (difference 1)
  - sgt1917 p.192 (f107) by_category 1911: categories of class animal, export = b) class line: cells give 13939689, printed 13939690 (difference 1)
  - sgt1917 p.193 (f107) by_category 1913: sum of categories, import = TOTAUX import: cells give 181254678, printed 144254678 (difference -37000000)
  - sgt1917 p.193 (f107) by_category 1913: categories of class animal, import = b) class line: cells give 49149781, printed 12149781 (difference -37000000)
  - sgt1917 p.193 (f107) by_category 1915: categories of class manufactures, import = b) class line: cells give 45087412, printed 45087612 (difference 200)
  - sgt1918 p.206 (f114) by_category 1910: categories of class animal, import = b) class line: cells give 6126348, printed 6156348 (difference 30000)
  - sgt1918 p.206 (f114) by_category 1911: sum of categories, export = TOTAUX export: cells give 143660813, printed 143660814 (difference 1)
  - sgt1918 p.206 (f114) by_category 1911: categories of class animal, export = b) class line: cells give 13939689, printed 13939690 (difference 1)
  - sgt1918 p.207 (f114) by_category 1915: categories of class manufactures, import = b) class line: cells give 45087412, printed 45087612 (difference 200)
  - sgt1919 p.232 (f127) by_category 1910: categories of class animal, import = b) class line: cells give 6126348, printed 6156348 (difference 30000)
  - sgt1919 p.232 (f127) by_category 1911: sum of categories, export = TOTAUX export: cells give 143660813, printed 143660814 (difference 1)
  - sgt1919 p.232 (f127) by_category 1911: categories of class animal, export = b) class line: cells give 13939689, printed 13939690 (difference 1)
  - sgt1919 p.232 (f127) by_category 1913: sum of categories, export = TOTAUX export: cells give 178663305, printed 178663605 (difference 300)
  - sgt1919 p.232 (f127) by_category 1913: categories of class manufactures, export = b) class line: cells give 12717415, printed 12717715 (difference 300)
  - sgt1919 p.233 (f127) by_category 1915: categories of class manufactures, import = b) class line: cells give 45087412, printed 45087612 (difference 200)
  - sgt1919 p.233 (f127) by_category 1919: sum of categories, export = TOTAUX export: cells give 202019871, printed 202028871 (difference 9000)
  - sgt1919 p.233 (f127) by_category 1919: categories of class vegetal, export = b) class line: cells give 122514705, printed 122523705 (difference 9000)
  - sgt1920 p.246 (f135) by_category 1911: sum of categories, export = TOTAUX export: cells give 143660813, printed 143660814 (difference 1)
  - sgt1920 p.246 (f135) by_category 1911: categories of class animal, export = b) class line: cells give 13939689, printed 13939690 (difference 1)
  - sgt1920 p.246 (f135) by_category 1913: sum of categories, export = TOTAUX export: cells give 178663305, printed 178663605 (difference 300)
  - sgt1920 p.246 (f135) by_category 1913: categories of class manufactures, export = b) class line: cells give 12717415, printed 12717715 (difference 300)
  - sgt1920 p.247 (f135) by_category 1915: categories of class manufactures, import = b) class line: cells give 45087412, printed 45087612 (difference 200)
  - sgt1920 p.247 (f135) by_category 1919: sum of categories, export = TOTAUX export: cells give 202019871, printed 202028871 (difference 9000)
  - sgt1920 p.247 (f135) by_category 1919: categories of class vegetal, export = b) class line: cells give 122514705, printed 122523705 (difference 9000)
  - sgt1921 p.262 (f142) by_category 1913: sum of categories, export = TOTAUX export: cells give 178663305, printed 178663605 (difference 300)
  - sgt1921 p.262 (f142) by_category 1913: categories of class manufactures, export = b) class line: cells give 12717415, printed 12717715 (difference 300)
  - sgt1921 p.262 (f142) by_category 1915: categories of class manufactures, import = b) class line: cells give 45087412, printed 45087612 (difference 200)
  - sgt1921 p.263 (f142) by_category 1919: sum of categories, export = TOTAUX export: cells give 202019871, printed 202028871 (difference 9000)
  - sgt1921 p.263 (f142) by_category 1919: categories of class vegetal, export = b) class line: cells give 122514705, printed 122523705 (difference 9000)
  - sgt1922 p.262 (f286) by_category 1913: sum of categories, export = TOTAUX export: cells give 178663305, printed 178663605 (difference 300)
  - sgt1922 p.262 (f286) by_category 1913: categories of class manufactures, export = b) class line: cells give 12717415, printed 12717715 (difference 300)
  - sgt1922 p.262 (f286) by_category 1915: categories of class manufactures, import = b) class line: cells give 45087412, printed 45087612 (difference 200)
  - sgt1922 p.262 (f286) by_category 1916: sum of categories, export = TOTAUX export: cells give 118830946, printed 118794946 (difference -36000)
  - sgt1922 p.262 (f286) by_category 1916: categories of class manufactures, export = b) class line: cells give 11672288, printed 11636288 (difference -36000)
  - sgt1922 p.263 (f287) by_category 1918: sum of categories, import = TOTAUX import: cells give 208442588, printed 207442588 (difference -1000000)
  - sgt1922 p.263 (f287) by_category 1918: categories of class vegetal, import = b) class line: cells give 53569271, printed 52569271 (difference -1000000)
  - sgt1922 p.263 (f287) by_category 1918: sum of categories, export = TOTAUX export: cells give 129554206, printed 129548206 (difference -6000)
  - sgt1922 p.263 (f287) by_category 1918: categories of class manufactures, export = b) class line: cells give 17350214, printed 17344214 (difference -6000)
  - sgt1922 p.263 (f287) by_category 1919: sum of categories, export = TOTAUX export: cells give 202019871, printed 202028871 (difference 9000)
  - sgt1922 p.263 (f287) by_category 1919: categories of class vegetal, export = b) class line: cells give 122514705, printed 122523705 (difference 9000)
  - sgt1923 p.274 (f776) by_category 1915: categories of class manufactures, import = b) class line: cells give 45087412, printed 45087612 (difference 200)
  - sgt1923 p.274 (f776) by_category 1916: sum of categories, export = TOTAUX export: cells give 118830946, printed 118794946 (difference -36000)
  - sgt1923 p.274 (f776) by_category 1916: categories of class manufactures, export = b) class line: cells give 11672288, printed 11636288 (difference -36000)
  - sgt1923 p.275 (f777) by_category 1919: sum of categories, export = TOTAUX export: cells give 202019871, printed 202028871 (difference 9000)
  - sgt1923 p.275 (f777) by_category 1919: categories of class vegetal, export = b) class line: cells give 122514705, printed 122523705 (difference 9000)
  - sgt1923 p.275 (f777) by_category 1923: sum of categories, import = TOTAUX import: cells give 817457220, printed 817459220 (difference 2000)
  - sgt1923 p.275 (f777) by_category 1923: categories of class animal, import = b) class line: cells give 46245152, printed 46247152 (difference 2000)
  - sgt1924 p.290 (f1280) by_category 1915: categories of class manufactures, import = b) class line: cells give 45087412, printed 45087612 (difference 200)
  - sgt1924 p.290 (f1280) by_category 1916: sum of categories, export = TOTAUX export: cells give 118830946, printed 118794946 (difference -36000)
  - sgt1924 p.290 (f1280) by_category 1916: categories of class manufactures, export = b) class line: cells give 11672288, printed 11636288 (difference -36000)
  - sgt1924 p.291 (f1281) by_category 1923: sum of categories, import = TOTAUX import: cells give 817457220, printed 817459220 (difference 2000)
  - sgt1924 p.291 (f1281) by_category 1923: categories of class animal, import = b) class line: cells give 46245152, printed 46247152 (difference 2000)
  - sgt1924 p.291 (f1281) by_category 1924: sum of categories, import = TOTAUX import: cells give 927943822, printed 927943882 (difference 60)
  - sgt1924 p.291 (f1281) by_category 1924: categories of class manufactures, import = b) class line: cells give 604302406, printed 606302506 (difference 2000100)
  - sgt1924 p.291 (f1281) by_category 1924: sum of categories, export = TOTAUX export: cells give 582343545, printed 582353545 (difference 10000)
  - sgt1924 p.291 (f1281) by_category 1924: categories of class animal, export = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1924 p.291 (f1281) by_category 1924: categories of class manufactures, export = b) class line: cells give 44630178, printed 44739278 (difference 109100)
  - sgt1925 p.324 (f348) by_category 1916: sum of categories, export = TOTAUX export: cells give 118830946, printed 118794946 (difference -36000)
  - sgt1925 p.324 (f348) by_category 1916: categories of class manufactures, export = b) class line: cells give 11672288, printed 11636288 (difference -36000)
  - sgt1925 p.324 (f348) by_category 1918: sum of categories, import = TOTAUX import: cells give 208442588, printed 207442588 (difference -1000000)
  - sgt1925 p.324 (f348) by_category 1918: categories of class vegetal, import = b) class line: cells give 53569271, printed 52569271 (difference -1000000)
  - sgt1925 p.324 (f348) by_category 1918: sum of categories, export = TOTAUX export: cells give 129554206, printed 129548206 (difference -6000)
  - sgt1925 p.324 (f348) by_category 1918: categories of class manufactures, export = b) class line: cells give 17350214, printed 17344214 (difference -6000)
  - sgt1925 p.325 (f349) by_category 1923: sum of categories, import = TOTAUX import: cells give 817457220, printed 817459220 (difference 2000)
  - sgt1925 p.325 (f349) by_category 1923: categories of class animal, import = b) class line: cells give 46245152, printed 46247152 (difference 2000)
  - sgt1925 p.325 (f349) by_category 1924: sum of categories, import = TOTAUX import: cells give 927943822, printed 927943882 (difference 60)
  - sgt1925 p.325 (f349) by_category 1924: categories of class manufactures, import = b) class line: cells give 604302406, printed 606302506 (difference 2000100)
  - sgt1925 p.325 (f349) by_category 1924: sum of categories, export = TOTAUX export: cells give 582343545, printed 582353545 (difference 10000)
  - sgt1925 p.325 (f349) by_category 1924: categories of class animal, export = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1925 p.325 (f349) by_category 1924: categories of class manufactures, export = b) class line: cells give 44630178, printed 44739278 (difference 109100)
  - sgt1925 p.325 (f349) by_category 1925: sum of categories, export = TOTAUX export: cells give 846223831, printed 846225831 (difference 2000)
  - sgt1925 p.325 (f349) by_category 1925: categories of class vegetal, export = b) class line: cells give 412118313, printed 412120313 (difference 2000)
  - sgt1926 p.294 (f858) by_category 1918: sum of categories, import = TOTAUX import: cells give 208442588, printed 207442588 (difference -1000000)
  - sgt1926 p.294 (f858) by_category 1918: categories of class vegetal, import = b) class line: cells give 53569271, printed 52569271 (difference -1000000)
  - sgt1926 p.294 (f858) by_category 1918: sum of categories, export = TOTAUX export: cells give 129554206, printed 129548206 (difference -6000)
  - sgt1926 p.294 (f858) by_category 1918: categories of class manufactures, export = b) class line: cells give 17350214, printed 17344214 (difference -6000)
  - sgt1926 p.294 (f858) by_category 1919: sum of categories, export = TOTAUX export: cells give 202019871, printed 202028871 (difference 9000)
  - sgt1926 p.294 (f858) by_category 1919: categories of class vegetal, export = b) class line: cells give 122514705, printed 122523705 (difference 9000)
  - sgt1926 p.295 (f859) by_category 1923: sum of categories, import = TOTAUX import: cells give 817457220, printed 817459220 (difference 2000)
  - sgt1926 p.295 (f859) by_category 1923: categories of class animal, import = b) class line: cells give 46245152, printed 46247152 (difference 2000)
  - sgt1926 p.295 (f859) by_category 1924: sum of categories, import = TOTAUX import: cells give 927943822, printed 927943882 (difference 60)
  - sgt1926 p.295 (f859) by_category 1924: categories of class manufactures, import = b) class line: cells give 604302406, printed 606302506 (difference 2000100)
  - sgt1926 p.295 (f859) by_category 1924: sum of categories, export = TOTAUX export: cells give 582343545, printed 582353545 (difference 10000)
  - sgt1926 p.295 (f859) by_category 1924: categories of class animal, export = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1926 p.295 (f859) by_category 1924: categories of class manufactures, export = b) class line: cells give 44630178, printed 44739278 (difference 109100)
  - sgt1926 p.295 (f859) by_category 1925: sum of categories, export = TOTAUX export: cells give 846223831, printed 846225831 (difference 2000)
  - sgt1926 p.295 (f859) by_category 1925: categories of class vegetal, export = b) class line: cells give 412118313, printed 412120313 (difference 2000)
  - sgt1926 p.295 (f859) by_category 1926: sum of categories, export = TOTAUX export: cells give 1269724945, printed 1269724895 (difference -50)
  - sgt1926 p.295 (f859) by_category 1926: categories of class animal, export = b) class line: cells give 103237393, printed 103237343 (difference -50)
  - sgt1927 p.292 (f320) by_category 1918: sum of categories, import = TOTAUX import: cells give 208442588, printed 207442588 (difference -1000000)
  - sgt1927 p.292 (f320) by_category 1918: categories of class vegetal, import = b) class line: cells give 53569271, printed 52569271 (difference -1000000)
  - sgt1927 p.292 (f320) by_category 1918: sum of categories, export = TOTAUX export: cells give 129554206, printed 129548206 (difference -6000)
  - sgt1927 p.292 (f320) by_category 1918: categories of class manufactures, export = b) class line: cells give 17350214, printed 17344214 (difference -6000)
  - sgt1927 p.292 (f320) by_category 1919: sum of categories, export = TOTAUX export: cells give 202019871, printed 202028871 (difference 9000)
  - sgt1927 p.292 (f320) by_category 1919: categories of class vegetal, export = b) class line: cells give 122514705, printed 122523705 (difference 9000)
  - sgt1927 p.293 (f321) by_category 1923: sum of categories, import = TOTAUX import: cells give 817457220, printed 817459220 (difference 2000)
  - sgt1927 p.293 (f321) by_category 1923: categories of class animal, import = b) class line: cells give 46245152, printed 46247152 (difference 2000)
  - sgt1927 p.293 (f321) by_category 1924: sum of categories, import = TOTAUX import: cells give 927943822, printed 927943882 (difference 60)
  - sgt1927 p.293 (f321) by_category 1924: categories of class manufactures, import = b) class line: cells give 604302406, printed 606302506 (difference 2000100)
  - sgt1927 p.293 (f321) by_category 1924: sum of categories, export = TOTAUX export: cells give 582343545, printed 582353545 (difference 10000)
  - sgt1927 p.293 (f321) by_category 1924: categories of class animal, export = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1927 p.293 (f321) by_category 1924: categories of class manufactures, export = b) class line: cells give 44630178, printed 44739278 (difference 109100)
  - sgt1927 p.293 (f321) by_category 1925: sum of categories, export = TOTAUX export: cells give 846223831, printed 846225831 (difference 2000)
  - sgt1927 p.293 (f321) by_category 1925: categories of class vegetal, export = b) class line: cells give 412118313, printed 412120313 (difference 2000)
  - sgt1927 p.293 (f321) by_category 1926: sum of categories, export = TOTAUX export: cells give 1269724945, printed 1269724895 (difference -50)
  - sgt1927 p.293 (f321) by_category 1926: categories of class animal, export = b) class line: cells give 103237393, printed 103237343 (difference -50)
  - sgt1928 p.296 (f848) by_category 1919: sum of categories, export = TOTAUX export: cells give 202019871, printed 202028871 (difference 9000)
  - sgt1928 p.296 (f848) by_category 1919: categories of class vegetal, export = b) class line: cells give 122514705, printed 122523705 (difference 9000)
  - sgt1928 p.297 (f849) by_category 1923: sum of categories, import = TOTAUX import: cells give 817457220, printed 817459220 (difference 2000)
  - sgt1928 p.297 (f849) by_category 1923: categories of class animal, import = b) class line: cells give 46245152, printed 46247152 (difference 2000)
  - sgt1928 p.297 (f849) by_category 1924: sum of categories, import = TOTAUX import: cells give 927943822, printed 927943882 (difference 60)
  - sgt1928 p.297 (f849) by_category 1924: categories of class manufactures, import = b) class line: cells give 604302406, printed 606302506 (difference 2000100)
  - sgt1928 p.297 (f849) by_category 1924: sum of categories, export = TOTAUX export: cells give 582343545, printed 582353545 (difference 10000)
  - sgt1928 p.297 (f849) by_category 1924: categories of class animal, export = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1928 p.297 (f849) by_category 1924: categories of class manufactures, export = b) class line: cells give 44630178, printed 44739278 (difference 109100)
  - sgt1928 p.297 (f849) by_category 1925: sum of categories, export = TOTAUX export: cells give 846223831, printed 846225831 (difference 2000)
  - sgt1928 p.297 (f849) by_category 1925: categories of class vegetal, export = b) class line: cells give 412118313, printed 412120313 (difference 2000)
  - sgt1928 p.297 (f849) by_category 1926: sum of categories, export = TOTAUX export: cells give 1269724945, printed 1269724895 (difference -50)
  - sgt1928 p.297 (f849) by_category 1926: categories of class animal, export = b) class line: cells give 103237393, printed 103237343 (difference -50)
  - sgt1928 p.297 (f849) by_category 1928: categories of class animal, import = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1928 p.297 (f849) by_category 1928: categories of class vegetal, import = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1929 p.298 (f326) by_category 1923: sum of categories, import = TOTAUX import: cells give 817457220, printed 817459220 (difference 2000)
  - sgt1929 p.298 (f326) by_category 1923: categories of class animal, import = b) class line: cells give 46245152, printed 46247152 (difference 2000)
  - sgt1929 p.299 (f327) by_category 1924: sum of categories, import = TOTAUX import: cells give 927943822, printed 927943882 (difference 60)
  - sgt1929 p.299 (f327) by_category 1924: categories of class manufactures, import = b) class line: cells give 604302406, printed 606302506 (difference 2000100)
  - sgt1929 p.299 (f327) by_category 1924: sum of categories, export = TOTAUX export: cells give 582343545, printed 582353545 (difference 10000)
  - sgt1929 p.299 (f327) by_category 1924: categories of class animal, export = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1929 p.299 (f327) by_category 1924: categories of class manufactures, export = b) class line: cells give 44630178, printed 44739278 (difference 109100)
  - sgt1929 p.299 (f327) by_category 1925: sum of categories, export = TOTAUX export: cells give 846223831, printed 846225831 (difference 2000)
  - sgt1929 p.299 (f327) by_category 1925: categories of class vegetal, export = b) class line: cells give 412118313, printed 412120313 (difference 2000)
  - sgt1929 p.299 (f327) by_category 1926: sum of categories, export = TOTAUX export: cells give 1269724945, printed 1269724895 (difference -50)
  - sgt1929 p.299 (f327) by_category 1926: categories of class animal, export = b) class line: cells give 103237393, printed 103237343 (difference -50)
  - sgt1929 p.299 (f327) by_category 1928: categories of class animal, import = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1929 p.299 (f327) by_category 1928: categories of class vegetal, import = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1929 p.299 (f327) by_category 1929: sum of categories, import = TOTAUX import: cells give 1984655000, printed 1984455000 (difference -200000)
  - sgt1929 p.299 (f327) by_category 1929: categories of class mineral, import = b) class line: cells give 197324000, printed 197124000 (difference -200000)
  - sgt1930 p.304 (f862) by_category 1923: sum of categories, import = TOTAUX import: cells give 817457220, printed 817459220 (difference 2000)
  - sgt1930 p.304 (f862) by_category 1923: categories of class animal, import = b) class line: cells give 46245152, printed 46247152 (difference 2000)
  - sgt1930 p.304 (f862) by_category 1924: sum of categories, import = TOTAUX import: cells give 927943822, printed 927943882 (difference 60)
  - sgt1930 p.304 (f862) by_category 1924: categories of class manufactures, import = b) class line: cells give 604302406, printed 606302506 (difference 2000100)
  - sgt1930 p.304 (f862) by_category 1924: sum of categories, export = TOTAUX export: cells give 582343545, printed 582353545 (difference 10000)
  - sgt1930 p.304 (f862) by_category 1924: categories of class animal, export = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1930 p.304 (f862) by_category 1924: categories of class manufactures, export = b) class line: cells give 44630178, printed 44739278 (difference 109100)
  - sgt1930 p.305 (f863) by_category 1925: sum of categories, export = TOTAUX export: cells give 846223831, printed 846225831 (difference 2000)
  - sgt1930 p.305 (f863) by_category 1925: categories of class vegetal, export = b) class line: cells give 412118313, printed 412120313 (difference 2000)
  - sgt1930 p.305 (f863) by_category 1926: sum of categories, export = TOTAUX export: cells give 1269724945, printed 1269724895 (difference -50)
  - sgt1930 p.305 (f863) by_category 1926: categories of class animal, export = b) class line: cells give 103237393, printed 103237343 (difference -50)
  - sgt1930 p.305 (f863) by_category 1928: categories of class vegetal, import = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1930 p.305 (f863) by_category 1929: sum of categories, import = TOTAUX import: cells give 1984655000, printed 1984455000 (difference -200000)
  - sgt1930 p.305 (f863) by_category 1929: categories of class mineral, import = b) class line: cells give 197324000, printed 197124000 (difference -200000)
  - sgt1930 p.305 (f863) by_category 1930: sum of categories, import = TOTAUX import: cells give 2107475000, printed 2107455000 (difference -20000)
  - sgt1930 p.305 (f863) by_category 1930: categories of class vegetal, import = b) class line: cells give 370171000, printed 370151000 (difference -20000)
  - sgt1930 p.305 (f863) by_category 1930: sum of categories, export = TOTAUX export: cells give 1126486000, printed 1127233000 (difference 747000)
  - sgt1930 p.305 (f863) by_category 1930: categories of class vegetal, export = b) class line: cells give 743769000, printed 744616000 (difference 847000)
  - sgt1930 p.305 (f863) by_category 1930: categories of class mineral, export = b) class line: cells give 228015000, printed 221015000 (difference -7000000)
  - sgt1930 p.305 (f863) by_category 1930: categories of class manufactures, export = b) class line: cells give 88747000, printed 88647000 (difference -100000)
  - sgt1931 p.308 (f261) by_category 1923: sum of categories, import = TOTAUX import: cells give 817457220, printed 817459220 (difference 2000)
  - sgt1931 p.308 (f261) by_category 1923: categories of class animal, import = b) class line: cells give 46245152, printed 46247152 (difference 2000)
  - sgt1931 p.308 (f261) by_category 1924: sum of categories, import = TOTAUX import: cells give 927943822, printed 927943882 (difference 60)
  - sgt1931 p.308 (f261) by_category 1924: categories of class manufactures, import = b) class line: cells give 604302406, printed 606302506 (difference 2000100)
  - sgt1931 p.308 (f261) by_category 1924: sum of categories, export = TOTAUX export: cells give 582343545, printed 582353545 (difference 10000)
  - sgt1931 p.308 (f261) by_category 1924: categories of class animal, export = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1931 p.308 (f261) by_category 1924: categories of class manufactures, export = b) class line: cells give 44630178, printed 44739278 (difference 109100)
  - sgt1931 p.308 (f261) by_category 1925: sum of categories, export = TOTAUX export: cells give 846223831, printed 846225831 (difference 2000)
  - sgt1931 p.308 (f261) by_category 1925: categories of class vegetal, export = b) class line: cells give 412118313, printed 412120313 (difference 2000)
  - sgt1931 p.309 (f261) by_category 1926: sum of categories, export = TOTAUX export: cells give 1269724945, printed 1269724895 (difference -50)
  - sgt1931 p.309 (f261) by_category 1926: categories of class animal, export = b) class line: cells give 103237393, printed 103237343 (difference -50)
  - sgt1931 p.309 (f261) by_category 1928: categories of class vegetal, import = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1931 p.309 (f261) by_category 1929: sum of categories, import = TOTAUX import: cells give 1984655000, printed 1984455000 (difference -200000)
  - sgt1931 p.309 (f261) by_category 1929: categories of class mineral, import = b) class line: cells give 197324000, printed 197124000 (difference -200000)
  - sgt1931 p.309 (f261) by_category 1930: sum of categories, import = TOTAUX import: cells give 2107475000, printed 2107455000 (difference -20000)
  - sgt1931 p.309 (f261) by_category 1930: categories of class vegetal, import = b) class line: cells give 370171000, printed 370151000 (difference -20000)
  - sgt1931 p.309 (f261) by_category 1930: sum of categories, export = TOTAUX export: cells give 1126486000, printed 1127233000 (difference 747000)
  - sgt1931 p.309 (f261) by_category 1930: categories of class vegetal, export = b) class line: cells give 743769000, printed 744616000 (difference 847000)
  - sgt1931 p.309 (f261) by_category 1930: categories of class mineral, export = b) class line: cells give 228015000, printed 221015000 (difference -7000000)
  - sgt1931 p.309 (f261) by_category 1930: categories of class manufactures, export = b) class line: cells give 88747000, printed 88647000 (difference -100000)
  - sgt1932 p.302 (f165) by_category 1923: sum of categories, import = TOTAUX import: cells give 817457220, printed 817459220 (difference 2000)
  - sgt1932 p.302 (f165) by_category 1923: categories of class animal, import = b) class line: cells give 46245152, printed 46247152 (difference 2000)
  - sgt1932 p.302 (f165) by_category 1924: sum of categories, import = TOTAUX import: cells give 927943822, printed 927943882 (difference 60)
  - sgt1932 p.302 (f165) by_category 1924: categories of class manufactures, import = b) class line: cells give 604302406, printed 606302506 (difference 2000100)
  - sgt1932 p.302 (f165) by_category 1924: sum of categories, export = TOTAUX export: cells give 582343545, printed 582353545 (difference 10000)
  - sgt1932 p.302 (f165) by_category 1924: categories of class animal, export = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1932 p.302 (f165) by_category 1924: categories of class manufactures, export = b) class line: cells give 44630178, printed 44739278 (difference 109100)
  - sgt1932 p.302 (f165) by_category 1925: sum of categories, export = TOTAUX export: cells give 846223831, printed 846225831 (difference 2000)
  - sgt1932 p.302 (f165) by_category 1925: categories of class vegetal, export = b) class line: cells give 412118313, printed 412120313 (difference 2000)
  - sgt1932 p.302 (f165) by_category 1926: sum of categories, export = TOTAUX export: cells give 1269724945, printed 1269724895 (difference -50)
  - sgt1932 p.302 (f165) by_category 1926: categories of class animal, export = b) class line: cells give 103237393, printed 103237343 (difference -50)
  - sgt1932 p.303 (f165) by_category 1928: categories of class animal, import = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1932 p.303 (f165) by_category 1928: categories of class vegetal, import = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1932 p.303 (f165) by_category 1929: sum of categories, import = TOTAUX import: cells give 1984655000, printed 1984455000 (difference -200000)
  - sgt1932 p.303 (f165) by_category 1929: categories of class mineral, import = b) class line: cells give 197324000, printed 197124000 (difference -200000)
  - sgt1932 p.303 (f165) by_category 1930: sum of categories, import = TOTAUX import: cells give 2107475000, printed 2107455000 (difference -20000)
  - sgt1932 p.303 (f165) by_category 1930: categories of class vegetal, import = b) class line: cells give 370171000, printed 370151000 (difference -20000)
  - sgt1932 p.303 (f165) by_category 1930: sum of categories, export = TOTAUX export: cells give 1126486000, printed 1127233000 (difference 747000)
  - sgt1932 p.303 (f165) by_category 1930: categories of class vegetal, export = b) class line: cells give 743769000, printed 744616000 (difference 847000)
  - sgt1932 p.303 (f165) by_category 1930: categories of class mineral, export = b) class line: cells give 228015000, printed 221015000 (difference -7000000)
  - sgt1932 p.303 (f165) by_category 1930: categories of class manufactures, export = b) class line: cells give 88747000, printed 88647000 (difference -100000)
  - sgt1932 p.303 (f165) by_category 1931: categories of class manufactures, export = b) class line: cells give 68279000, printed 68277000 (difference -2000)
  - sgt1932 p.303 (f165) by_category 1932: categories of class mineral, export = b) class line: cells give 107127000, printed 107125000 (difference -2000)
  - sgt1933 p.174 (f100) by_category 1924: sum of categories, import = TOTAUX import: cells give 927943822, printed 927943882 (difference 60)
  - sgt1933 p.174 (f100) by_category 1924: categories of class manufactures, import = b) class line: cells give 604302406, printed 606302506 (difference 2000100)
  - sgt1933 p.174 (f100) by_category 1924: sum of categories, export = TOTAUX export: cells give 582343545, printed 582353545 (difference 10000)
  - sgt1933 p.174 (f100) by_category 1924: categories of class animal, export = b) class line: cells give 54347670, printed 54347560 (difference -110)
  - sgt1933 p.174 (f100) by_category 1924: categories of class manufactures, export = b) class line: cells give 44630178, printed 44739278 (difference 109100)
  - sgt1933 p.174 (f100) by_category 1925: sum of categories, export = TOTAUX export: cells give 846223831, printed 846225831 (difference 2000)
  - sgt1933 p.174 (f100) by_category 1925: categories of class vegetal, export = b) class line: cells give 412118313, printed 412120313 (difference 2000)
  - sgt1933 p.174 (f100) by_category 1926: sum of categories, export = TOTAUX export: cells give 1269724945, printed 1269724895 (difference -50)
  - sgt1933 p.174 (f100) by_category 1926: categories of class animal, export = b) class line: cells give 103237393, printed 103237343 (difference -50)
  - sgt1933 p.175 (f100) by_category 1928: categories of class animal, import = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1933 p.175 (f100) by_category 1928: categories of class vegetal, import = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1933 p.175 (f100) by_category 1929: sum of categories, import = TOTAUX import: cells give 1984655000, printed 1984455000 (difference -200000)
  - sgt1933 p.175 (f100) by_category 1929: categories of class mineral, import = b) class line: cells give 197324000, printed 197124000 (difference -200000)
  - sgt1933 p.175 (f100) by_category 1930: sum of categories, import = TOTAUX import: cells give 2107475000, printed 2107455000 (difference -20000)
  - sgt1933 p.175 (f100) by_category 1930: categories of class vegetal, import = b) class line: cells give 370171000, printed 370151000 (difference -20000)
  - sgt1933 p.175 (f100) by_category 1930: sum of categories, export = TOTAUX export: cells give 1126486000, printed 1127233000 (difference 747000)
  - sgt1933 p.175 (f100) by_category 1930: categories of class vegetal, export = b) class line: cells give 743769000, printed 744616000 (difference 847000)
  - sgt1933 p.175 (f100) by_category 1930: categories of class mineral, export = b) class line: cells give 228015000, printed 221015000 (difference -7000000)
  - sgt1933 p.175 (f100) by_category 1930: categories of class manufactures, export = b) class line: cells give 88747000, printed 88647000 (difference -100000)
  - sgt1933 p.175 (f100) by_category 1931: sum of categories, export = TOTAUX export: cells give 835874000, printed 835872000 (difference -2000)
  - sgt1933 p.175 (f100) by_category 1931: categories of class manufactures, export = b) class line: cells give 68279000, printed 68277000 (difference -2000)
  - sgt1933 p.175 (f100) by_category 1932: categories of class mineral, export = b) class line: cells give 107127000, printed 107125000 (difference -2000)
  - sgt1933 p.175 (f100) by_category 1933: sum of categories, export = TOTAUX export: cells give 680886000, printed 685886000 (difference 5000000)
  - sgt1933 p.175 (f100) by_category 1933: categories of class vegetal, export = b) class line: cells give 472381000, printed 477381000 (difference 5000000)
  - sgt1934 p.170 (f98) by_category 1925: sum of categories, export = TOTAUX export: cells give 846223831, printed 846225831 (difference 2000)
  - sgt1934 p.170 (f98) by_category 1925: categories of class vegetal, export = b) class line: cells give 412118313, printed 412120313 (difference 2000)
  - sgt1934 p.170 (f98) by_category 1926: sum of categories, export = TOTAUX export: cells give 1269724945, printed 1269724895 (difference -50)
  - sgt1934 p.170 (f98) by_category 1926: categories of class animal, export = b) class line: cells give 103237393, printed 103237343 (difference -50)
  - sgt1934 p.170 (f98) by_category 1928: categories of class animal, import = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1934 p.170 (f98) by_category 1928: categories of class vegetal, import = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1934 p.171 (f98) by_category 1929: sum of categories, import = TOTAUX import: cells give 1984655000, printed 1984455000 (difference -200000)
  - sgt1934 p.171 (f98) by_category 1929: categories of class mineral, import = b) class line: cells give 197324000, printed 197124000 (difference -200000)
  - sgt1934 p.171 (f98) by_category 1930: sum of categories, import = TOTAUX import: cells give 2107475000, printed 2107455000 (difference -20000)
  - sgt1934 p.171 (f98) by_category 1930: categories of class vegetal, import = b) class line: cells give 370171000, printed 370151000 (difference -20000)
  - sgt1934 p.171 (f98) by_category 1930: sum of categories, export = TOTAUX export: cells give 1126486000, printed 1127233000 (difference 747000)
  - sgt1934 p.171 (f98) by_category 1930: categories of class vegetal, export = b) class line: cells give 743769000, printed 744616000 (difference 847000)
  - sgt1934 p.171 (f98) by_category 1930: categories of class mineral, export = b) class line: cells give 228015000, printed 221015000 (difference -7000000)
  - sgt1934 p.171 (f98) by_category 1930: categories of class manufactures, export = b) class line: cells give 88747000, printed 88647000 (difference -100000)
  - sgt1934 p.171 (f98) by_category 1931: sum of categories, export = TOTAUX export: cells give 835874000, printed 835872000 (difference -2000)
  - sgt1934 p.171 (f98) by_category 1931: categories of class manufactures, export = b) class line: cells give 68279000, printed 68277000 (difference -2000)
  - sgt1934 p.171 (f98) by_category 1932: categories of class mineral, export = b) class line: cells give 107127000, printed 107125000 (difference -2000)
  - sgt1934 p.171 (f98) by_category 1933: sum of categories, export = TOTAUX export: cells give 680886000, printed 685886000 (difference 5000000)
  - sgt1934 p.171 (f98) by_category 1933: categories of class vegetal, export = b) class line: cells give 472381000, printed 477381000 (difference 5000000)
  - sgt1934 p.171 (f98) by_category 1934: categories of class animal, import = b) class line: cells give 52690000, printed 52090000 (difference -600000)
  - sgt1934 p.171 (f98) by_category 1934: categories of class manufactures, import = b) class line: cells give 815142000, printed 815742000 (difference 600000)
  - sgt1935 p.170 (f190) by_category 1926: sum of categories, export = TOTAUX export: cells give 1269724945, printed 1269724895 (difference -50)
  - sgt1935 p.170 (f190) by_category 1926: categories of class animal, export = b) class line: cells give 103237393, printed 103237343 (difference -50)
  - sgt1935 p.170 (f190) by_category 1928: categories of class animal, import = b) class line: cells give 89953000, printed 89922000 (difference -31000)
  - sgt1935 p.170 (f190) by_category 1928: categories of class vegetal, import = b) class line: cells give 351790000, printed 351821000 (difference 31000)
  - sgt1935 p.170 (f190) by_category 1929: sum of categories, import = TOTAUX import: cells give 1984655000, printed 1984455000 (difference -200000)
  - sgt1935 p.170 (f190) by_category 1929: categories of class mineral, import = b) class line: cells give 197324000, printed 197124000 (difference -200000)
  - sgt1935 p.171 (f191) by_category 1930: sum of categories, import = TOTAUX import: cells give 2107475000, printed 2107455000 (difference -20000)
  - sgt1935 p.171 (f191) by_category 1930: categories of class vegetal, import = b) class line: cells give 370171000, printed 370151000 (difference -20000)
  - sgt1935 p.171 (f191) by_category 1930: sum of categories, export = TOTAUX export: cells give 1126486000, printed 1127233000 (difference 747000)
  - sgt1935 p.171 (f191) by_category 1930: categories of class vegetal, export = b) class line: cells give 743769000, printed 744616000 (difference 847000)
  - sgt1935 p.171 (f191) by_category 1930: categories of class mineral, export = b) class line: cells give 228015000, printed 221015000 (difference -7000000)
  - sgt1935 p.171 (f191) by_category 1930: categories of class manufactures, export = b) class line: cells give 88747000, printed 88647000 (difference -100000)
  - sgt1935 p.171 (f191) by_category 1931: sum of categories, export = TOTAUX export: cells give 835874000, printed 835872000 (difference -2000)
  - sgt1935 p.171 (f191) by_category 1931: categories of class manufactures, export = b) class line: cells give 68279000, printed 68277000 (difference -2000)
  - sgt1935 p.171 (f191) by_category 1932: categories of class mineral, export = b) class line: cells give 107127000, printed 107125000 (difference -2000)
  - sgt1935 p.171 (f191) by_category 1933: sum of categories, export = TOTAUX export: cells give 680886000, printed 685886000 (difference 5000000)
  - sgt1935 p.171 (f191) by_category 1933: categories of class vegetal, export = b) class line: cells give 472381000, printed 477381000 (difference 5000000)
  - sgt1935 p.171 (f191) by_category 1934: categories of class animal, import = b) class line: cells give 52690000, printed 52090000 (difference -600000)
  - sgt1935 p.171 (f191) by_category 1934: categories of class manufactures, import = b) class line: cells give 815142000, printed 815742000 (difference 600000)
  - sgt1935 p.171 (f191) by_category 1935: sum of categories, import = TOTAUX import: cells give 1230944000, printed 1230624000 (difference -320000)
  - sgt1935 p.171 (f191) by_category 1935: categories of class manufactures, import = b) class line: cells give 872858000, printed 872808000 (difference -50000)

- Overlapping printings: 10480 cell comparisons with other editions printing the same cell; 23 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1913 / animal_products / import | sgt1917 | 41085618 | sgt1922 | 4085618 |
| 1913 / yarns / export | sgt1913 | 42454 | sgt1922 | 42154 |
| 1913 / yarns / export | sgt1917 | 42454 | sgt1922 | 42154 |
| 1913 / yarns / export | sgt1918 | 42454 | sgt1922 | 42154 |
| 1914 / farinaceous_foods / export | sgt1914 | 2228410 | sgt1923 | 2858009 |
| 1914 / fruits_seeds / export | sgt1914 | 2858009 | sgt1923 | 2228410 |
| 1914 / colonial_goods / export | sgt1914 | 18044629 | sgt1923 | 269278 |
| 1914 / oils_saps / export | sgt1914 | 60218 | sgt1923 | 18044629 |
| 1914 / medicinal_plants / export | sgt1914 | 269278 | sgt1923 | 60248 |
| 1916 / pottery_glass / export | sgt1916 | 104527 | sgt1925 | 140527 |
| 1916 / pottery_glass / export | sgt1917 | 104527 | sgt1925 | 140527 |
| 1916 / pottery_glass / export | sgt1918 | 104527 | sgt1925 | 140527 |
| 1916 / pottery_glass / export | sgt1919 | 104527 | sgt1925 | 140527 |
| 1916 / pottery_glass / export | sgt1920 | 104527 | sgt1925 | 140527 |
| 1916 / pottery_glass / export | sgt1921 | 104527 | sgt1925 | 140527 |
| 1918 / beverages / import | sgt1918 | 1604952 | sgt1927 | 2604952 |
| 1918 / beverages / import | sgt1919 | 1604952 | sgt1927 | 2604952 |
| 1918 / beverages / import | sgt1920 | 1604952 | sgt1927 | 2604952 |
| 1918 / beverages / import | sgt1921 | 1604952 | sgt1927 | 2604952 |
| 1918 / yarns / export | sgt1918 | 30258 | sgt1927 | 36258 |
| 1918 / yarns / export | sgt1919 | 30258 | sgt1927 | 36258 |
| 1918 / yarns / export | sgt1920 | 30258 | sgt1927 | 36258 |
| 1918 / yarns / export | sgt1921 | 30258 | sgt1927 | 36258 |

- Flagged cells: total_mismatch: 5.

  - sgt1925 p.324 1916 manufactures / pottery_glass / export / value / francs = 140527 (total_mismatch)
  - sgt1927 p.290 1918 vegetal / beverages / import / value / francs = 2604952 (total_mismatch)
  - sgt1927 p.292 1918 manufactures / yarns / export / value / francs = 36258 (total_mismatch)
  - sgt1928 p.294 1919 vegetal / vegetal_misc / export / value / francs = 2780995 (total_mismatch)
  - sgt1935 p.168 1929 mineral / metals / import / value / francs = 48917000 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (80 printings): sgt1913 f128, sgt1914 f171, sgt1915 f113, sgt1916 f105, sgt1917 f106, sgt1917 f106, sgt1917 f107, sgt1917 f107, sgt1918 f113, sgt1918 f113, sgt1918 f114, sgt1918 f114, sgt1919 f126, sgt1919 f126, sgt1919 f127, sgt1919 f127, sgt1920 f134, sgt1920 f134, sgt1920 f135, sgt1920 f135, sgt1921 f141, sgt1921 f141, sgt1921 f142, sgt1921 f142, sgt1922 f284, sgt1922 f285, sgt1922 f286, sgt1922 f287, sgt1923 f774, sgt1923 f775, sgt1923 f776, sgt1923 f777, sgt1924 f1278, sgt1924 f1279, sgt1924 f1280, sgt1924 f1281, sgt1925 f346, sgt1925 f347, sgt1925 f348, sgt1925 f349, sgt1926 f856, sgt1926 f857, sgt1926 f858, sgt1926 f859, sgt1927 f318, sgt1927 f319, sgt1927 f320, sgt1927 f321, sgt1928 f846, sgt1928 f847, sgt1928 f848, sgt1928 f849, sgt1929 f324, sgt1929 f325, sgt1929 f326, sgt1929 f327, sgt1930 f860, sgt1930 f861, sgt1930 f862, sgt1930 f863, sgt1931 f260, sgt1931 f260, sgt1931 f261, sgt1931 f261, sgt1932 f164, sgt1932 f164, sgt1932 f165, sgt1932 f165, sgt1933 f99, sgt1933 f99, sgt1933 f100, sgt1933 f100, sgt1934 f97, sgt1934 f97, sgt1934 f98, sgt1934 f98, sgt1935 f188, sgt1935 f189, sgt1935 f190, sgt1935 f191.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
