# Hôpital des contagieux de la Rabta (Ernest-Conseil) : mouvement des entrées et sorties

*Rabta contagious-diseases hospital (Ernest-Conseil): admissions and discharges.*

Source: *Statistique générale de la Tunisie*, chapter III (health), editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1920, sgt1921, sgt1922, sgt1923, sgt1926, sgt1927, sgt1928, sgt1929, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views used: sgt1914 (`bc6p06z32vj`): p. 43, f47; sgt1915 (`bc6p06xjjwk`): p. 45, f33; sgt1916 (`bc6p06xk9vb`): p. 45, f34; sgt1917 (`bc6p06xm9zn`): p. 49, f35; sgt1920 (`bc6p06xn9c2`): p. 51, f37; sgt1921 (`bc6p06x1hnq`): p. 51, f37; sgt1922 (`bpt6k9105649x`): p. 51, f75; sgt1923 (`bpt6k9105649x`): p. 57, f559; sgt1926 (`bpt6k9105650k`): p. 69, f633; sgt1927 (`bpt6k91056510`): p. 67, f95; sgt1928 (`bpt6k91056510`): p. 67, f619; sgt1929 (`bpt6k9105652d`): p. 69, f97; sgt1931 (`bc6p06z32h3`): p. 79, f83; sgt1932 (`bc6p06xpg03`): p. 79, f52; sgt1933 (`bc6p06xpt1j`): p. 49, f37; sgt1934 (`bc6p06xk6pp`): p. 45, f35; sgt1935 (`bpt6k9105653t`): p. 46, f66; sgt1936 (`bpt6k91056547`): p. 35, f46; sgt1937 (`bc6p06xjj40`): p. 35, f20; sgt1938 (`bc6p06xkf8q`): p. 34, f20; sgt1939 (`bpt6k9105739w`): p. 36, f42.

Transcriptions: `../transcribed/health_pop_<edition>.txt`, section `@rabta_movements`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_population.py build`. Per-check output: `health_validation.json`.

Rows: 261. Years: 1912–1939.

Printed for overlapping year windows: each year is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition) and every other printing of the same cell is compared below. Duplicate printings are not stored.

Years printed by each edition: sgt1913 1912–1913; sgt1914 1912–1914; sgt1915 1913–1915; sgt1916 1914–1916; sgt1917 1915–1917; sgt1918 1916–1918; sgt1919 1916–1919; sgt1920 1916–1920; sgt1921 1917–1921; sgt1922 1918–1922; sgt1923 1919–1923; sgt1924 1922–1924; sgt1925 1922–1925; sgt1926 1922–1926; sgt1927 1923–1927; sgt1928 1924–1928; sgt1929 1925–1929; sgt1930 1926–1930; sgt1931 1926–1931; sgt1932 1927–1932; sgt1933 1931–1933; sgt1934 1932–1934; sgt1935 1933–1935; sgt1936 1934–1936; sgt1937 1935–1937; sgt1938 1936–1938; sgt1939 1937–1939.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to
- `movement`: `carried_over_and_admitted` (patients present on 1 January plus admissions during the year), `discharged_recovered`, `discharged_died`, `remaining_31_december`, `stillborn`
- `movement_fr`: column heading as printed
- `sex_age`: `male` (Hommes), `female` (Femmes), `child` (Enfants), `total` (only where the parts are not printed)
- `sex_age_fr`: as printed
- `value`: count (integer), except where the notes say otherwise; printed » = 0
- `flag`: empty, or `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected` (see below)

Printed totals (row totals, TOTAUX lines, nationality brackets) and the printed "différence en plus / en moins" columns are not stored; they were used for validation.

Rabta contagious-diseases hospital ("Annexe de la Rabta" in sgt1922–sgt1923, then "Hôpital des contagieux de la Rabta", "Hôpital Ernest-Conseil" from sgt1935). sgt1926–sgt1928 add "restants au 31 décembre" for the edition's last year.

sgt1936 prints the year labels in reverse order (1936, 1935, 1934), but the first two rows equal the 1934 and 1935 rows of sgt1935 and the third totals 3.183, the 1936 total of the diseases table, so the rows were assigned by content. Failed checks: 1929 deaths 182 + 22 + 15 = 219 against 270 (sgt1929 and sgt1930), 1933 recoveries 1.990 vs 1.989 (sgt1935).

## Validation

- Checks against printed totals: 321; passed: 305; failed: 16.

Failed checks (printed values kept; every one was re-read on the page image and the printed figures are as transcribed; see the commentary above for the cells involved):

  - sgt1917 rabta_movements 1917 rec: m+f+c vs total: cells give 189, printed 190
  - sgt1918 rabta_movements 1917 rec: m+f+c vs total: cells give 189, printed 190
  - sgt1919 rabta_movements 1917 rec: m+f+c vs total: cells give 189, printed 190
  - sgt1920 rabta_movements 1917 rec: m+f+c vs total: cells give 189, printed 190
  - sgt1921 rabta_movements 1917 rec: m+f+c vs total: cells give 189, printed 190
  - sgt1929 rabta_movements 1929 dth: m+f+c vs total: cells give 219, printed 270
  - sgt1930 rabta_movements 1929 dth: m+f+c vs total: cells give 219, printed 270
  - sgt1931 rabta_movements 1929 dth: m+f+c vs total: cells give 219, printed 270
  - sgt1932 rabta_movements 1929 dth: m+f+c vs total: cells give 219, printed 270
  - sgt1932 rabta_movements 1932 adm: m+f+c vs total: cells give 3024, printed 2624
  - sgt1933 rabta_movements 1932 adm: m+f+c vs total: cells give 3024, printed 2624
  - sgt1933 rabta_movements 1933 rec: m+f+c vs total: cells give 1990, printed 1989
  - sgt1934 rabta_movements 1932 adm: m+f+c vs total: cells give 3024, printed 2624
  - sgt1934 rabta_movements 1933 rec: m+f+c vs total: cells give 1990, printed 1989
  - sgt1935 rabta_movements 1933 rec: m+f+c vs total: cells give 1990, printed 1989
  - sgt1937 rabta_movements 1935 rec: m+f+c vs total: cells give 2095, printed 2145

- Overlapping printings: 936 cell comparisons between editions; 2 differences.

| year | cell | edition | printed | latest edition | printed | stored (edition, flag) |
|---|---|---|---|---|---|---|
| 1935 | rec/c | sgt1935 | 283 | sgt1937 | 233 | 233 (sgt1937) |
| 1935 | rec/c | sgt1936 | 283 | sgt1937 | 233 | 233 (sgt1937) |

- Flagged cells: none.
