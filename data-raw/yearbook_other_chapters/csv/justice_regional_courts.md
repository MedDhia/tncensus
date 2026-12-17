# Tribunaux régionaux : affaires civiles et correctionnelles (procédures)

*Regional courts: civil and correctional proceedings (movement).*

Source: *Statistique générale de la Tunisie*, chapter *Justice*, editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 60, f60; sgt1914 (`bc6p06z32vj`): p. 60, f63; sgt1915 (`bc6p06xjjwk`): p. 62, f42; sgt1916 (`bc6p06xk9vb`): p. 62, f43; sgt1917 (`bc6p06xm9zn`): p. 66, f44; sgt1918 (`bc6p06xkhhr`): p. 68, f45; sgt1919 (`bc6p06x1hp2`): p. 68, f45; sgt1920 (`bc6p06xn9c2`): p. 68, f46; sgt1921 (`bc6p06x1hnq`): p. 68, f45; sgt1922 (`bpt6k9105649x`): p. 68, f92; sgt1923 (`bpt6k9105649x`): p. 77, f575; sgt1924 (`bpt6k9105649x`): p. 75, f1065; sgt1925 (`bpt6k9105650k`): p. 74, f98; sgt1926 (`bpt6k9105650k`): p. 84, f648; sgt1927 (`bpt6k91056510`): p. 86, f110; sgt1928 (`bpt6k91056510`): p. 82, f634; sgt1929 (`bpt6k9105652d`): p. 84, f112; sgt1930 (`bpt6k9105652d`): p. 88, f646; sgt1931 (`bc6p06z32h3`): p. 94, f98; sgt1932 (`bc6p06xpg03`): p. 94, f60; sgt1933 (`bc6p06xpt1j`): p. 64, f45; sgt1934 (`bc6p06xk6pp`): p. 60, f43.

Transcriptions: `../transcribed/justice_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_justice.py build`.

Rows: 1344. Years: 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934.

Unit: number of cases (integer); `»` printed = 0.

Printed for overlapping year windows (ten years for the French courts until sgt1930, three from sgt1935; five years for the Ouzara and the regional courts; two years for the caïds and presidents): each year is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition); every other printing of the same cell is compared below and not stored.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section name
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures
- `matter`: `civil`, `correctional`, `penal`, `criminal` (Affaires civiles / correctionnelles / pénales / criminelles)
- `tribunal`: court as printed
- `measure`: English code of the printed column (see measure_fr)
- `measure_fr`: printed French heading
- `value`: count of cases (integer); money in francs with centimes; percentages as printed
- `flag`: empty, `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected`

"Tribunaux régionaux": per regional court and year, proceedings pending from the previous year (Il restait de l'année précédente), entered in the year (Procédures inscrites dans l'année) and pending at 31 December (Reste au 31 décembre). The TOTAUX line is a check only; the identity "pending at the end of year N = pending at the start of N+1" is also checked.

The page-by-page survey of the chapter in every edition (every table found, with views) is in `justice_survey.md` and in `justice_validation.json` (`_survey`).

## Validation

