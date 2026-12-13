# Navigation : c) sur le littoral ; marchandises et passagers

*Navigation: shipping on the coast, goods and passengers, by year.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1914, sgt1915, sgt1916, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1931, sgt1932, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1914 (`bc6p06z32vj`): p. 242, f197; sgt1915 (`bc6p06xjjwk`): p. 320, f171; sgt1916 (`bc6p06xk9vb`): p. 328, f176; sgt1918 (`bc6p06xkhhr`): p. 324, f173; sgt1919 (`bc6p06x1hp2`): p. 366, f194; sgt1920 (`bc6p06xn9c2`): p. 394, f209; sgt1921 (`bc6p06x1hnq`): p. 408, f215; sgt1922 (`bpt6k9105649x`): p. 408, f432; sgt1923 (`bpt6k9105649x`): p. 420, f922; sgt1924 (`bpt6k9105649x`): p. 436, f1426; sgt1925 (`bpt6k9105650k`): p. 470, f494; sgt1926 (`bpt6k9105650k`): p. 440, f1004; sgt1927 (`bpt6k91056510`): p. 438, f466; sgt1928 (`bpt6k91056510`): p. 442, f994; sgt1929 (`bpt6k9105652d`): p. 444, f472; sgt1931 (`bc6p06z32h3`): p. 454, f357; sgt1932 (`bc6p06xpg03`): p. 444, f236; sgt1934 (`bc6p06xk6pp`): p. 266, f146; sgt1935 (`bpt6k9105653t`): p. 266, f286; sgt1936 (`bpt6k91056547`): p. 156, f167; sgt1937 (`bc6p06xjj40`): p. 141, f73; sgt1938 (`bc6p06xkf8q`): p. 143, f74; sgt1939 (`bpt6k9105739w`): p. 141, f147.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 294. Years: 1891, 1892, 1893, 1894, 1895, 1896, 1897, 1898, 1899, 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Units: ships, tonnes, passengers, as printed. value_type: count.

Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten years; each year is stored once, from the latest edition printing it (1913 from sgt1922, 1914 from sgt1923, 1915 from sgt1924, 1916 from sgt1925, 1917 from sgt1926, 1918-1927 from sgt1927; every cell 1914-1926 printed by two to six editions); every other printing of the same cell is compared and the differences listed below.

## Columns

- `census`: edition the value is taken from: the latest edition printing that year legibly (rule 4; see notes on the gutter)
- `table_id`: `navigation_c` (Mouvement des navires, c) Sur le littoral ; marchandises et passagers)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: calendar year of the movement
- `movement`: `entries` or `exits`
- `movement_fr`: as printed
- `measure`: `ships`, `goods`, `passengers`
- `measure_fr`: column as printed
- `unit`: `ships`, `tonnes`, `persons`
- `value`: as printed
- `flag`: empty or `reprint_corrected` (see notes)

Shipping on the Tunisian coast (all ports together), entries and exits: ships, tonnes of goods, passengers, by calendar year. The last year of each edition was checked against the TOTAUX of a) *par port* of the same edition (ships, goods and passengers, entries and exits).

Explanation of the failed check and of the overlap difference: sgt1923 prints the 1923 exits of goods as 3.616.904 tonnes, while its own a) par port and b) par pavillons TOTAUX give 3.626.904; sgt1924, sgt1925, sgt1926 and sgt1927 reprint the year as 3.626.904, which is the value stored (rule 4, from sgt1927, flagged `reprint_corrected`). Printings re-read on native-resolution crops of f922 and f1426. sgt1925-1927: the reference year of each edition agrees with its own a) par port TOTAUX, and every year they reprint agrees with the earlier printings. The 1921 entries of goods are printed 46.468 tonnes in every edition (apparently a dropped digit; no check covers it, kept as printed).

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 161; passed: 154; failed: 7.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1914 p.242 (f197) nav_yearly 1914 E.goods = TOTAUX of a) par port: cells give 676992, printed 676999 (difference 7)
  - sgt1915 p.320 (f171) nav_yearly 1915 S.goods = TOTAUX of a) par port: cells give 1780274, printed 1708274 (difference -72000)
  - sgt1918 p.324 (f173) nav_yearly 1918 S.passengers = TOTAUX of a) par port: cells give 38503, printed 38502 (difference -1)
  - sgt1920 p.394 (f209) nav_yearly 1920 S.ships = TOTAUX of a) par port: cells give 8333, printed 8833 (difference 500)
  - sgt1923 p.420 (f922) nav_yearly 1923 S.goods = TOTAUX of a) par port: cells give 3626904, printed 3616904 (difference -10000)
  - sgt1934 p.266 (f146) nav_yearly 1934 S.passengers = TOTAUX of a) par port: cells give 69759, printed 14608 (difference -55151)
  - sgt1936 p.156 (f167) nav_yearly 1936 S.goods = TOTAUX of a) par port: cells give 305195, printed 3053195 (difference 2748000)

