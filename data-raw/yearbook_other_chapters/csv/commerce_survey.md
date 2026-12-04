# Commerce chapter: survey of sgt1922, sgt1923, sgt1924

Chapter XII *Commerce et navigation*, volume `bpt6k9105649x`. Views confirmed on the page images: sgt1922
f281 (chapter title) to f436 (blank), f437 = chapter XIII Colonisation; sgt1923 f771 to f926 (f927 =
Colonisation); sgt1924 f1275 to f1430 (blank; f1431 = Colonisation). The three editions have the same layout
view for view (offsets +490 and +994 from sgt1922; checked on contact sheets and Gallica OCR word counts per
view). Pages are upright; most tables run across two-page spreads (even view = row headings + first years, odd
view = remaining years and, from c) on, the averages "Moyenne des années"). Each edition covers the last ten
years (1913-1922, 1914-1923, 1915-1924), so every yearly series falls under SPEC_ADDENDUM rule 4.

## Views (sgt1922 numbering; add 490 for sgt1923, 994 for sgt1924)

| views | content | layout, approx. cells per edition | proposed CSV |
|---|---|---|---|
| 281 | chapter title | – | – |
| 282-283 | Renseignements généraux: a) Mouvement global des importations et des exportations; b) Résumé ... par classe de produits (valeur en francs) | 3 + 12 lines x 10 years, ~150 | `commerce_trade_by_class` (**done**; a) used as check) |
| 284-287 | c) Résumé des importations et des exportations par catégorie de produits (valeur en francs): ~31 nomenclature categories x import/export, 10 years + 3 five-year averages | ~800 | `commerce_trade_by_category` (**done**) |
| 288-289 | d) Classement des produits par pays de provenance et de destination: by class, France et Algérie vs l'Étranger et colonies françaises, import/export, 10 years | ~400 | `commerce_trade_by_origin_group` (**done**) |
| 290-293 | e) Résumé des relations commerciales avec les différents pays (valeur en francs): ~35 countries x import/export, 10 years + 3 averages | ~900 | `commerce_trade_by_country` |
| 294-295 | f) Droits (de douane) perçus, by product category, 10 years + averages, francs with centimes | ~450 | `commerce_customs_duties` (**done**) |
| 296-297 | droits de sortie: export duties by product (animals, hides, olive oil, alfa, sponges, colis postaux, taxes ...), 10 years + averages | ~350 | `commerce_export_duties` (**done**) |
| 298-305 | Relations commerciales avec les principaux pays (1913-1922): FRANCE, a) importations, b) exportations, quantity (with unit column) and value by product line, 10 years | ~2400 | `commerce_country_products` |
| 306-309 | same, ALGÉRIE | ~1500 | idem |
| 310-313 | same, ANGLETERRE | ~1000 | idem |
| 314-317 | same, ITALIE | ~1600 | idem |
| 318-321 | same, ÉTATS-UNIS | ~800 | idem |
| 322-325 | same, BELGIQUE | ~700 | idem |
| 326-403 | Commerce des principaux produits (1913-1922): per product (livestock by species, hides, wool, eggs, fish, cereals and flours, pulses, dates, olive oil, alfa, cork, minerals: phosphates, iron, lead, zinc ore; metals; manufactures: sacks, chéchias, machines, soap, sparterie ...): import/export quantity and value by year (left page) and by country of provenance/destination for the last three years (boxed sub-tables) | ~78 views, ~15000 | `commerce_product_trade` and `commerce_product_trade_by_country` |
| 404-407 | Consommation: animals slaughtered by commune (boeufs/vaches, veaux, moutons, chèvres, porcs, chameaux, autres), one year | ~500 | `commerce_slaughter_by_commune` |
| 408-409 | Céréales: a) importation/exportation by campaign 1912-13 to 1921-22 with balance (7 products), 10 campaigns + 3 averages | ~260 | `commerce_cereals_balance` (**done**) |
| 410-411 | Céréales: b) stocks (production, commercial campaign, seed, consumption) 1913-1921; c) consommation moyenne 1912-1921 | ~100 | `commerce_cereals_stocks` (**done**) |
| 412-415 | same for olive oil (huile d'olive) and wine (vins) | ~150 | `commerce_oil_wine_balance` (**done**) |
| 416-421 | Mercuriales: monthly prices at Tunis (meat by cut, hides, wool, eggs, cereals, pulses, olive oil ...), minimum/maximum/average | ~2500 | `commerce_prices` |
| 422-424 | Magasins généraux: mouvement des marchandises, Tunis and Sousse (existing, entries, exits, remaining; quantity and value) | ~400 | `commerce_bonded_warehouses` |
| 425-426 | Poids et mesures: vérification by circonscription, and c) résultats généraux 1913-1922 | ~300 | `commerce_weights_measures` (**done**) |
| 427 | Laboratoire de chimie: analyses by nature of sample and service | ~300 | `commerce_chemistry_lab` (**done**) |
| 428-429 | Navigation: a) mouvement des navires par port (21 ports): entries / exits / combined: ships, tonnage, goods, passengers, livestock | ~350 | `commerce_navigation_by_port` |
| 430-431 | b) by flag (pavillon; steam/sail), same measures | ~400 | `commerce_navigation_by_flag` |
| 432 | c) sur le littoral: ships, goods (tonnes), passengers, entries and exits, 1913-1922 | ~60 | `commerce_navigation_yearly` |
| 433 | d) Cabotage: weight of cargo by port of dispatch and destination | ~60 | `commerce_cabotage` |
| 434-435 | Pêches maritimes: by type of fishing and flag (Tunisian, Italian, French, Greek, Sicilian-Maltese): boats, tonnage, crews; recapitulation and catch (kg, francs) | ~150 | `commerce_fisheries` |
| 436 | blank | – | – |

