# Résultats des instances d'immatriculation. d) Jugement des oppositions

*Results of the registration proceedings: oppositions judged, by decision and seat.*

Source: *Statistique générale de la Tunisie*, chapter *Propriété immobilière / Tribunal mixte / Propriété foncière*, editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 167, f157; sgt1914 (`bc6p06z32vj`): p. 76, f79; sgt1915 (`bc6p06xjjwk`): p. 76, f49; sgt1916 (`bc6p06xk9vb`): p. 76, f50; sgt1917 (`bc6p06xm9zn`): p. 80, f51; sgt1918 (`bc6p06xkhhr`): p. 84, f53; sgt1919 (`bc6p06x1hp2`): p. 84, f53; sgt1920 (`bc6p06xn9c2`): p. 84, f54; sgt1921 (`bc6p06x1hnq`): p. 84, f53; sgt1922 (`bpt6k9105649x`): p. 84, f108; sgt1923 (`bpt6k9105649x`): p. 90, f592; sgt1924 (`bpt6k9105649x`): p. 92, f1082; sgt1925 (`bpt6k9105650k`): p. 94, f118; sgt1926 (`bpt6k9105650k`): p. 105, f669; sgt1927 (`bpt6k91056510`): p. 103, f131; sgt1928 (`bpt6k91056510`): p. 103, f655; sgt1929 (`bpt6k9105652d`): p. 105, f133; sgt1930 (`bpt6k9105652d`): p. 109, f667; sgt1931 (`bc6p06z32h3`): p. 115, f117; sgt1932 (`bc6p06xpg03`): p. 115, f70; sgt1933 (`bc6p06xpt1j`): p. 85, f55; sgt1934 (`bc6p06xk6pp`): p. 81, f53; sgt1935 (`bpt6k9105653t`): p. 75, f95.

Transcriptions: `../transcribed/property_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_property.py build`.

Rows: 196. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935.

Unit: number of oppositions.

Printed once per edition for the edition year (SPEC_ADDENDUM rule 5): every edition is kept, with `year`; no year is printed by two editions.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: `oppositions`
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures (the edition year: each edition prints the table for its own year)
- `decision`: `accepted`, `rejected`, `withdrawn` (suivies de désistement), `not_ruled` (sur lesquelles il n'a pas été statué), `referred` (renvoyées devant les juridictions de droit commun)
- `decision_fr`: printed line heading
- `seat`: `tunis` or `sousse` (siège of the Tribunal mixte)
- `seat_fr`: as printed
- `value`: number of oppositions
- `flag`: empty, or `total_mismatch` (printed value kept), `derived_from_totals`, `row_realigned`, `not_applicable` (nothing printed)

Not printed in sgt1936 and sgt1939. sgt1935 prints the Totaux line with both seats and the grand total (no brace total). sgt1929: nothing printed under Tunis for "sur lesquelles il n'a pas été statué" (NA, `not_applicable`).

Flagged cells: sgt1931 oppositions withdrawn / sousse: printed 131; its line and its column are both -18 off their printed totals (printed value kept).

Survey of the whole chapter in every edition: `property_survey.md`.

## Validation

- Checks against printed totals and identities: 160; passed: 152; failed: 8.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.167 (f157) oppositions Total@all = all lines, both seats: cells give 1034, printed 794 (difference -240)
  - sgt1914 p.76 (f79) oppositions Total@all = all lines, both seats: cells give 789, printed 577 (difference -212)
  - sgt1915 p.76 (f49) oppositions Total@all = all lines, both seats: cells give 500, printed 262 (difference -238)
  - sgt1916 p.76 (f50) oppositions Total@all = all lines, both seats: cells give 399, printed 222 (difference -177)
  - sgt1917 p.80 (f51) oppositions Total@all = all lines, both seats: cells give 266, printed 119 (difference -147)
  - sgt1931 p.115 (f117) oppositions withdrawn: total = tunis + sousse: cells give 460, printed 442 (difference -18)
  - sgt1931 p.115 (f117) oppositions sousse: lines vs Total: cells give 438, printed 420 (difference -18)
  - sgt1931 p.115 (f117) oppositions Total@all = all lines, both seats: cells give 1332, printed 1314 (difference -18)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: not_applicable: 3, total_mismatch: 1.

  - sgt1918 p.84 1918 not_ruled / tunis = NA (not_applicable)
  - sgt1918 p.84 1918 not_ruled / sousse = NA (not_applicable)
  - sgt1929 p.105 1929 not_ruled / tunis = NA (not_applicable)
  - sgt1931 p.115 1931 withdrawn / sousse = 131 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (18 printings): sgt1918 f53, sgt1919 f53, sgt1920 f54, sgt1921 f53, sgt1922 f108, sgt1923 f592, sgt1924 f1082, sgt1925 f118, sgt1926 f669, sgt1927 f131, sgt1928 f655, sgt1929 f133, sgt1930 f667, sgt1931 f117, sgt1932 f70, sgt1933 f55, sgt1934 f53, sgt1935 f95.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (5 printings): sgt1913 f157, sgt1914 f79, sgt1915 f49, sgt1916 f50, sgt1917 f51.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