- Overlapping printings: 1308 cell comparisons with other editions printing the same cell; 30 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1892 / entries / goods | sgt1913 | 207160 | sgt1914 | 207169 |
| 1892 / entries / passengers | sgt1913 | 58166 | sgt1914 | 58165 |
| 1907 / entries / passengers | sgt1913 | 72469 | sgt1916 | 72460 |
| 1908 / entries / goods | sgt1913 | 640494 | sgt1918 | 640404 |
| 1908 / entries / goods | sgt1914 | 640494 | sgt1918 | 640404 |
| 1908 / entries / goods | sgt1915 | 640494 | sgt1918 | 640404 |
| 1908 / entries / goods | sgt1916 | 640494 | sgt1918 | 640404 |
| 1909 / entries / ships | sgt1913 | 12600 | sgt1918 | 12609 |
| 1911 / entries / goods | sgt1913 | 641857 | sgt1920 | 941857 |
| 1911 / entries / goods | sgt1914 | 641857 | sgt1920 | 941857 |
| 1911 / entries / goods | sgt1915 | 641857 | sgt1920 | 941857 |
| 1911 / entries / goods | sgt1916 | 641857 | sgt1920 | 941857 |
| 1911 / entries / goods | sgt1917 | 641857 | sgt1920 | 941857 |
| 1911 / entries / goods | sgt1918 | 641857 | sgt1920 | 941857 |
| 1915 / exits / goods | sgt1915 | 1708274 | sgt1924 | 1780274 |
| 1918 / exits / passengers | sgt1918 | 38502 | sgt1927 | 38503 |
| 1918 / exits / passengers | sgt1919 | 38502 | sgt1927 | 38503 |
| 1918 / exits / passengers | sgt1920 | 38502 | sgt1927 | 38503 |
| 1920 / exits / ships | sgt1920 | 8833 | sgt1929 | 8333 |
| 1920 / exits / goods | sgt1920 | 2260849 | sgt1929 | 2260819 |
| 1921 / entries / goods | sgt1921 | 629468 | sgt1931 | 46468 |
| 1923 / exits / goods | sgt1923 | 3616904 | sgt1932 | 3626904 |
| 1933 / entries / ships | sgt1933 | 7056 | sgt1936 | 7456 |
| 1933 / entries / ships | sgt1934 | 7056 | sgt1936 | 7456 |
| 1933 / entries / ships | sgt1935 | 7056 | sgt1936 | 7456 |
| 1934 / entries / goods | sgt1936 | 912562 | sgt1937 | 912262 |
| 1934 / entries / passengers | sgt1936 | 67354 | sgt1937 | 67864 |
| 1934 / exits / passengers | sgt1934 | 14608 | sgt1937 | 69759 |
| 1935 / entries / goods | sgt1936 | 791465 | sgt1938 | 791165 |
| 1935 / entries / passengers | sgt1936 | 63927 | sgt1938 | 63027 |

- Flagged cells: reprint_corrected: 1.

  - sgt1932 p.444 1923 exits / goods / tonnes = 3626904 (reprint_corrected)

## Image versus OCR

- Read cell by cell on the page images (27 printings): sgt1913 f145, sgt1914 f197, sgt1915 f171, sgt1916 f176, sgt1917 f181, sgt1918 f173, sgt1919 f194, sgt1920 f209, sgt1921 f215, sgt1922 f432, sgt1923 f922, sgt1924 f1426, sgt1925 f494, sgt1926 f1004, sgt1927 f466, sgt1928 f994, sgt1929 f472, sgt1930 f1008, sgt1931 f357, sgt1932 f236, sgt1933 f148, sgt1934 f146, sgt1935 f286, sgt1936 f167, sgt1937 f73, sgt1938 f74, sgt1939 f147.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
