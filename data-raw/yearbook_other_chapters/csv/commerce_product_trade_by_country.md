# Commerce des principaux produits : importation et exportation par pays de provenance et de destination

*Trade in the principal products: imports and exports by country of provenance and destination (quantity).*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1922. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1922 (`bpt6k9105649x`): p. 304, f328, p. 305, f329, p. 306, f330, p. 307, f331, p. 308, f332, p. 309, f333, p. 310, f334, p. 311, f335, p. 312, f336, p. 313, f337, p. 314, f338, p. 315, f339, p. 316, f340, p. 317, f341, p. 318, f342, p. 319, f343, p. 322, f346, p. 323, f347, p. 324, f348, p. 325, f349, p. 326, f350, p. 327, f351, p. 328, f352, p. 329, f353, p. 332, f356, p. 333, f357, p. 334, f358, p. 335, f359, p. 336, f360, p. 337, f361, p. 338, f362, p. 339, f363, p. 340, f364, p. 341, f365, p. 342, f366, p. 343, f367, p. 344, f368, p. 345, f369, p. 346, f370, p. 348, f372, p. 350, f374, p. 351, f375, p. 352, f376, p. 353, f377, p. 354, f378, p. 356, f380, p. 357, f381, p. 358, f382, p. 359, f383, p. 362, f386, p. 363, f387, p. 364, f388, p. 365, f389, p. 366, f390, p. 367, f391, p. 368, f392, p. 369, f393, p. 370, f394, p. 371, f395, p. 372, f396, p. 374, f398, p. 376, f400, p. 377, f401, p. 378, f402, p. 379, f403.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 7720. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922.

Units: quantities in the unit printed (Tête, Kilo, Quint = quintal métrique, Hectol. = hectolitre, Pièce), never converted; values in francs. value_type: quantities and francs.

Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten years; each year is stored once, from the latest edition printing it legibly (1913 from sgt1922, 1914 from sgt1923, 1915-1924 from sgt1924); every other printing of the same cell is compared and the differences listed below.

## Columns

- `census`: edition the value is taken from: the latest edition printing that year legibly (rule 4)
- `table_id`: `principal_products_c` (Commerce des principaux produits, c) par pays de provenance et de destination)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: calendar year of the trade
- `product_class`: `animal`, `vegetal`, `mineral`, `manufactures` (the four classes of the customs nomenclature)
- `product_class_fr`: as printed
- `product_group`: code of the group heading (e.g. `live_animals`)
- `product_group_fr`: group heading as printed (e.g. *Animaux vivants*)
- `product`: code derived from the printed line (ASCII slug of `product_fr`)
- `product_fr`: product line as printed; no nomenclature number is printed in these tables
- `flow`: `import` or `export`
- `flow_fr`: as printed
- `country`: country of provenance (imports) or destination (exports), English
- `country_fr`: country as printed
- `country_code`: short code (as in `commerce_trade_by_country`)
- `measure`: `quantity`
- `measure_fr`: quantité
- `unit`: unit as printed in the heading of the box (e.g. *par têtes*, *en quintaux*)
- `value`: as printed; » stored as 0
- `flag`: empty, `illegible` or `total_mismatch` (misprinted cell, see notes)

Table c) of each product group of the section *Commerce des principaux produits (1913-1922)*: for each product, one box of imports by country of provenance (even view) and one of exports by country of destination (odd view), quantities for ten years, with a TOTAL line. TOTAL is not stored: it is checked against the sum of the countries and against the a) quantity of `commerce_product_trade` (same edition). Where the product and the country also appear in `commerce_country_products` (same line and unit), the quantities are compared as well. Boxes printed *Néant* are not stored.

Survey of the whole chapter and of the views still to transcribe: `commerce_survey.md`.

