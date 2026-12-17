# Justice française : affaires commerciales, par tribunal

*French justice: commercial cases, by court.*

Source: *Statistique générale de la Tunisie*, chapter *Justice*, editions sgt1913, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 56, f56, p. 58, f58; sgt1915 (`bc6p06xjjwk`): p. 58, f40, p. 60, f41; sgt1916 (`bc6p06xk9vb`): p. 58, f41, p. 60, f42; sgt1917 (`bc6p06xm9zn`): p. 62, f42, p. 64, f43; sgt1918 (`bc6p06xkhhr`): p. 64, f43, p. 66, f44; sgt1919 (`bc6p06x1hp2`): p. 64, f43, p. 66, f44; sgt1920 (`bc6p06xn9c2`): p. 64, f44, p. 66, f45; sgt1921 (`bc6p06x1hnq`): p. 64, f43, p. 66, f44; sgt1922 (`bpt6k9105649x`): p. 64, f88, p. 66, f90; sgt1923 (`bpt6k9105649x`): p. 73, f571, p. 75, f573; sgt1924 (`bpt6k9105649x`): p. 71, f1061, p. 73, f1063; sgt1925 (`bpt6k9105650k`): p. 71, f95; sgt1926 (`bpt6k9105650k`): p. 81, f645; sgt1927 (`bpt6k91056510`): p. 83, f107; sgt1928 (`bpt6k91056510`): p. 79, f631; sgt1929 (`bpt6k9105652d`): p. 81, f109; sgt1931 (`bc6p06z32h3`): p. 91, f95; sgt1932 (`bc6p06xpg03`): p. 91, f58; sgt1933 (`bc6p06xpt1j`): p. 60, f43; sgt1934 (`bc6p06xk6pp`): p. 56, f41; sgt1935 (`bpt6k9105653t`): p. 52, f72; sgt1936 (`bpt6k91056547`): p. 43, f54; sgt1937 (`bc6p06xjj40`): p. 43, f24; sgt1938 (`bc6p06xkf8q`): p. 41, f23; sgt1939 (`bpt6k9105739w`): p. 43, f49.

Transcriptions: `../transcribed/justice_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_justice.py build`.

Rows: 666. Years: 1885, 1886, 1887, 1888, 1889, 1890, 1891, 1892, 1893, 1894, 1895, 1896, 1897, 1898, 1899, 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Unit: number of judgments / cases.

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

"Affaires commerciales": commercial judgments by type, bankruptcies (faillites) and liquidations per year and court; the printed *Totaux* column is used for the row check.

sgt1939 prints » in the Tunis TOTAUX column for 1937 and 1938 (stored NA, `not_applicable`; the row check is skipped).

The page-by-page survey of the chapter in every edition (every table found, with views) is in `justice_survey.md` and in `justice_validation.json` (`_survey`).

## Validation

