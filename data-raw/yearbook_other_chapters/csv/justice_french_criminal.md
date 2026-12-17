# Justice française : affaires criminelles et correctionnelles jugées, par tribunal

*French justice: criminal and correctional cases judged, by court.*

Source: *Statistique générale de la Tunisie*, chapter *Justice*, editions sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1915 (`bc6p06xjjwk`): p. 57, f39; sgt1916 (`bc6p06xk9vb`): p. 57, f40, p. 59, f41; sgt1917 (`bc6p06xm9zn`): p. 61, f41, p. 63, f42; sgt1918 (`bc6p06xkhhr`): p. 63, f42, p. 65, f43; sgt1919 (`bc6p06x1hp2`): p. 63, f42, p. 65, f43; sgt1920 (`bc6p06xn9c2`): p. 63, f43, p. 65, f44; sgt1921 (`bc6p06x1hnq`): p. 63, f42, p. 65, f43; sgt1922 (`bpt6k9105649x`): p. 63, f87, p. 65, f89; sgt1923 (`bpt6k9105649x`): p. 72, f570, p. 74, f572; sgt1924 (`bpt6k9105649x`): p. 70, f1060, p. 72, f1062; sgt1925 (`bpt6k9105650k`): p. 70, f94; sgt1926 (`bpt6k9105650k`): p. 80, f644; sgt1927 (`bpt6k91056510`): p. 82, f106; sgt1928 (`bpt6k91056510`): p. 78, f630; sgt1929 (`bpt6k9105652d`): p. 80, f108; sgt1931 (`bc6p06z32h3`): p. 90, f94; sgt1932 (`bc6p06xpg03`): p. 90, f58; sgt1933 (`bc6p06xpt1j`): p. 60, f43; sgt1934 (`bc6p06xk6pp`): p. 56, f41; sgt1935 (`bpt6k9105653t`): p. 52, f72; sgt1936 (`bpt6k91056547`): p. 43, f54; sgt1937 (`bc6p06xjj40`): p. 43, f24; sgt1938 (`bc6p06xkf8q`): p. 41, f23; sgt1939 (`bpt6k9105739w`): p. 43, f49.

Transcriptions: `../transcribed/justice_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_justice.py build`.

Rows: 330. Years: 1885, 1886, 1887, 1888, 1889, 1890, 1891, 1892, 1893, 1894, 1895, 1896, 1897, 1898, 1899, 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Unit: number of cases.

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

"Affaires criminelles et correctionnelles": criminal cases judged (by the criminal court) and correctional cases judged after a hearing of both parties (contradictoirement) or by default (par défaut), per year, for the Tribunal de première instance of Tunis and of Sousse. The printed *Totaux* (not stored, used for the row check) exclude, says the footnote, "the default cases brought back on opposition" (affaires par défaut revenues sur opposition).

The page-by-page survey of the chapter in every edition (every table found, with views) is in `justice_survey.md` and in `justice_validation.json` (`_survey`).

## Validation

