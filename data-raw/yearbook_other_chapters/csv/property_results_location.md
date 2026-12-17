# Résultats des instances d'immatriculation. b) Situation des immeubles

*Results of the registration proceedings: urban and rural properties by legal status, outcome and seat.*

Source: *Statistique générale de la Tunisie*, chapter *Propriété immobilière / Tribunal mixte / Propriété foncière*, editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 166, f156; sgt1914 (`bc6p06z32vj`): p. 75, f78; sgt1915 (`bc6p06xjjwk`): p. 75, f48; sgt1916 (`bc6p06xk9vb`): p. 75, f49; sgt1917 (`bc6p06xm9zn`): p. 79, f50; sgt1918 (`bc6p06xkhhr`): p. 83, f52; sgt1919 (`bc6p06x1hp2`): p. 83, f52; sgt1920 (`bc6p06xn9c2`): p. 83, f53; sgt1921 (`bc6p06x1hnq`): p. 83, f52; sgt1922 (`bpt6k9105649x`): p. 83, f107; sgt1923 (`bpt6k9105649x`): p. 89, f591; sgt1924 (`bpt6k9105649x`): p. 91, f1081; sgt1925 (`bpt6k9105650k`): p. 93, f117; sgt1926 (`bpt6k9105650k`): p. 104, f668; sgt1927 (`bpt6k91056510`): p. 102, f130; sgt1928 (`bpt6k91056510`): p. 102, f654; sgt1929 (`bpt6k9105652d`): p. 104, f132; sgt1930 (`bpt6k9105652d`): p. 108, f666; sgt1931 (`bc6p06z32h3`): p. 114, f116; sgt1932 (`bc6p06xpg03`): p. 114, f70; sgt1933 (`bc6p06xpt1j`): p. 84, f55; sgt1934 (`bc6p06xk6pp`): p. 80, f53; sgt1935 (`bpt6k9105653t`): p. 74, f94; sgt1936 (`bpt6k91056547`): p. 54, f65; sgt1937 (`bc6p06xjj40`): p. 54, f30; sgt1938 (`bc6p06xkf8q`): p. 52, f29; sgt1939 (`bpt6k9105739w`): p. 54, f60.

Transcriptions: `../transcribed/property_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_property.py build`.

Rows: 1032. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Unit: number of properties.

Printed once per edition for the edition year (SPEC_ADDENDUM rule 5): every edition is kept, with `year`; no year is printed by two editions.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: `location`
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures (the edition year: each edition prints the table for its own year)
- `location`: `urban` or `rural`
- `location_fr`: as printed
- `legal_status`: `melk` (freehold), `enzel` (perpetual-rent tenure), `habous` (mortmain endowment)
- `legal_status_fr`: as printed
- `outcome`: result of the registration proceeding
- `outcome_fr`: printed column heading
- `seat`: `tunis` or `sousse` (siège of the Tribunal mixte)
- `seat_fr`: as printed
- `value`: number of properties
- `flag`: empty, or `total_mismatch` (printed value kept), `derived_from_totals`, `row_realigned`, `not_applicable` (nothing printed)

Check against a): urban + rural = legal status a) for each status, outcome and seat.

Failed checks (printed errors): sgt1924 brace total rural immatriculation 173 for 139 + 44 = 183, and the radiation Tunis 2 is printed under enzel (urban) here but under melk in a); sgt1926 urban melk printed total 108 with a radiation Sousse 1 that neither the urban Totaux (») nor a) counts; sgt1930 rejet Sousse: melk 5 + 4 = 9 for a) 8 and habous 0 + 1 for a) 2; sgt1936 immatriculation Tunis: melk 136 + 144 = 280 for a) 279, enzel 45 + 21 = 66 for a) 67.

Flagged cells: sgt1926 location urban.melk / rad.sousse: printed 1; its line and its column are both -1 off their printed totals (printed value kept).

Survey of the whole chapter in every edition: `property_survey.md`.

## Validation