Comparison with `commerce_country_products` (same edition, country, flow and line): 200 cells compared, 27 differ. The differing cells were re-read on both tables' images and stand as printed (the two tables of the same edition disagree; neither is corrected): sgt1922 Espèce chevaline export France 1913: c) 102, commerce_country_products 0; sgt1922 Espèce chevaline export France 1914: c) 347, commerce_country_products 0; sgt1922 Espèce chevaline export France 1915: c) 65, commerce_country_products 0; sgt1922 Espèce chevaline export France 1916: c) 45, commerce_country_products 0; sgt1922 Espèce chevaline export France 1917: c) 3, commerce_country_products 0; sgt1922 Espèce chevaline export France 1918: c) 1, commerce_country_products 0; sgt1922 Espèce chevaline export France 1919: c) 3, commerce_country_products 0; sgt1922 Espèce chevaline export Italie 1916: c) 1, commerce_country_products 0; sgt1922 Espèce mulassière export France 1913: c) 15, commerce_country_products 0; sgt1922 Espèce mulassière export France 1914: c) 48, commerce_country_products 0; sgt1922 Espèce mulassière export France 1915: c) 6, commerce_country_products 0; sgt1922 Espèce mulassière export France 1916: c) 21, commerce_country_products 0; sgt1922 Espèce mulassière export France 1917: c) 4, commerce_country_products 0; sgt1922 Espèce mulassière export France 1918: c) 1, commerce_country_products 0; sgt1922 Espèce asine export France 1913: c) 24, commerce_country_products 0; sgt1922 Espèce asine export France 1914: c) 18, commerce_country_products 0; sgt1922 Espèce asine export France 1915: c) 2, commerce_country_products 0; sgt1922 Espèce asine export France 1917: c) 304, commerce_country_products 0; sgt1922 Espèce asine export France 1918: c) 1, commerce_country_products 0; sgt1922 Espèce asine export France 1919: c) 2, commerce_country_products 0; sgt1922 Espèce bovine import France 1914: c) 194, commerce_country_products 183; sgt1922 Espèce bovine import Algérie 1914: c) 6958, commerce_country_products 6315; sgt1922 Espèce ovine import France 1921: c) 2, commerce_country_products 0; sgt1922 Espèce ovine import Algérie 1915: c) 97802, commerce_country_products 97800; sgt1922 Espèce caprine import France 1914: c) 1706, commerce_country_products 0; sgt1922 Espèce caprine export France 1917: c) 3, commerce_country_products 0; sgt1922 Espèce caprine export Algérie 1920: c) 3, commerce_country_products 0.

## Validation

