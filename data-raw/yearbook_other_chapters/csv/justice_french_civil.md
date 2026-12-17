# Justice française : affaires civiles, par tribunal

*French justice: civil cases, by court.*

Source: *Statistique générale de la Tunisie*, chapter *Justice*, editions sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1915 (`bc6p06xjjwk`): p. 57, f39, p. 59, f40; sgt1916 (`bc6p06xk9vb`): p. 57, f40, p. 59, f41; sgt1917 (`bc6p06xm9zn`): p. 61, f41, p. 63, f42; sgt1918 (`bc6p06xkhhr`): p. 63, f42, p. 65, f43; sgt1919 (`bc6p06x1hp2`): p. 63, f42, p. 65, f43; sgt1920 (`bc6p06xn9c2`): p. 63, f43, p. 65, f44; sgt1921 (`bc6p06x1hnq`): p. 63, f42, p. 65, f43; sgt1922 (`bpt6k9105649x`): p. 63, f87, p. 65, f89; sgt1923 (`bpt6k9105649x`): p. 72, f570, p. 74, f572; sgt1924 (`bpt6k9105649x`): p. 70, f1060, p. 72, f1062; sgt1925 (`bpt6k9105650k`): p. 70, f94; sgt1926 (`bpt6k9105650k`): p. 80, f644; sgt1927 (`bpt6k91056510`): p. 82, f106; sgt1928 (`bpt6k91056510`): p. 78, f630; sgt1929 (`bpt6k9105652d`): p. 80, f108; sgt1931 (`bc6p06z32h3`): p. 90, f94; sgt1932 (`bc6p06xpg03`): p. 90, f58; sgt1933 (`bc6p06xpt1j`): p. 60, f43; sgt1934 (`bc6p06xk6pp`): p. 56, f41; sgt1935 (`bpt6k9105653t`): p. 52, f72; sgt1936 (`bpt6k91056547`): p. 43, f54; sgt1937 (`bc6p06xjj40`): p. 43, f24; sgt1938 (`bc6p06xkf8q`): p. 41, f23; sgt1939 (`bpt6k9105739w`): p. 43, f49.

Transcriptions: `../transcribed/justice_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_justice.py build`.

Rows: 403. Years: 1885, 1886, 1887, 1888, 1889, 1890, 1891, 1892, 1893, 1894, 1895, 1896, 1897, 1898, 1899, 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Unit: number of judgments.

Printed for overlapping year windows (ten years for the French courts until sgt1930, three from sgt1935; five years for the Ouzara and the regional courts; two years for the caïds and presidents): each year is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition); every other printing of the same cell is compared below and not stored.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section name
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures
- `court`: French court of first instance as printed (`Tunis`, `Sousse`)
- `measure`: English code of the printed column (see measure_fr)
- `measure_fr`: printed French heading
- `value`: count of cases (integer); money in francs with centimes; percentages as printed
- `flag`: empty, `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected`

"Affaires civiles": civil judgments by type (contradictory, by default, preparatory, on petition) per year and court; the printed *Totaux* column is used for the row check.

Cells stored from an earlier printing (flag `reprint_corrected`; the latest printing fails the printed row total, the earlier one passes it): 1918 Tunis preparatory: 177 from sgt1924 instead of 122 in sgt1927 (sgt1922-sgt1924 print 177 and the 1918 Tunis total 1.223 = 521 + 293 + 177 + 232; sgt1925-sgt1930 print 122); 1920 Sousse default: 197 from sgt1924 instead of 192 in sgt1929 (sgt1922-sgt1924 print 197 and the 1920 Sousse total 540 = 234 + 197 + 51 + 58; sgt1925-sgt1929 print 192); 1921 Tunis contradictory: 857 from sgt1924 instead of 257 in sgt1931 (sgt1922-sgt1924 print 857 and the 1921 Tunis total 2.485 = 857 + 589 + 217 + 822; sgt1925-sgt1930 print 257); 1924 Sousse contradictory: 343 from sgt1924 instead of 363 in sgt1932 (sgt1924 prints 343 and the 1924 Sousse total 1.038 = 343 + 461 + 42 + 192; sgt1925-sgt1930 print 363); 1934 Tunis contradictory: 7711 from sgt1935 instead of 7714 in sgt1936 (sgt1935 prints 7.711 and the 1934 Tunis total 15.133 = 7.711 + 6.067 + 912 + 443; sgt1936 prints 7.714).

