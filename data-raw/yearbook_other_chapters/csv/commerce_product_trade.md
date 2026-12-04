# Commerce des principaux produits : importation et exportation par année solaire (quantité ; valeur en francs)

*Trade in the principal products: imports and exports by calendar year (quantity; value in francs).*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1922. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1922 (`bpt6k9105649x`): p. 302, f326, p. 303, f327, p. 310, f334, p. 311, f335, p. 312, f336, p. 313, f337, p. 316, f340, p. 317, f341, p. 320, f344, p. 321, f345, p. 322, f346, p. 323, f347, p. 330, f354, p. 331, f355, p. 336, f360, p. 337, f361, p. 338, f362, p. 339, f363, p. 340, f364, p. 341, f365, p. 346, f370, p. 347, f371, p. 350, f374, p. 351, f375, p. 354, f378, p. 355, f379, p. 356, f380, p. 357, f381, p. 358, f382, p. 359, f383, p. 360, f384, p. 361, f385, p. 366, f390, p. 367, f391, p. 370, f394, p. 371, f395, p. 372, f396, p. 373, f397, p. 376, f400, p. 377, f401.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 2920. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922.

Units: quantities in the unit printed (Tête, Kilo, Quint = quintal métrique, Hectol. = hectolitre, Pièce), never converted; values in francs. value_type: quantities and francs.

Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten years; each year is stored once, from the latest edition printing it legibly (1913 from sgt1922, 1914 from sgt1923, 1915-1924 from sgt1924); every other printing of the same cell is compared and the differences listed below.

## Columns

- `census`: edition the value is taken from: the latest edition printing that year legibly (rule 4)
- `table_id`: `principal_products_ab` (Commerce des principaux produits, a) quantité and b) valeur en francs, par année solaire)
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
- `measure`: `quantity` (table a) or `value` (table b)
- `measure_fr`: quantité / valeur en francs
- `unit`: unit as printed in the UNITÉ column of table a) (its ditto resolved), `francs` for values
- `value`: as printed; » stored as 0
- `flag`: empty, `illegible` or `total_mismatch` (misprinted cell, see notes)

Each product group of the section *Commerce des principaux produits (1913-1922)* prints a) quantities and b) values in francs by calendar year, one line per product and flow (Importation / Exportation), followed by three averages (*Moyenne des années* 1913-1917, 1918-1922, 1913-1922). The averages are not stored; each is checked against the mean of the stored years (the printed averages are rounded or truncated to the unit, so a difference below 1 passes). The quantities by country of the same products (table c) are in `commerce_product_trade_by_country`; their TOTAL lines are checked against the a) quantities.

Survey of the whole chapter and of the views still to transcribe: `commerce_survey.md`.