- Checks against printed totals and identities: 2408; passed: 2278; failed: 130.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.60 (f60) tn_regional [civil] 1909:pending_start: lines vs TOTAUX: cells give 372, printed 342 (difference -30)
  - sgt1913 p.60 (f60) tn_regional [civil] 1911:pending_start: lines vs TOTAUX: cells give 1522, printed 1531 (difference 9)
  - sgt1914 p.60 (f63) tn_regional [civil] 1911:pending_start: lines vs TOTAUX: cells give 1522, printed 1531 (difference 9)
  - sgt1915 p.62 (f42) tn_regional [correctional] 1915:entered: lines vs TOTAUX: cells give 16163, printed 15863 (difference -300)
  - sgt1917 p.66 (f44) tn_regional [civil] 1914:entered: lines vs TOTAUX: cells give 11081, printed 10781 (difference -300)
  - sgt1917 p.66 (f44) tn_regional [correctional] 1915:entered: lines vs TOTAUX: cells give 16163, printed 15863 (difference -300)
  - sgt1918 p.68 (f45) tn_regional [correctional] 1914:entered: lines vs TOTAUX: cells give 15430, printed 15680 (difference 250)
  - sgt1918 p.68 (f45) tn_regional [correctional] 1915:entered: lines vs TOTAUX: cells give 16163, printed 15863 (difference -300)
  - sgt1918 p.68 (f45) tn_regional [correctional] 1916:entered: lines vs TOTAUX: cells give 15857, printed 15854 (difference -3)
  - sgt1919 p.68 (f45) tn_regional [correctional] 1915:entered: lines vs TOTAUX: cells give 16163, printed 15863 (difference -300)
  - sgt1919 p.68 (f45) tn_regional [correctional] 1916:entered: lines vs TOTAUX: cells give 15857, printed 15854 (difference -3)
  - sgt1920 p.68 (f46) tn_regional [correctional] 1916:entered: lines vs TOTAUX: cells give 15857, printed 15854 (difference -3)
  - sgt1921 p.68 (f45) tn_regional [civil] 1921:entered: lines vs TOTAUX: cells give 17105, printed 17125 (difference 20)
  - sgt1922 p.68 (f92) tn_regional [civil] 1921:entered: lines vs TOTAUX: cells give 17105, printed 17125 (difference 20)
  - sgt1922 p.68 (f92) tn_regional [correctional] 1919:entered: lines vs TOTAUX: cells give 17989, printed 17980 (difference -9)
  - sgt1923 p.77 (f575) tn_regional [civil] 1921:entered: lines vs TOTAUX: cells give 17105, printed 17125 (difference 20)
  - sgt1923 p.77 (f575) tn_regional [civil] 1923:entered: lines vs TOTAUX: cells give 16183, printed 16083 (difference -100)
  - sgt1923 p.77 (f575) tn_regional [correctional] 1919:entered: lines vs TOTAUX: cells give 17989, printed 17980 (difference -9)
  - sgt1924 p.75 (f1065) tn_regional [civil] 1921:entered: lines vs TOTAUX: cells give 17105, printed 17125 (difference 20)
  - sgt1924 p.75 (f1065) tn_regional [civil] 1922:pending_start: lines vs TOTAUX: cells give 5617, printed 5647 (difference 30)
  - sgt1924 p.75 (f1065) tn_regional [civil] 1923:entered: lines vs TOTAUX: cells give 16183, printed 16083 (difference -100)
  - sgt1924 p.75 (f1065) tn_regional [civil] 1924:pending_end: lines vs TOTAUX: cells give 4407, printed 4377 (difference -30)
  - sgt1924 p.75 (f1065) tn_regional [civil] TOTAUX: pending_end 1921 = pending_start 1922: cells give 5617, printed 5647 (difference 30)
  - sgt1925 p.74 (f98) tn_regional [civil] 1921:entered: lines vs TOTAUX: cells give 17105, printed 17125 (difference 20)
  - sgt1925 p.74 (f98) tn_regional [civil] 1923:entered: lines vs TOTAUX: cells give 16183, printed 16083 (difference -100)
  - sgt1926 p.84 (f648) tn_regional [civil] 1926:entered: lines vs TOTAUX: cells give 11933, printed 12133 (difference 200)
  - sgt1929 p.84 (f112) tn_regional [correctional] 1927:convicted: lines vs TOTAUX: cells give 13587, printed 13857 (difference 270)
  - sgt1929 p.84 (f112) tn_regional [correctional] 1928:convicted: lines vs TOTAUX: cells give 11661, printed 11631 (difference -30)
  - sgt1929 p.84 (f112) tn_regional [correctional] Driba 1928: pending_end = pending_start + entered - convicted - acquitted: cells give 1144, printed 1174 (difference 30)
  - sgt1929 p.84 (f112) tn_regional [correctional] TOTAUX 1927: pending_end = pending_start + entered - convicted - acquitted: cells give 2864, printed 3134 (difference 270)
  - sgt1930 p.88 (f646) tn_regional [civil] 1930:pending_start: lines vs TOTAUX: cells give 5388, printed 5748 (difference 360)
  - sgt1930 p.88 (f646) tn_regional [civil] Driba: pending_end 1929 = pending_start 1930: cells give 2952, printed 2592 (difference -360)
  - sgt1930 p.88 (f646) tn_regional [correctional] Gafsa 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 190, printed 207 (difference 17)
  - sgt1930 p.88 (f646) tn_regional [correctional] TOTAUX 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 4154, printed 4171 (difference 17)
  - sgt1931 p.94 (f98) tn_regional [correctional] 1927:pending_start: lines vs TOTAUX: cells give 3285, printed 3495 (difference 210)
  - sgt1931 p.94 (f98) tn_regional [correctional] 1928:convicted: lines vs TOTAUX: cells give 11634, printed 11631 (difference -3)
  - sgt1931 p.94 (f98) tn_regional [correctional] Driba 1927: pending_end = pending_start + entered - convicted - acquitted: cells give 856, printed 766 (difference -90)
  - sgt1931 p.94 (f98) tn_regional [correctional] Sousse 1928: pending_end = pending_start + entered - convicted - acquitted: cells give 600, printed 603 (difference 3)
  - sgt1931 p.94 (f98) tn_regional [correctional] Gafsa 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 190, printed 207 (difference 17)
  - sgt1931 p.94 (f98) tn_regional [correctional] TOTAUX 1927: pending_end = pending_start + entered - convicted - acquitted: cells give 3434, printed 3134 (difference -300)
  - sgt1931 p.94 (f98) tn_regional [correctional] TOTAUX 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 4154, printed 4171 (difference 17)
  - sgt1932 p.94 (f60) tn_regional [civil] 1929:entered: lines vs TOTAUX: cells give 13332, printed 13322 (difference -10)
  - sgt1932 p.94 (f60) tn_regional [civil] 1929:pending_end: lines vs TOTAUX: cells give 5388, printed 5748 (difference 360)
  - sgt1932 p.94 (f60) tn_regional [civil] 1930:pending_start: lines vs TOTAUX: cells give 5388, printed 5748 (difference 360)
  - sgt1932 p.94 (f60) tn_regional [correctional] 1929:entered: lines vs TOTAUX: cells give 14101, printed 14116 (difference 15)
  - sgt1932 p.94 (f60) tn_regional [correctional] 1929:pending_end: lines vs TOTAUX: cells give 3205, printed 3196 (difference -9)
  - sgt1932 p.94 (f60) tn_regional [correctional] 1930:pending_start: lines vs TOTAUX: cells give 3205, printed 3196 (difference -9)
  - sgt1932 p.94 (f60) tn_regional [correctional] 1930:entered: lines vs TOTAUX: cells give 18549, printed 18540 (difference -9)
  - sgt1932 p.94 (f60) tn_regional [correctional] 1930:convicted: lines vs TOTAUX: cells give 15112, printed 15111 (difference -1)
  - sgt1932 p.94 (f60) tn_regional [correctional] 1931:entered: lines vs TOTAUX: cells give 16926, printed 16924 (difference -2)
  - sgt1932 p.94 (f60) tn_regional [correctional] 1932:entered: lines vs TOTAUX: cells give 14760, printed 15560 (difference 800)
  - sgt1932 p.94 (f60) tn_regional [correctional] 1932:pending_end: lines vs TOTAUX: cells give 4957, printed 4357 (difference -600)
  - sgt1932 p.94 (f60) tn_regional [correctional] Driba 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 1476, printed 1776 (difference 300)
  - sgt1932 p.94 (f60) tn_regional [correctional] Sousse 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 1133, printed 2129 (difference 996)
  - sgt1932 p.94 (f60) tn_regional [correctional] Kairouan 1931: pending_end = pending_start + entered - convicted - acquitted: cells give 207, printed 205 (difference -2)
  - sgt1932 p.94 (f60) tn_regional [correctional] Kairouan 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 144, printed 143 (difference -1)
  - sgt1932 p.94 (f60) tn_regional [correctional] Le Kef 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 223, printed 323 (difference 100)
  - sgt1932 p.94 (f60) tn_regional [correctional] Gafsa 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 189, printed 207 (difference 18)
  - sgt1932 p.94 (f60) tn_regional [correctional] Gafsa 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 135, printed 140 (difference 5)
  - sgt1932 p.94 (f60) tn_regional [correctional] Gabès 1929: pending_end = pending_start + entered - convicted - acquitted: cells give 312, printed 321 (difference 9)
  - sgt1932 p.94 (f60) tn_regional [correctional] Gabès 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 313, printed 304 (difference -9)
  - sgt1932 p.94 (f60) tn_regional [correctional] TOTAUX 1929: pending_end = pending_start + entered - convicted - acquitted: cells give 3211, printed 3196 (difference -15)
  - sgt1932 p.94 (f60) tn_regional [correctional] TOTAUX 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 4145, printed 4171 (difference 26)
  - sgt1933 p.64 (f45) tn_regional [civil] 1929:entered: lines vs TOTAUX: cells give 13332, printed 13322 (difference -10)
  - sgt1933 p.64 (f45) tn_regional [civil] 1929:pending_end: lines vs TOTAUX: cells give 5388, printed 5748 (difference 360)
  - sgt1933 p.64 (f45) tn_regional [civil] 1930:pending_start: lines vs TOTAUX: cells give 5388, printed 5748 (difference 360)
  - sgt1933 p.64 (f45) tn_regional [civil] 1933:pending_end: lines vs TOTAUX: cells give 4080, printed 4180 (difference 100)
  - sgt1933 p.64 (f45) tn_regional [correctional] 1930:convicted: lines vs TOTAUX: cells give 15112, printed 15111 (difference -1)
  - sgt1933 p.64 (f45) tn_regional [correctional] 1931:entered: lines vs TOTAUX: cells give 16926, printed 16924 (difference -2)
  - sgt1933 p.64 (f45) tn_regional [correctional] 1932:entered: lines vs TOTAUX: cells give 14760, printed 15560 (difference 800)
  - sgt1933 p.64 (f45) tn_regional [correctional] 1932:pending_end: lines vs TOTAUX: cells give 4957, printed 4357 (difference -600)
  - sgt1933 p.64 (f45) tn_regional [correctional] 1933:pending_start: lines vs TOTAUX: cells give 4957, printed 4357 (difference -600)
  - sgt1933 p.64 (f45) tn_regional [correctional] 1933:entered: lines vs TOTAUX: cells give 15752, printed 15757 (difference 5)
  - sgt1933 p.64 (f45) tn_regional [correctional] Driba 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 1476, printed 1776 (difference 300)
  - sgt1933 p.64 (f45) tn_regional [correctional] Driba 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 2113, printed 1723 (difference -390)
  - sgt1933 p.64 (f45) tn_regional [correctional] Sousse 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 1133, printed 2129 (difference 996)
  - sgt1933 p.64 (f45) tn_regional [correctional] Sousse 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 2473, printed 2111 (difference -362)
  - sgt1933 p.64 (f45) tn_regional [correctional] Kairouan 1931: pending_end = pending_start + entered - convicted - acquitted: cells give 207, printed 205 (difference -2)
  - sgt1933 p.64 (f45) tn_regional [correctional] Kairouan 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 144, printed 143 (difference -1)
  - sgt1933 p.64 (f45) tn_regional [correctional] Kairouan 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 60, printed 108 (difference 48)
  - sgt1933 p.64 (f45) tn_regional [correctional] Le Kef 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 223, printed 323 (difference 100)
  - sgt1933 p.64 (f45) tn_regional [correctional] Le Kef 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 914, printed 959 (difference 45)
  - sgt1933 p.64 (f45) tn_regional [correctional] Sfax 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 245, printed 257 (difference 12)
  - sgt1933 p.64 (f45) tn_regional [correctional] Gafsa 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 189, printed 207 (difference 18)
  - sgt1933 p.64 (f45) tn_regional [correctional] Gafsa 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 135, printed 140 (difference 5)
  - sgt1933 p.64 (f45) tn_regional [correctional] Gafsa 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 55, printed 84 (difference 29)
  - sgt1933 p.64 (f45) tn_regional [correctional] Gabès 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 221, printed 232 (difference 11)
  - sgt1933 p.64 (f45) tn_regional [correctional] Béja 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 192, printed 204 (difference 12)
  - sgt1933 p.64 (f45) tn_regional [correctional] TOTAUX 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 4154, printed 4171 (difference 17)
  - sgt1934 p.60 (f43) tn_regional [civil] 1930:pending_start: lines vs TOTAUX: cells give 5378, printed 5338 (difference -40)
  - sgt1934 p.60 (f43) tn_regional [civil] 1931:pending_start: lines vs TOTAUX: cells give 5003, printed 4993 (difference -10)
  - sgt1934 p.60 (f43) tn_regional [civil] 1932:pending_start: lines vs TOTAUX: cells give 4855, printed 5155 (difference 300)
  - sgt1934 p.60 (f43) tn_regional [civil] 1933:pending_end: lines vs TOTAUX: cells give 4402, printed 4280 (difference -122)
  - sgt1934 p.60 (f43) tn_regional [civil] 1934:pending_start: lines vs TOTAUX: cells give 4402, printed 4280 (difference -122)
  - sgt1934 p.60 (f43) tn_regional [civil] 1934:pending_end: lines vs TOTAUX: cells give 4018, printed 4027 (difference 9)
  - sgt1934 p.60 (f43) tn_regional [civil] Sousse: pending_end 1931 = pending_start 1932: cells give 584, printed 284 (difference -300)
  - sgt1934 p.60 (f43) tn_regional [civil] Béja: pending_end 1930 = pending_start 1931: cells give 225, printed 235 (difference 10)
  - sgt1934 p.60 (f43) tn_regional [correctional] 1930:pending_start: lines vs TOTAUX: cells give 3205, printed 3196 (difference -9)
  - sgt1934 p.60 (f43) tn_regional [correctional] 1930:convicted: lines vs TOTAUX: cells give 15112, printed 15111 (difference -1)
  - sgt1934 p.60 (f43) tn_regional [correctional] 1931:entered: lines vs TOTAUX: cells give 16926, printed 16924 (difference -2)
  - sgt1934 p.60 (f43) tn_regional [correctional] 1932:entered: lines vs TOTAUX: cells give 14760, printed 15560 (difference 800)
  - sgt1934 p.60 (f43) tn_regional [correctional] 1932:pending_end: lines vs TOTAUX: cells give 4957, printed 4357 (difference -600)
  - sgt1934 p.60 (f43) tn_regional [correctional] 1933:pending_start: lines vs TOTAUX: cells give 4957, printed 4357 (difference -600)
  - sgt1934 p.60 (f43) tn_regional [correctional] 1933:entered: lines vs TOTAUX: cells give 15752, printed 15757 (difference 5)
  - sgt1934 p.60 (f43) tn_regional [correctional] 1934:pending_start: lines vs TOTAUX: cells give 5725, printed 5698 (difference -27)
  - sgt1934 p.60 (f43) tn_regional [correctional] 1934:pending_end: lines vs TOTAUX: cells give 7740, printed 6940 (difference -800)
  - sgt1934 p.60 (f43) tn_regional [correctional] Driba 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 1476, printed 1776 (difference 300)
  - sgt1934 p.60 (f43) tn_regional [correctional] Driba 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 2113, printed 1723 (difference -390)
  - sgt1934 p.60 (f43) tn_regional [correctional] Sousse 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 1133, printed 2129 (difference 996)
  - sgt1934 p.60 (f43) tn_regional [correctional] Sousse 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 2473, printed 2111 (difference -362)
  - sgt1934 p.60 (f43) tn_regional [correctional] Sousse 1934: pending_end = pending_start + entered - convicted - acquitted: cells give 1850, printed 1824 (difference -26)
  - sgt1934 p.60 (f43) tn_regional [correctional] Sousse: pending_end 1933 = pending_start 1934: cells give 2111, printed 2157 (difference 46)
  - sgt1934 p.60 (f43) tn_regional [correctional] Kairouan 1931: pending_end = pending_start + entered - convicted - acquitted: cells give 207, printed 205 (difference -2)
  - sgt1934 p.60 (f43) tn_regional [correctional] Kairouan 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 144, printed 143 (difference -1)
  - sgt1934 p.60 (f43) tn_regional [correctional] Kairouan 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 60, printed 108 (difference 48)
  - sgt1934 p.60 (f43) tn_regional [correctional] Le Kef 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 223, printed 323 (difference 100)
  - sgt1934 p.60 (f43) tn_regional [correctional] Le Kef 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 914, printed 959 (difference 45)
  - sgt1934 p.60 (f43) tn_regional [correctional] Le Kef 1934: pending_end = pending_start + entered - convicted - acquitted: cells give 1084, printed 1888 (difference 804)
  - sgt1934 p.60 (f43) tn_regional [correctional] Le Kef: pending_end 1933 = pending_start 1934: cells give 959, printed 955 (difference -4)
  - sgt1934 p.60 (f43) tn_regional [correctional] Sfax 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 245, printed 257 (difference 12)
  - sgt1934 p.60 (f43) tn_regional [correctional] Gafsa 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 189, printed 207 (difference 18)
  - sgt1934 p.60 (f43) tn_regional [correctional] Gafsa 1932: pending_end = pending_start + entered - convicted - acquitted: cells give 135, printed 140 (difference 5)
  - sgt1934 p.60 (f43) tn_regional [correctional] Gafsa 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 55, printed 84 (difference 29)
  - sgt1934 p.60 (f43) tn_regional [correctional] Gabès 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 313, printed 304 (difference -9)
  - sgt1934 p.60 (f43) tn_regional [correctional] Gabès 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 221, printed 232 (difference 11)
  - sgt1934 p.60 (f43) tn_regional [correctional] Béja 1933: pending_end = pending_start + entered - convicted - acquitted: cells give 192, printed 204 (difference 12)
  - sgt1934 p.60 (f43) tn_regional [correctional] Béja 1934: pending_end = pending_start + entered - convicted - acquitted: cells give 233, printed 228 (difference -5)
  - sgt1934 p.60 (f43) tn_regional [correctional] Béja: pending_end 1933 = pending_start 1934: cells give 204, printed 209 (difference 5)
  - sgt1934 p.60 (f43) tn_regional [correctional] TOTAUX 1930: pending_end = pending_start + entered - convicted - acquitted: cells give 4154, printed 4171 (difference 17)
  - sgt1934 p.60 (f43) tn_regional [correctional] TOTAUX: pending_end 1933 = pending_start 1934: cells give 5678, printed 5698 (difference 20)