- Checks against printed totals and identities: 549; passed: 471; failed: 78.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.58 (f58) fr_commercial [Sousse] 1894: total = contradictory + default + preparatory + bankruptcies + judicial_liquidations: cells give 165, printed 162 (difference -3)
  - sgt1918 p.66 (f44) fr_commercial [Sousse] 1915: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 162, printed 159 (difference -3)
  - sgt1919 p.66 (f44) fr_commercial [Sousse] 1915: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 139, printed 149 (difference 10)
  - sgt1919 p.66 (f44) fr_commercial [Sousse] 1916: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 277, printed 377 (difference 100)
  - sgt1919 p.66 (f44) fr_commercial [Sousse] 1919: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 335, printed 235 (difference -100)
  - sgt1920 p.66 (f45) fr_commercial [Sousse] 1915: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 139, printed 149 (difference 10)
  - sgt1920 p.66 (f45) fr_commercial [Sousse] 1916: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 277, printed 377 (difference 100)
  - sgt1920 p.66 (f45) fr_commercial [Sousse] 1919: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 335, printed 235 (difference -100)
  - sgt1920 p.66 (f45) fr_commercial [Sousse] 1920: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 310, printed 242 (difference -68)
  - sgt1921 p.66 (f44) fr_commercial [Sousse] 1915: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 139, printed 149 (difference 10)
  - sgt1921 p.66 (f44) fr_commercial [Sousse] 1916: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 277, printed 377 (difference 100)
  - sgt1921 p.66 (f44) fr_commercial [Sousse] 1919: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 335, printed 235 (difference -100)
  - sgt1921 p.66 (f44) fr_commercial [Sousse] 1920: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 310, printed 242 (difference -68)
  - sgt1922 p.64 (f88) fr_commercial [Tunis] 1922: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 4300, printed 2780 (difference -1520)
  - sgt1922 p.66 (f90) fr_commercial [Sousse] 1915: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 139, printed 149 (difference 10)
  - sgt1922 p.66 (f90) fr_commercial [Sousse] 1916: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 277, printed 377 (difference 100)
  - sgt1922 p.66 (f90) fr_commercial [Sousse] 1919: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 335, printed 235 (difference -100)
  - sgt1922 p.66 (f90) fr_commercial [Sousse] 1920: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 310, printed 242 (difference -68)
  - sgt1923 p.73 (f571) fr_commercial [Tunis] 1922: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 4300, printed 2780 (difference -1520)
  - sgt1923 p.75 (f573) fr_commercial [Sousse] 1915: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 139, printed 149 (difference 10)
  - sgt1923 p.75 (f573) fr_commercial [Sousse] 1916: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 277, printed 377 (difference 100)
  - sgt1923 p.75 (f573) fr_commercial [Sousse] 1919: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 335, printed 235 (difference -100)
  - sgt1923 p.75 (f573) fr_commercial [Sousse] 1920: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 310, printed 242 (difference -68)
  - sgt1924 p.71 (f1061) fr_commercial [Tunis] 1922: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 4300, printed 2780 (difference -1520)
  - sgt1924 p.73 (f1063) fr_commercial [Sousse] 1915: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 139, printed 149 (difference 10)
  - sgt1924 p.73 (f1063) fr_commercial [Sousse] 1916: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 277, printed 377 (difference 100)
  - sgt1924 p.73 (f1063) fr_commercial [Sousse] 1919: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 335, printed 235 (difference -100)
  - sgt1924 p.73 (f1063) fr_commercial [Sousse] 1920: total = contradictory + default + preparatory + on_petition + bankruptcies + liquidations: cells give 310, printed 242 (difference -68)
  - sgt1925 p.71 (f95) fr_commercial 1916: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 277, printed 377 (difference 100)
  - sgt1925 p.71 (f95) fr_commercial 1919: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 335, printed 235 (difference -100)
  - sgt1925 p.71 (f95) fr_commercial 1920: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 310, printed 242 (difference -68)
  - sgt1925 p.71 (f95) fr_commercial 1922: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4300, printed 2780 (difference -1520)
  - sgt1926 p.81 (f645) fr_commercial 1919: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 335, printed 235 (difference -100)
  - sgt1926 p.81 (f645) fr_commercial 1920: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 310, printed 242 (difference -68)
  - sgt1926 p.81 (f645) fr_commercial 1922: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4300, printed 2780 (difference -1520)
  - sgt1926 p.81 (f645) fr_commercial 1926: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 3145, printed 3170 (difference 25)
  - sgt1927 p.83 (f107) fr_commercial 1919: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 335, printed 235 (difference -100)
  - sgt1927 p.83 (f107) fr_commercial 1920: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 310, printed 242 (difference -68)
  - sgt1927 p.83 (f107) fr_commercial 1922: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4300, printed 2780 (difference -1520)
  - sgt1927 p.83 (f107) fr_commercial 1926: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 3145, printed 3170 (difference 25)
  - sgt1928 p.79 (f631) fr_commercial 1919: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 335, printed 235 (difference -100)
  - sgt1928 p.79 (f631) fr_commercial 1920: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 310, printed 242 (difference -68)
  - sgt1928 p.79 (f631) fr_commercial 1922: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4300, printed 2780 (difference -1520)
  - sgt1928 p.79 (f631) fr_commercial 1926: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 3145, printed 3170 (difference 25)
  - sgt1929 p.81 (f109) fr_commercial 1920: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 310, printed 242 (difference -68)
  - sgt1929 p.81 (f109) fr_commercial 1922: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4300, printed 2780 (difference -1520)
  - sgt1929 p.81 (f109) fr_commercial 1926: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 3145, printed 3170 (difference 25)
  - sgt1929 p.81 (f109) fr_commercial 1929: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4138, printed 4128 (difference -10)
  - sgt1930 p.85 (f643) fr_commercial 1922: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4300, printed 2780 (difference -1520)
  - sgt1930 p.85 (f643) fr_commercial 1926: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 3145, printed 3170 (difference 25)
  - sgt1930 p.85 (f643) fr_commercial 1929: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4138, printed 4128 (difference -10)
  - sgt1931 p.91 (f95) fr_commercial 1922: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4300, printed 2780 (difference -1520)
  - sgt1931 p.91 (f95) fr_commercial 1926: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 3145, printed 3170 (difference 25)
  - sgt1931 p.91 (f95) fr_commercial 1929: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4138, printed 4128 (difference -10)
  - sgt1932 p.91 (f58) fr_commercial 1932: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 1867, printed 2567 (difference 700)
  - sgt1932 p.91 (f58) fr_commercial 1922: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4300, printed 2780 (difference -1520)
  - sgt1932 p.91 (f58) fr_commercial 1926: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 3145, printed 3170 (difference 25)
  - sgt1932 p.91 (f58) fr_commercial 1929: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 4138, printed 4128 (difference -10)
  - sgt1932 p.91 (f58) fr_commercial 1932: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 8001, printed 6159 (difference -1842)
  - sgt1933 p.60 (f43) fr_commercial 1932: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 1867, printed 2567 (difference 700)
  - sgt1933 p.60 (f43) fr_commercial 1933: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 2388, printed 2378 (difference -10)
  - sgt1933 p.60 (f43) fr_commercial 1932: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 8001, printed 6159 (difference -1842)
  - sgt1934 p.56 (f41) fr_commercial 1932: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 1867, printed 2567 (difference 700)
  - sgt1934 p.56 (f41) fr_commercial 1933: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 2388, printed 2378 (difference -10)
  - sgt1934 p.56 (f41) fr_commercial 1932: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 8001, printed 6159 (difference -1842)
  - sgt1934 p.56 (f41) fr_commercial 1934: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 8046, printed 7746 (difference -300)
  - sgt1935 p.52 (f72) fr_commercial 1933: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 2388, printed 2378 (difference -10)
  - sgt1935 p.52 (f72) fr_commercial 1934: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 1442, printed 1542 (difference 100)
  - sgt1936 p.43 (f54) fr_commercial 1934: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 1442, printed 1542 (difference 100)
  - sgt1936 p.43 (f54) fr_commercial 1936: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 685, printed 677 (difference -8)
  - sgt1937 p.43 (f24) fr_commercial 1936: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 685, printed 677 (difference -8)
  - sgt1937 p.43 (f24) fr_commercial 1937: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 830, printed 522 (difference -308)
  - sgt1937 p.43 (f24) fr_commercial 1937: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 1976, printed 0 (difference -1976)
  - sgt1938 p.41 (f23) fr_commercial 1936: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 685, printed 677 (difference -8)
  - sgt1938 p.41 (f23) fr_commercial 1937: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 530, printed 522 (difference -8)
  - sgt1938 p.41 (f23) fr_commercial 1937: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 1976, printed 0 (difference -1976)
  - sgt1938 p.41 (f23) fr_commercial 1938: total@Tunis = contradictory@Tunis + default@Tunis + preparatory@Tunis + on_petition@Tunis + bankruptcies@Tunis + liquidations@Tunis: cells give 1619, printed 0 (difference -1619)
  - sgt1939 p.43 (f49) fr_commercial 1937: total@Sousse = contradictory@Sousse + default@Sousse + preparatory@Sousse + on_petition@Sousse + bankruptcies@Sousse + liquidations@Sousse: cells give 530, printed 522 (difference -8)