- Checks against printed totals and identities: 1199; passed: 1131; failed: 68.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1914 p.75 (f78) location melk imm.tunis: urban + rural = a): cells give 131, printed 136 (difference 5)
  - sgt1914 p.75 (f78) location melk rej.tunis: urban + rural = a): cells give 15, printed 14 (difference -1)
  - sgt1914 p.75 (f78) location melk total: urban + rural = a): cells give 216, printed 220 (difference 4)
  - sgt1914 p.75 (f78) location enzel imm.tunis: urban + rural = a): cells give 63, printed 59 (difference -4)
  - sgt1914 p.75 (f78) location enzel total: urban + rural = a): cells give 76, printed 72 (difference -4)
  - sgt1916 p.75 (f49) location melk rej.tunis: urban + rural = a): cells give 6, printed 5 (difference -1)
  - sgt1916 p.75 (f49) location melk total: urban + rural = a): cells give 92, printed 91 (difference -1)
  - sgt1916 p.75 (f49) location habous rej.tunis: urban + rural = a): cells give 1, printed 2 (difference 1)
  - sgt1916 p.75 (f49) location habous total: urban + rural = a): cells give 8, printed 9 (difference 1)
  - sgt1918 p.83 (f52) location enzel imm.sousse: urban + rural = a): cells give 4, printed 2 (difference -2)
  - sgt1918 p.83 (f52) location habous imm.tunis: urban + rural = a): cells give 2, printed 4 (difference 2)
  - sgt1919 p.83 (f52) location melk imm.tunis: urban + rural = a): cells give 17, printed 16 (difference -1)
  - sgt1919 p.83 (f52) location melk rej.tunis: urban + rural = a): cells give 3, printed 4 (difference 1)
  - sgt1919 p.83 (f52) location enzel rad.sousse: urban + rural = a): cells give 0, printed 1 (difference 1)
  - sgt1919 p.83 (f52) location enzel total: urban + rural = a): cells give 6, printed 7 (difference 1)
  - sgt1919 p.83 (f52) location habous rad.sousse: urban + rural = a): cells give 1, printed 0 (difference -1)
  - sgt1919 p.83 (f52) location habous total: urban + rural = a): cells give 9, printed 8 (difference -1)
  - sgt1924 p.91 (f1081) location Total@pair rural imm.tunis+imm.sousse: cells give 183, printed 173 (difference -10)
  - sgt1924 p.91 (f1081) location melk rad.tunis: urban + rural = a): cells give 0, printed 2 (difference 2)
  - sgt1924 p.91 (f1081) location melk total: urban + rural = a): cells give 236, printed 238 (difference 2)
  - sgt1924 p.91 (f1081) location enzel rad.tunis: urban + rural = a): cells give 2, printed 0 (difference -2)
  - sgt1924 p.91 (f1081) location enzel total: urban + rural = a): cells give 136, printed 134 (difference -2)
  - sgt1926 p.104 (f668) location urban.melk: total = imm.tunis + imm.sousse + rej.tunis + rej.sousse + rad.tunis + rad.sousse: cells give 109, printed 108 (difference -1)
  - sgt1926 p.104 (f668) location rad.sousse: lines vs Total urban: cells give 1, printed 0 (difference -1)
  - sgt1926 p.104 (f668) location melk rad.sousse: urban + rural = a): cells give 1, printed 0 (difference -1)
  - sgt1930 p.108 (f666) location melk rej.sousse: urban + rural = a): cells give 9, printed 8 (difference -1)
  - sgt1930 p.108 (f666) location melk total: urban + rural = a): cells give 355, printed 354 (difference -1)
  - sgt1930 p.108 (f666) location habous rej.sousse: urban + rural = a): cells give 1, printed 2 (difference 1)
  - sgt1930 p.108 (f666) location habous total: urban + rural = a): cells give 63, printed 64 (difference 1)
  - sgt1932 p.114 (f70) location imm.tunis: lines vs TOTAUX: cells give 1208, printed 604 (difference -604)
  - sgt1932 p.114 (f70) location imm.sousse: lines vs TOTAUX: cells give 194, printed 97 (difference -97)
  - sgt1932 p.114 (f70) location rej.tunis: lines vs TOTAUX: cells give 62, printed 31 (difference -31)
  - sgt1932 p.114 (f70) location rej.sousse: lines vs TOTAUX: cells give 24, printed 12 (difference -12)
  - sgt1932 p.114 (f70) location rad.tunis: lines vs TOTAUX: cells give 6, printed 3 (difference -3)
  - sgt1932 p.114 (f70) location rad.sousse: lines vs TOTAUX: cells give 2, printed 1 (difference -1)
  - sgt1932 p.114 (f70) location total: lines vs TOTAUX: cells give 1496, printed 748 (difference -748)
  - sgt1933 p.84 (f55) location imm.tunis: lines vs total: cells give 906, printed 453 (difference -453)
  - sgt1933 p.84 (f55) location imm.sousse: lines vs total: cells give 318, printed 159 (difference -159)
  - sgt1933 p.84 (f55) location rej.tunis: lines vs total: cells give 64, printed 32 (difference -32)
  - sgt1933 p.84 (f55) location rej.sousse: lines vs total: cells give 14, printed 7 (difference -7)
  - sgt1933 p.84 (f55) location rad.tunis: lines vs total: cells give 6, printed 3 (difference -3)
  - sgt1933 p.84 (f55) location rad.sousse: lines vs total: cells give 4, printed 2 (difference -2)
  - sgt1933 p.84 (f55) location total: lines vs total: cells give 1312, printed 656 (difference -656)
  - sgt1934 p.80 (f53) location imm.tunis: lines vs total: cells give 894, printed 447 (difference -447)
  - sgt1934 p.80 (f53) location imm.sousse: lines vs total: cells give 184, printed 92 (difference -92)
  - sgt1934 p.80 (f53) location rej.tunis: lines vs total: cells give 64, printed 32 (difference -32)
  - sgt1934 p.80 (f53) location rej.sousse: lines vs total: cells give 22, printed 11 (difference -11)
  - sgt1934 p.80 (f53) location rad.tunis: lines vs total: cells give 4, printed 2 (difference -2)
  - sgt1934 p.80 (f53) location rad.sousse: lines vs total: cells give 14, printed 7 (difference -7)
  - sgt1934 p.80 (f53) location total: lines vs total: cells give 1182, printed 591 (difference -591)
  - sgt1936 p.54 (f65) location melk imm.tunis: urban + rural = a): cells give 280, printed 279 (difference -1)
  - sgt1936 p.54 (f65) location melk total: urban + rural = a): cells give 395, printed 394 (difference -1)
  - sgt1936 p.54 (f65) location enzel imm.tunis: urban + rural = a): cells give 66, printed 67 (difference 1)
  - sgt1936 p.54 (f65) location enzel total: urban + rural = a): cells give 76, printed 77 (difference 1)
  - sgt1937 p.54 (f30) location imm.tunis: lines vs total: cells give 592, printed 296 (difference -296)
  - sgt1937 p.54 (f30) location imm.sousse: lines vs total: cells give 244, printed 122 (difference -122)
  - sgt1937 p.54 (f30) location rej.tunis: lines vs total: cells give 54, printed 27 (difference -27)
  - sgt1937 p.54 (f30) location rej.sousse: lines vs total: cells give 32, printed 16 (difference -16)
  - sgt1937 p.54 (f30) location rad.tunis: lines vs total: cells give 12, printed 6 (difference -6)
  - sgt1937 p.54 (f30) location rad.sousse: lines vs total: cells give 2, printed 1 (difference -1)
  - sgt1937 p.54 (f30) location total: lines vs total: cells give 936, printed 468 (difference -468)
  - sgt1938 p.52 (f29) location imm.tunis: lines vs total: cells give 644, printed 322 (difference -322)
  - sgt1938 p.52 (f29) location imm.sousse: lines vs total: cells give 200, printed 100 (difference -100)
  - sgt1938 p.52 (f29) location rej.tunis: lines vs total: cells give 94, printed 47 (difference -47)
  - sgt1938 p.52 (f29) location rej.sousse: lines vs total: cells give 28, printed 14 (difference -14)
  - sgt1938 p.52 (f29) location rad.tunis: lines vs total: cells give 10, printed 5 (difference -5)
  - sgt1938 p.52 (f29) location rad.sousse: lines vs total: cells give 8, printed 4 (difference -4)
  - sgt1938 p.52 (f29) location total: lines vs total: cells give 984, printed 492 (difference -492)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: total_mismatch: 1.

  - sgt1926 p.104 1926 urban / melk / radiation / sousse = 1 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (22 printings): sgt1918 f52, sgt1919 f52, sgt1920 f53, sgt1921 f52, sgt1922 f107, sgt1923 f591, sgt1924 f1081, sgt1925 f117, sgt1926 f668, sgt1927 f130, sgt1928 f654, sgt1929 f132, sgt1930 f666, sgt1931 f116, sgt1932 f70, sgt1933 f55, sgt1934 f53, sgt1935 f94, sgt1936 f65, sgt1937 f30, sgt1938 f29, sgt1939 f60.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (5 printings): sgt1913 f156, sgt1914 f78, sgt1915 f48, sgt1916 f49, sgt1917 f50.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
