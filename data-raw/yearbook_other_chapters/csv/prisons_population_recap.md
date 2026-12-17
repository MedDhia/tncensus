# Récapitulation du chiffre des détenus

*Prison population: yearly summary.*

Source: *Statistique générale de la Tunisie*, chapter *Établissements pénitentiaires*, editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1914 (`bc6p06z32vj`): p. 69, f72; sgt1915 (`bc6p06xjjwk`): p. 69, f45; sgt1916 (`bc6p06xk9vb`): p. 69, f46; sgt1917 (`bc6p06xm9zn`): p. 73, f48; sgt1918 (`bc6p06xkhhr`): p. 78, f50; sgt1919 (`bc6p06x1hp2`): p. 78, f50; sgt1920 (`bc6p06xn9c2`): p. 78, f51; sgt1921 (`bc6p06x1hnq`): p. 78, f50; sgt1922 (`bpt6k9105649x`): p. 78, f102; sgt1923 (`bpt6k9105649x`): p. 84, f586; sgt1924 (`bpt6k9105649x`): p. 86, f1076; sgt1925 (`bpt6k9105650k`): p. 88, f112; sgt1926 (`bpt6k9105650k`): p. 99, f663; sgt1927 (`bpt6k91056510`): p. 101, f125; sgt1928 (`bpt6k91056510`): p. 97, f649; sgt1929 (`bpt6k9105652d`): p. 99, f127; sgt1930 (`bpt6k9105652d`): p. 103, f661; sgt1931 (`bc6p06z32h3`): p. 109, f111; sgt1934 (`bc6p06xk6pp`): p. 75, f50; sgt1935 (`bpt6k9105653t`): p. 69, f89; sgt1936 (`bpt6k91056547`): p. 50, f61; sgt1937 (`bc6p06xjj40`): p. 50, f28; sgt1938 (`bc6p06xkf8q`): p. 48, f27; sgt1939 (`bpt6k9105739w`): p. 50, f56.

Transcriptions: `../transcribed/prisons_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_prisons.py build`.

Rows: 216. Years: 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Unit: persons (population figures and average), entries / releases (count), days of detention.

Printed for overlapping year windows: each year is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition); every other printing is compared below.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section name (`recap`)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: calendar year of the figures
- `measure`: `start`, `entries`, `exits`, `end`, `detention_days`, `average`
- `measure_fr`: printed column heading
- `value`: number of prisoners (start, end, average), of entries / releases, or of days of detention
- `flag`: empty, `illegible` or `reprint_corrected`

"Récapitulation du chiffre des détenus" ("Récapitulation" with ten years up to sgt1924, two years sgt1925-sgt1930, three in sgt1935, five in sgt1936 and sgt1939): for all the prisons of the Regency, the number of prisoners at 1 January, entries, releases, number at 31 December, days of detention and the average daily population (*effectif moyen*). The year 1931 is not printed by any edition; 1932 is printed only by sgt1936.

Checks: end = start + entries − releases; start of year N+1 = end of year N; average = days of detention / days in the year (to ±1).

Cells stored from an earlier printing (flag `reprint_corrected`): 1934 end: 2638 from sgt1935 (sgt1936 prints the 31 December 1934 population with its middle digit broken ("2 6·8"); sgt1935 prints 2.638, which is also sgt1935's and sgt1936's 1 January 1935 figure).

sgt1924 reprints 1915 with end 3.082 and 1.012.231 days (sgt1922-sgt1923: 2.874 and 1.092.231); the latest printing is stored by rule 4 (3.082 also satisfies 3.147 + 23.044 − 23.109), the earlier figures are listed among the differences.

Survey of the whole chapter in every edition: `prisons_survey.md`.

## Validation