- Overlapping printings: 4236 cell comparisons with other editions printing the same cell; 50 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1911 /  / civil /  /  / Driba / pending_start | sgt1913 | 789 | sgt1915 | 798 |
| 1911 /  / civil /  /  / Driba / pending_start | sgt1914 | 789 | sgt1915 | 798 |
| 1914 /  / civil /  /  / Sfax / entered | sgt1917 | 1490 | sgt1918 | 1190 |
| 1914 /  / correctional /  /  / Driba / entered | sgt1914 | 4832 | sgt1918 | 4582 |
| 1914 /  / correctional /  /  / Driba / entered | sgt1915 | 4832 | sgt1918 | 4582 |
| 1914 /  / correctional /  /  / Driba / entered | sgt1916 | 4832 | sgt1918 | 4582 |
| 1914 /  / correctional /  /  / Driba / entered | sgt1917 | 4832 | sgt1918 | 4582 |
| 1915 /  / correctional /  /  / Sousse / entered | sgt1916 | 2100 | sgt1919 | 2400 |
| 1916 /  / correctional /  /  / Driba / entered | sgt1916 | 5351 | sgt1920 | 5354 |
| 1916 /  / correctional /  /  / Driba / entered | sgt1917 | 5351 | sgt1920 | 5354 |
| 1924 /  / civil /  /  / Gafsa / pending_end | sgt1924 | 143 | sgt1928 | 113 |
| 1926 /  / civil /  /  / Gabès / entered | sgt1926 | 605 | sgt1930 | 805 |
| 1927 /  / civil /  /  / Sousse / pending_start | sgt1927 | 512 | sgt1931 | 542 |
| 1927 /  / civil /  /  / Sousse / pending_start | sgt1928 | 512 | sgt1931 | 542 |
| 1927 /  / civil /  /  / Sousse / pending_start | sgt1929 | 512 | sgt1931 | 542 |
| 1927 /  / civil /  /  / Sousse / pending_start | sgt1930 | 512 | sgt1931 | 542 |
| 1927 /  / correctional /  /  / Driba / pending_start | sgt1927 | 804 | sgt1931 | 894 |
| 1927 /  / correctional /  /  / Driba / pending_start | sgt1928 | 804 | sgt1931 | 894 |
| 1927 /  / correctional /  /  / Driba / pending_start | sgt1929 | 804 | sgt1931 | 894 |
| 1927 /  / correctional /  /  / Driba / pending_start | sgt1930 | 804 | sgt1931 | 894 |
| 1928 /  / correctional /  /  / Driba / convicted | sgt1929 | 3168 | sgt1932 | 3138 |
| 1928 /  / correctional /  /  / Sousse / convicted | sgt1931 | 3254 | sgt1932 | 3251 |
| 1929 /  / civil /  /  / Driba / pending_end | sgt1929 | 2952 | sgt1933 | 2592 |
| 1929 /  / civil /  /  / Driba / pending_end | sgt1930 | 2952 | sgt1933 | 2592 |
| 1929 /  / civil /  /  / Driba / pending_end | sgt1931 | 2952 | sgt1933 | 2592 |
| 1929 /  / correctional /  /  / Gabès / pending_end | sgt1932 | 321 | sgt1933 | 312 |
| 1930 /  / civil /  /  / Driba / pending_start | sgt1931 | 2952 | sgt1934 | 2592 |
| 1930 /  / civil /  /  / Kairouan / pending_start | sgt1930 | 463 | sgt1934 | 453 |
| 1930 /  / civil /  /  / Kairouan / pending_start | sgt1931 | 463 | sgt1934 | 453 |
| 1930 /  / civil /  /  / Kairouan / pending_start | sgt1932 | 463 | sgt1934 | 453 |
| 1930 /  / civil /  /  / Kairouan / pending_start | sgt1933 | 463 | sgt1934 | 453 |
| 1930 /  / correctional /  /  / Gafsa / convicted | sgt1930 | 545 | sgt1934 | 546 |
| 1930 /  / correctional /  /  / Gafsa / convicted | sgt1931 | 545 | sgt1934 | 546 |
| 1930 /  / correctional /  /  / Gabès / pending_start | sgt1930 | 312 | sgt1934 | 321 |
| 1930 /  / correctional /  /  / Gabès / pending_start | sgt1931 | 312 | sgt1934 | 321 |
| 1930 /  / correctional /  /  / Gabès / pending_start | sgt1933 | 312 | sgt1934 | 321 |
| 1931 /  / civil /  /  / Béja / pending_start | sgt1931 | 225 | sgt1934 | 235 |
| 1931 /  / civil /  /  / Béja / pending_start | sgt1932 | 225 | sgt1934 | 235 |
| 1931 /  / civil /  /  / Béja / pending_start | sgt1933 | 225 | sgt1934 | 235 |
| 1931 /  / correctional /  /  / Kairouan / entered | sgt1931 | 926 | sgt1934 | 928 |
| 1932 /  / civil /  /  / Sousse / pending_start | sgt1932 | 584 | sgt1934 | 284 |
| 1932 /  / civil /  /  / Sousse / pending_start | sgt1933 | 584 | sgt1934 | 284 |
| 1932 /  / civil /  /  / Sousse / pending_end | sgt1932 | 675 | sgt1934 | 673 |
| 1932 /  / civil /  /  / Le Kef / pending_end | sgt1932 | 324 | sgt1934 | 321 |
| 1932 /  / civil /  /  / Sfax / pending_end | sgt1932 | 483 | sgt1934 | 485 |
| 1932 /  / civil /  /  / Béja / pending_end | sgt1932 | 121 | sgt1934 | 124 |
| 1933 /  / civil /  /  / Sousse / pending_end | sgt1933 | 250 | sgt1934 | 350 |
| 1933 /  / civil /  /  / Le Kef / pending_end | sgt1933 | 273 | sgt1934 | 373 |
| 1933 /  / civil /  /  / Gabès / pending_end | sgt1933 | 256 | sgt1934 | 288 |
| 1933 /  / civil /  /  / Béja / pending_end | sgt1933 | 114 | sgt1934 | 204 |