## Work plan and status

Order: yearly summaries and by-country tables first (282-297), then navigation (428-435), then the
country-by-product tables (298-325), the principal-products section (326-403), and the remaining
consumption / prices / warehouses / weights pages.

| CSV | status | views read |
|---|---|---|
| `commerce_trade_by_class` | **done**, sgt1922-1924, 96 rows | f282-283, f772-773, f1276-1277, every cell read on native-resolution crops (img: all) |
| `commerce_trade_by_category` | **done**, sgt1922-1924, 768 rows | f284-287, f774-777, f1278-1281, every cell read on native-resolution crops (img: all); gutter cells `?` (sgt1923 1918: 21 lines; sgt1924 1918: all lines, 1919: 11 lines), stored from the latest legible printing |
| `commerce_trade_by_origin_group` | **done**, sgt1922-1924, 192 rows | f288-289, f778-779, f1282-1283, every cell read on native-resolution crops (img: all); gutter cells `?` (sgt1922 1918 France-Algérie: mineral export, TOTAL; sgt1923 1919 France-Algérie: all lines) |
| `commerce_trade_by_country` | **done**, sgt1922-1924, 696 rows | f290-293, f780-783, f1284-1287, every cell read on native-resolution crops (img: all), each printing independently; gutter cells `?` (sgt1922 1916 most lines, sgt1923 1917 f782 6 lines and 1918 larger values), stored from the latest legible printing |
| `commerce_customs_duties` | **done**, sgt1922-1924, 420 rows | f294-295, f784-785, f1288-1289, every cell read on native-resolution crops (img: all), each printing independently; gutter cells `?` (sgt1922 1917: 3 lines + TOTAL, 1916 one line + TOTAL; sgt1923 1918: 29 lines + TOTAL) |
| `commerce_export_duties` | **done**, sgt1922-1924, 452 rows | f296-297, f786-787, f1290-1291, every cell read on native-resolution crops (img: all); sgt1924 prints 40 lines (26 earlier); gutter cells `?` (sgt1922 1916 TOTAL; sgt1923 1917 all non-zero lines, 1918 five lines + TOTAL) |
| `commerce_navigation_by_port` | **done**, sgt1922-1924, 630 rows | f428-429, f918-919, f1422-1423, every cell read on native-resolution crops (img: all), each printing independently; 4 misprinted cells flagged `total_mismatch` |
| `commerce_navigation_by_flag` | **done**, sgt1922-1924, 980 rows | f430-431, f920-921, f1424-1425, every cell read on native-resolution crops (img: all); 6 sgt1922 cells flagged `total_mismatch` |
| `commerce_navigation_yearly` | **done**, 1913-1924, 72 rows | f432, f922, f1426, every cell read on native-resolution crops (img: all); one overlap difference (1923 exits goods, sgt1923 misprint) |
| `commerce_cabotage` | **done**, sgt1922-1924, 150 rows | f433, f923, f1427, every cell read on native-resolution crops (img: all) |
| `commerce_fisheries` | **done**, sgt1922-1924, 252 rows | f434-435, f924-925, f1428-1429, every cell read on native-resolution crops (img: all); Greek crews in the gutter |
| `commerce_slaughter_by_commune` | **done**, sgt1922-1924, 1298 rows | f404-407, f894-897, f1398-1401, every cell read on native-resolution crops (img: all), each printing independently; 21 failed checks (printed totals), explained in the notes; sgt1924 Tunis/Tozeur bœufs realigned |
| `commerce_cereals_balance` | **done**, sgt1922-1924, 252 rows | f408-409, f898-899, f1402-1403, every cell read on native-resolution crops (img: all), each printing independently; gutter cells `?` (sgt1922 1915-16 maize, sgt1923 1916-17 all lines, sgt1923 flour export 1914-15 ink blot); 4 balances `total_mismatch` (located by the printed averages), 1 `row_realigned` |
| `commerce_cereals_stocks` | **done**, sgt1922-1924, 258 rows | f410-411, f900-901, f1404-1405, every cell read on native-resolution crops (img: all), each printing typed separately; sgt1923 prints harvest 1922 as "1923" (misprint); 6 failed identities (oats 1916, 1919 in each edition) and 1 failed average (sgt1923 maize, flagged `total_mismatch`), explained in the notes |
| `commerce_oil_wine_balance` | **done**, sgt1922-1924, 156 rows | f412-415, f902-905, f1406-1409, every cell read on native-resolution crops (img: all), each printing typed separately; 10 failed checks (oil 1919 and wine 1916 remaining, in each edition; sgt1922 wine c) total; three sgt1923 oil averages), explained in the notes |
| `commerce_prices` | **done**, sgt1922-1924, 4032 rows | f416-421, f906-911, f1410-1415, every cell read on native-resolution crops (img: all), each printing typed separately; content differs by edition (sgt1922 only: live veal, eggs, chickpeas, wine per hl); 15 gutter cells `illegible` (sgt1923); 11 failed min <= avg <= max checks, explained in the notes; 2 cells with the hundreds digit missing flagged `total_mismatch` |
| `commerce_bonded_warehouses` | **done**, sgt1922-1924, 1040 rows | f422-424, f912-914, f1416-1418, every cell read on native-resolution crops (img: all), each printing typed separately from its own images; TOTAL column and TOTAUX checks only; 62 failed checks (misprints and the sgt1923 Sousse TOTAL omitting the stock), explained in the notes; 6 cells flagged `total_mismatch` |
| `commerce_weights_measures` | **done**, sgt1922-1924, 368 rows | f425-426, f915-916, f1419-1420, every cell read on native-resolution crops (img: all), each printing typed separately from its own images; c) 1913-1924 by rule 4 (198 cells compared, no differences); 5 failed checks, 2 cells flagged `total_mismatch`, explained in the notes |
| `commerce_chemistry_lab` | **done**, sgt1922-1924, 842 rows | f427, f917, f1421, every cell read on native-resolution crops (img: all), each printing typed separately; sample list and service columns differ by edition (no Contributions column in sgt1924); 11 failed checks, 4 cells flagged `total_mismatch`, explained in the notes |
| `commerce_country_products` | **done**: sgt1922, sgt1923, sgt1924, all six countries, imports and exports, 8276 rows (1913-1924) | f298-325, f788-815, f1292-1319 read on native-resolution crops; 11384 overlap comparisons, 24 misreadings corrected, 7 genuine reprint differences listed; 207 failed TOTAUX checks explained in the notes; 3 cells `total_mismatch`, 312 last-year quantities `illegible` (gutter) |
| `commerce_product_trade` | **sgt1922 done** (f326-403), 2920 rows; sgt1923 (f816-893) and sgt1924 (f1320-1397) to do | every cell read on native-resolution crops (img: all), 1916 (gutter) on joined crops of the two facing views; 874 checks (printed averages and TOTAL lines), 112 failed, each explained in a comment of `transcribed/commerce_sgt1922.txt`; 7 cells flagged (6 `derived_from_totals`, 1 `illegible`) |
| `commerce_product_trade_by_country` | **sgt1922 done** (f326-403), 7720 rows; sgt1923 and sgt1924 to do | every cell read on native-resolution crops (img: all); 2760 checks (sum of countries = TOTAL, TOTAL = a) quantity), 81 failed, each explained in the transcription; 1 cell `total_mismatch`; compared, for information only, with `commerce_country_products` |
| all others listed above | to do | – |