- Checks against printed totals and identities: 566; passed: 481; failed: 85.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.55 (f55) fr_criminal [Sousse] 1903: total = criminal + correctional_contradictory + correctional_default: cells give 337, printed 325 (difference -12)
  - sgt1914 p.55 (f58) fr_criminal [Tunis] 1914: total = criminal + correctional_contradictory + correctional_default: cells give 1866, printed 1820 (difference -46)
  - sgt1917 p.61 (f41) fr_criminal [Tunis] 1917: total = criminal + correctional_contradictory + correctional_default: cells give 1305, printed 1287 (difference -18)
  - sgt1918 p.63 (f42) fr_criminal [Tunis] 1917: total = criminal + correctional_contradictory + correctional_default: cells give 1305, printed 1287 (difference -18)
  - sgt1919 p.63 (f42) fr_criminal [Tunis] 1917: total = criminal + correctional_contradictory + correctional_default: cells give 1305, printed 1287 (difference -18)
  - sgt1919 p.63 (f42) fr_criminal [Tunis] 1919: total = criminal + correctional_contradictory + correctional_default: cells give 1495, printed 1473 (difference -22)
  - sgt1920 p.63 (f43) fr_criminal [Tunis] 1917: total = criminal + correctional_contradictory + correctional_default: cells give 1305, printed 1287 (difference -18)
  - sgt1920 p.63 (f43) fr_criminal [Tunis] 1919: total = criminal + correctional_contradictory + correctional_default: cells give 1495, printed 1473 (difference -22)
  - sgt1920 p.65 (f44) fr_criminal [Sousse] 1920: total = criminal + correctional_contradictory + correctional_default: cells give 538, printed 520 (difference -18)
  - sgt1921 p.63 (f42) fr_criminal [Tunis] 1917: total = criminal + correctional_contradictory + correctional_default: cells give 1305, printed 1287 (difference -18)
  - sgt1921 p.63 (f42) fr_criminal [Tunis] 1919: total = criminal + correctional_contradictory + correctional_default: cells give 1495, printed 1473 (difference -22)
  - sgt1921 p.63 (f42) fr_criminal [Tunis] 1921: total = criminal + correctional_contradictory + correctional_default: cells give 2242, printed 2198 (difference -44)
  - sgt1921 p.65 (f43) fr_criminal [Sousse] 1920: total = criminal + correctional_contradictory + correctional_default: cells give 538, printed 520 (difference -18)
  - sgt1922 p.63 (f87) fr_criminal [Tunis] 1917: total = criminal + correctional_contradictory + correctional_default: cells give 1305, printed 1287 (difference -18)
  - sgt1922 p.63 (f87) fr_criminal [Tunis] 1919: total = criminal + correctional_contradictory + correctional_default: cells give 1495, printed 1473 (difference -22)
  - sgt1922 p.63 (f87) fr_criminal [Tunis] 1921: total = criminal + correctional_contradictory + correctional_default: cells give 2242, printed 2198 (difference -44)
  - sgt1922 p.65 (f89) fr_criminal [Sousse] 1920: total = criminal + correctional_contradictory + correctional_default: cells give 538, printed 520 (difference -18)
  - sgt1923 p.72 (f570) fr_criminal [Tunis] 1917: total = criminal + correctional_contradictory + correctional_default: cells give 1305, printed 1287 (difference -18)
  - sgt1923 p.72 (f570) fr_criminal [Tunis] 1919: total = criminal + correctional_contradictory + correctional_default: cells give 1495, printed 1473 (difference -22)
  - sgt1923 p.72 (f570) fr_criminal [Tunis] 1921: total = criminal + correctional_contradictory + correctional_default: cells give 2242, printed 2198 (difference -44)
  - sgt1923 p.74 (f572) fr_criminal [Sousse] 1920: total = criminal + correctional_contradictory + correctional_default: cells give 538, printed 520 (difference -18)
  - sgt1923 p.74 (f572) fr_criminal [Sousse] 1923: total = criminal + correctional_contradictory + correctional_default: cells give 449, printed 432 (difference -17)
  - sgt1924 p.70 (f1060) fr_criminal [Tunis] 1917: total = criminal + correctional_contradictory + correctional_default: cells give 1305, printed 1287 (difference -18)
  - sgt1924 p.70 (f1060) fr_criminal [Tunis] 1919: total = criminal + correctional_contradictory + correctional_default: cells give 1495, printed 1473 (difference -22)
  - sgt1924 p.70 (f1060) fr_criminal [Tunis] 1921: total = criminal + correctional_contradictory + correctional_default: cells give 2242, printed 2198 (difference -44)
  - sgt1924 p.72 (f1062) fr_criminal [Sousse] 1920: total = criminal + correctional_contradictory + correctional_default: cells give 538, printed 520 (difference -18)
  - sgt1924 p.72 (f1062) fr_criminal [Sousse] 1923: total = criminal + correctional_contradictory + correctional_default: cells give 449, printed 432 (difference -17)
  - sgt1925 p.70 (f94) fr_criminal 1920: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 638, printed 520 (difference -118)
  - sgt1925 p.70 (f94) fr_criminal 1923: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 449, printed 432 (difference -17)
  - sgt1925 p.70 (f94) fr_criminal 1917: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1305, printed 1287 (difference -18)
  - sgt1925 p.70 (f94) fr_criminal 1919: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1495, printed 1473 (difference -22)
  - sgt1925 p.70 (f94) fr_criminal 1921: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2242, printed 2198 (difference -44)
  - sgt1925 p.70 (f94) fr_criminal 1925: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2079, printed 2050 (difference -29)
  - sgt1926 p.80 (f644) fr_criminal 1920: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 638, printed 520 (difference -118)
  - sgt1926 p.80 (f644) fr_criminal 1923: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 449, printed 432 (difference -17)
  - sgt1926 p.80 (f644) fr_criminal 1917: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1305, printed 1287 (difference -18)
  - sgt1926 p.80 (f644) fr_criminal 1919: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1495, printed 1473 (difference -22)
  - sgt1926 p.80 (f644) fr_criminal 1921: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2242, printed 2198 (difference -44)
  - sgt1926 p.80 (f644) fr_criminal 1925: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2079, printed 2050 (difference -29)
  - sgt1926 p.80 (f644) fr_criminal 1926: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1824, printed 1787 (difference -37)
  - sgt1927 p.82 (f106) fr_criminal 1920: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 638, printed 520 (difference -118)
  - sgt1927 p.82 (f106) fr_criminal 1923: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 449, printed 432 (difference -17)
  - sgt1927 p.82 (f106) fr_criminal 1919: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1495, printed 1473 (difference -22)
  - sgt1927 p.82 (f106) fr_criminal 1921: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2242, printed 2198 (difference -44)
  - sgt1927 p.82 (f106) fr_criminal 1925: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2079, printed 2050 (difference -29)
  - sgt1927 p.82 (f106) fr_criminal 1926: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1824, printed 1787 (difference -37)
  - sgt1928 p.78 (f630) fr_criminal 1920: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 638, printed 520 (difference -118)
  - sgt1928 p.78 (f630) fr_criminal 1923: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 449, printed 432 (difference -17)
  - sgt1928 p.78 (f630) fr_criminal 1928: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 702, printed 704 (difference 2)
  - sgt1928 p.78 (f630) fr_criminal 1919: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1495, printed 1473 (difference -22)
  - sgt1928 p.78 (f630) fr_criminal 1921: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2242, printed 2198 (difference -44)
  - sgt1928 p.78 (f630) fr_criminal 1925: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2079, printed 2050 (difference -29)
  - sgt1928 p.78 (f630) fr_criminal 1926: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1824, printed 1787 (difference -37)
  - sgt1929 p.80 (f108) fr_criminal 1920: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 638, printed 520 (difference -118)
  - sgt1929 p.80 (f108) fr_criminal 1923: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 449, printed 432 (difference -17)
  - sgt1929 p.80 (f108) fr_criminal 1928: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 702, printed 704 (difference 2)
  - sgt1929 p.80 (f108) fr_criminal 1929: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 711, printed 712 (difference 1)
  - sgt1929 p.80 (f108) fr_criminal 1921: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2242, printed 2198 (difference -44)
  - sgt1929 p.80 (f108) fr_criminal 1925: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2079, printed 2050 (difference -29)
  - sgt1929 p.80 (f108) fr_criminal 1926: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1824, printed 1787 (difference -37)
  - sgt1929 p.80 (f108) fr_criminal 1929: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2269, printed 2236 (difference -33)
  - sgt1930 p.84 (f642) fr_criminal 1923: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 449, printed 432 (difference -17)
  - sgt1930 p.84 (f642) fr_criminal 1928: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 702, printed 704 (difference 2)
  - sgt1930 p.84 (f642) fr_criminal 1929: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 711, printed 712 (difference 1)
  - sgt1930 p.84 (f642) fr_criminal 1921: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2242, printed 2198 (difference -44)
  - sgt1930 p.84 (f642) fr_criminal 1925: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2079, printed 2050 (difference -29)
  - sgt1930 p.84 (f642) fr_criminal 1926: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1824, printed 1787 (difference -37)
  - sgt1930 p.84 (f642) fr_criminal 1929: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2269, printed 2236 (difference -33)
  - sgt1931 p.90 (f94) fr_criminal 1923: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 449, printed 432 (difference -17)
  - sgt1931 p.90 (f94) fr_criminal 1929: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 711, printed 712 (difference 1)
  - sgt1931 p.90 (f94) fr_criminal 1921: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2242, printed 2498 (difference 256)
  - sgt1931 p.90 (f94) fr_criminal 1925: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2079, printed 2050 (difference -29)
  - sgt1931 p.90 (f94) fr_criminal 1926: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1824, printed 1787 (difference -37)
  - sgt1931 p.90 (f94) fr_criminal 1929: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2269, printed 2236 (difference -33)
  - sgt1932 p.90 (f58) fr_criminal 1923: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 449, printed 432 (difference -17)
  - sgt1932 p.90 (f58) fr_criminal 1928: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 702, printed 704 (difference 2)
  - sgt1932 p.90 (f58) fr_criminal 1929: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 711, printed 712 (difference 1)
  - sgt1932 p.90 (f58) fr_criminal 1931: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 704, printed 604 (difference -100)
  - sgt1932 p.90 (f58) fr_criminal 1925: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2079, printed 2050 (difference -29)
  - sgt1932 p.90 (f58) fr_criminal 1926: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 1824, printed 1787 (difference -37)
  - sgt1932 p.90 (f58) fr_criminal 1929: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 2269, printed 2236 (difference -33)
  - sgt1933 p.60 (f43) fr_criminal 1931: total@Sousse = criminal@Sousse + correctional_contradictory@Sousse + correctional_default@Sousse: cells give 704, printed 604 (difference -100)
  - sgt1933 p.60 (f43) fr_criminal 1933: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 3390, printed 3384 (difference -6)
  - sgt1934 p.56 (f41) fr_criminal 1933: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 3390, printed 3384 (difference -6)
  - sgt1935 p.52 (f72) fr_criminal 1933: total@Tunis = criminal@Tunis + correctional_contradictory@Tunis + correctional_default@Tunis: cells give 3390, printed 3384 (difference -6)

