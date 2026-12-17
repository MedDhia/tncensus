# Hôpital Sadiki : mouvement des entrées et sorties

*Sadiki Hospital: admissions and discharges.*

Source: *Statistique générale de la Tunisie*, chapter III (health), editions sgt1914, sgt1915, sgt1923, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views used: sgt1914 (`bc6p06z32vj`): p. 42, f46; sgt1915 (`bc6p06xjjwk`): p. 44, f33; sgt1923 (`bpt6k9105649x`): p. 56, f558; sgt1925 (`bpt6k9105650k`): p. 58, f82; sgt1926 (`bpt6k9105650k`): p. 67, f631; sgt1927 (`bpt6k91056510`): p. 65, f93; sgt1928 (`bpt6k91056510`): p. 65, f617; sgt1929 (`bpt6k9105652d`): p. 67, f95; sgt1931 (`bc6p06z32h3`): p. 77, f81; sgt1932 (`bc6p06xpg03`): p. 77, f51; sgt1933 (`bc6p06xpt1j`): p. 48, f37; sgt1934 (`bc6p06xk6pp`): p. 44, f35; sgt1935 (`bpt6k9105653t`): p. 44, f64; sgt1936 (`bpt6k91056547`): p. 34, f45; sgt1937 (`bc6p06xjj40`): p. 34, f20; sgt1938 (`bc6p06xkf8q`): p. 33, f19; sgt1939 (`bpt6k9105739w`): p. 35, f41.