Share of the commerce_trade_by_category value covered by the b) lines of each group (information, not a check; the categories also contain products not detailed here): sgt1922 live_animals import 1913: b) lines 6891995 of category 7208396 (95.6%); sgt1922 live_animals import 1914: b) lines 2389043 of category 2602457 (91.8%); sgt1922 live_animals import 1915: b) lines 6036545 of category 6064860 (99.5%); sgt1922 live_animals import 1916: b) lines 766318 of category 887913 (86.3%); sgt1922 live_animals import 1917: b) lines 1738603 of category 1762853 (98.6%); sgt1922 live_animals import 1918: b) lines 1550902 of category 1598302 (97.0%); sgt1922 live_animals import 1919: b) lines 3338661 of category 3402991 (98.1%); sgt1922 live_animals import 1920: b) lines 5019158 of category 5039081 (99.6%); sgt1922 live_animals import 1921: b) lines 10998140 of category 11008453 (99.9%); sgt1922 live_animals import 1922: b) lines 22811685 of category 23004677 (99.2%); sgt1922 live_animals export 1913: b) lines 12075526 of category 12121722 (99.6%); sgt1922 live_animals export 1914: b) lines 4746029 of category 4807752 (98.7%); sgt1922 live_animals export 1915: b) lines 10950132 of category 10963227 (99.9%); sgt1922 live_animals export 1916: b) lines 4370546 of category 4372526 (100.0%); sgt1922 live_animals export 1917: b) lines 3538933 of category 3558943 (99.4%); sgt1922 live_animals export 1918: b) lines 407749 of category 410789 (99.3%); sgt1922 live_animals export 1919: b) lines 1911097 of category 1911956 (100.0%); sgt1922 live_animals export 1920: b) lines 8679408 of category 8691987 (99.9%); sgt1922 live_animals export 1921: b) lines 18782854 of category 18788612 (100.0%); sgt1922 live_animals export 1922: b) lines 14264402 of category 14347675 (99.4%); sgt1922 metals import 1913: b) lines 7817383 of category 8660621 (90.3%); sgt1922 metals import 1914: b) lines 5768614 of category 6567720 (87.8%); sgt1922 metals import 1915: b) lines 1814743 of category 2355625 (77.0%); sgt1922 metals import 1916: b) lines 1869442 of category 5808163 (32.2%); sgt1922 metals import 1917: b) lines 1704635 of category 3546972 (48.1%); sgt1922 metals import 1918: b) lines 2353476 of category 3714512 (63.4%); sgt1922 metals import 1919: b) lines 5036911 of category 10871705 (46.3%); sgt1922 metals import 1920: b) lines 18833090 of category 27278587 (69.0%); sgt1922 metals import 1921: b) lines 21422456 of category 28256669 (75.8%); sgt1922 metals import 1922: b) lines 20751031 of category 25935397 (80.0%); sgt1922 metals export 1913: b) lines 0 of category 23712884 (0.0%); sgt1922 metals export 1914: b) lines 201540 of category 14446953 (1.4%); sgt1922 metals export 1915: b) lines 4109098 of category 11611442 (35.4%); sgt1922 metals export 1916: b) lines 13502165 of category 27795790 (48.6%); sgt1922 metals export 1917: b) lines 15794785 of category 28709840 (55.0%); sgt1922 metals export 1918: b) lines 13193100 of category 24031268 (54.9%); sgt1922 metals export 1919: b) lines 4911780 of category 10771687 (45.6%); sgt1922 metals export 1920: b) lines 18058550 of category 47685266 (37.9%); sgt1922 metals export 1921: b) lines 35029920 of category 49832923 (70.3%); sgt1922 metals export 1922: b) lines 15486480 of category 51406383 (30.1%); sgt1922 chemicals import 1913: b) lines 86314 of category 1396494 (6.2%); sgt1922 chemicals import 1914: b) lines 19700 of category 1074306 (1.8%); sgt1922 chemicals import 1915: b) lines 8103 of category 1232410 (0.7%); sgt1922 chemicals import 1916: b) lines 0 of category 2365422 (0.0%); sgt1922 chemicals import 1917: b) lines 14425 of category 3481453 (0.4%); sgt1922 chemicals import 1918: b) lines 967571 of category 5460904 (17.7%); sgt1922 chemicals import 1919: b) lines 1316740 of category 4226850 (31.2%); sgt1922 chemicals import 1920: b) lines 2879560 of category 7967518 (36.1%); sgt1922 chemicals import 1921: b) lines 1786728 of category 7011507 (25.5%); sgt1922 chemicals import 1922: b) lines 2501061 of category 10590838 (23.6%); sgt1922 chemicals export 1913: b) lines 1336159 of category 1673370 (79.8%); sgt1922 chemicals export 1914: b) lines 662972 of category 1022138 (64.9%); sgt1922 chemicals export 1915: b) lines 927137 of category 1658568 (55.9%); sgt1922 chemicals export 1916: b) lines 1353130 of category 1918998 (70.5%); sgt1922 chemicals export 1917: b) lines 581066 of category 3912792 (14.9%); sgt1922 chemicals export 1918: b) lines 93077 of category 4557656 (2.0%); sgt1922 chemicals export 1919: b) lines 117595 of category 1364034 (8.6%); sgt1922 chemicals export 1920: b) lines 559077 of category 2961994 (18.9%); sgt1922 chemicals export 1921: b) lines 441874 of category 4132473 (10.7%); sgt1922 chemicals export 1922: b) lines 1184460 of category 11418855 (10.4%); sgt1922 leather import 1913: b) lines 3221249 of category 3251825 (99.1%); sgt1922 leather import 1914: b) lines 2781112 of category 2847510 (97.7%); sgt1922 leather import 1915: b) lines 3438498 of category 3468500 (99.1%); sgt1922 leather import 1916: b) lines 3755540 of category 3771356 (99.6%); sgt1922 leather import 1917: b) lines 3622953 of category 3996317 (90.7%); sgt1922 leather import 1918: b) lines 4942213 of category 4949459 (99.9%); sgt1922 leather import 1919: b) lines 11100325 of category 11108130 (99.9%); sgt1922 leather import 1920: b) lines 32409796 of category 33731636 (96.1%); sgt1922 leather import 1921: b) lines 12233657 of category 13724016 (89.1%); sgt1922 leather import 1922: b) lines 13669239 of category 15085931 (90.6%); sgt1922 leather export 1913: b) lines 209157 of category 211252 (99.0%); sgt1922 leather export 1914: b) lines 153596 of category 165996 (92.5%); sgt1922 leather export 1915: b) lines 313813 of category 314813 (99.7%); sgt1922 leather export 1916: b) lines 312573 of category 312573 (100.0%); sgt1922 leather export 1917: b) lines 143383 of category 143383 (100.0%); sgt1922 leather export 1918: b) lines 38190 of category 38190 (100.0%); sgt1922 leather export 1919: b) lines 431477 of category 431477 (100.0%); sgt1922 leather export 1920: b) lines 1122967 of category 1158827 (96.9%); sgt1922 leather export 1921: b) lines 1129015 of category 1256335 (89.9%); sgt1922 leather export 1922: b) lines 3655518 of category 3655518 (100.0%); sgt1922 metal_goods import 1913: b) lines 19529275 of category 19429275 (100.5%); sgt1922 metal_goods import 1914: b) lines 14149819 of category 14862138 (95.2%); sgt1922 metal_goods import 1915: b) lines 5272177 of category 5272177 (100.0%); sgt1922 metal_goods import 1916: b) lines 7004165 of category 7791265 (89.9%); sgt1922 metal_goods import 1917: b) lines 5648291 of category 6794474 (83.1%); sgt1922 metal_goods import 1918: b) lines 4534518 of category 9282178 (48.9%); sgt1922 metal_goods import 1919: b) lines 10651200 of category 22449409 (47.4%); sgt1922 metal_goods import 1920: b) lines 44142520 of category 81377709 (54.2%); sgt1922 metal_goods import 1921: b) lines 41714330 of category 79861479 (52.2%); sgt1922 metal_goods import 1922: b) lines 52920882 of category 86365379 (61.3%); sgt1922 metal_goods export 1913: b) lines 480739 of category 498989 (96.3%); sgt1922 metal_goods export 1914: b) lines 451193 of category 556201 (81.1%); sgt1922 metal_goods export 1915: b) lines 658698 of category 661523 (99.6%); sgt1922 metal_goods export 1916: b) lines 489151 of category 501571 (97.5%); sgt1922 metal_goods export 1917: b) lines 838802 of category 844302 (99.3%); sgt1922 metal_goods export 1918: b) lines 607453 of category 609153 (99.7%); sgt1922 metal_goods export 1919: b) lines 8692546 of category 8692696 (100.0%); sgt1922 metal_goods export 1920: b) lines 1062891 of category 2547122 (41.7%); sgt1922 metal_goods export 1921: b) lines 1852020 of category 1905314 (97.2%); sgt1922 metal_goods export 1922: b) lines 2237910 of category 2549910 (87.8%).