- Flagged cells: not_applicable: 64, ocr_corrected: 3.

  - sgt1929 p.84 1925 civil / Gafsa / entered = 714 (ocr_corrected)
  - sgt1929 p.84 1925 civil / Gafsa / pending_end = 206 (ocr_corrected)
  - sgt1929 p.84 1925 civil / Gafsa / pending_start = 113 (ocr_corrected)
  - sgt1925 p.74 1921 correctional / Béja / acquitted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Béja / acquitted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Béja / acquitted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Béja / acquitted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Béja / convicted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Béja / convicted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Béja / convicted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Béja / convicted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Driba / acquitted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Driba / acquitted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Driba / acquitted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Driba / acquitted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Driba / convicted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Driba / convicted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Driba / convicted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Driba / convicted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Gabès / acquitted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Gabès / acquitted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Gabès / acquitted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Gabès / acquitted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Gabès / convicted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Gabès / convicted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Gabès / convicted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Gabès / convicted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Gafsa / acquitted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Gafsa / acquitted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Gafsa / acquitted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Gafsa / acquitted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Gafsa / convicted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Gafsa / convicted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Gafsa / convicted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Gafsa / convicted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Kairouan / acquitted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Kairouan / acquitted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Kairouan / acquitted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Kairouan / acquitted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Kairouan / convicted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Kairouan / convicted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Kairouan / convicted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Kairouan / convicted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Le Kef / acquitted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Le Kef / acquitted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Le Kef / acquitted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Le Kef / acquitted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Le Kef / convicted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Le Kef / convicted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Le Kef / convicted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Le Kef / convicted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Sfax / acquitted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Sfax / acquitted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Sfax / acquitted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Sfax / acquitted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Sfax / convicted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Sfax / convicted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Sfax / convicted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Sfax / convicted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Sousse / acquitted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Sousse / acquitted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Sousse / acquitted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Sousse / acquitted = NA (not_applicable)
  - sgt1925 p.74 1921 correctional / Sousse / convicted = NA (not_applicable)
  - sgt1926 p.84 1922 correctional / Sousse / convicted = NA (not_applicable)
  - sgt1927 p.86 1923 correctional / Sousse / convicted = NA (not_applicable)
  - sgt1928 p.82 1924 correctional / Sousse / convicted = NA (not_applicable)