- Overlapping printings: 1368 cell comparisons with other editions printing the same cell; 54 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1903 / Sousse /  /  /  /  / criminal | sgt1913 | 20 | sgt1915 | 8 |
| 1910 / Sousse /  /  /  /  / correctional_contradictory | sgt1913 | 405 | sgt1919 | 454 |
| 1910 / Sousse /  /  /  /  / correctional_contradictory | sgt1914 | 405 | sgt1919 | 454 |
| 1910 / Sousse /  /  /  /  / correctional_contradictory | sgt1915 | 405 | sgt1919 | 454 |
| 1910 / Sousse /  /  /  /  / correctional_contradictory | sgt1916 | 405 | sgt1919 | 454 |
| 1910 / Sousse /  /  /  /  / correctional_contradictory | sgt1917 | 405 | sgt1919 | 454 |
| 1910 / Sousse /  /  /  /  / correctional_contradictory | sgt1918 | 405 | sgt1919 | 454 |
| 1910 / Sousse /  /  /  /  / correctional_default | sgt1913 | 94 | sgt1919 | 89 |
| 1910 / Sousse /  /  /  /  / correctional_default | sgt1914 | 94 | sgt1919 | 89 |
| 1910 / Sousse /  /  /  /  / correctional_default | sgt1915 | 94 | sgt1919 | 89 |
| 1910 / Sousse /  /  /  /  / correctional_default | sgt1916 | 94 | sgt1919 | 89 |
| 1910 / Sousse /  /  /  /  / correctional_default | sgt1917 | 94 | sgt1919 | 89 |
| 1910 / Sousse /  /  /  /  / correctional_default | sgt1918 | 94 | sgt1919 | 89 |
| 1911 / Sousse /  /  /  /  / correctional_contradictory | sgt1913 | 446 | sgt1920 | 461 |
| 1911 / Sousse /  /  /  /  / correctional_contradictory | sgt1914 | 446 | sgt1920 | 461 |
| 1911 / Sousse /  /  /  /  / correctional_contradictory | sgt1915 | 446 | sgt1920 | 461 |
| 1911 / Sousse /  /  /  /  / correctional_contradictory | sgt1916 | 446 | sgt1920 | 461 |
| 1911 / Sousse /  /  /  /  / correctional_contradictory | sgt1917 | 446 | sgt1920 | 461 |
| 1911 / Sousse /  /  /  /  / correctional_contradictory | sgt1918 | 446 | sgt1920 | 461 |
| 1911 / Sousse /  /  /  /  / correctional_default | sgt1913 | 75 | sgt1920 | 100 |
| 1911 / Sousse /  /  /  /  / correctional_default | sgt1914 | 75 | sgt1920 | 100 |
| 1911 / Sousse /  /  /  /  / correctional_default | sgt1915 | 75 | sgt1920 | 100 |
| 1911 / Sousse /  /  /  /  / correctional_default | sgt1916 | 75 | sgt1920 | 100 |
| 1911 / Sousse /  /  /  /  / correctional_default | sgt1917 | 75 | sgt1920 | 100 |
| 1911 / Sousse /  /  /  /  / correctional_default | sgt1918 | 75 | sgt1920 | 100 |
| 1912 / Sousse /  /  /  /  / correctional_contradictory | sgt1913 | 453 | sgt1921 | 506 |
| 1912 / Sousse /  /  /  /  / correctional_contradictory | sgt1914 | 453 | sgt1921 | 506 |
| 1912 / Sousse /  /  /  /  / correctional_contradictory | sgt1915 | 453 | sgt1921 | 506 |
| 1912 / Sousse /  /  /  /  / correctional_contradictory | sgt1916 | 453 | sgt1921 | 506 |
| 1912 / Sousse /  /  /  /  / correctional_contradictory | sgt1917 | 453 | sgt1921 | 506 |
| 1912 / Sousse /  /  /  /  / correctional_contradictory | sgt1918 | 453 | sgt1921 | 506 |
| 1912 / Sousse /  /  /  /  / correctional_default | sgt1913 | 99 | sgt1921 | 96 |
| 1912 / Sousse /  /  /  /  / correctional_default | sgt1914 | 99 | sgt1921 | 96 |
| 1912 / Sousse /  /  /  /  / correctional_default | sgt1915 | 99 | sgt1921 | 96 |
| 1912 / Sousse /  /  /  /  / correctional_default | sgt1916 | 99 | sgt1921 | 96 |
| 1912 / Sousse /  /  /  /  / correctional_default | sgt1917 | 99 | sgt1921 | 96 |
| 1912 / Sousse /  /  /  /  / correctional_default | sgt1918 | 99 | sgt1921 | 96 |
| 1914 / Sousse /  /  /  /  / correctional_contradictory | sgt1914 | 479 | sgt1923 | 487 |
| 1914 / Sousse /  /  /  /  / correctional_contradictory | sgt1915 | 479 | sgt1923 | 487 |
| 1914 / Sousse /  /  /  /  / correctional_contradictory | sgt1916 | 479 | sgt1923 | 487 |
| 1914 / Sousse /  /  /  /  / correctional_contradictory | sgt1917 | 479 | sgt1923 | 487 |
| 1914 / Sousse /  /  /  /  / correctional_contradictory | sgt1918 | 479 | sgt1923 | 487 |
| 1920 / Sousse /  /  /  /  / correctional_contradictory | sgt1920 | 416 | sgt1929 | 516 |
| 1920 / Sousse /  /  /  /  / correctional_contradictory | sgt1921 | 416 | sgt1929 | 516 |
| 1920 / Sousse /  /  /  /  / correctional_contradictory | sgt1922 | 416 | sgt1929 | 516 |
| 1920 / Sousse /  /  /  /  / correctional_contradictory | sgt1923 | 416 | sgt1929 | 516 |
| 1920 / Sousse /  /  /  /  / correctional_contradictory | sgt1924 | 416 | sgt1929 | 516 |
| 1928 / Sousse /  /  /  /  / correctional_contradictory | sgt1931 | 535 | sgt1932 | 533 |
| 1931 / Sousse /  /  /  /  / criminal | sgt1931 | 0 | sgt1933 | 9 |
| 1931 / Sousse /  /  /  /  / correctional_contradictory | sgt1931 | 0 | sgt1933 | 524 |
| 1931 / Sousse /  /  /  /  / correctional_default | sgt1931 | 0 | sgt1933 | 171 |
| 1934 / Sousse /  /  /  /  / criminal | sgt1934 | 0 | sgt1936 | 13 |
| 1934 / Sousse /  /  /  /  / correctional_contradictory | sgt1934 | 0 | sgt1936 | 454 |
| 1934 / Sousse /  /  /  /  / correctional_default | sgt1934 | 0 | sgt1936 | 161 |