- Checks against printed totals and identities: 472; passed: 319; failed: 153.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.68 (f68) recap 1904: end = start + entries - exits: cells give 1583, printed 1581 (difference -2)
  - sgt1913 p.68 (f68) recap 1904: average = detention days / 366 (to 1): cells give 1647, printed 1651 (difference 4)
  - sgt1913 p.68 (f68) recap 1908: average = detention days / 366 (to 1): cells give 2189, printed 2195 (difference 6)
  - sgt1913 p.68 (f68) recap 1909: average = detention days / 365 (to 1): cells give 2824, printed 2797 (difference -27)
  - sgt1913 p.68 (f68) recap 1912: end = start + entries - exits: cells give 3220, printed 2720 (difference -500)
  - sgt1913 p.68 (f68) recap 1912: average = detention days / 366 (to 1): cells give 2577, printed 2585 (difference 8)
  - sgt1913 p.68 (f68) recap start 1913 = end 1912: cells give 2720, printed 2801 (difference 81)
  - sgt1913 p.68 (f68) recap 1913: end = start + entries - exits: cells give 2824, printed 2724 (difference -100)
  - sgt1913 p.68 (f68) recap 1913: average = detention days / 365 (to 1): cells give 2508, printed 2510 (difference 2)
  - sgt1914 p.69 (f72) recap 1904: end = start + entries - exits: cells give 1582, printed 1581 (difference -1)
  - sgt1914 p.69 (f72) recap 1904: average = detention days / 366 (to 1): cells give 1647, printed 1651 (difference 4)
  - sgt1914 p.69 (f72) recap 1908: average = detention days / 366 (to 1): cells give 2189, printed 2195 (difference 6)
  - sgt1914 p.69 (f72) recap 1912: average = detention days / 366 (to 1): cells give 2577, printed 2585 (difference 8)
  - sgt1914 p.69 (f72) recap start 1913 = end 1912: cells give 2720, printed 2801 (difference 81)
  - sgt1914 p.69 (f72) recap 1913: end = start + entries - exits: cells give 2824, printed 2724 (difference -100)
  - sgt1914 p.69 (f72) recap 1913: average = detention days / 365 (to 1): cells give 2508, printed 2510 (difference 2)
  - sgt1914 p.69 (f72) recap start 1914 = end 1913: cells give 2724, printed 2786 (difference 62)
  - sgt1914 p.69 (f72) recap 1914: end = start + entries - exits: cells give 3323, printed 3147 (difference -176)
  - sgt1914 p.69 (f72) recap 1914: average = detention days / 365 (to 1): cells give 2782, printed 2773 (difference -9)
  - sgt1915 p.69 (f45) recap 1908: average = detention days / 366 (to 1): cells give 2189, printed 2195 (difference 6)
  - sgt1915 p.69 (f45) recap 1912: end = start + entries - exits: cells give 2920, printed 2720 (difference -200)
  - sgt1915 p.69 (f45) recap 1912: average = detention days / 366 (to 1): cells give 2577, printed 2585 (difference 8)
  - sgt1915 p.69 (f45) recap start 1913 = end 1912: cells give 2720, printed 2801 (difference 81)
  - sgt1915 p.69 (f45) recap 1913: end = start + entries - exits: cells give 2824, printed 2724 (difference -100)
  - sgt1915 p.69 (f45) recap 1913: average = detention days / 365 (to 1): cells give 2508, printed 2510 (difference 2)
  - sgt1915 p.69 (f45) recap start 1914 = end 1913: cells give 2724, printed 2726 (difference 2)
  - sgt1915 p.69 (f45) recap 1914: end = start + entries - exits: cells give 3263, printed 3147 (difference -116)
  - sgt1915 p.69 (f45) recap 1914: average = detention days / 365 (to 1): cells give 2782, printed 2773 (difference -9)
  - sgt1915 p.69 (f45) recap 1915: end = start + entries - exits: cells give 3082, printed 2874 (difference -208)
  - sgt1915 p.69 (f45) recap 1915: average = detention days / 365 (to 1): cells give 2992, printed 2969 (difference -23)
  - sgt1916 p.69 (f46) recap 1908: average = detention days / 366 (to 1): cells give 2189, printed 2195 (difference 6)
  - sgt1916 p.69 (f46) recap 1912: end = start + entries - exits: cells give 2920, printed 2720 (difference -200)
  - sgt1916 p.69 (f46) recap 1912: average = detention days / 366 (to 1): cells give 2577, printed 2585 (difference 8)
  - sgt1916 p.69 (f46) recap start 1913 = end 1912: cells give 2720, printed 2801 (difference 81)
  - sgt1916 p.69 (f46) recap 1913: end = start + entries - exits: cells give 2824, printed 2724 (difference -100)
  - sgt1916 p.69 (f46) recap 1913: average = detention days / 365 (to 1): cells give 2508, printed 2510 (difference 2)
  - sgt1916 p.69 (f46) recap start 1914 = end 1913: cells give 2724, printed 2726 (difference 2)
  - sgt1916 p.69 (f46) recap 1914: end = start + entries - exits: cells give 3263, printed 3147 (difference -116)
  - sgt1916 p.69 (f46) recap 1914: average = detention days / 365 (to 1): cells give 2782, printed 2773 (difference -9)
  - sgt1916 p.69 (f46) recap 1915: end = start + entries - exits: cells give 2782, printed 2874 (difference 92)
  - sgt1916 p.69 (f46) recap 1915: average = detention days / 365 (to 1): cells give 2992, printed 2969 (difference -23)
  - sgt1917 p.73 (f48) recap 1908: average = detention days / 366 (to 1): cells give 2189, printed 2195 (difference 6)
  - sgt1917 p.73 (f48) recap 1912: end = start + entries - exits: cells give 2920, printed 2720 (difference -200)
  - sgt1917 p.73 (f48) recap 1912: average = detention days / 366 (to 1): cells give 2577, printed 2585 (difference 8)
  - sgt1917 p.73 (f48) recap start 1913 = end 1912: cells give 2720, printed 2801 (difference 81)
  - sgt1917 p.73 (f48) recap 1913: end = start + entries - exits: cells give 2824, printed 2724 (difference -100)
  - sgt1917 p.73 (f48) recap 1913: average = detention days / 365 (to 1): cells give 2508, printed 2510 (difference 2)
  - sgt1917 p.73 (f48) recap start 1914 = end 1913: cells give 2724, printed 2726 (difference 2)
  - sgt1917 p.73 (f48) recap 1914: end = start + entries - exits: cells give 3263, printed 3147 (difference -116)
  - sgt1917 p.73 (f48) recap 1914: average = detention days / 365 (to 1): cells give 2782, printed 2773 (difference -9)
  - sgt1917 p.73 (f48) recap 1915: end = start + entries - exits: cells give 2782, printed 2874 (difference 92)
  - sgt1917 p.73 (f48) recap 1915: average = detention days / 365 (to 1): cells give 2992, printed 2969 (difference -23)
  - sgt1918 p.78 (f50) recap 1912: end = start + entries - exits: cells give 2920, printed 2720 (difference -200)
  - sgt1918 p.78 (f50) recap 1912: average = detention days / 366 (to 1): cells give 2577, printed 2585 (difference 8)
  - sgt1918 p.78 (f50) recap start 1913 = end 1912: cells give 2720, printed 2801 (difference 81)
  - sgt1918 p.78 (f50) recap 1913: end = start + entries - exits: cells give 2824, printed 2724 (difference -100)
  - sgt1918 p.78 (f50) recap 1913: average = detention days / 365 (to 1): cells give 2508, printed 2510 (difference 2)
  - sgt1918 p.78 (f50) recap start 1914 = end 1913: cells give 2724, printed 2726 (difference 2)
  - sgt1918 p.78 (f50) recap 1914: end = start + entries - exits: cells give 3263, printed 3147 (difference -116)
  - sgt1918 p.78 (f50) recap 1914: average = detention days / 365 (to 1): cells give 2782, printed 2773 (difference -9)
  - sgt1918 p.78 (f50) recap 1915: end = start + entries - exits: cells give 3082, printed 2874 (difference -208)
  - sgt1918 p.78 (f50) recap 1915: average = detention days / 365 (to 1): cells give 2992, printed 2969 (difference -23)
  - sgt1918 p.78 (f50) recap start 1918 = end 1917: cells give 3128, printed 3012 (difference -116)
  - sgt1919 p.78 (f50) recap start 1912 = end 1911: cells give 2668, printed 2663 (difference -5)
  - sgt1919 p.78 (f50) recap 1912: end = start + entries - exits: cells give 2915, printed 2720 (difference -195)
  - sgt1919 p.78 (f50) recap 1912: average = detention days / 366 (to 1): cells give 2577, printed 2585 (difference 8)
  - sgt1919 p.78 (f50) recap start 1913 = end 1912: cells give 2720, printed 2801 (difference 81)
  - sgt1919 p.78 (f50) recap 1913: end = start + entries - exits: cells give 2824, printed 2724 (difference -100)
  - sgt1919 p.78 (f50) recap 1913: average = detention days / 365 (to 1): cells give 2508, printed 2510 (difference 2)
  - sgt1919 p.78 (f50) recap start 1914 = end 1913: cells give 2724, printed 2726 (difference 2)
  - sgt1919 p.78 (f50) recap 1914: end = start + entries - exits: cells give 3263, printed 3147 (difference -116)
  - sgt1919 p.78 (f50) recap 1914: average = detention days / 365 (to 1): cells give 2782, printed 2773 (difference -9)
  - sgt1919 p.78 (f50) recap 1915: end = start + entries - exits: cells give 3082, printed 2874 (difference -208)
  - sgt1919 p.78 (f50) recap 1915: average = detention days / 365 (to 1): cells give 2992, printed 2969 (difference -23)
  - sgt1919 p.78 (f50) recap start 1918 = end 1917: cells give 3128, printed 3012 (difference -116)
  - sgt1919 p.78 (f50) recap start 1919 = end 1918: cells give 2730, printed 2732 (difference 2)
  - sgt1919 p.78 (f50) recap 1919: average = detention days / 365 (to 1): cells give 2847, printed 2751 (difference -96)
  - sgt1920 p.78 (f51) recap start 1912 = end 1911: cells give 2668, printed 2663 (difference -5)
  - sgt1920 p.78 (f51) recap 1912: end = start + entries - exits: cells give 2915, printed 2720 (difference -195)
  - sgt1920 p.78 (f51) recap 1912: average = detention days / 366 (to 1): cells give 2577, printed 2585 (difference 8)
  - sgt1920 p.78 (f51) recap start 1913 = end 1912: cells give 2720, printed 2801 (difference 81)
  - sgt1920 p.78 (f51) recap 1913: end = start + entries - exits: cells give 2824, printed 2724 (difference -100)
  - sgt1920 p.78 (f51) recap 1913: average = detention days / 365 (to 1): cells give 2508, printed 2510 (difference 2)
  - sgt1920 p.78 (f51) recap start 1914 = end 1913: cells give 2724, printed 2726 (difference 2)
  - sgt1920 p.78 (f51) recap 1914: end = start + entries - exits: cells give 3263, printed 3147 (difference -116)
  - sgt1920 p.78 (f51) recap 1914: average = detention days / 365 (to 1): cells give 2782, printed 2773 (difference -9)
  - sgt1920 p.78 (f51) recap 1915: end = start + entries - exits: cells give 3082, printed 2874 (difference -208)
  - sgt1920 p.78 (f51) recap 1915: average = detention days / 365 (to 1): cells give 2992, printed 2969 (difference -23)
  - sgt1920 p.78 (f51) recap start 1918 = end 1917: cells give 3128, printed 3012 (difference -116)
  - sgt1920 p.78 (f51) recap start 1919 = end 1918: cells give 2730, printed 2732 (difference 2)
  - sgt1920 p.78 (f51) recap 1919: average = detention days / 365 (to 1): cells give 2847, printed 2751 (difference -96)
  - sgt1920 p.78 (f51) recap start 1920 = end 1919: cells give 2770, printed 2735 (difference -35)
  - sgt1920 p.78 (f51) recap 1920: average = detention days / 366 (to 1): cells give 3303, printed 3087 (difference -216)
  - sgt1921 p.78 (f50) recap 1912: average = detention days / 366 (to 1): cells give 2577, printed 2585 (difference 8)
  - sgt1921 p.78 (f50) recap start 1913 = end 1912: cells give 2720, printed 2801 (difference 81)
  - sgt1921 p.78 (f50) recap 1913: end = start + entries - exits: cells give 2824, printed 2724 (difference -100)
  - sgt1921 p.78 (f50) recap 1913: average = detention days / 365 (to 1): cells give 2508, printed 2510 (difference 2)
  - sgt1921 p.78 (f50) recap start 1914 = end 1913: cells give 2724, printed 2726 (difference 2)
  - sgt1921 p.78 (f50) recap 1914: end = start + entries - exits: cells give 3263, printed 3147 (difference -116)
  - sgt1921 p.78 (f50) recap 1914: average = detention days / 365 (to 1): cells give 2782, printed 2773 (difference -9)
  - sgt1921 p.78 (f50) recap 1915: end = start + entries - exits: cells give 3082, printed 2874 (difference -208)
  - sgt1921 p.78 (f50) recap 1915: average = detention days / 365 (to 1): cells give 2992, printed 2969 (difference -23)
  - sgt1921 p.78 (f50) recap 1917: end = start + entries - exits: cells give 4128, printed 3128 (difference -1000)
  - sgt1921 p.78 (f50) recap start 1918 = end 1917: cells give 3128, printed 3012 (difference -116)
  - sgt1921 p.78 (f50) recap start 1919 = end 1918: cells give 2730, printed 2732 (difference 2)
  - sgt1921 p.78 (f50) recap 1919: average = detention days / 365 (to 1): cells give 2847, printed 2751 (difference -96)
  - sgt1921 p.78 (f50) recap start 1920 = end 1919: cells give 2770, printed 2735 (difference -35)
  - sgt1921 p.78 (f50) recap 1920: average = detention days / 366 (to 1): cells give 3303, printed 3087 (difference -216)
  - sgt1921 p.78 (f50) recap start 1921 = end 1920: cells give 3440, printed 3457 (difference 17)
  - sgt1922 p.78 (f102) recap 1913: end = start + entries - exits: cells give 2824, printed 2724 (difference -100)
  - sgt1922 p.78 (f102) recap 1913: average = detention days / 365 (to 1): cells give 2508, printed 2510 (difference 2)
  - sgt1922 p.78 (f102) recap start 1914 = end 1913: cells give 2724, printed 2726 (difference 2)
  - sgt1922 p.78 (f102) recap 1914: end = start + entries - exits: cells give 2363, printed 3147 (difference 784)
  - sgt1922 p.78 (f102) recap 1914: average = detention days / 365 (to 1): cells give 2782, printed 2773 (difference -9)
  - sgt1922 p.78 (f102) recap 1915: end = start + entries - exits: cells give 3082, printed 2874 (difference -208)
  - sgt1922 p.78 (f102) recap 1915: average = detention days / 365 (to 1): cells give 2992, printed 2969 (difference -23)
  - sgt1922 p.78 (f102) recap 1917: end = start + entries - exits: cells give 4128, printed 3128 (difference -1000)
  - sgt1922 p.78 (f102) recap start 1918 = end 1917: cells give 3128, printed 3012 (difference -116)
  - sgt1922 p.78 (f102) recap start 1919 = end 1918: cells give 2730, printed 2732 (difference 2)
  - sgt1922 p.78 (f102) recap 1919: average = detention days / 365 (to 1): cells give 2847, printed 2751 (difference -96)
  - sgt1922 p.78 (f102) recap start 1920 = end 1919: cells give 2770, printed 2735 (difference -35)
  - sgt1922 p.78 (f102) recap 1920: average = detention days / 366 (to 1): cells give 3303, printed 3087 (difference -216)
  - sgt1922 p.78 (f102) recap start 1921 = end 1920: cells give 3440, printed 3457 (difference 17)
  - sgt1922 p.78 (f102) recap start 1922 = end 1921: cells give 3335, printed 3322 (difference -13)
  - sgt1923 p.84 (f586) recap 1914: end = start + entries - exits: cells give 2363, printed 3147 (difference 784)
  - sgt1923 p.84 (f586) recap 1914: average = detention days / 365 (to 1): cells give 2782, printed 2773 (difference -9)
  - sgt1923 p.84 (f586) recap 1915: end = start + entries - exits: cells give 3082, printed 2874 (difference -208)
  - sgt1923 p.84 (f586) recap 1915: average = detention days / 365 (to 1): cells give 2992, printed 2969 (difference -23)
  - sgt1923 p.84 (f586) recap 1917: end = start + entries - exits: cells give 4128, printed 3128 (difference -1000)
  - sgt1923 p.84 (f586) recap start 1918 = end 1917: cells give 3128, printed 3012 (difference -116)
  - sgt1923 p.84 (f586) recap start 1919 = end 1918: cells give 2730, printed 2732 (difference 2)
  - sgt1923 p.84 (f586) recap 1919: average = detention days / 365 (to 1): cells give 2847, printed 2751 (difference -96)
  - sgt1923 p.84 (f586) recap start 1920 = end 1919: cells give 2770, printed 2735 (difference -35)
  - sgt1923 p.84 (f586) recap 1920: average = detention days / 366 (to 1): cells give 3303, printed 3087 (difference -216)
  - sgt1923 p.84 (f586) recap start 1921 = end 1920: cells give 3440, printed 3457 (difference 17)
  - sgt1923 p.84 (f586) recap start 1922 = end 1921: cells give 3335, printed 3322 (difference -13)
  - sgt1924 p.86 (f1076) recap 1915: average = detention days / 365 (to 1): cells give 2773, printed 2969 (difference 196)
  - sgt1924 p.86 (f1076) recap start 1916 = end 1915: cells give 3082, printed 2874 (difference -208)
  - sgt1924 p.86 (f1076) recap 1917: end = start + entries - exits: cells give 4128, printed 3128 (difference -1000)
  - sgt1924 p.86 (f1076) recap start 1918 = end 1917: cells give 3128, printed 3012 (difference -116)
  - sgt1924 p.86 (f1076) recap start 1919 = end 1918: cells give 2730, printed 2732 (difference 2)
  - sgt1924 p.86 (f1076) recap 1919: average = detention days / 365 (to 1): cells give 2847, printed 2751 (difference -96)
  - sgt1924 p.86 (f1076) recap start 1920 = end 1919: cells give 2770, printed 2735 (difference -35)
  - sgt1924 p.86 (f1076) recap 1920: average = detention days / 366 (to 1): cells give 3303, printed 3087 (difference -216)
  - sgt1924 p.86 (f1076) recap start 1921 = end 1920: cells give 3440, printed 3457 (difference 17)
  - sgt1924 p.86 (f1076) recap start 1922 = end 1921: cells give 3335, printed 3322 (difference -13)
  - sgt1930 p.103 (f661) recap 1930: average = detention days / 365 (to 1): cells give 2487, printed 2479 (difference -8)
  - sgt1931 p.109 (f111) recap 1930: average = detention days / 365 (to 1): cells give 3086, printed 3072 (difference -14)
  - sgt1931 p.109 (f111) recap 1931: end = start + entries - exits: cells give 2624, printed 2896 (difference 272)
  - sgt1936 p.50 (f61) recap 1936: average = detention days / 366 (to 1): cells give 3190, printed 3198 (difference 8)
  - sgt1937 p.50 (f28) recap 1936: average = detention days / 366 (to 1): cells give 3190, printed 3198 (difference 8)
  - sgt1938 p.48 (f27) recap 1936: average = detention days / 366 (to 1): cells give 3190, printed 3198 (difference 8)
  - sgt1939 p.50 (f56) recap 1936: average = detention days / 366 (to 1): cells give 3190, printed 3198 (difference 8)