The page-by-page survey of the chapter in every edition (every table found, with views) is in `justice_survey.md` and in `justice_validation.json` (`_survey`).

## Validation

- Checks against printed totals and identities: 548; passed: 449; failed: 99.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1914 p.55 (f58) fr_civil [Tunis] 1914: total = contradictory + default + preparatory + on_petition: cells give 2611, printed 2619 (difference 8)
  - sgt1915 p.57 (f39) fr_civil [Tunis] 1914: total = contradictory + default + preparatory + on_petition: cells give 2611, printed 2619 (difference 8)
  - sgt1916 p.57 (f40) fr_civil [Tunis] 1914: total = contradictory + default + preparatory + on_petition: cells give 2611, printed 2619 (difference 8)
  - sgt1916 p.59 (f41) fr_civil [Sousse] 1908: total = contradictory + default + preparatory + on_petition: cells give 1014, printed 1004 (difference -10)
  - sgt1916 p.59 (f41) fr_civil [Sousse] 1916: total = contradictory + default + preparatory + on_petition: cells give 373, printed 407 (difference 34)
  - sgt1917 p.61 (f41) fr_civil [Tunis] 1914: total = contradictory + default + preparatory + on_petition: cells give 2611, printed 2619 (difference 8)
  - sgt1917 p.61 (f41) fr_civil [Tunis] 1917: total = contradictory + default + preparatory + on_petition: cells give 1160, printed 1150 (difference -10)
  - sgt1917 p.63 (f42) fr_civil [Sousse] 1908: total = contradictory + default + preparatory + on_petition: cells give 1014, printed 1004 (difference -10)
  - sgt1917 p.63 (f42) fr_civil [Sousse] 1916: total = contradictory + default + preparatory + on_petition: cells give 373, printed 407 (difference 34)
  - sgt1918 p.63 (f42) fr_civil [Tunis] 1914: total = contradictory + default + preparatory + on_petition: cells give 2611, printed 2619 (difference 8)
  - sgt1918 p.63 (f42) fr_civil [Tunis] 1917: total = contradictory + default + preparatory + on_petition: cells give 1160, printed 1150 (difference -10)
  - sgt1918 p.65 (f43) fr_civil [Sousse] 1916: total = contradictory + default + preparatory + on_petition: cells give 373, printed 407 (difference 34)
  - sgt1919 p.63 (f42) fr_civil [Tunis] 1914: total = contradictory + default + preparatory + on_petition: cells give 2611, printed 2619 (difference 8)
  - sgt1919 p.63 (f42) fr_civil [Tunis] 1917: total = contradictory + default + preparatory + on_petition: cells give 1160, printed 1150 (difference -10)
  - sgt1919 p.65 (f43) fr_civil [Sousse] 1916: total = contradictory + default + preparatory + on_petition: cells give 350, printed 400 (difference 50)
  - sgt1920 p.63 (f43) fr_civil [Tunis] 1914: total = contradictory + default + preparatory + on_petition: cells give 2611, printed 2619 (difference 8)
  - sgt1920 p.63 (f43) fr_civil [Tunis] 1917: total = contradictory + default + preparatory + on_petition: cells give 1160, printed 1150 (difference -10)
  - sgt1920 p.65 (f44) fr_civil [Sousse] 1916: total = contradictory + default + preparatory + on_petition: cells give 350, printed 400 (difference 50)
  - sgt1921 p.63 (f42) fr_civil [Tunis] 1914: total = contradictory + default + preparatory + on_petition: cells give 2611, printed 2619 (difference 8)
  - sgt1921 p.63 (f42) fr_civil [Tunis] 1917: total = contradictory + default + preparatory + on_petition: cells give 1160, printed 1150 (difference -10)
  - sgt1921 p.65 (f43) fr_civil [Sousse] 1916: total = contradictory + default + preparatory + on_petition: cells give 350, printed 400 (difference 50)
  - sgt1922 p.63 (f87) fr_civil [Tunis] 1914: total = contradictory + default + preparatory + on_petition: cells give 2611, printed 2619 (difference 8)
  - sgt1922 p.63 (f87) fr_civil [Tunis] 1917: total = contradictory + default + preparatory + on_petition: cells give 1160, printed 1150 (difference -10)
  - sgt1922 p.65 (f89) fr_civil [Sousse] 1916: total = contradictory + default + preparatory + on_petition: cells give 350, printed 400 (difference 50)
  - sgt1923 p.72 (f570) fr_civil [Tunis] 1917: total = contradictory + default + preparatory + on_petition: cells give 1160, printed 1150 (difference -10)
  - sgt1923 p.74 (f572) fr_civil [Sousse] 1916: total = contradictory + default + preparatory + on_petition: cells give 350, printed 400 (difference 50)
  - sgt1924 p.70 (f1060) fr_civil [Tunis] 1917: total = contradictory + default + preparatory + on_petition: cells give 1160, printed 1150 (difference -10)
  - sgt1924 p.72 (f1062) fr_civil [Sousse] 1916: total = contradictory + default + preparatory + on_petition: cells give 350, printed 400 (difference 50)
  - sgt1925 p.70 (f94) fr_civil 1916: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 350, printed 400 (difference 50)
  - sgt1925 p.70 (f94) fr_civil 1920: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 535, printed 540 (difference 5)
  - sgt1925 p.70 (f94) fr_civil 1922: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 607, printed 602 (difference -5)
  - sgt1925 p.70 (f94) fr_civil 1924: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1058, printed 1038 (difference -20)
  - sgt1925 p.70 (f94) fr_civil 1917: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1160, printed 1150 (difference -10)
  - sgt1925 p.70 (f94) fr_civil 1918: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1168, printed 1223 (difference 55)
  - sgt1925 p.70 (f94) fr_civil 1921: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1885, printed 2485 (difference 600)
  - sgt1925 p.70 (f94) fr_civil 1924: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 3075, printed 3025 (difference -50)
  - sgt1926 p.80 (f644) fr_civil 1920: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 535, printed 540 (difference 5)
  - sgt1926 p.80 (f644) fr_civil 1922: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 607, printed 602 (difference -5)
  - sgt1926 p.80 (f644) fr_civil 1924: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1058, printed 1038 (difference -20)
  - sgt1926 p.80 (f644) fr_civil 1917: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1160, printed 1150 (difference -10)
  - sgt1926 p.80 (f644) fr_civil 1918: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1168, printed 1223 (difference 55)
  - sgt1926 p.80 (f644) fr_civil 1921: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1885, printed 2485 (difference 600)
  - sgt1926 p.80 (f644) fr_civil 1924: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 3075, printed 3025 (difference -50)
  - sgt1927 p.82 (f106) fr_civil 1920: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 535, printed 540 (difference 5)
  - sgt1927 p.82 (f106) fr_civil 1922: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 607, printed 602 (difference -5)
  - sgt1927 p.82 (f106) fr_civil 1924: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1058, printed 1038 (difference -20)
  - sgt1927 p.82 (f106) fr_civil 1927: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1224, printed 1233 (difference 9)
  - sgt1927 p.82 (f106) fr_civil 1918: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1168, printed 1223 (difference 55)
  - sgt1927 p.82 (f106) fr_civil 1921: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1885, printed 2485 (difference 600)
  - sgt1927 p.82 (f106) fr_civil 1924: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 3075, printed 3025 (difference -50)
  - sgt1928 p.78 (f630) fr_civil 1920: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 535, printed 540 (difference 5)
  - sgt1928 p.78 (f630) fr_civil 1922: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 607, printed 602 (difference -5)
  - sgt1928 p.78 (f630) fr_civil 1924: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1058, printed 1038 (difference -20)
  - sgt1928 p.78 (f630) fr_civil 1927: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1224, printed 1233 (difference 9)
  - sgt1928 p.78 (f630) fr_civil 1928: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1467, printed 1489 (difference 22)
  - sgt1928 p.78 (f630) fr_civil 1921: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1885, printed 2485 (difference 600)
  - sgt1928 p.78 (f630) fr_civil 1924: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 3075, printed 3025 (difference -50)
  - sgt1929 p.80 (f108) fr_civil 1920: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 535, printed 540 (difference 5)
  - sgt1929 p.80 (f108) fr_civil 1922: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 607, printed 602 (difference -5)
  - sgt1929 p.80 (f108) fr_civil 1924: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1058, printed 1038 (difference -20)
  - sgt1929 p.80 (f108) fr_civil 1927: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1224, printed 1233 (difference 9)
  - sgt1929 p.80 (f108) fr_civil 1928: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1467, printed 1489 (difference 22)
  - sgt1929 p.80 (f108) fr_civil 1929: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 2004, printed 1933 (difference -71)
  - sgt1929 p.80 (f108) fr_civil 1921: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1885, printed 2485 (difference 600)
  - sgt1929 p.80 (f108) fr_civil 1924: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 3075, printed 3025 (difference -50)
  - sgt1929 p.80 (f108) fr_civil 1929: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 5825, printed 5225 (difference -600)
  - sgt1930 p.84 (f642) fr_civil 1922: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 607, printed 602 (difference -5)
  - sgt1930 p.84 (f642) fr_civil 1924: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1058, printed 1038 (difference -20)
  - sgt1930 p.84 (f642) fr_civil 1927: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1224, printed 1233 (difference 9)
  - sgt1930 p.84 (f642) fr_civil 1928: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1467, printed 1489 (difference 22)
  - sgt1930 p.84 (f642) fr_civil 1929: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 2004, printed 1933 (difference -71)
  - sgt1930 p.84 (f642) fr_civil 1921: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1885, printed 2485 (difference 600)
  - sgt1930 p.84 (f642) fr_civil 1924: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 3075, printed 3025 (difference -50)
  - sgt1930 p.84 (f642) fr_civil 1929: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 5825, printed 5225 (difference -600)
  - sgt1931 p.90 (f94) fr_civil 1922: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 607, printed 602 (difference -5)
  - sgt1931 p.90 (f94) fr_civil 1924: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1058, printed 1038 (difference -20)
  - sgt1931 p.90 (f94) fr_civil 1927: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1224, printed 1233 (difference 9)
  - sgt1931 p.90 (f94) fr_civil 1928: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1467, printed 1489 (difference 22)
  - sgt1931 p.90 (f94) fr_civil 1929: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 2004, printed 1933 (difference -71)
  - sgt1931 p.90 (f94) fr_civil 1921: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 1885, printed 2485 (difference 600)
  - sgt1931 p.90 (f94) fr_civil 1924: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 3075, printed 3025 (difference -50)
  - sgt1931 p.90 (f94) fr_civil 1929: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 5825, printed 5225 (difference -600)
  - sgt1932 p.90 (f58) fr_civil 1922: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 607, printed 602 (difference -5)
  - sgt1932 p.90 (f58) fr_civil 1924: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1058, printed 1038 (difference -20)
  - sgt1932 p.90 (f58) fr_civil 1927: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1224, printed 1233 (difference 9)
  - sgt1932 p.90 (f58) fr_civil 1928: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1467, printed 1489 (difference 22)
  - sgt1932 p.90 (f58) fr_civil 1929: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 2004, printed 1933 (difference -71)
  - sgt1932 p.90 (f58) fr_civil 1932: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1447, printed 1547 (difference 100)
  - sgt1932 p.90 (f58) fr_civil 1924: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 3075, printed 3025 (difference -50)
  - sgt1932 p.90 (f58) fr_civil 1929: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 5825, printed 5225 (difference -600)
  - sgt1933 p.60 (f43) fr_civil 1932: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1447, printed 1547 (difference 100)
  - sgt1933 p.60 (f43) fr_civil 1933: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 13629, printed 12953 (difference -676)
  - sgt1934 p.56 (f41) fr_civil 1932: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse: cells give 1447, printed 1547 (difference 100)
  - sgt1934 p.56 (f41) fr_civil 1933: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 13629, printed 12953 (difference -676)
  - sgt1935 p.52 (f72) fr_civil 1933: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 13629, printed 12953 (difference -676)
  - sgt1936 p.43 (f54) fr_civil 1934: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 15136, printed 15133 (difference -3)
  - sgt1936 p.43 (f54) fr_civil 1936: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 9825, printed 11456 (difference 1631)
  - sgt1937 p.43 (f24) fr_civil 1936: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 9825, printed 11456 (difference 1631)
  - sgt1938 p.41 (f23) fr_civil 1936: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis: cells give 9825, printed 11456 (difference 1631)