## Validation

- Checks against printed totals and identities: 874; passed: 762; failed: 112.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1922 p.303 (f327) product_trade Espèce asine import quantity: average 1913-1917: cells give 24.2, printed 22 (difference -2.2)
  - sgt1922 p.303 (f327) product_trade Espèce asine import quantity: average 1913-1922: cells give 26.1, printed 25 (difference -1.1)
  - sgt1922 p.303 (f327) product_trade Espèce caméline export quantity: average 1918-1922: cells give 230.8, printed 321 (difference 90.2)
  - sgt1922 p.303 (f327) product_trade Espèce bovine import quantity: average 1918-1922: cells give 2718.4, printed 2712 (difference -6.4)
  - sgt1922 p.303 (f327) product_trade Espèce bovine import quantity: average 1913-1922: cells give 7837.1, printed 7835 (difference -2.1)
  - sgt1922 p.303 (f327) product_trade Espèce porcine import quantity: average 1913-1917: cells give 28.2, printed 26 (difference -2.2)
  - sgt1922 p.303 (f327) product_trade Espèce mulassière import value: average 1918-1922: cells give 1302376.4, printed 1302577 (difference 200.6)
  - sgt1922 p.303 (f327) product_trade Espèce mulassière export value: average 1918-1922: cells give 63440.0, printed 61840 (difference -1600.0)
  - sgt1922 p.303 (f327) product_trade Espèce mulassière export value: average 1913-1922: cells give 55805.0, printed 55005 (difference -800.0)
  - sgt1922 p.303 (f327) product_trade Espèce bovine import value: average 1913-1917: cells give 2118277.8, printed 2158278 (difference 40000.2)
  - sgt1922 p.303 (f327) product_trade Espèce bovine import value: average 1913-1922: cells give 2944656.4, printed 2964656 (difference 19999.6)
  - sgt1922 p.303 (f327) product_trade Espèce caprine import value: average 1918-1922: cells give 162152.6, printed 160552 (difference -1600.6)
  - sgt1922 p.303 (f327) product_trade Espèce caprine import value: average 1913-1922: cells give 104011.5, printed 103211 (difference -800.5)
  - sgt1922 p.303 (f327) product_trade Espèce porcine export value: average 1918-1922: cells give 1211198.0, printed 1211186 (difference -12.0)
  - sgt1922 p.303 (f327) product_trade Espèce porcine export value: average 1913-1922: cells give 691379.0, printed 691370 (difference -9.0)
  - sgt1922 p.311 (f335) product_trade Laines export quantity: average 1913-1917: cells give 10675.6, printed 5935 (difference -4740.6)
  - sgt1922 p.311 (f335) product_trade Laines export quantity: average 1913-1922: cells give 6715.9, printed 3846 (difference -2869.9)
  - sgt1922 p.311 (f335) product_trade Soies export quantity: average 1913-1917: cells give 49.6, printed 60 (difference 10.4)
  - sgt1922 p.311 (f335) product_trade Soies export quantity: average 1918-1922: cells give 49.2, printed 59 (difference 9.8)
  - sgt1922 p.311 (f335) product_trade Peaux brutes export value: average 1913-1917: cells give 3398092.4, printed 3380092 (difference -18000.4)
  - sgt1922 p.311 (f335) product_trade Peaux brutes export value: average 1913-1922: cells give 4938086.2, printed 4929086 (difference -9000.2)
  - sgt1922 p.317 (f341) product_trade Poissons secs, salés ou fumés export quantity: average 1918-1922: cells give 292430.2, printed 292410 (difference -20.2)
  - sgt1922 p.317 (f341) product_trade Eponges (y compris les colis postaux) import quantity: average 1918-1922: cells give 33565.8, printed 33706 (difference 140.2)
  - sgt1922 p.317 (f341) product_trade Eponges (y compris les colis postaux) import quantity: average 1913-1922: cells give 22285.8, printed 22356 (difference 70.2)
  - sgt1922 p.321 (f345) product_trade Blé dur et blé tendre export quantity: average 1918-1922: cells give 373104.0, printed 353104 (difference -20000.0)
  - sgt1922 p.321 (f345) product_trade Avoine import quantity: average 1913-1917: cells give 1232.2, printed 1262 (difference 29.8)
  - sgt1922 p.321 (f345) product_trade Maïs import quantity: average 1913-1922: cells give 114055.5, printed 228111 (difference 114055.5)
  - sgt1922 p.321 (f345) product_trade Haricots et autres farineux export quantity: average 1918-1922: cells give 1987.6, printed 2007 (difference 19.4)
  - sgt1922 p.321 (f345) product_trade Haricots et autres farineux export quantity: average 1913-1922: cells give 1496.7, printed 1507 (difference 10.3)
  - sgt1922 p.321 (f345) product_trade Pommes de terre import quantity: average 1918-1922: cells give 70336.0, printed 10336 (difference -60000.0)
  - sgt1922 p.321 (f345) product_trade Pommes de terre import quantity: average 1913-1922: cells give 76334.7, printed 46334 (difference -30000.7)
  - sgt1922 p.323 (f347) product_trade Blé dur et blé tendre import value: average 1913-1917: cells give 4480915.8, printed 4624916 (difference 144000.2)
  - sgt1922 p.323 (f347) product_trade Blé dur et blé tendre import value: average 1913-1922: cells give 11560172.3, printed 11632172 (difference 71999.7)
  - sgt1922 p.323 (f347) product_trade Semoules en pâtes import value: average 1913-1917: cells give 164070.4, printed 164170 (difference 99.6)
  - sgt1922 p.323 (f347) product_trade Semoules en pâtes import value: average 1913-1922: cells give 98920.1, printed 98970 (difference 49.9)
  - sgt1922 p.323 (f347) product_trade Orge import value: average 1918-1922: cells give 4750754.2, printed 4710754 (difference -40000.2)
  - sgt1922 p.323 (f347) product_trade Orge import value: average 1913-1922: cells give 2922372.0, printed 2902372 (difference -20000.0)
  - sgt1922 p.323 (f347) product_trade Maïs import value: average 1913-1917: cells give 2235799.2, printed 2289199 (difference 53399.8)
  - sgt1922 p.323 (f347) product_trade Maïs import value: average 1913-1922: cells give 5631493.6, printed 5658193 (difference 26699.4)
  - sgt1922 p.323 (f347) product_trade Pois chiches export value: average 1913-1917: cells give 43480.8, printed 43479 (difference -1.8)
  - sgt1922 p.331 (f355) product_trade Dattes dégla export quantity: average 1913-1922: cells give 13359.8, printed 6360 (difference -6999.8)
  - sgt1922 p.331 (f355) product_trade Figues export value: average 1918-1922: cells give 10220.2, printed 10202 (difference -18.2)
  - sgt1922 p.331 (f355) product_trade Figues export value: average 1913-1922: cells give 9101.2, printed 9092 (difference -9.2)
  - sgt1922 p.331 (f355) product_trade Amandes export value: average 1918-1922: cells give 1489708.6, printed 1489701 (difference -7.6)
  - sgt1922 p.331 (f355) product_trade Amandes export value: average 1913-1922: cells give 954915.2, printed 954911 (difference -4.2)
  - sgt1922 p.331 (f355) product_trade Graine de lin export value: average 1913-1922: cells give 881064.7, printed 891065 (difference 10000.3)
  - sgt1922 p.337 (f361) product_trade Huile d'olive (y compris les colis postaux) export value: average 1913-1917: cells give 16978410.2, printed 16984410 (difference 5999.8)
  - sgt1922 p.337 (f361) product_trade Huile d'olive (y compris les colis postaux) export value: average 1913-1922: cells give 31425714.6, printed 11428715 (difference -19996999.6)
  - sgt1922 p.339 (f363) product_trade Bois import quantity: average 1918-1922: cells give 308863.8, printed 247825 (difference -61038.8)
  - sgt1922 p.339 (f363) product_trade Bois import quantity: average 1913-1922: cells give 303290.9, printed 272771 (difference -30519.9)
  - sgt1922 p.339 (f363) product_trade Bois export quantity: average 1918-1922: cells give 56293.2, printed 56289 (difference -4.2)
  - sgt1922 p.339 (f363) product_trade Bois export quantity: average 1913-1922: cells give 70680.0, printed 70678 (difference -2.0)
  - sgt1922 p.339 (f363) product_trade Alfa export quantity: average 1913-1922: cells give 289663.5, printed 289634 (difference -29.5)
  - sgt1922 p.339 (f363) product_trade Henné export quantity: average 1918-1922: cells give 1144.8, printed 1745 (difference 600.2)
  - sgt1922 p.341 (f365) product_trade Bois import value: average 1913-1922: cells give 7530959.8, printed 7515959 (difference -15000.8)
  - sgt1922 p.341 (f365) product_trade Liège export value: average 1913-1917: cells give 1071096.2, printed 1191096 (difference 119999.8)
  - sgt1922 p.341 (f365) product_trade Liège export value: average 1918-1922: cells give 1429577.0, printed 1409637 (difference -19940.0)
  - sgt1922 p.341 (f365) product_trade Liège export value: average 1913-1922: cells give 1250336.6, printed 1310367 (difference 60030.4)
  - sgt1922 p.341 (f365) product_trade Ecorces à tan export value: average 1918-1922: cells give 704999.8, printed 704989 (difference -10.8)
  - sgt1922 p.341 (f365) product_trade Ecorces à tan export value: average 1913-1922: cells give 629584.2, printed 629579 (difference -5.2)
  - sgt1922 p.347 (f371) product_trade Houille import quantity: average 1918-1922: cells give 1275465.2, printed 1258275 (difference -17190.2)
  - sgt1922 p.347 (f371) product_trade Houille import quantity: average 1913-1922: cells give 1371970.4, printed 1363375 (difference -8595.4)
  - sgt1922 p.347 (f371) product_trade Essence import quantity: average 1913-1917: cells give 15101.6, printed 17102 (difference 2000.4)
  - sgt1922 p.347 (f371) product_trade Essence import quantity: average 1913-1922: cells give 26230.5, printed 27230 (difference 999.5)
  - sgt1922 p.347 (f371) product_trade Huiles lourdes et résidus de pétrole import quantity: average 1918-1922: cells give 25914.6, printed 23648 (difference -2266.6)
  - sgt1922 p.347 (f371) product_trade Huiles lourdes et résidus de pétrole import quantity: average 1913-1922: cells give 23712.8, printed 22579 (difference -1133.8)
  - sgt1922 p.347 (f371) product_trade Houille import value: average 1918-1922: cells give 28228415.4, printed 28228412 (difference -3.4)
  - sgt1922 p.347 (f371) product_trade Houille import value: average 1913-1922: cells give 18529237.5, printed 18529236 (difference -1.5)
  - sgt1922 p.347 (f371) product_trade Huiles de pétrole raffinées import value: average 1918-1922: cells give 4834921.8, printed 4835922 (difference 1000.2)
  - sgt1922 p.347 (f371) product_trade Huiles lourdes et résidus de pétrole import value: average 1918-1922: cells give 3478275.8, printed 3478076 (difference -199.8)
  - sgt1922 p.351 (f375) product_trade Minerai de fer import quantity: average 1913-1917: cells give 32490.8, printed 32591 (difference 100.2)
  - sgt1922 p.351 (f375) product_trade Minerai de plomb import quantity: average 1918-1922: cells give 27482.0, printed 25482 (difference -2000.0)
  - sgt1922 p.351 (f375) product_trade Minerai de plomb import quantity: average 1913-1922: cells give 20297.6, printed 19298 (difference -999.6)
  - sgt1922 p.351 (f375) product_trade Minerai de plomb export quantity: average 1918-1922: cells give 70643.2, printed 70653 (difference 9.8)
  - sgt1922 p.351 (f375) product_trade Minerai de plomb export quantity: average 1913-1922: cells give 192585.1, printed 192590 (difference 4.9)
  - sgt1922 p.351 (f375) product_trade Phosphates export value: average 1918-1922: cells give 77306466.6, printed 77288467 (difference -17999.6)
  - sgt1922 p.351 (f375) product_trade Phosphates export value: average 1913-1922: cells give 53248777.0, printed 53239777 (difference -9000.0)
  - sgt1922 p.351 (f375) product_trade Minerai de fer export value: average 1913-1917: cells give 6599286.0, printed 6590285 (difference -9001.0)
  - sgt1922 p.351 (f375) product_trade Minerai de fer export value: average 1918-1922: cells give 13096632.4, printed 13097232 (difference 599.6)
  - sgt1922 p.351 (f375) product_trade Minerai de fer export value: average 1913-1922: cells give 9847959.2, printed 9848259 (difference 299.8)
  - sgt1922 p.351 (f375) product_trade Minerai de plomb import value: average 1918-1922: cells give 1427354.4, printed 1427356 (difference 1.6)
  - sgt1922 p.351 (f375) product_trade Minerai de plomb import value: average 1913-1922: cells give 890253.8, printed 890255 (difference 1.2)
  - sgt1922 p.355 (f379) product_trade Plombs import value: average 1918-1922: cells give 409924.8, printed 410025 (difference 100.2)
  - sgt1922 p.355 (f379) product_trade Plombs import value: average 1913-1922: cells give 283675.5, printed 283726 (difference 50.5)
  - sgt1922 p.357 (f381) product_trade Sel marin export quantity: average 1913-1917: cells give 422074.2, printed 522074 (difference 99999.8)
  - sgt1922 p.359 (f383) product_trade Superphosphate de chaux export value: average 1913-1922: cells give 427407.7, printed 427428 (difference 20.3)
  - sgt1922 p.361 (f385) product_trade Tissus de coton import quantity: average 1918-1922: cells give 33643.8, printed 33614 (difference -29.8)
  - sgt1922 p.361 (f385) product_trade Sacs de jute import value: average 1913-1917: cells give 2498900.2, printed 2898901 (difference 400000.8)
  - sgt1922 p.361 (f385) product_trade Sacs de jute import value: average 1913-1922: cells give 6479964.8, printed 6679965 (difference 200000.2)
  - sgt1922 p.361 (f385) product_trade Tissus de coton import value: average 1918-1922: cells give 71718262.4, printed 71778262 (difference 59999.6)
  - sgt1922 p.361 (f385) product_trade Tissus de coton export value: average 1913-1917: cells give 442263.8, printed 442268 (difference 4.2)
  - sgt1922 p.361 (f385) product_trade Tissus de coton export value: average 1913-1922: cells give 650958.1, printed 650960 (difference 1.9)
  - sgt1922 p.367 (f391) product_trade Peaux tannées ou mégissées import value: average 1918-1922: cells give 7199752.4, printed 7139752 (difference -60000.4)
  - sgt1922 p.367 (f391) product_trade Peaux tannées ou mégissées import value: average 1913-1922: cells give 4503196.2, printed 4473196 (difference -30000.2)
  - sgt1922 p.367 (f391) product_trade Peaux tannées ou mégissées export value: average 1918-1922: cells give 461397.0, printed 461417 (difference 20.0)
  - sgt1922 p.367 (f391) product_trade Peaux tannées ou mégissées export value: average 1913-1922: cells give 266579.1, printed 266589 (difference 9.9)
  - sgt1922 p.371 (f395) product_trade Machines pour l'agriculture import quantity: average 1918-1922: cells give 15049.8, printed 17050 (difference 2000.2)
  - sgt1922 p.371 (f395) product_trade Machines pour l'agriculture import quantity: average 1913-1922: cells give 13154.1, printed 14154 (difference 999.9)
  - sgt1922 p.371 (f395) product_trade Ouvrages en métaux export quantity: average 1918-1922: cells give 5771.0, printed 4771 (difference -1000.0)
  - sgt1922 p.371 (f395) product_trade Ouvrages en métaux export quantity: average 1913-1922: cells give 6443.5, printed 5944 (difference -499.5)
  - sgt1922 p.373 (f397) product_trade Machines pour l'agriculture import value: average 1913-1917: cells give 978385.4, printed 978425 (difference 39.6)
  - sgt1922 p.373 (f397) product_trade Machines pour l'agriculture import value: average 1913-1922: cells give 3972285.9, printed 3972306 (difference 20.1)
  - sgt1922 p.373 (f397) product_trade Machines dynamo-électriques import value: average 1913-1917: cells give 123615.8, printed 123216 (difference -399.8)
  - sgt1922 p.373 (f397) product_trade Machines dynamo-électriques import value: average 1913-1922: cells give 544685.1, printed 544485 (difference -200.1)
  - sgt1922 p.377 (f401) product_trade Ouvrages de sparterie export quantity: average 1918-1922: cells give 11418.2, printed 11402 (difference -16.2)
  - sgt1922 p.377 (f401) product_trade Ouvrages de sparterie export quantity: average 1913-1922: cells give 14631.0, printed 14623 (difference -8.0)
  - sgt1922 p.377 (f401) product_trade Savons import value: average 1913-1917: cells give 1228033.8, printed 1228044 (difference 10.2)
  - sgt1922 p.377 (f401) product_trade Savons import value: average 1913-1922: cells give 2229113.5, printed 2229119 (difference 5.5)
  - sgt1922 p.377 (f401) product_trade Ouvrages de sparterie import value: average 1918-1922: cells give 54641.8, printed 54821 (difference 179.2)
  - sgt1922 p.377 (f401) product_trade Ouvrages de sparterie import value: average 1913-1922: cells give 27495.0, printed 27585 (difference 90.0)
  - sgt1922 p.377 (f401) product_trade Ouvrages de sparterie export value: average 1918-1922: cells give 1473625.8, printed 1474426 (difference 800.2)
  - sgt1922 p.377 (f401) product_trade Ouvrages de sparterie export value: average 1913-1922: cells give 1059379.6, printed 1059780 (difference 400.4)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: derived_from_totals: 6, illegible: 1.

  - sgt1922 p.310 1916 animal / animal_spoils / peaux_brutes / import / quantity / Quint = 384 (derived_from_totals)
  - sgt1922 p.330 1916 vegetal / fruits_seeds / dattes_communes / import / quantity / quint. = 6467 (derived_from_totals)
  - sgt1922 p.338 1916 vegetal / other_vegetal / vins_ordinaires / export / quantity / hectol. = 47837 (derived_from_totals)
  - sgt1922 p.370 1916 manufactures / metal_goods / machines_dynamo_electriques / import / quantity / quint = 90 (derived_from_totals)
  - sgt1922 p.370 1916 manufactures / metal_goods / machines_outils / import / quantity / quint = 554 (derived_from_totals)
  - sgt1922 p.317 1920 animal / fisheries / poissons_secs_sales_ou_fumes / export / value / francs = NA (illegible)
  - sgt1922 p.323 1922 vegetal / cereals / pommes_de_terre / import / value / francs = 5008155 (derived_from_totals)