### Principal products, sgt1922 f326-403 (survey)

Each product group fills two to six spreads (even view = left page, odd view = right page): a) quantities,
UNITÉS column, 1913-1916 on the even view and 1917-1922 + *Moyenne des années* 1913-1917, 1918-1922, 1913-1922
on the odd view; b) values in francs, same layout (no unit column); c) one box per product, imports by
*pays de provenance* on the even view and exports by *pays de destination* on the odd view, ten years
1913-1922 with a TOTAL line, quantities only, unit in the box heading; *Néant* boxes print » throughout.
The 1916 column of a) and b) lies in the gutter of the even view. No nomenclature number is printed.
Groups and views: Animaux vivants f326-333; Dépouilles d'animaux f334-337; Produits animaux f336-339;
Pêches f340-343; Céréales et farineux alimentaires f344-353; Fruits et graines f354-359; Huiles végétales
f360-363; Autres produits végétaux f362-369; Combustibles minéraux f370-373; Produits miniers (phosphates,
minerais de fer, de plomb, de zinc) f374-377; Métaux (fers, plombs, zinc) f378-381; Produits chimiques (sel
marin, superphosphate de chaux; a) on f380-381, b) c) on f382-383; the Sel marin export values are printed
as *Valeurs rectifiées*); Tissus (lin/chanvre/ramie, jute, sacs de jute, coton, laine, fez/chéchias) f384-391;
Peaux et pelleterie f390-395; Ouvrages en métaux (four kinds of machines and ouvrages en métaux) f394-401;
Autres produits fabriqués (savons, ouvrages de sparterie) f400-403. A group's a) b) often start below the
last c) boxes of the previous group on the same view. sgt1923 (+490) and sgt1924 (+994) are expected to repeat
the layout with the years shifted; check before transcribing.