- Overlapping printings: 786 cell comparisons with other editions printing the same cell; 52 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1904 / start | sgt1913 | 1606 | sgt1914 | 1605 |
| 1909 / detention_days | sgt1913 | 1030734 | sgt1918 | 1020734 |
| 1912 / start | sgt1919 | 2663 | sgt1921 | 2668 |
| 1912 / start | sgt1920 | 2663 | sgt1921 | 2668 |
| 1912 / entries | sgt1913 | 18883 | sgt1921 | 18383 |
| 1912 / entries | sgt1915 | 18583 | sgt1921 | 18383 |
| 1912 / entries | sgt1916 | 18583 | sgt1921 | 18383 |
| 1912 / entries | sgt1917 | 18583 | sgt1921 | 18383 |
| 1912 / entries | sgt1918 | 18583 | sgt1921 | 18383 |
| 1912 / entries | sgt1919 | 18583 | sgt1921 | 18383 |
| 1912 / entries | sgt1920 | 18583 | sgt1921 | 18383 |
| 1914 / start | sgt1914 | 2786 | sgt1923 | 2726 |
| 1914 / exits | sgt1914 | 23061 | sgt1923 | 23961 |
| 1914 / exits | sgt1915 | 23061 | sgt1923 | 23961 |
| 1914 / exits | sgt1916 | 23061 | sgt1923 | 23961 |
| 1914 / exits | sgt1917 | 23061 | sgt1923 | 23961 |
| 1914 / exits | sgt1918 | 23061 | sgt1923 | 23961 |
| 1914 / exits | sgt1919 | 23061 | sgt1923 | 23961 |
| 1914 / exits | sgt1920 | 23061 | sgt1923 | 23961 |
| 1914 / exits | sgt1921 | 23061 | sgt1923 | 23961 |
| 1915 / exits | sgt1916 | 23409 | sgt1924 | 23109 |
| 1915 / exits | sgt1917 | 23409 | sgt1924 | 23109 |
| 1915 / end | sgt1915 | 2874 | sgt1924 | 3082 |
| 1915 / end | sgt1916 | 2874 | sgt1924 | 3082 |
| 1915 / end | sgt1917 | 2874 | sgt1924 | 3082 |
| 1915 / end | sgt1918 | 2874 | sgt1924 | 3082 |
| 1915 / end | sgt1919 | 2874 | sgt1924 | 3082 |
| 1915 / end | sgt1920 | 2874 | sgt1924 | 3082 |
| 1915 / end | sgt1921 | 2874 | sgt1924 | 3082 |
| 1915 / end | sgt1922 | 2874 | sgt1924 | 3082 |
| 1915 / end | sgt1923 | 2874 | sgt1924 | 3082 |
| 1915 / detention_days | sgt1915 | 1092231 | sgt1924 | 1012231 |
| 1915 / detention_days | sgt1916 | 1092231 | sgt1924 | 1012231 |
| 1915 / detention_days | sgt1917 | 1092231 | sgt1924 | 1012231 |
| 1915 / detention_days | sgt1918 | 1092231 | sgt1924 | 1012231 |
| 1915 / detention_days | sgt1919 | 1092231 | sgt1924 | 1012231 |
| 1915 / detention_days | sgt1920 | 1092231 | sgt1924 | 1012231 |
| 1915 / detention_days | sgt1921 | 1092231 | sgt1924 | 1012231 |
| 1915 / detention_days | sgt1922 | 1092231 | sgt1924 | 1012231 |
| 1915 / detention_days | sgt1923 | 1092231 | sgt1924 | 1012231 |
| 1917 / entries | sgt1917 | 17481 | sgt1924 | 18481 |
| 1917 / entries | sgt1918 | 17481 | sgt1924 | 18481 |
| 1917 / entries | sgt1919 | 17481 | sgt1924 | 18481 |
| 1917 / entries | sgt1920 | 17481 | sgt1924 | 18481 |
| 1930 / start | sgt1930 | 1979 | sgt1931 | 2523 |
| 1930 / entries | sgt1930 | 14388 | sgt1931 | 15250 |
| 1930 / exits | sgt1930 | 14015 | sgt1931 | 14902 |
| 1930 / end | sgt1930 | 2352 | sgt1931 | 2871 |
| 1930 / detention_days | sgt1930 | 907611 | sgt1931 | 1126258 |
| 1930 / average | sgt1930 | 2479 | sgt1931 | 3072 |
| 1931 / end | sgt1931 | 2896 | sgt1934 | 2624 |
| 1934 / end | sgt1936 |  | sgt1938 | 2638 |

- Flagged cells: reprint_corrected: 1.

  - sgt1935 p.69 1934 end = 2638 (reprint_corrected)

## Image versus OCR

- Read cell by cell on the page images (20 printings): sgt1918 f50, sgt1919 f50, sgt1920 f51, sgt1921 f50, sgt1923 f586, sgt1925 f112, sgt1926 f663, sgt1927 f125, sgt1928 f649, sgt1929 f127, sgt1930 f661, sgt1931 f111, sgt1932 f67, sgt1933 f52, sgt1934 f50, sgt1935 f89, sgt1936 f61, sgt1937 f28, sgt1938 f27, sgt1939 f56.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (7 printings): sgt1913 f68, sgt1914 f72, sgt1915 f45, sgt1916 f46, sgt1917 f48, sgt1922 f102, sgt1924 f1076.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