## Image versus OCR

- Read cell by cell on the page images (64 printings): sgt1922 f326, sgt1922 f327, sgt1922 f326, sgt1922 f327, sgt1922 f334, sgt1922 f335, sgt1922 f334, sgt1922 f335, sgt1922 f336, sgt1922 f337, sgt1922 f336, sgt1922 f337, sgt1922 f340, sgt1922 f341, sgt1922 f340, sgt1922 f341, sgt1922 f344, sgt1922 f345, sgt1922 f346, sgt1922 f347, sgt1922 f354, sgt1922 f355, sgt1922 f354, sgt1922 f355, sgt1922 f360, sgt1922 f361, sgt1922 f360, sgt1922 f361, sgt1922 f362, sgt1922 f363, sgt1922 f364, sgt1922 f365, sgt1922 f370, sgt1922 f371, sgt1922 f370, sgt1922 f371, sgt1922 f374, sgt1922 f375, sgt1922 f374, sgt1922 f375, sgt1922 f378, sgt1922 f379, sgt1922 f378, sgt1922 f379, sgt1922 f380, sgt1922 f381, sgt1922 f382, sgt1922 f383, sgt1922 f384, sgt1922 f385, sgt1922 f384, sgt1922 f385, sgt1922 f390, sgt1922 f391, sgt1922 f390, sgt1922 f391, sgt1922 f394, sgt1922 f395, sgt1922 f396, sgt1922 f397, sgt1922 f400, sgt1922 f401, sgt1922 f400, sgt1922 f401.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