- Overlapping printings: 2565 cell comparisons with other editions printing the same cell; 49 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1894 / Sousse /  /  /  /  / default | sgt1913 | 34 | sgt1915 | 31 |
| 1911 / Sousse /  /  /  /  / preparatory | sgt1913 | 25 | sgt1920 | 28 |
| 1911 / Sousse /  /  /  /  / preparatory | sgt1914 | 25 | sgt1920 | 28 |
| 1911 / Sousse /  /  /  /  / preparatory | sgt1915 | 25 | sgt1920 | 28 |
| 1911 / Sousse /  /  /  /  / preparatory | sgt1916 | 25 | sgt1920 | 28 |
| 1911 / Sousse /  /  /  /  / preparatory | sgt1917 | 25 | sgt1920 | 28 |
| 1911 / Sousse /  /  /  /  / preparatory | sgt1918 | 25 | sgt1920 | 28 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1913 | 49 | sgt1921 | 20 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1914 | 49 | sgt1921 | 20 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1915 | 49 | sgt1921 | 20 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1916 | 49 | sgt1921 | 20 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1917 | 49 | sgt1921 | 20 |
| 1912 / Sousse /  /  /  /  / preparatory | sgt1918 | 49 | sgt1921 | 20 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1913 | 220 | sgt1922 | 151 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1914 | 220 | sgt1922 | 151 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1915 | 220 | sgt1922 | 151 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1916 | 220 | sgt1922 | 151 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1917 | 220 | sgt1922 | 151 |
| 1913 / Sousse /  /  /  /  / contradictory | sgt1918 | 220 | sgt1922 | 151 |
| 1914 / Sousse /  /  /  /  / contradictory | sgt1914 | 262 | sgt1923 | 198 |
| 1914 / Sousse /  /  /  /  / contradictory | sgt1915 | 262 | sgt1923 | 198 |
| 1914 / Sousse /  /  /  /  / contradictory | sgt1916 | 262 | sgt1923 | 198 |
| 1914 / Sousse /  /  /  /  / contradictory | sgt1917 | 262 | sgt1923 | 198 |
| 1914 / Sousse /  /  /  /  / contradictory | sgt1918 | 262 | sgt1923 | 198 |
| 1915 / Sousse /  /  /  /  / contradictory | sgt1915 | 117 | sgt1924 | 97 |
| 1915 / Sousse /  /  /  /  / contradictory | sgt1916 | 117 | sgt1924 | 97 |
| 1915 / Sousse /  /  /  /  / contradictory | sgt1917 | 117 | sgt1924 | 97 |
| 1915 / Sousse /  /  /  /  / contradictory | sgt1918 | 117 | sgt1924 | 97 |
| 1915 / Sousse /  /  /  /  / bankruptcies | sgt1918 | 4 | sgt1924 | 1 |
| 1916 / Sousse /  /  /  /  / contradictory | sgt1916 | 262 | sgt1925 | 138 |
| 1916 / Sousse /  /  /  /  / contradictory | sgt1917 | 262 | sgt1925 | 138 |
| 1916 / Sousse /  /  /  /  / contradictory | sgt1918 | 262 | sgt1925 | 138 |
| 1917 / Sousse /  /  /  /  / contradictory | sgt1917 | 250 | sgt1926 | 101 |
| 1917 / Sousse /  /  /  /  / contradictory | sgt1918 | 250 | sgt1926 | 101 |
| 1918 / Sousse /  /  /  /  / contradictory | sgt1918 | 184 | sgt1927 | 87 |
| 1931 / Sousse /  /  /  /  / contradictory | sgt1931 | 0 | sgt1933 | 668 |
| 1931 / Sousse /  /  /  /  / default | sgt1931 | 0 | sgt1933 | 453 |
| 1931 / Sousse /  /  /  /  / preparatory | sgt1931 | 0 | sgt1933 | 48 |
| 1931 / Sousse /  /  /  /  / on_petition | sgt1931 | 0 | sgt1933 | 397 |
| 1931 / Sousse /  /  /  /  / bankruptcies | sgt1931 | 0 | sgt1933 | 130 |
| 1931 / Sousse /  /  /  /  / liquidations | sgt1931 | 0 | sgt1933 | 34 |
| 1934 / Sousse /  /  /  /  / contradictory | sgt1934 | 0 | sgt1936 | 545 |
| 1934 / Tunis /  /  /  /  / default | sgt1934 | 1498 | sgt1936 | 1198 |
| 1934 / Sousse /  /  /  /  / default | sgt1934 | 0 | sgt1936 | 445 |
| 1934 / Sousse /  /  /  /  / preparatory | sgt1934 | 0 | sgt1936 | 48 |
| 1934 / Sousse /  /  /  /  / on_petition | sgt1934 | 0 | sgt1936 | 312 |
| 1934 / Sousse /  /  /  /  / bankruptcies | sgt1934 | 0 | sgt1936 | 79 |
| 1934 / Sousse /  /  /  /  / liquidations | sgt1934 | 0 | sgt1936 | 13 |
| 1937 / Sousse /  /  /  /  / contradictory | sgt1937 | 489 | sgt1939 | 189 |

