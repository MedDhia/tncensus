# Pêches maritimes par nationalité et par genre de pêche

*Sea fisheries, by nationality and type of fishing.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 156, f146; sgt1914 (`bc6p06z32vj`): p. 243, f198; sgt1915 (`bc6p06xjjwk`): p. 321, f171; sgt1916 (`bc6p06xk9vb`): p. 329, f176; sgt1917 (`bc6p06xm9zn`): p. 341, f181; sgt1918 (`bc6p06xkhhr`): p. 325, f173; sgt1919 (`bc6p06x1hp2`): p. 367, f194; sgt1920 (`bc6p06xn9c2`): p. 396, f210; sgt1921 (`bc6p06x1hnq`): p. 410, f216; sgt1922 (`bpt6k9105649x`): p. 410, f434; sgt1923 (`bpt6k9105649x`): p. 422, f924; sgt1924 (`bpt6k9105649x`): p. 438, f1428; sgt1925 (`bpt6k9105650k`): p. 472, f496; sgt1926 (`bpt6k9105650k`): p. 442, f1006; sgt1927 (`bpt6k91056510`): p. 440, f468; sgt1928 (`bpt6k91056510`): p. 444, f996; sgt1929 (`bpt6k9105652d`): p. 446, f474; sgt1930 (`bpt6k9105652d`): p. 452, f1010; sgt1931 (`bc6p06z32h3`): p. 456, f359; sgt1932 (`bc6p06xpg03`): p. 446, f237; sgt1933 (`bc6p06xpt1j`): p. 272, f149; sgt1935 (`bpt6k9105653t`): p. 268, f288; sgt1936 (`bpt6k91056547`): p. 158, f169; sgt1937 (`bc6p06xjj40`): p. 142, f74; sgt1938 (`bc6p06xkf8q`): p. 144, f75; sgt1939 (`bpt6k9105739w`): p. 142, f148.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 2059. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1936, 1937, 1938, 1939.

Units: boats, tonneaux de jauge, persons, kg, francs, as printed. value_type: count (catch in kg and francs).

Selection: each edition prints a single year; no overlap.

## Columns

- `census`: edition (each edition prints one year, its reference year)
- `table_id`: `fisheries` (Pêches maritimes par nationalité et par genre de pêche)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the movement (not printed in the heading; the reference year of the edition, confirmed by c) sur le littoral)
- `fishing_type_fr`: genre de pêche as printed
- `ship_flag`: nationality of the boats (`tunisia`, `italy`, `france`, `greece`, `anglo_maltese`); `all` for foot fishers and the catch, printed for all nationalities together
- `ship_flag_fr`: as printed (empty for `all`)
- `measure`: `boats`, `tonnage`, `crew`, `foot_fishers`, `catch_weight`, `catch_value`
- `measure_fr`: column as printed
- `unit`: `boats`, `tons register`, `persons`, `kg`, `francs`
- `value`: as printed (» stored as 0; empty when the francs were not yet received)
- `flag`: empty, `not_applicable` (value not yet received, footnote) or `total_mismatch` (see notes)

Sea fisheries by type of fishing and nationality of the boats: boats, register tonnage and crews for Tunisian, Italian, French, Greek and Anglo-Maltese boats; foot fishers (pêcheurs à pied) and the catch in kilograms and francs, printed for all nationalities together (`ship_flag` = `all`). The *Récapitulation* columns and the TOTAUX line are not stored; they were used as checks (nationalities = récapitulation on every line; lines = TOTAUX).

Types of fishing as printed: sgt1922 prints four lines (Sardines, Anchois, Allaches; Pêches en mer et dans les lacs; Éponges; Thonaires); sgt1923-1927 split sea and lake fishing (printed *Pêche en mer* and *— dans les lacs*, typed *Pêche dans les lacs*; sgt1926 adds *(Non portés au Titre III)* to the sardines line). No English translation is attempted.

Year: not printed; the reference year of each edition (1922 to 1927), as for the navigation tables. No overlap between editions.

Missing values: sgt1922 prints `(1)` for the francs of sea/lake fishing, of the thonaires and of the total, with the footnote *Au moment de mettre sous presse ces renseignements ne nous sont pas encore parvenus*: stored empty with `not_applicable`. sgt1923 prints » » for the catch of *Pêche en mer* (stored 0 as printed, though evidently not reported). sgt1924-1927: the kg of *Pêche en mer* carries the footnote *A l'exception des ports de : Hammamet, Monastir, Mahdia*.

Gutter: the Greek crews column lies against the binding on the left page; every cell was read on the native-resolution crop (cut digits repeated at the edge of the right page) and equals the récapitulation minus the other nationalities.