## Image reading

`commerce_trade_by_class`: every cell of every printing (sgt1922 f282|f283, sgt1923 f772|f773, sgt1924
f1276|f1277) read on native-resolution crops; the OCR was not used for these values. The overlapping years
were read independently on each printing.

`commerce_trade_by_category`: every cell of every printing (sgt1922 f284-287, sgt1923 f774-777, sgt1924
f1278-1281) read on native-resolution crops; the five-year averages were read only where needed to locate the
misprints behind failing totals (not stored). The fourth year of each spread lies in the gutter (see the notes).
The sgt1923 and sgt1924 lines were re-typed in full from their own page images (f774-777, f1278-1281),
without reference to the sgt1922 transcription; differences only in gutter legibility (see the notes).

`commerce_trade_by_origin_group`: every cell of every printing (sgt1922 f288|f289, sgt1923 f778|f779,
sgt1924 f1282|f1283) read on native-resolution crops, each printing independently; OCR not used.

`commerce_trade_by_country`: every cell of every printing (sgt1922 f290-293, sgt1923 f780-783, sgt1924
f1284-1287) read on native-resolution crops, each printing typed from its own image; the printed averages were
transcribed as check columns (not stored). OCR not used.

`commerce_customs_duties` and `commerce_export_duties`: every cell of every printing (sgt1922 f294-297, sgt1923 f784-787, sgt1924 f1288-1291) read on native-resolution crops, each printing typed from its own image; the printed averages were read only to try to locate failing totals (not stored). OCR not used.

`commerce_prices`: every cell of every printing (sgt1922 f416-421, sgt1923 f906-911, sgt1924 f1410-1415) read on native-resolution crops, each printing typed from its own images; gutter columns read on both facing pages; Gallica OCR used only as a cross-check.

`commerce_weights_measures` and `commerce_chemistry_lab`: every cell of every printing (sgt1922 f425-427, sgt1923 f915-917, sgt1924 f1419-1421) read on native-resolution crops, each printing typed from its own images; cells behind failing checks re-read on zoomed crops. OCR not used.

`commerce_product_trade` and `commerce_product_trade_by_country` (sgt1922 f326-403): every cell read on
native-resolution crops, 0.75x-1x for the bodies and 1.6x-4x for every cell behind a failing check; the 1916
gutter column read on joined crops of both facing views. The printed averages and TOTAL lines are transcribed
as check columns only. OCR not used.
