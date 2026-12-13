# Navigation : d) cabotage ; mouvement par port d'expédition et de destination

*Navigation: coastal trade, by port of dispatch and destination.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 155, f145; sgt1914 (`bc6p06z32vj`): p. 242, f197; sgt1915 (`bc6p06xjjwk`): p. 320, f171; sgt1916 (`bc6p06xk9vb`): p. 328, f176; sgt1917 (`bc6p06xm9zn`): p. 340, f181; sgt1918 (`bc6p06xkhhr`): p. 324, f173; sgt1919 (`bc6p06x1hp2`): p. 366, f194; sgt1920 (`bc6p06xn9c2`): p. 395, f209; sgt1921 (`bc6p06x1hnq`): p. 409, f215; sgt1922 (`bpt6k9105649x`): p. 409, f433; sgt1923 (`bpt6k9105649x`): p. 421, f923; sgt1924 (`bpt6k9105649x`): p. 437, f1427; sgt1925 (`bpt6k9105650k`): p. 471, f495; sgt1926 (`bpt6k9105650k`): p. 441, f1005; sgt1927 (`bpt6k91056510`): p. 439, f467; sgt1928 (`bpt6k91056510`): p. 443, f995; sgt1929 (`bpt6k9105652d`): p. 445, f473; sgt1930 (`bpt6k9105652d`): p. 451, f1009; sgt1931 (`bc6p06z32h3`): p. 455, f358; sgt1932 (`bc6p06xpg03`): p. 445, f236; sgt1933 (`bc6p06xpt1j`): p. 271, f148; sgt1935 (`bpt6k9105653t`): p. 267, f287; sgt1936 (`bpt6k91056547`): p. 157, f168; sgt1937 (`bc6p06xjj40`): p. 140, f73; sgt1938 (`bc6p06xkf8q`): p. 142, f74; sgt1939 (`bpt6k9105739w`): p. 140, f146.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 1274. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1935, 1936, 1937, 1938, 1939.

Unit: quintaux métriques (100 kg), as printed, not converted. value_type: quintaux.

Selection: each edition prints a single year; no overlap.

## Columns

- `census`: edition (each edition prints one year, its reference year)
- `table_id`: `navigation_d` (d) Cabotage ; mouvement par port d'expédition et de destination)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the movement (not printed in the heading; the reference year of the edition, confirmed by c) sur le littoral)
- `port`: port as printed (*Ports non occupés* = unstaffed ports, as printed)
- `direction`: `dispatch` (port d'expédition) or `destination` (port de destination)
- `direction_fr`: as printed
- `measure`: `cargo_weight`
- `measure_fr`: poids des cargaisons
- `unit`: `quintaux` (quintaux métriques, 100 kg; not converted)
- `value`: as printed (» stored as 0)
- `flag`: empty

Coastal trade (cabotage): weight of cargoes by port of dispatch and by port of destination, 25 ports (the same list in every edition sgt1922-1927), quintaux métriques. Each cargo is counted once at each end, so the two TOTAUX are equal; TOTAUX not stored (checked against the lines).

Year: not printed; the reference year of each edition (1922 to 1927), as for a) par port. No overlap between editions. sgt1925 misprints the heading letter as a) for d). Every check passes in the six editions.

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 52; passed: 45; failed: 7.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1915 p.320 (f171) cabotage destination: lines vs Totaux: cells give 1109246, printed 1109247 (difference 1)
  - sgt1919 p.366 (f194) cabotage destination: lines vs Totaux: cells give 780521, printed 800521 (difference 20000)
  - sgt1935 p.267 (f287) cabotage destination: lines vs Totaux: cells give 978780, printed 928780 (difference -50000)
  - sgt1936 p.157 (f168) cabotage dispatch: lines vs Totaux: cells give 1183310, printed 1180431 (difference -2879)
  - sgt1937 p.140 (f73) cabotage destination: lines vs Totaux: cells give 562990, printed 562920 (difference -70)
  - sgt1938 p.142 (f74) cabotage destination: lines vs Totaux: cells give 584598, printed 680430 (difference 95832)
  - sgt1938 p.142 (f74) cabotage dispatch: lines vs Totaux: cells give 744060, printed 759910 (difference 15850)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: none.

## Image versus OCR

- Read cell by cell on the page images (26 printings): sgt1913 f145, sgt1914 f197, sgt1915 f171, sgt1916 f176, sgt1917 f181, sgt1918 f173, sgt1919 f194, sgt1920 f209, sgt1921 f215, sgt1922 f433, sgt1923 f923, sgt1924 f1427, sgt1925 f495, sgt1926 f1005, sgt1927 f467, sgt1928 f995, sgt1929 f473, sgt1930 f1009, sgt1931 f358, sgt1932 f236, sgt1933 f148, sgt1935 f287, sgt1936 f168, sgt1937 f73, sgt1938 f74, sgt1939 f146.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