Explanation of the failed checks (sgt1926 only; sgt1922-1925 and sgt1927 pass every check; cells re-read on zoomed crops of f1006-1007): the French tonnage of *Pêche en mer* is clearly printed 34, while the récapitulation (5.244) and the French TOTAUX (121) both imply 94: flagged `total_mismatch` (printed value kept); this accounts for the récapitulation and TOTAUX tonnage failures. The boats récapitulation of *Pêche en mer* (2.943) and of the TOTAUX (4.114) exceed the nationalities (2.940, 4.111) by 3; every boats cell stands as printed, not located.

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 901; passed: 825; failed: 76.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.156 (f146) fisheries francs: lines vs Totaux: cells give 6865100, printed 6835100 (difference -30000)
  - sgt1914 p.243 (f198) fisheries kg: lines vs Totaux: cells give 6656600, printed 56600 (difference -6600000)
  - sgt1915 p.321 (f171) fisheries IT.ships: lines vs Totaux: cells give 1471, printed 871 (difference -600)
  - sgt1915 p.321 (f171) fisheries R.ships: lines vs Totaux: cells give 2903, printed 2912 (difference 9)
  - sgt1915 p.321 (f171) fisheries francs: lines vs Totaux: cells give 4820770, printed 4820710 (difference -60)
  - sgt1915 p.321 (f171) fisheries Éponges: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 1229, printed 620 (difference -609)
  - sgt1917 p.341 (f181) fisheries IT.tonnage: lines vs Totaux: cells give 2338, printed 2333 (difference -5)
  - sgt1917 p.341 (f181) fisheries FR.ships: lines vs Totaux: cells give 28, printed 11 (difference -17)
  - sgt1917 p.341 (f181) fisheries FR.tonnage: lines vs Totaux: cells give 74, printed 91 (difference 17)
  - sgt1917 p.341 (f181) fisheries FR.crew: lines vs Totaux: cells give 93, printed 64 (difference -29)
  - sgt1917 p.341 (f181) fisheries GR.ships: lines vs Totaux: cells give 12, printed 11 (difference -1)
  - sgt1917 p.341 (f181) fisheries GR.tonnage: lines vs Totaux: cells give 63, printed 62 (difference -1)
  - sgt1917 p.341 (f181) fisheries GR.crew: lines vs Totaux: cells give 195, printed 191 (difference -4)
  - sgt1917 p.341 (f181) fisheries AM.ships: lines vs Totaux: cells give 105, printed 89 (difference -16)
  - sgt1917 p.341 (f181) fisheries AM.tonnage: lines vs Totaux: cells give 136, printed 116 (difference -20)
  - sgt1917 p.341 (f181) fisheries AM.crew: lines vs Totaux: cells give 308, printed 291 (difference -17)
  - sgt1917 p.341 (f181) fisheries Pêche en mer et dans les lacs: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 1676, printed 1642 (difference -34)
  - sgt1917 p.341 (f181) fisheries Pêche en mer et dans les lacs: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 3239, printed 3235 (difference -4)
  - sgt1917 p.341 (f181) fisheries Totaux: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 5194, printed 5199 (difference 5)
  - sgt1917 p.341 (f181) fisheries Pêche en mer et dans les lacs: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew + foot: cells give 5445, printed 5395 (difference -50)
  - sgt1918 p.325 (f173) fisheries francs: lines vs Totaux: cells give 8125735, printed 8125705 (difference -30)
  - sgt1918 p.325 (f173) fisheries Pêches en mer et dans les lacs: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 5895, printed 6063 (difference 168)
  - sgt1918 p.325 (f173) fisheries Totaux: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 8724, printed 8892 (difference 168)
  - sgt1919 p.367 (f194) fisheries AM.crew: lines vs Totaux: cells give 220, printed 213 (difference -7)
  - sgt1919 p.367 (f194) fisheries Thonaires: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 727, printed 1002 (difference 275)
  - sgt1919 p.367 (f194) fisheries Pêches en mer et dans les lacs: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 6251, printed 6486 (difference 235)
  - sgt1919 p.367 (f194) fisheries Totaux: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 9031, printed 9548 (difference 517)
  - sgt1920 p.396 (f210) fisheries francs: lines vs Totaux: cells give 13810111, printed 13819116 (difference 9005)
  - sgt1920 p.396 (f210) fisheries Pêches en mer et dans les lacs: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 6559, printed 6801 (difference 242)
  - sgt1920 p.396 (f210) fisheries Thonaires: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 437, printed 925 (difference 488)
  - sgt1920 p.396 (f210) fisheries Totaux: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 10206, printed 10936 (difference 730)
  - sgt1926 p.442 (f1006) fisheries FR.tonnage: lines vs Totaux: cells give 61, printed 121 (difference 60)
  - sgt1926 p.442 (f1006) fisheries Pêche en mer: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 2940, printed 2943 (difference 3)
  - sgt1926 p.442 (f1006) fisheries Totaux: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 4111, printed 4114 (difference 3)
  - sgt1926 p.442 (f1006) fisheries Pêche en mer: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 5184, printed 5244 (difference 60)
  - sgt1930 p.452 (f1010) fisheries Thonaires: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 78, printed 39 (difference -39)
  - sgt1930 p.452 (f1010) fisheries Totaux: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 4081, printed 4042 (difference -39)
  - sgt1930 p.452 (f1010) fisheries Thonaires: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 1120, printed 560 (difference -560)
  - sgt1930 p.452 (f1010) fisheries Totaux: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 9794, printed 9234 (difference -560)
  - sgt1930 p.452 (f1010) fisheries Pêche dans les lacs: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 139, printed 119 (difference -20)
  - sgt1930 p.452 (f1010) fisheries Thonaires: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 490, printed 245 (difference -245)
  - sgt1930 p.452 (f1010) fisheries Totaux: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 14580, printed 14315 (difference -265)
  - sgt1934 p.268 (f147) fisheries TN.tonnage: lines vs Totaux: cells give 3925, printed 3926 (difference 1)
  - sgt1934 p.268 (f147) fisheries AM.crew: lines vs Totaux: cells give 171, printed 167 (difference -4)
  - sgt1934 p.268 (f147) fisheries Eponges: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 2233, printed 2234 (difference 1)
  - sgt1934 p.268 (f147) fisheries Sardines, anchois, allaches: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 663, printed 659 (difference -4)
  - sgt1935 p.268 (f288) fisheries kg: lines vs Totaux: cells give 7790350, printed 7790359 (difference 9)
  - sgt1935 p.268 (f288) fisheries francs: lines vs Totaux: cells give 23998449, printed 24058449 (difference 60000)
  - sgt1935 p.268 (f288) fisheries Pêche en mer: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 1606, printed 0 (difference -1606)
  - sgt1935 p.268 (f288) fisheries Thonaires: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 0, printed 40 (difference 40)
  - sgt1935 p.268 (f288) fisheries Pêche en mer: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 2961, printed 0 (difference -2961)
  - sgt1935 p.268 (f288) fisheries Eponges: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 2208, printed 2209 (difference 1)
  - sgt1935 p.268 (f288) fisheries Thonaires: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 0, printed 379 (difference 379)
  - sgt1935 p.268 (f288) fisheries Pêche en mer: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 6159, printed 0 (difference -6159)
  - sgt1935 p.268 (f288) fisheries Thonaires: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 0, printed 179 (difference 179)
  - sgt1936 p.158 (f169) fisheries Pêche de mer: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 2648, printed 0 (difference -2648)
  - sgt1936 p.158 (f169) fisheries Éponges: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 798, printed 2418550 (difference 2417752)
  - sgt1936 p.158 (f169) fisheries Thonaires: R.ships = TN.ships + IT.ships + FR.ships + GR.ships + AM.ships: cells give 0, printed 2879 (difference 2879)
  - sgt1936 p.158 (f169) fisheries Pêche de mer: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 4490, printed 0 (difference -4490)
  - sgt1936 p.158 (f169) fisheries Éponges: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 2491, printed 798 (difference -1693)
  - sgt1936 p.158 (f169) fisheries Thonaires: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + GR.tonnage + AM.tonnage: cells give 0, printed 48 (difference 48)
  - sgt1936 p.158 (f169) fisheries Pêche de mer: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 9199, printed 0 (difference -9199)
  - sgt1936 p.158 (f169) fisheries Éponges: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 2879, printed 2491 (difference -388)
  - sgt1936 p.158 (f169) fisheries Thonaires: R.crew = TN.crew + IT.crew + FR.crew + GR.crew + AM.crew: cells give 0, printed 448 (difference 448)
  - sgt1937 p.142 (f74) fisheries Thonaires: R.ships = TN.ships + IT.ships + FR.ships + OT.ships: cells give 0, printed 58 (difference 58)
  - sgt1937 p.142 (f74) fisheries Pêche de mer: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + OT.tonnage: cells give 3137, printed 3136.4 (difference -0.6)
  - sgt1937 p.142 (f74) fisheries Thonaires: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + OT.tonnage: cells give 0, printed 588 (difference 588)
  - sgt1937 p.142 (f74) fisheries Éponges: R.crew = TN.crew + IT.crew + FR.crew + OT.crew: cells give 2822, printed 2820 (difference -2)
  - sgt1937 p.142 (f74) fisheries Thonaires: R.crew = TN.crew + IT.crew + FR.crew + OT.crew: cells give 0, printed 516 (difference 516)
  - sgt1938 p.144 (f75) fisheries Pêche en mer (y compris thon et sardines): R.ships = TN.ships + IT.ships + FR.ships + OT.ships: cells give 2772, printed 2771 (difference -1)
  - sgt1938 p.144 (f75) fisheries Pêche en mer (y compris thon et sardines): R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + OT.tonnage: cells give 4636, printed 4836 (difference 200)
  - sgt1938 p.144 (f75) fisheries Eponges: R.crew = TN.crew + IT.crew + FR.crew + OT.crew: cells give 3067, printed 3107 (difference 40)
  - sgt1939 p.142 (f148) fisheries Pêche en mer: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + OT.tonnage: cells give 274, printed 0 (difference -274)
  - sgt1939 p.142 (f148) fisheries Éponges: R.tonnage = TN.tonnage + IT.tonnage + FR.tonnage + OT.tonnage: cells give 2583, printed 2682 (difference 99)
  - sgt1939 p.142 (f148) fisheries Pêche en mer: R.crew = TN.crew + IT.crew + FR.crew + OT.crew: cells give 10269, printed 10275 (difference 6)
  - sgt1939 p.142 (f148) fisheries Éponges: R.crew = TN.crew + IT.crew + FR.crew + OT.crew: cells give 2286, printed 2285 (difference -1)

