# Forêts. c) Rendement en argent des produits forestiers

*Forests: money yield of forest products, by product (1922-1923) or by sale (1924-1939), in francs.*

Source: *Statistique générale de la Tunisie*, chapter *Agriculture*, editions sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1916 (`bc6p06xk9vb`): p. 164, f94; sgt1917 (`bc6p06xm9zn`): p. 166, f94; sgt1918 (`bc6p06xkhhr`): p. 180, f101; sgt1919 (`bc6p06x1hp2`): p. 204, f113; sgt1920 (`bc6p06xn9c2`): p. 210, f117; sgt1921 (`bc6p06x1hnq`): p. 230, f125; sgt1922 (`bpt6k9105649x`): p. 230, f254; sgt1923 (`bpt6k9105649x`): p. 242, f744; sgt1924 (`bpt6k9105649x`): p. 256, f1246; sgt1925 (`bpt6k9105650k`): p. 284, f308; sgt1926 (`bpt6k9105650k`): p. 254, f818; sgt1927 (`bpt6k91056510`): p. 253, f281; sgt1928 (`bpt6k91056510`): p. 253, f805; sgt1929 (`bpt6k9105652d`): p. 255, f283; sgt1930 (`bpt6k9105652d`): p. 259, f817; sgt1931 (`bc6p06z32h3`): p. 265, f230; sgt1932 (`bc6p06xpg03`): p. 259, f143; sgt1933 (`bc6p06xpt1j`): p. 142, f84; sgt1934 (`bc6p06xk6pp`): p. 138, f82; sgt1935 (`bpt6k9105653t`): p. 133, f153; sgt1936 (`bpt6k91056547`): p. 104, f115; sgt1937 (`bc6p06xjj40`): p. 106, f56; sgt1938 (`bc6p06xkf8q`): p. 106, f56; sgt1939 (`bpt6k9105739w`): p. 108, f114.

Transcriptions: `../transcribed/agriculture_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_agriculture.py build`.

Rows: 261. Years: 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Units: francs, francs per unit, and quantity units (`unit`); value_type: money (and quantities).

Printed once per edition (SPEC_ADDENDUM rule 5): every edition is kept; `year` = edition year.

## Columns

- `census`: edition the value is taken from (rule 4 series: the latest edition printing that year; rule 5 tables: the edition)
- `table_id`: transcription section
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: edition year
- `line_no`: order of the line on the page
- `item_fr`: printed line heading: product (sgt1922-sgt1923) or sale (from sgt1924), as printed
- `observation_fr`: printed observation (sgt1922-sgt1923), else empty
- `in_total`: `yes`, or `no` for the montant des condamnations (mémoire) of sgt1922, printed beside the table and not part of its TOTAUX
- `measure`: `quantity`, `unit_price`, `total_price` (sgt1922-sgt1923 columns), or `revenue` (the single amount column from sgt1924)
- `measure_fr`: printed column heading (or the table title for the single amount column)
- `unit`: `francs`, `francs_per_<unit>`, or the quantity unit (`cubic_metres`, `steres`, `quintals`, `linear_metres`, `count`); never converted
- `unit_fr`: unit as printed ("—" = ditto of the line above; fr. c = francs and centimes)
- `value`: printed value (» = 0)
- `flag`: empty, or `total_mismatch`

