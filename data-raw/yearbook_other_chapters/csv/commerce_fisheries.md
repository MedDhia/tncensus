# Pêches maritimes par nationalité et par genre de pêche

*Sea fisheries, by nationality and type of fishing.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1922 (`bpt6k9105649x`): p. 410, f434; sgt1923 (`bpt6k9105649x`): p. 422, f924; sgt1924 (`bpt6k9105649x`): p. 438, f1428; sgt1925 (`bpt6k9105650k`): p. 472, f496; sgt1926 (`bpt6k9105650k`): p. 442, f1006; sgt1927 (`bpt6k91056510`): p. 440, f468; sgt1928 (`bpt6k91056510`): p. 444, f996; sgt1929 (`bpt6k9105652d`): p. 446, f474; sgt1930 (`bpt6k9105652d`): p. 452, f1010; sgt1931 (`bc6p06z32h3`): p. 456, f359; sgt1932 (`bc6p06xpg03`): p. 446, f237; sgt1935 (`bpt6k9105653t`): p. 268, f288; sgt1936 (`bpt6k91056547`): p. 158, f169; sgt1937 (`bc6p06xjj40`): p. 142, f74; sgt1938 (`bc6p06xkf8q`): p. 144, f75; sgt1939 (`bpt6k9105739w`): p. 142, f148.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 1357. Years: 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1934, 1936, 1937, 1938, 1939.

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

- Checks against printed totals and identities: 506; passed: 465; failed: 41.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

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

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: not_applicable: 2, total_mismatch: 4.

  - sgt1922 p.410 1922 all / catch_value / francs = NA (not_applicable)
  - sgt1922 p.410 1922 all / catch_value / francs = NA (not_applicable)
  - sgt1926 p.442 1926 france / tonnage / tons register = 34 (total_mismatch)
  - sgt1930 p.452 1930 anglo_maltese / boats / boats = 39 (total_mismatch)
  - sgt1930 p.452 1930 anglo_maltese / tonnage / tons register = 560 (total_mismatch)
  - sgt1930 p.452 1930 anglo_maltese / crew / persons = 245 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (16 printings): sgt1922 f434, sgt1923 f924, sgt1924 f1428, sgt1925 f496, sgt1926 f1006, sgt1927 f468, sgt1928 f996, sgt1929 f474, sgt1930 f1010, sgt1931 f359, sgt1932 f237, sgt1935 f288, sgt1936 f169, sgt1937 f74, sgt1938 f75, sgt1939 f148.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