- Flagged cells: ocr_corrected: 1.

  - sgt1925 p.71 1916 Tunis / bankruptcies = 12 (ocr_corrected)

## Image versus OCR

- Read cell by cell on the page images (18 printings): sgt1918 f43 Tunis, sgt1918 f44 Sousse, sgt1919 f43 Tunis, sgt1919 f44 Sousse, sgt1920 f44 Tunis, sgt1920 f45 Sousse, sgt1921 f43 Tunis, sgt1921 f44 Sousse, sgt1926 f645, sgt1931 f95, sgt1932 f58, sgt1933 f43, sgt1934 f41, sgt1935 f72, sgt1936 f54, sgt1937 f24, sgt1938 f23, sgt1939 f49.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (21 printings): sgt1913 f56 Tunis, sgt1913 f58 Sousse, sgt1914 f59 Tunis, sgt1914 f61 Sousse, sgt1915 f40 Tunis, sgt1915 f41 Sousse, sgt1916 f41 Tunis, sgt1916 f42 Sousse, sgt1917 f42 Tunis, sgt1917 f43 Sousse, sgt1922 f88 Tunis, sgt1922 f90 Sousse, sgt1923 f571 Tunis, sgt1923 f573 Sousse, sgt1924 f1061 Tunis, sgt1924 f1063 Sousse, sgt1925 f95, sgt1927 f107, sgt1928 f631 (1928 line), sgt1929 f109 (1929 line), sgt1930 f643 (1930 line).
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 18.