## Image versus OCR

- Read cell by cell on the page images (29 printings): sgt1918 f45 civil, sgt1918 f45 correctional, sgt1919 f45 civil, sgt1919 f45 correctional, sgt1920 f46 civil, sgt1920 f46 correctional, sgt1921 f45 civil, sgt1921 f45 correctional, sgt1922 f92 civil, sgt1922 f92 correctional, sgt1923 f575 civil, sgt1923 f575 correctional, sgt1924 f1065 civil, sgt1924 f1065 correctional, sgt1925 f98 civil, sgt1925 f98 correctional, sgt1926 f648 civil, sgt1927 f110 civil, sgt1928 f634 civil, sgt1928 f634 correctional, sgt1930 f646 civil, sgt1931 f98 civil, sgt1931 f98 correctional, sgt1932 f60 civil, sgt1932 f60 correctional, sgt1933 f45 civil, sgt1933 f45 correctional, sgt1934 f43 civil, sgt1934 f43 correctional.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (15 printings): sgt1913 f60 civil, sgt1913 f60 correctional, sgt1914 f63 civil, sgt1914 f63 correctional, sgt1915 f42 civil, sgt1915 f42 correctional, sgt1916 f43 civil, sgt1916 f43 correctional, sgt1917 f44 civil, sgt1917 f44 correctional, sgt1926 f648 correctional, sgt1927 f110 correctional (1923-1924 on f110 (the 1924 'Reste' column partly in the binding), 1925-1927 on f111), sgt1929 f112 civil, sgt1929 f112 correctional (1927-1929 (f113)), sgt1930 f646 correctional (1926-1927 on f646, 1928-1930 rows checked on f647 crops).
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 16.