- Checks against printed totals and identities: 2760; passed: 2679; failed: 81.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1922 p.306 (f330) product_by_country Espèce ovine import 1921: sum of countries = TOTAL: cells give 30704, printed 30702 (difference -2)
  - sgt1922 p.308 (f332) product_by_country Volailles import 1920: TOTAL = a) quantity: cells give 0, printed 21 (difference 21)
  - sgt1922 p.308 (f332) product_by_country Volailles import 1922: TOTAL = a) quantity: cells give 32, printed 22 (difference -10)
  - sgt1922 p.312 (f336) product_by_country Soies import 1921: TOTAL = a) quantity: cells give 257, printed 557 (difference 300)
  - sgt1922 p.314 (f338) product_by_country Beurre import 1921: TOTAL = a) quantity: cells give 1159, printed 1158 (difference -1)
  - sgt1922 p.315 (f339) product_by_country Cire export 1914: sum of countries = TOTAL: cells give 27919, printed 27899 (difference -20)
  - sgt1922 p.315 (f339) product_by_country Cire export 1917: TOTAL = a) quantity: cells give 78919, printed 77091 (difference -1828)
  - sgt1922 p.315 (f339) product_by_country Beurre export 1922: TOTAL = a) quantity: cells give 7082, printed 71 (difference -7011)
  - sgt1922 p.317 (f341) product_by_country Poissons frais export 1919: sum of countries = TOTAL: cells give 188209, printed 188159 (difference -50)
  - sgt1922 p.318 (f342) product_by_country Poissons conservés, marinés ou autrement préparés (y compris les thons et boutargues) import 1916: sum of countries = TOTAL: cells give 276029, printed 276034 (difference 5)
  - sgt1922 p.318 (f342) product_by_country Poissons conservés, marinés ou autrement préparés (y compris les thons et boutargues) import 1917: sum of countries = TOTAL: cells give 53165, printed 53135 (difference -30)
  - sgt1922 p.318 (f342) product_by_country Poissons conservés, marinés ou autrement préparés (y compris les thons et boutargues) import 1917: TOTAL = a) quantity: cells give 53135, printed 53165 (difference 30)
  - sgt1922 p.318 (f342) product_by_country Poissons conservés, marinés ou autrement préparés (y compris les thons et boutargues) import 1920: TOTAL = a) quantity: cells give 230269, printed 320269 (difference 90000)
  - sgt1922 p.318 (f342) product_by_country Eponges (y compris les colis postaux) import 1914: sum of countries = TOTAL: cells give 26717, printed 25717 (difference -1000)
  - sgt1922 p.319 (f343) product_by_country Eponges (y compris les colis postaux) export 1915: sum of countries = TOTAL: cells give 139147, printed 139814 (difference 667)
  - sgt1922 p.319 (f343) product_by_country Eponges (y compris les colis postaux) export 1917: sum of countries = TOTAL: cells give 89511, printed 89508 (difference -3)
  - sgt1922 p.322 (f346) product_by_country Blé dur et blé tendre import 1915: sum of countries = TOTAL: cells give 77190, printed 75321 (difference -1869)
  - sgt1922 p.324 (f348) product_by_country Semoules en pâtes import 1918: TOTAL = a) quantity: cells give 11, printed 12 (difference 1)
  - sgt1922 p.325 (f349) product_by_country Semoules en pâtes export 1913: sum of countries = TOTAL: cells give 667, printed 676 (difference 9)
  - sgt1922 p.325 (f349) product_by_country Orge export 1922: sum of countries = TOTAL: cells give 128050, printed 128040 (difference -10)
  - sgt1922 p.327 (f351) product_by_country Avoine export 1919: TOTAL = a) quantity: cells give 322926, printed 302926 (difference -20000)
  - sgt1922 p.327 (f351) product_by_country Maïs export 1921: sum of countries = TOTAL: cells give 5075, printed 5271 (difference 196)
  - sgt1922 p.327 (f351) product_by_country Fèves export 1915: sum of countries = TOTAL: cells give 41279, printed 46329 (difference 5050)
  - sgt1922 p.327 (f351) product_by_country Fèves export 1918: TOTAL = a) quantity: cells give 104358, printed 104368 (difference 10)
  - sgt1922 p.328 (f352) product_by_country Pois chiches import 1917: sum of countries = TOTAL: cells give 3755, printed 3815 (difference 60)
  - sgt1922 p.328 (f352) product_by_country Pommes de terre import 1914: sum of countries = TOTAL: cells give 93067, printed 102067 (difference 9000)
  - sgt1922 p.328 (f352) product_by_country Pommes de terre import 1919: TOTAL = a) quantity: cells give 57958, printed 57959 (difference 1)
  - sgt1922 p.329 (f353) product_by_country Pois chiches export 1922: TOTAL = a) quantity: cells give 2670, printed 2669 (difference -1)
  - sgt1922 p.332 (f356) product_by_country Dattes communes import 1917: TOTAL = a) quantity: cells give 6930, printed 6990 (difference 60)
  - sgt1922 p.332 (f356) product_by_country Figues import 1922: TOTAL = a) quantity: cells give 4541, printed 4542 (difference 1)
  - sgt1922 p.333 (f357) product_by_country Dattes dégla export 1915: sum of countries = TOTAL: cells give 13011, printed 13010 (difference -1)
  - sgt1922 p.333 (f357) product_by_country Dattes dégla export 1918: sum of countries = TOTAL: cells give 11685, printed 11680 (difference -5)
  - sgt1922 p.334 (f358) product_by_country Amandes import 1921: sum of countries = TOTAL: cells give 1395, printed 1396 (difference 1)
  - sgt1922 p.341 (f365) product_by_country Bois export 1920: TOTAL = a) quantity: cells give 100389, printed 100380 (difference -9)
  - sgt1922 p.342 (f366) product_by_country Henné import 1917: sum of countries = TOTAL: cells give 2090, printed 2114 (difference 24)
  - sgt1922 p.342 (f366) product_by_country Henné import 1920: sum of countries = TOTAL: cells give 2513, printed 2512 (difference -1)
  - sgt1922 p.342 (f366) product_by_country Henné import 1920: TOTAL = a) quantity: cells give 2512, printed 2513 (difference 1)
  - sgt1922 p.343 (f367) product_by_country Alfa export 1918: TOTAL = a) quantity: cells give 20323, printed 20863 (difference 540)
  - sgt1922 p.343 (f367) product_by_country Henné export 1920: sum of countries = TOTAL: cells give 1569, printed 1509 (difference -60)
  - sgt1922 p.343 (f367) product_by_country Henné export 1920: TOTAL = a) quantity: cells give 1509, printed 1569 (difference 60)
  - sgt1922 p.344 (f368) product_by_country Ecorces à tan import 1920: sum of countries = TOTAL: cells give 950, printed 1000 (difference 50)
  - sgt1922 p.344 (f368) product_by_country Fourrages import 1920: sum of countries = TOTAL: cells give 8954, printed 8964 (difference 10)
  - sgt1922 p.344 (f368) product_by_country Fourrages import 1920: TOTAL = a) quantity: cells give 8964, printed 8954 (difference -10)
  - sgt1922 p.344 (f368) product_by_country Vins ordinaires import 1918: TOTAL = a) quantity: cells give 82, printed 588 (difference 506)
  - sgt1922 p.346 (f370) product_by_country Houille import 1921: sum of countries = TOTAL: cells give 1554059, printed 1553359 (difference -700)
  - sgt1922 p.346 (f370) product_by_country Houille import 1922: sum of countries = TOTAL: cells give 1714371, printed 1714471 (difference 100)
  - sgt1922 p.351 (f375) product_by_country Phosphates export 1920: sum of countries = TOTAL: cells give 14816561, printed 14816619 (difference 58)
  - sgt1922 p.351 (f375) product_by_country Phosphates export 1920: TOTAL = a) quantity: cells give 14816619, printed 14816561 (difference -58)
  - sgt1922 p.351 (f375) product_by_country Phosphates export 1921: sum of countries = TOTAL: cells give 14552340, printed 14552390 (difference 50)
  - sgt1922 p.352 (f376) product_by_country Minerai de fer import 1920: TOTAL = a) quantity: cells give 0, printed 15700 (difference 15700)
  - sgt1922 p.353 (f377) product_by_country Minerai de fer export 1920: sum of countries = TOTAL: cells give 4385683, printed 4385713 (difference 30)
  - sgt1922 p.353 (f377) product_by_country Minerai de fer export 1920: TOTAL = a) quantity: cells give 4385713, printed 4385743 (difference 30)
  - sgt1922 p.353 (f377) product_by_country Minerai de plomb export 1920: TOTAL = a) quantity: cells give 71888, printed 71838 (difference -50)
  - sgt1922 p.354 (f378) product_by_country Fers import 1920: sum of countries = TOTAL: cells give 168319, printed 167419 (difference -900)
  - sgt1922 p.354 (f378) product_by_country Fers import 1921: sum of countries = TOTAL: cells give 159901, printed 159001 (difference -900)
  - sgt1922 p.354 (f378) product_by_country Fers import 1921: TOTAL = a) quantity: cells give 159001, printed 159901 (difference 900)
  - sgt1922 p.356 (f380) product_by_country Plombs import 1922: sum of countries = TOTAL: cells give 5616, printed 5566 (difference -50)
  - sgt1922 p.358 (f382) product_by_country Superphosphate de chaux import 1920: TOTAL = a) quantity: cells give 102841, printed 102842 (difference 1)
  - sgt1922 p.358 (f382) product_by_country Superphosphate de chaux import 1921: sum of countries = TOTAL: cells give 59507, printed 59552 (difference 45)
  - sgt1922 p.359 (f383) product_by_country Sel marin export 1913: sum of countries = TOTAL: cells give 716918, printed 717418 (difference 500)
  - sgt1922 p.362 (f386) product_by_country Tissus de jute autres que les sacs import 1919: sum of countries = TOTAL: cells give 2688, printed 3688 (difference 1000)
  - sgt1922 p.362 (f386) product_by_country Tissus de jute autres que les sacs import 1920: sum of countries = TOTAL: cells give 2902, printed 2896 (difference -6)
  - sgt1922 p.362 (f386) product_by_country Tissus de jute autres que les sacs import 1922: TOTAL = a) quantity: cells give 1263, printed 1262 (difference -1)
  - sgt1922 p.363 (f387) product_by_country Tissus de lin, de chanvre et de ramie export 1916: TOTAL = a) quantity: cells give 89, printed 189 (difference 100)
  - sgt1922 p.363 (f387) product_by_country Tissus de lin, de chanvre et de ramie export 1922: sum of countries = TOTAL: cells give 207, printed 297 (difference 90)
  - sgt1922 p.363 (f387) product_by_country Tissus de lin, de chanvre et de ramie export 1922: TOTAL = a) quantity: cells give 297, printed 207 (difference -90)
  - sgt1922 p.365 (f389) product_by_country Tissus de laine export 1916: sum of countries = TOTAL: cells give 1451, printed 1450 (difference -1)
  - sgt1922 p.368 (f392) product_by_country Peaux tannées ou mégissées import 1919: sum of countries = TOTAL: cells give 11206, printed 11606 (difference 400)
  - sgt1922 p.368 (f392) product_by_country Peaux tannées ou mégissées import 1919: TOTAL = a) quantity: cells give 11606, printed 11206 (difference -400)
  - sgt1922 p.368 (f392) product_by_country Peaux tannées ou mégissées import 1921: sum of countries = TOTAL: cells give 6734, printed 6735 (difference 1)
  - sgt1922 p.368 (f392) product_by_country Peaux tannées ou mégissées import 1921: TOTAL = a) quantity: cells give 6735, printed 6734 (difference -1)
  - sgt1922 p.368 (f392) product_by_country Peaux corroyées import 1915: sum of countries = TOTAL: cells give 1413, printed 1517 (difference 104)
  - sgt1922 p.369 (f393) product_by_country Peaux tannées ou mégissées export 1920: sum of countries = TOTAL: cells give 323, printed 324 (difference 1)
  - sgt1922 p.369 (f393) product_by_country Peaux tannées ou mégissées export 1920: TOTAL = a) quantity: cells give 324, printed 323 (difference -1)
  - sgt1922 p.371 (f395) product_by_country Ouvrages en peau ou en cuir export 1920: sum of countries = TOTAL: cells give 140, printed 141 (difference 1)
  - sgt1922 p.371 (f395) product_by_country Ouvrages en peau ou en cuir export 1920: TOTAL = a) quantity: cells give 141, printed 140 (difference -1)
  - sgt1922 p.374 (f398) product_by_country Machines pour l'agriculture import 1919: TOTAL = a) quantity: cells give 13477, printed 13478 (difference 1)
  - sgt1922 p.374 (f398) product_by_country Machines-outils import 1918: TOTAL = a) quantity: cells give 407, printed 408 (difference 1)
  - sgt1922 p.379 (f403) product_by_country Ouvrages de sparterie export 1918: TOTAL = a) quantity: cells give 20800, printed 20890 (difference 90)
  - sgt1922 p.379 (f403) product_by_country Ouvrages de sparterie export 1919: TOTAL = a) quantity: cells give 7409, printed 7400 (difference -9)
  - sgt1922 p.379 (f403) product_by_country Ouvrages de sparterie export 1921: sum of countries = TOTAL: cells give 5203, printed 7203 (difference 2000)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: total_mismatch: 1.

  - sgt1922 p.306 1921 animal / live_animals / espece_ovine / import / France / france / quantity / têtes = 2 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (146 printings): sgt1922 f328, sgt1922 f328, sgt1922 f328, sgt1922 f329, sgt1922 f329, sgt1922 f329, sgt1922 f330, sgt1922 f330, sgt1922 f330, sgt1922 f331, sgt1922 f331, sgt1922 f331, sgt1922 f332, sgt1922 f332, sgt1922 f332, sgt1922 f333, sgt1922 f333, sgt1922 f333, sgt1922 f334, sgt1922 f335, sgt1922 f336, sgt1922 f336, sgt1922 f337, sgt1922 f337, sgt1922 f338, sgt1922 f338, sgt1922 f338, sgt1922 f339, sgt1922 f339, sgt1922 f339, sgt1922 f340, sgt1922 f341, sgt1922 f342, sgt1922 f342, sgt1922 f342, sgt1922 f343, sgt1922 f343, sgt1922 f343, sgt1922 f346, sgt1922 f347, sgt1922 f348, sgt1922 f348, sgt1922 f348, sgt1922 f348, sgt1922 f349, sgt1922 f349, sgt1922 f349, sgt1922 f349, sgt1922 f350, sgt1922 f350, sgt1922 f350, sgt1922 f351, sgt1922 f351, sgt1922 f351, sgt1922 f352, sgt1922 f352, sgt1922 f352, sgt1922 f353, sgt1922 f353, sgt1922 f353, sgt1922 f356, sgt1922 f356, sgt1922 f356, sgt1922 f357, sgt1922 f357, sgt1922 f357, sgt1922 f358, sgt1922 f358, sgt1922 f359, sgt1922 f359, sgt1922 f360, sgt1922 f361, sgt1922 f362, sgt1922 f363, sgt1922 f364, sgt1922 f365, sgt1922 f366, sgt1922 f366, sgt1922 f366, sgt1922 f367, sgt1922 f367, sgt1922 f367, sgt1922 f368, sgt1922 f368, sgt1922 f368, sgt1922 f369, sgt1922 f369, sgt1922 f369, sgt1922 f370, sgt1922 f371, sgt1922 f372, sgt1922 f372, sgt1922 f372, sgt1922 f373, sgt1922 f373, sgt1922 f373, sgt1922 f374, sgt1922 f375, sgt1922 f376, sgt1922 f376, sgt1922 f376, sgt1922 f377, sgt1922 f377, sgt1922 f377, sgt1922 f378, sgt1922 f379, sgt1922 f380, sgt1922 f380, sgt1922 f381, sgt1922 f381, sgt1922 f382, sgt1922 f382, sgt1922 f383, sgt1922 f383, sgt1922 f386, sgt1922 f386, sgt1922 f386, sgt1922 f387, sgt1922 f387, sgt1922 f387, sgt1922 f388, sgt1922 f388, sgt1922 f389, sgt1922 f389, sgt1922 f390, sgt1922 f391, sgt1922 f392, sgt1922 f392, sgt1922 f393, sgt1922 f393, sgt1922 f394, sgt1922 f395, sgt1922 f396, sgt1922 f397, sgt1922 f398, sgt1922 f398, sgt1922 f398, sgt1922 f399, sgt1922 f399, sgt1922 f399, sgt1922 f400, sgt1922 f401, sgt1922 f402, sgt1922 f402, sgt1922 f403, sgt1922 f403.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