- Overlapping printings: 90 cell comparisons with other editions printing the same cell; 53 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1934 / Sardines, anchois, allaches / tunisia / boats | sgt1934 | 39 | sgt1935 | 61 |
| 1934 / Sardines, anchois, allaches / tunisia / tonnage | sgt1934 | 69 | sgt1935 | 98 |
| 1934 / Sardines, anchois, allaches / tunisia / crew | sgt1934 | 325 | sgt1935 | 230 |
| 1934 / Sardines, anchois, allaches / italy / boats | sgt1934 | 64 | sgt1935 | 51 |
| 1934 / Sardines, anchois, allaches / italy / tonnage | sgt1934 | 844 | sgt1935 | 142 |
| 1934 / Sardines, anchois, allaches / italy / crew | sgt1934 | 247 | sgt1935 | 216 |
| 1934 / Sardines, anchois, allaches / france / boats | sgt1934 | 19 | sgt1935 | 22 |
| 1934 / Sardines, anchois, allaches / france / tonnage | sgt1934 | 42 | sgt1935 | 48 |
| 1934 / Sardines, anchois, allaches / france / crew | sgt1934 | 87 | sgt1935 | 112 |
| 1934 / Sardines, anchois, allaches / anglo_maltese / crew | sgt1934 | 4 | sgt1935 | 0 |
| 1934 / Sardines, anchois, allaches / all / catch_weight | sgt1934 | 1157406 | sgt1935 | 1235650 |
| 1934 / Sardines, anchois, allaches / all / catch_value | sgt1934 | 1026801 | sgt1935 | 827825 |
| 1934 / Pêche en mer / tunisia / boats | sgt1934 | 2165 | sgt1935 | 1317 |
| 1934 / Pêche en mer / tunisia / tonnage | sgt1934 | 3276 | sgt1935 | 1969 |
| 1934 / Pêche en mer / tunisia / crew | sgt1934 | 7754 | sgt1935 | 5118 |
| 1934 / Pêche en mer / italy / boats | sgt1934 | 473 | sgt1935 | 206 |
| 1934 / Pêche en mer / italy / tonnage | sgt1934 | 1376 | sgt1935 | 841 |
| 1934 / Pêche en mer / italy / crew | sgt1934 | 1810 | sgt1935 | 805 |
| 1934 / Pêche en mer / france / boats | sgt1934 | 52 | sgt1935 | 41 |
| 1934 / Pêche en mer / france / tonnage | sgt1934 | 92 | sgt1935 | 97 |
| 1934 / Pêche en mer / france / crew | sgt1934 | 174 | sgt1935 | 120 |
| 1934 / Pêche en mer / anglo_maltese / boats | sgt1934 | 55 | sgt1935 | 42 |
| 1934 / Pêche en mer / anglo_maltese / tonnage | sgt1934 | 77 | sgt1935 | 54 |
| 1934 / Pêche en mer / anglo_maltese / crew | sgt1934 | 167 | sgt1935 | 116 |
| 1934 / Pêche en mer / all / foot_fishers | sgt1934 | 126 | sgt1935 | 0 |
| 1934 / Pêche en mer / all / catch_weight | sgt1934 | 6552594 | sgt1935 | 5416289 |
| 1934 / Pêche en mer / all / catch_value | sgt1934 | 18255062 | sgt1935 | 13430711 |
| 1934 / Pêche dans les lacs / tunisia / boats | sgt1934 | 46 | sgt1935 | 0 |
| 1934 / Pêche dans les lacs / tunisia / tonnage | sgt1934 | 75 | sgt1935 | 0 |
| 1934 / Pêche dans les lacs / tunisia / crew | sgt1934 | 142 | sgt1935 | 0 |
| 1934 / Pêche dans les lacs / france / boats | sgt1934 | 1 | sgt1935 | 0 |
| 1934 / Pêche dans les lacs / france / tonnage | sgt1934 | 2 | sgt1935 | 0 |
| 1934 / Pêche dans les lacs / france / crew | sgt1934 | 2 | sgt1935 | 0 |
| 1934 / Pêche dans les lacs / all / catch_weight | sgt1934 | 472030 | sgt1935 | 695679 |
| 1934 / Pêche dans les lacs / all / catch_value | sgt1934 | 2333343 | sgt1935 | 2671758 |
| 1934 / Eponges / tunisia / boats | sgt1934 | 406 | sgt1935 | 415 |
| 1934 / Eponges / tunisia / tonnage | sgt1934 | 505 | sgt1935 | 543 |
| 1934 / Eponges / tunisia / crew | sgt1934 | 1468 | sgt1935 | 1417 |
| 1934 / Eponges / italy / boats | sgt1934 | 243 | sgt1935 | 180 |
| 1934 / Eponges / italy / tonnage | sgt1934 | 1677 | sgt1935 | 1600 |
| 1934 / Eponges / italy / crew | sgt1934 | 564 | sgt1935 | 678 |
| 1934 / Eponges / greece / boats | sgt1934 | 5 | sgt1935 | 8 |
| 1934 / Eponges / greece / tonnage | sgt1934 | 51 | sgt1935 | 65 |
| 1934 / Eponges / greece / crew | sgt1934 | 115 | sgt1935 | 146 |
| 1934 / Eponges / all / catch_weight | sgt1934 | 165100 | sgt1935 | 107102 |
| 1934 / Eponges / all / catch_value | sgt1934 | 6399427 | sgt1935 | 5389960 |
| 1934 / Thonaires / tunisia / crew | sgt1934 | 8 | sgt1935 | 0 |
| 1934 / Thonaires / italy / boats | sgt1934 | 40 | sgt1935 | 0 |
| 1934 / Thonaires / italy / tonnage | sgt1934 | 379 | sgt1935 | 0 |
| 1934 / Thonaires / italy / crew | sgt1934 | 214 | sgt1935 | 0 |
| 1934 / Thonaires / all / foot_fishers | sgt1934 | 241 | sgt1935 | 0 |
| 1934 / Thonaires / all / catch_weight | sgt1934 | 693489 | sgt1935 | 335630 |
| 1934 / Thonaires / all / catch_value | sgt1934 | 3112054 | sgt1935 | 1678195 |

- Flagged cells: not_applicable: 2, total_mismatch: 4.

  - sgt1922 p.410 1922 all / catch_value / francs = NA (not_applicable)
  - sgt1922 p.410 1922 all / catch_value / francs = NA (not_applicable)
  - sgt1926 p.442 1926 france / tonnage / tons register = 34 (total_mismatch)
  - sgt1930 p.452 1930 anglo_maltese / boats / boats = 39 (total_mismatch)
  - sgt1930 p.452 1930 anglo_maltese / tonnage / tons register = 560 (total_mismatch)
  - sgt1930 p.452 1930 anglo_maltese / crew / persons = 245 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (27 printings): sgt1913 f146, sgt1914 f198, sgt1915 f171, sgt1916 f176, sgt1917 f181, sgt1918 f173, sgt1919 f194, sgt1920 f210, sgt1921 f216, sgt1922 f434, sgt1923 f924, sgt1924 f1428, sgt1925 f496, sgt1926 f1006, sgt1927 f468, sgt1928 f996, sgt1929 f474, sgt1930 f1010, sgt1931 f359, sgt1932 f237, sgt1933 f149, sgt1934 f147, sgt1935 f288, sgt1936 f169, sgt1937 f74, sgt1938 f75, sgt1939 f148.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