Printed in every edition beside b). sgt1922 and sgt1923 print one line per product (unités, quantités, prix moyen à l'unité, prix total, observations); from sgt1924 one amount per sale (adjudication, marché de gré à gré), menus produits and, from sgt1935, chasse and transactions. Amounts in francs and centimes as printed. Rule 5: each edition kept. The TOTAL / TOTAUX lines are checks only. Lines without quantity or price (» printed) store the amount only. sgt1922's souches de bruyère bracket two amounts (4e annuité; marché gré à gré): two lines; sgt1936 brackets two lines (adjudications diverses; cessions de gré à gré) to one amount: one line.

Checks: lines = TOTAL; for sgt1922-sgt1923, quantity x prix moyen = prix total (to half a centime per unit, the rounding of the printed price). Footnotes of the sale lines (sums payable the next year) are given in the transcriptions; the next edition prints them as their own lines (e.g. sgt1925 "Adjudication du 17 juin 1924 (Somme payable en 1925)" 19.920).

Every failed check below was re-read on a zoomed native-resolution crop: they are printed inconsistencies (printed values kept). sgt1923 prints the liège de reproduction price "2.872 »" (1.906.471,30 / 66.365 = 28,73: flagged `total_mismatch`) and the bois d'industrie price 39,83 where 1.036.806 / 27.283 = 38,00 (price or amount; not identifiable, kept unflagged; the amount fits the TOTAUX). sgt1936: the lines give 6.696.691,90, the TOTAL prints 6.696.688,90 (3 francs; every cell re-read, not identifiable).

Survey of the whole chapter in every edition: `agriculture_survey.md`.

## Validation

- Checks against printed totals and identities: 79; passed: 60; failed: 19.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1916 p.164 (f94) forest_c Bois d'industrie (pin maritime) (mèt. cub.): quantity x unit price = prix total (to half a centime per unit): cells give 28426.85, printed 28400 (difference -26.85)
  - sgt1916 p.164 (f94) forest_c Bois de chauffage (chêne-zéen, chêne-liège et pin d'alep) (stères): quantity x unit price = prix total (to half a centime per unit): cells give 45266.25, printed 40765 (difference -4501.25)
  - sgt1916 p.164 (f94) forest_c Ecorces à tan (chêne-liège) (quint.): quantity x unit price = prix total (to half a centime per unit): cells give 245709.10, printed 245870 (difference 160.90)
  - sgt1916 p.164 (f94) forest_c Etais de mine (pin d'alep) (mèt. lin.): quantity x unit price = prix total (to half a centime per unit): cells give 152653.30, printed 86635 (difference -66018.30)
  - sgt1916 p.164 (f94) forest_c Menus produits: quantity x unit price = prix total (to half a centime per unit): cells give 0.00, printed 87350.56 (difference 87350.56)
  - sgt1916 p.164 (f94) forest_c TOTAL: quantity x unit price = prix total (to half a centime per unit): cells give 0.00, printed 1188729.06 (difference 1188729.06)
  - sgt1917 p.166 (f94) forest_c Bois d'industrie (chêne-zéen) (m.c.): quantity x unit price = prix total (to half a centime per unit): cells give 427925.90, printed 246002 (difference -181923.90)
  - sgt1917 p.166 (f94) forest_c Etais de mine (mèt. lin.): quantity x unit price = prix total (to half a centime per unit): cells give 338030.00, printed 342395 (difference 4365.00)
  - sgt1917 p.166 (f94) forest_c Liège de reproduction (quint.): quantity x unit price = prix total (to half a centime per unit): cells give 80219.26, printed 80234 (difference 14.74)
  - sgt1917 p.166 (f94) forest_c Menus produits: quantity x unit price = prix total (to half a centime per unit): cells give 0.00, printed 103253.31 (difference 103253.31)
  - sgt1917 p.166 (f94) forest_c TOTAL: quantity x unit price = prix total (to half a centime per unit): cells give 0.00, printed 1266404.31 (difference 1266404.31)
  - sgt1918 p.180 (f101) forest_c Etais de mine, perches (pin d'alep): quantity x unit price = prix total (to half a centime per unit): cells give 67704.00, printed 68090 (difference 386.00)
  - sgt1918 p.180 (f101) forest_c Liège de reproduction: quantity x unit price = prix total (to half a centime per unit): cells give 22882.75, printed 22896 (difference 13.25)
  - sgt1919 p.204 (f113) forest_c Bois d'industrie (chêne-zéen, bois de charronnage): quantity x unit price = prix total (to half a centime per unit): cells give 182251.92, printed 182332.16 (difference 80.24)
  - sgt1919 p.204 (f113) forest_c Bois de chauffage (chêne-zéen, chêne-liège, chêne vert et pin d'alep): quantity x unit price = prix total (to half a centime per unit): cells give 25996.00, printed 25696 (difference -300.00)
  - sgt1919 p.204 (f113) forest_c Liège de reproduction: quantity x unit price = prix total (to half a centime per unit): cells give 851479.56, printed 851827 (difference 347.44)
  - sgt1923 p.242 (f744) forest_c Bois d'industrie (chêne-zéen, bois de charronnage): quantity x unit price = prix total (to half a centime per unit): cells give 1086681.89, printed 1036806 (difference -49875.89)
  - sgt1923 p.242 (f744) forest_c Liège de reproduction: quantity x unit price = prix total (to half a centime per unit): cells give 190600280.00, printed 1906471.30 (difference -188693808.70)
  - sgt1936 p.104 (f115) forest_c lines vs TOTAL: cells give 6696691.90, printed 6696688.90 (difference -3.00)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: total_mismatch: 1.

  - sgt1923 p.242 1923 6 / yes / unit_price / francs_per_quintals = 2872 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (22 printings): sgt1918 f101, sgt1919 f113, sgt1920 f117, sgt1921 f125, sgt1922 f254, sgt1923 f744, sgt1924 f1246, sgt1925 f308, sgt1926 f818, sgt1927 f281, sgt1928 f805, sgt1929 f283, sgt1930 f817, sgt1931 f230, sgt1932 f143, sgt1933 f84, sgt1934 f82, sgt1935 f153, sgt1936 f115, sgt1937 f56, sgt1938 f56, sgt1939 f114.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (5 printings): sgt1913 f119, sgt1914 f146, sgt1915 f93, sgt1916 f94, sgt1917 f94.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