- Flagged cells: none.

## Image versus OCR

- Read cell by cell on the page images (20 printings): sgt1918 f42 Tunis, sgt1918 f43 Sousse, sgt1919 f42 Tunis, sgt1919 f43 Sousse, sgt1920 f43 Tunis, sgt1920 f44 Sousse, sgt1921 f42 Tunis, sgt1921 f43 Sousse, sgt1924 f1060 Tunis, sgt1925 f94, sgt1926 f644, sgt1931 f94, sgt1932 f58, sgt1933 f43, sgt1934 f41, sgt1935 f72, sgt1936 f54, sgt1937 f24, sgt1938 f23, sgt1939 f49.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (19 printings): sgt1913 f55 Tunis, sgt1913 f55 Sousse, sgt1914 f58 Tunis, sgt1914 f58 Sousse, sgt1915 f39 Tunis, sgt1915 f39 Sousse, sgt1916 f40 Tunis, sgt1916 f41 Sousse, sgt1917 f41 Tunis, sgt1917 f42 Sousse, sgt1922 f87 Tunis, sgt1922 f89 Sousse, sgt1923 f570 Tunis, sgt1923 f572 Sousse, sgt1924 f1062 Sousse, sgt1927 f106, sgt1928 f630 (1928 line), sgt1929 f108 (1929 line), sgt1930 f642 (1930 line).
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 1.