- Overlapping printings: 1726 cell comparisons with other editions printing the same cell; 66 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1912 / Sousse /  /  /  /  / contradictory | sgt1913 | 864 | sgt1921 | 217 |
| 1912 / Sousse /  /  /  /  / contradictory | sgt1914 | 864 | sgt1921 | 217 |
| 1912 / Sousse /  /  /  /  / contradictory | sgt1915 | 864 | sgt1921 | 217 |
| 1912 / Sousse /  /  /  /  / contradictory | sgt1916 | 864 | sgt1921 | 217 |
| 1912 / Sousse /  /  /  /  / contradictory | sgt1917 | 864 | sgt1921 | 217 |
| 1912 / Sousse /  /  /  /  / contradictory | sgt1918 | 864 | sgt1921 | 217 |
| 1912 / Sousse /  /  /  /  / default | sgt1913 | 231 | sgt1921 | 218 |
| 1912 / Sousse /  /  /  /  / default | sgt1914 | 231 | sgt1921 | 218 |
| 1912 / Sousse /  /  /  /  / default | sgt1915 | 231 | sgt1921 | 218 |
| 1912 / Sousse /  /  /  /  / default | sgt1916 | 231 | sgt1921 | 218 |
| 1912 / Sousse /  /  /  /  / default | sgt1917 | 231 | sgt1921 | 218 |
| 1912 / Sousse /  /  /  /  / default | sgt1918 | 231 | sgt1921 | 218 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1913 | 40 | sgt1921 | 65 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1914 | 40 | sgt1921 | 65 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1915 | 40 | sgt1921 | 65 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1916 | 40 | sgt1921 | 65 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1917 | 40 | sgt1921 | 65 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1918 | 40 | sgt1921 | 65 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1913 | 254 | sgt1922 | 209 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1914 | 254 | sgt1922 | 209 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1915 | 254 | sgt1922 | 209 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1916 | 254 | sgt1922 | 209 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1917 | 254 | sgt1922 | 209 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1918 | 254 | sgt1922 | 209 |
| 1914 / Sousse /  /  /  /  / contradictory | sgt1914 | 364 | sgt1923 | 287 |
| 1914 / Sousse /  /  /  /  / contradictory | sgt1915 | 364 | sgt1923 | 287 |
| 1914 / Sousse /  /  /  /  / contradictory | sgt1916 | 364 | sgt1923 | 287 |
| 1914 / Sousse /  /  /  /  / contradictory | sgt1917 | 364 | sgt1923 | 287 |
| 1914 / Sousse /  /  /  /  / contradictory | sgt1918 | 364 | sgt1923 | 287 |
| 1915 / Sousse /  /  /  /  / contradictory | sgt1915 | 175 | sgt1924 | 151 |
| 1915 / Sousse /  /  /  /  / contradictory | sgt1916 | 175 | sgt1924 | 151 |
| 1915 / Sousse /  /  /  /  / contradictory | sgt1917 | 175 | sgt1924 | 151 |
| 1915 / Sousse /  /  /  /  / contradictory | sgt1918 | 175 | sgt1924 | 151 |
| 1916 / Sousse /  /  /  /  / contradictory | sgt1916 | 183 | sgt1925 | 160 |
| 1916 / Sousse /  /  /  /  / contradictory | sgt1917 | 183 | sgt1925 | 160 |
| 1916 / Sousse /  /  /  /  / contradictory | sgt1918 | 183 | sgt1925 | 160 |
| 1917 / Sousse /  /  /  /  / contradictory | sgt1917 | 243 | sgt1926 | 181 |
| 1917 / Sousse /  /  /  /  / contradictory | sgt1918 | 243 | sgt1926 | 181 |
| 1918 / Tunis /  /  /  /  / preparatory | sgt1918 | 177 | sgt1927 | 122 |
| 1918 / Tunis /  /  /  /  / preparatory | sgt1919 | 177 | sgt1927 | 122 |
| 1918 / Tunis /  /  /  /  / preparatory | sgt1920 | 177 | sgt1927 | 122 |
| 1918 / Tunis /  /  /  /  / preparatory | sgt1921 | 177 | sgt1927 | 122 |
| 1918 / Tunis /  /  /  /  / preparatory | sgt1922 | 177 | sgt1927 | 122 |
| 1918 / Tunis /  /  /  /  / preparatory | sgt1923 | 177 | sgt1927 | 122 |
| 1918 / Tunis /  /  /  /  / preparatory | sgt1924 | 177 | sgt1927 | 122 |
| 1918 / Sousse /  /  /  /  / contradictory | sgt1918 | 159 | sgt1927 | 112 |
| 1920 / Sousse /  /  /  /  / default | sgt1920 | 197 | sgt1929 | 192 |
| 1920 / Sousse /  /  /  /  / default | sgt1921 | 197 | sgt1929 | 192 |
| 1920 / Sousse /  /  /  /  / default | sgt1922 | 197 | sgt1929 | 192 |
| 1920 / Sousse /  /  /  /  / default | sgt1923 | 197 | sgt1929 | 192 |
| 1920 / Sousse /  /  /  /  / default | sgt1924 | 197 | sgt1929 | 192 |
| 1921 / Tunis /  /  /  /  / contradictory | sgt1921 | 857 | sgt1931 | 257 |
| 1921 / Tunis /  /  /  /  / contradictory | sgt1922 | 857 | sgt1931 | 257 |
| 1921 / Tunis /  /  /  /  / contradictory | sgt1923 | 857 | sgt1931 | 257 |
| 1921 / Tunis /  /  /  /  / contradictory | sgt1924 | 857 | sgt1931 | 257 |
| 1924 / Sousse /  /  /  /  / contradictory | sgt1924 | 343 | sgt1932 | 363 |
| 1931 / Sousse /  /  /  /  / contradictory | sgt1931 | 0 | sgt1933 | 684 |
| 1931 / Sousse /  /  /  /  / default | sgt1931 | 0 | sgt1933 | 478 |
| 1931 / Sousse /  /  /  /  / preparatory | sgt1931 | 0 | sgt1933 | 42 |
| 1931 / Sousse /  /  /  /  / on_petition | sgt1931 | 0 | sgt1933 | 206 |
| 1934 / Tunis /  /  /  /  / contradictory | sgt1934 | 7711 | sgt1936 | 7714 |
| 1934 / Tunis /  /  /  /  / contradictory | sgt1935 | 7711 | sgt1936 | 7714 |
| 1934 / Sousse /  /  /  /  / contradictory | sgt1934 | 0 | sgt1936 | 708 |
| 1934 / Sousse /  /  /  /  / default | sgt1934 | 0 | sgt1936 | 283 |
| 1934 / Sousse /  /  /  /  / preparatory | sgt1934 | 0 | sgt1936 | 78 |
| 1934 / Sousse /  /  /  /  / on_petition | sgt1934 | 0 | sgt1936 | 114 |