Transcriptions: `../transcribed/health_pop_<edition>.txt`, section `@sadiki_movements`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_population.py build`. Per-check output: `health_validation.json`.

Rows: 267. Years: 1912–1939.

Printed for overlapping year windows: each year is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition) and every other printing of the same cell is compared below. Duplicate printings are not stored.

Years printed by each edition: sgt1913 1912–1913; sgt1914 1912–1914; sgt1915 1913–1915; sgt1916 1914–1916; sgt1917 1915–1917; sgt1918 1916–1918; sgt1919 1916–1919; sgt1920 1916–1920; sgt1921 1917–1921; sgt1922 1918–1922; sgt1923 1914–1923; sgt1924 1915–1924; sgt1925 1912–1925; sgt1926 1917–1926; sgt1927 1918–1927; sgt1928 1919–1928; sgt1929 1920–1929; sgt1930 1921–1930; sgt1931 1921–1931; sgt1932 1922–1932; sgt1933 1931–1933; sgt1934 1932–1934; sgt1935 1933–1935; sgt1936 1934–1936; sgt1937 1935–1937; sgt1938 1936–1938; sgt1939 1937–1939.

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

Table a) "Mouvement des entrées et sorties" of the Hôpital Sadiki, printed for long windows (5 to 14 years). The first group is "Report au 1er janvier et entrées". sgt1922 and sgt1923 add a column "Nouveau-nés morts-nés" (all », stored as 0, `stillborn` / `total`).

**1935 women admitted**: sgt1936 prints 1.448, but 2.393 + 1.488 + 428 = 4.309 (printed in both); the sgt1935 value 1.488 is kept (`reprint_corrected`). Failed group checks, all re-read: sgt1925 1912 deaths (243 vs 245) and 1913 admissions (2.950 vs 2.951), 1934 recoveries 3.830 vs 3.930 (sgt1935 and sgt1936), and the 1936 row of sgt1936 (admissions 4.882 vs 4.874, recoveries 4.531 vs 4.331, deaths 323 vs 343; the population table gives 4.680 admissions). No cell identifiable; none flagged.

## Validation

- Checks against printed totals: 490; passed: 470; failed: 20.

Failed checks (printed values kept; every one was re-read on the page image and the printed figures are as transcribed; see the commentary above for the cells involved):

  - sgt1913 sadiki_movements 1912 adm: m+f+c vs total: cells give 3106, printed 2806
  - sgt1914 sadiki_movements 1914 adm: m+f+c vs total: cells give 6459, printed 2458
  - sgt1915 sadiki_movements 1914 adm: m+f+c vs total: cells give 6459, printed 2458
  - sgt1916 sadiki_movements 1914 adm: m+f+c vs total: cells give 6459, printed 2458
  - sgt1925 sadiki_movements 1912 dth: m+f+c vs total: cells give 243, printed 245
  - sgt1925 sadiki_movements 1913 adm: m+f+c vs total: cells give 2950, printed 2951
  - sgt1934 sadiki_movements 1934 rec: m+f+c vs total: cells give 3830, printed 3930
  - sgt1935 sadiki_movements 1934 rec: m+f+c vs total: cells give 3830, printed 3930
  - sgt1936 sadiki_movements 1934 rec: m+f+c vs total: cells give 3830, printed 3930
  - sgt1936 sadiki_movements 1935 adm: m+f+c vs total: cells give 4269, printed 4309
  - sgt1936 sadiki_movements 1936 adm: m+f+c vs total: cells give 4882, printed 4874
  - sgt1936 sadiki_movements 1936 rec: m+f+c vs total: cells give 4531, printed 4331
  - sgt1936 sadiki_movements 1936 dth: m+f+c vs total: cells give 323, printed 343
  - sgt1937 sadiki_movements 1935 adm: m+f+c vs total: cells give 4269, printed 4309
  - sgt1937 sadiki_movements 1936 adm: m+f+c vs total: cells give 4882, printed 4874
  - sgt1937 sadiki_movements 1936 rec: m+f+c vs total: cells give 4531, printed 4331
  - sgt1937 sadiki_movements 1936 dth: m+f+c vs total: cells give 323, printed 343
  - sgt1938 sadiki_movements 1936 adm: m+f+c vs total: cells give 4882, printed 4874
  - sgt1938 sadiki_movements 1936 rec: m+f+c vs total: cells give 4531, printed 4331
  - sgt1938 sadiki_movements 1936 dth: m+f+c vs total: cells give 323, printed 343

- Overlapping printings: 1654 cell comparisons between editions; 26 differences.

| year | cell | edition | printed | latest edition | printed | stored (edition, flag) |
|---|---|---|---|---|---|---|
| 1912 | adm/m | sgt1913 | 2420 | sgt1925 | 2120 | 2120 (sgt1925) |
| 1912 | dth/f | sgt1913 | 18 | sgt1925 | 16 | 16 (sgt1925) |
| 1912 | dth/f | sgt1914 | 18 | sgt1925 | 16 | 16 (sgt1925) |
| 1913 | adm/c | sgt1913 | 196 | sgt1925 | 195 | 195 (sgt1925) |
| 1913 | adm/c | sgt1914 | 196 | sgt1925 | 195 | 195 (sgt1925) |
| 1913 | adm/c | sgt1915 | 196 | sgt1925 | 195 | 195 (sgt1925) |
| 1914 | adm/m | sgt1914 | 5892 | sgt1925 | 1891 | 1891 (sgt1925) |
| 1914 | adm/m | sgt1915 | 5892 | sgt1925 | 1891 | 1891 (sgt1925) |
| 1914 | adm/m | sgt1916 | 5892 | sgt1925 | 1891 | 1891 (sgt1925) |
| 1914 | stillborn/t | sgt1914 | 5 | sgt1923 | 0 | 0 (sgt1923) |
| 1914 | stillborn/t | sgt1915 | 5 | sgt1923 | 0 | 0 (sgt1923) |
| 1914 | stillborn/t | sgt1916 | 5 | sgt1923 | 0 | 0 (sgt1923) |
| 1915 | stillborn/t | sgt1915 | 3 | sgt1923 | 0 | 0 (sgt1923) |
| 1915 | stillborn/t | sgt1916 | 3 | sgt1923 | 0 | 0 (sgt1923) |
| 1915 | stillborn/t | sgt1917 | 3 | sgt1923 | 0 | 0 (sgt1923) |
| 1916 | stillborn/t | sgt1916 | 5 | sgt1923 | 0 | 0 (sgt1923) |
| 1916 | stillborn/t | sgt1917 | 5 | sgt1923 | 0 | 0 (sgt1923) |
| 1916 | stillborn/t | sgt1918 | 5 | sgt1923 | 0 | 0 (sgt1923) |
| 1916 | stillborn/t | sgt1919 | 5 | sgt1923 | 0 | 0 (sgt1923) |
| 1916 | stillborn/t | sgt1920 | 5 | sgt1923 | 0 | 0 (sgt1923) |
| 1917 | stillborn/t | sgt1917 | 4 | sgt1923 | 0 | 0 (sgt1923) |
| 1917 | stillborn/t | sgt1918 | 4 | sgt1923 | 0 | 0 (sgt1923) |
| 1917 | stillborn/t | sgt1919 | 4 | sgt1923 | 0 | 0 (sgt1923) |
| 1917 | stillborn/t | sgt1920 | 4 | sgt1923 | 0 | 0 (sgt1923) |
| 1917 | stillborn/t | sgt1921 | 4 | sgt1923 | 0 | 0 (sgt1923) |
| 1935 | adm/f | sgt1935 | 1488 | sgt1937 | 1448 | 1488 (sgt1935, reprint_corrected) |

- Flagged cells: reprint_corrected: 1.

  - sgt1935 1935 carried_over_and_admitted / Report au 1er janvier et entrées / female / Femmes = 1488 (reprint_corrected)