- Flagged cells: reprint_corrected: 5.

  - sgt1924 p.72 1924 Sousse / contradictory = 343 (reprint_corrected)
  - sgt1924 p.72 1920 Sousse / default = 197 (reprint_corrected)
  - sgt1924 p.70 1921 Tunis / contradictory = 857 (reprint_corrected)
  - sgt1935 p.52 1934 Tunis / contradictory = 7711 (reprint_corrected)
  - sgt1924 p.70 1918 Tunis / preparatory = 177 (reprint_corrected)

## Image versus OCR

- Read cell by cell on the page images (19 printings): sgt1918 f42 Tunis, sgt1918 f43 Sousse, sgt1919 f42 Tunis, sgt1919 f43 Sousse, sgt1920 f43 Tunis, sgt1920 f44 Sousse, sgt1921 f42 Tunis, sgt1921 f43 Sousse, sgt1925 f94, sgt1926 f644, sgt1931 f94, sgt1932 f58, sgt1933 f43, sgt1934 f41, sgt1935 f72, sgt1936 f54, sgt1937 f24, sgt1938 f23, sgt1939 f49.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (20 printings): sgt1913 f55 Tunis, sgt1913 f57 Sousse, sgt1914 f58 Tunis, sgt1914 f60 Sousse, sgt1915 f39 Tunis, sgt1915 f40 Sousse, sgt1916 f40 Tunis, sgt1916 f41 Sousse, sgt1917 f41 Tunis, sgt1917 f42 Sousse, sgt1922 f87 Tunis, sgt1922 f89 Sousse, sgt1923 f570 Tunis, sgt1923 f572 Sousse, sgt1924 f1060 Tunis, sgt1924 f1062 Sousse, sgt1927 f106, sgt1928 f630 (1928 line), sgt1929 f108 (1929 line), sgt1930 f642 (1928 and 1930 lines).
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 1.
