# Navigation : mouvement des navires, a) par port

*Navigation: movement of ships, by port.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 151, f141; sgt1914 (`bc6p06z32vj`): p. 238, f193; sgt1915 (`bc6p06xjjwk`): p. 316, f169, p. 317, f169; sgt1916 (`bc6p06xk9vb`): p. 324, f174, p. 325, f174; sgt1917 (`bc6p06xm9zn`): p. 336, f179, p. 337, f179; sgt1918 (`bc6p06xkhhr`): p. 320, f171, p. 321, f171; sgt1919 (`bc6p06x1hp2`): p. 362, f192, p. 363, f192; sgt1920 (`bc6p06xn9c2`): p. 390, f207, p. 391, f207; sgt1921 (`bc6p06x1hnq`): p. 404, f213, p. 405, f213; sgt1922 (`bpt6k9105649x`): p. 404, f428, p. 405, f429; sgt1923 (`bpt6k9105649x`): p. 416, f918, p. 417, f919; sgt1924 (`bpt6k9105649x`): p. 432, f1422, p. 433, f1423; sgt1925 (`bpt6k9105650k`): p. 466, f490, p. 467, f491; sgt1926 (`bpt6k9105650k`): p. 436, f1000, p. 437, f1001; sgt1927 (`bpt6k91056510`): p. 434, f462, p. 435, f463; sgt1928 (`bpt6k91056510`): p. 438, f990, p. 439, f991; sgt1929 (`bpt6k9105652d`): p. 440, f468, p. 441, f469; sgt1930 (`bpt6k9105652d`): p. 446, f1004, p. 447, f1005; sgt1931 (`bc6p06z32h3`): p. 452, f356, p. 453, f356; sgt1932 (`bc6p06xpg03`): p. 442, f235, p. 443, f235; sgt1933 (`bc6p06xpt1j`): p. 268, f147, p. 269, f147; sgt1934 (`bc6p06xk6pp`): p. 264, f145, p. 265, f145; sgt1935 (`bpt6k9105653t`): p. 264, f284, p. 265, f285; sgt1936 (`bpt6k91056547`): p. 154, f165, p. 155, f166; sgt1937 (`bc6p06xjj40`): p. 138, f72, p. 139, f72; sgt1938 (`bc6p06xkf8q`): p. 140, f73, p. 141, f73; sgt1939 (`bpt6k9105739w`): p. 138, f144, p. 139, f145.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 5814. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Units: as printed (ships, tonneaux de jauge, tonnes, passengers, head). value_type: count.

Selection: each edition prints a single year; no overlap.

## Columns

- `census`: edition (each edition prints one year, its reference year)
- `table_id`: `navigation_a` (Mouvement des navires, a) Par port)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the movement (not printed in the heading; the reference year of the edition, confirmed by c) sur le littoral)
- `port`: port as printed
- `movement`: `entries` or `exits`
- `movement_fr`: as printed
- `measure`: `ships`, `tonnage`, `goods`, `passengers`, `livestock`
- `measure_fr`: column as printed
- `unit`: `ships`, `tons register` (tonneaux de jauge), `tonnes`, `persons`, `head`
- `value`: as printed (» stored as 0)
- `flag`: empty or `total_mismatch` (see notes)

Movement of ships by port (21 ports, printed in order of importance, which changes from one edition to the next): ships, register tonnage, tonnes of goods, passengers and head of livestock, entries and exits. The printed *Entrées et sorties réunies* block and the TOTAUX line are not stored; they were used as checks (entries + exits = combined on every line and measure; lines = TOTAUX).

Year: the heading prints no year. Each edition prints the movement of its reference year (sgt1922: 1922, sgt1923: 1923, ..., sgt1927: 1927); the TOTAUX of entries agree with the yearly series c) *sur le littoral* of the same edition (see `commerce_navigation_yearly`). The editions do not overlap. Port names are stored as printed (sgt1927 prints *Mahdia* where the earlier editions print *Mehdia*).

Gutter: the entries livestock column (Têtes de bétail) lies against the binding on the left page (repeated, cut, at the edge of the right page in sgt1923, sgt1924 and sgt1927); every cell was read on the crop and equals combined minus exits. sgt1922: the exits ships TOTAUX is partly hidden (`?` in the transcription; check only).

Explanation of the failed checks (each cell re-read on a zoomed native-resolution crop; in every case the line check and the column check fail by the same amount, which locates the misprint, flagged `total_mismatch`): sgt1922 Tunis-Goulette S.tonnage: printed 1.454.848; entries + exits = combined and the column TOTAUX both give 1.434.848; sgt1923 Tabarka S.goods: printed 9.550; the combined line and the column TOTAUX both give 9.553; sgt1924 Sfax S.tonnage: printed 353.802; the combined line and the column TOTAUX both give 953.802; sgt1924 Bizerte E.passengers: printed 3.303; the combined line and the column TOTAUX both give 8.303; sgt1925 Sousse E.ships: printed 569; the combined line (1.330 - 661) and the column TOTAUX (9.782) both give 669; sgt1927 Bizerte S.ships: printed 600; the combined line (1.012 - 512) gives 500, and with the next cell the column TOTAUX (9.325) is reached; sgt1928 La Chebba E.tonnage: printed 763; entries + exits = combined and column TOTAUX both give 762; sgt1928 Tabarka S.tonnage: printed 33.852; entries + exits = combined and column TOTAUX both give 33.872; sgt1935 Aghir E.tonnage: printed 1.268; entries + exits = combined (2.409 - 1.146) and column TOTAUX both give 1.263; sgt1935 Adjim E.livestock: printed 968; entries + exits = combined (969) and column TOTAUX (2.588) both give 969; sgt1937 Nabeul S.goods: printed 58 (repeated from R.goods); row (58 - 33) and S.goods TOTAUX both give 25; sgt1938 Sousse S.tonnage: printed 65.507 (missing trailing 0); row (1.307.719 - 652.649) and S.tonnage TOTAUX both give 655.070; sgt1927 Houmt-Souk S.ships: printed 667; the combined line (1.339 - 678) gives 661 (column TOTAUX: see the previous cell); sgt1927 Houmt-Souk E.tonnage: printed 89.064; the combined line (168.004 - 83.940) and the column TOTAUX both give 84.064; sgt1927 Mahdia S.passengers: printed 167; the combined line (366 - 179) gives 187, and with the next cell the column TOTAUX (73.486) is reached; sgt1927 Aghir S.passengers: printed 509; the combined line (759 - 259) gives 500 (column TOTAUX: see the previous cell). sgt1927 Gabès: the combined livestock is printed 99 while entries 16 (re-read on both facing pages) + exits 78 = 94, and the combined TOTAUX (22.953) agrees with 94: a misprint in the combined block (not stored). sgt1926 passes every check.

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 3442; passed: 3308; failed: 134.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1915 S.tonnage: sum of lines = Totaux: cells give 2003999, printed 2004059 (difference 60)
  - sgt1915 Monastir tonnage: entries + exits = combined: cells give 107075, printed 107135 (difference 60)
  - sgt1915 S.goods: sum of lines = Totaux: cells give 1780574, printed 1780274 (difference -300)
  - sgt1915 El-Biban goods: entries + exits = combined: cells give 6107, printed 5807 (difference -300)
  - sgt1916 S.goods: sum of lines = Totaux: cells give 1821562, printed 1821592 (difference 30)
  - sgt1916 R.goods: sum of lines = Totaux: cells give 2165316, printed 2165346 (difference 30)
  - sgt1916 R.passengers: sum of lines = Totaux: cells give 137767, printed 137707 (difference -60)
  - sgt1916 Aghir passengers: entries + exits = combined: cells give 4025, printed 4085 (difference 60)
  - sgt1916 R.livestock: sum of lines = Totaux: cells give 91231, printed 91431 (difference 200)
  - sgt1916 Aghir livestock: entries + exits = combined: cells give 2586, printed 2386 (difference -200)
  - sgt1917 E.ships: sum of lines = Totaux: cells give 8306, printed 8300 (difference -6)
  - sgt1917 Aghir ships: entries + exits = combined: cells give 1162, printed 1156 (difference -6)
  - sgt1917 S.tonnage: sum of lines = Totaux: cells give 1150720, printed 1150727 (difference 7)
  - sgt1917 Sidi-Daoud tonnage: entries + exits = combined: cells give 3883, printed 3890 (difference 7)
  - sgt1919 S.ships: sum of lines = Totaux: cells give 8291, printed 8471 (difference 180)
  - sgt1919 La Chebba ships: entries + exits = combined: cells give 190, printed 370 (difference 180)
  - sgt1919 S.goods: sum of lines = Totaux: cells give 1841514, printed 1841414 (difference -100)
  - sgt1919 Nabeul goods: entries + exits = combined: cells give 630, printed 530 (difference -100)
  - sgt1920 S.tonnage: sum of lines = Totaux: cells give 2339691, printed 2339621 (difference -70)
  - sgt1920 Zarzis tonnage: entries + exits = combined: cells give 11225, printed 11155 (difference -70)
  - sgt1920 R.passengers: sum of lines = Totaux: cells give 147402, printed 147406 (difference 4)
  - sgt1920 Sfax passengers: entries + exits = combined: cells give 9469, printed 9465 (difference -4)
  - sgt1922 S.tonnage: sum of lines = Totaux: cells give 3227897, printed 3207897 (difference -20000)
  - sgt1922 Tunis-Goulette tonnage: entries + exits = combined: cells give 2906962, printed 2886962 (difference -20000)
  - sgt1923 S.goods: sum of lines = Totaux: cells give 3626901, printed 3626904 (difference 3)
  - sgt1923 Tabarka goods: entries + exits = combined: cells give 11065, printed 11068 (difference 3)
  - sgt1924 S.tonnage: sum of lines = Totaux: cells give 2881106, printed 3481106 (difference 600000)
  - sgt1924 Sfax tonnage: entries + exits = combined: cells give 1308499, printed 1908499 (difference 600000)
  - sgt1924 E.passengers: sum of lines = Totaux: cells give 63316, printed 68316 (difference 5000)
  - sgt1924 Bizerte passengers: entries + exits = combined: cells give 11796, printed 16796 (difference 5000)
  - sgt1925 E.ships: sum of lines = Totaux: cells give 9682, printed 9782 (difference 100)
  - sgt1925 Sousse ships: entries + exits = combined: cells give 1230, printed 1330 (difference 100)
  - sgt1927 S.ships: sum of lines = Totaux: cells give 9431, printed 9325 (difference -106)
  - sgt1927 Bizerte ships: entries + exits = combined: cells give 1112, printed 1012 (difference -100)
  - sgt1927 Houmt-Souk ships: entries + exits = combined: cells give 1345, printed 1339 (difference -6)
  - sgt1927 E.tonnage: sum of lines = Totaux: cells give 4381619, printed 4376619 (difference -5000)
  - sgt1927 Houmt-Souk tonnage: entries + exits = combined: cells give 173004, printed 168004 (difference -5000)
  - sgt1927 S.passengers: sum of lines = Totaux: cells give 73475, printed 73486 (difference 11)
  - sgt1927 Mahdia passengers: entries + exits = combined: cells give 346, printed 366 (difference 20)
  - sgt1927 Aghir passengers: entries + exits = combined: cells give 768, printed 759 (difference -9)
  - sgt1927 R.livestock: sum of lines = Totaux: cells give 22958, printed 22953 (difference -5)
  - sgt1927 Gabès livestock: entries + exits = combined: cells give 94, printed 99 (difference 5)
  - sgt1928 E.tonnage: sum of lines = Totaux: cells give 4429381, printed 4429380 (difference -1)
  - sgt1928 S.tonnage: sum of lines = Totaux: cells give 4407741, printed 4407761 (difference 20)
  - sgt1928 Tabarka tonnage: entries + exits = combined: cells give 67724, printed 67744 (difference 20)
  - sgt1928 La Chebba tonnage: entries + exits = combined: cells give 1525, printed 1524 (difference -1)
  - sgt1928 R.passengers: sum of lines = Totaux: cells give 147439, printed 147499 (difference 60)
  - sgt1928 Zarzis passengers: entries + exits = combined: cells give 569, printed 509 (difference -60)
  - sgt1928 R.livestock: sum of lines = Totaux: cells give 44506, printed 44551 (difference 45)
  - sgt1928 Tunis-Goulette livestock: entries + exits = combined: cells give 34498, printed 34493 (difference -5)
  - sgt1928 Gabès livestock: entries + exits = combined: cells give 40, printed 0 (difference -40)
  - sgt1930 R.goods: sum of lines = Totaux: cells give 5088823, printed 51088823 (difference 46000000)
  - sgt1930 Totaux goods: entries + exits = combined: cells give 5088823, printed 51088823 (difference 46000000)
  - sgt1934 R.tonnage: sum of lines = Totaux: cells give 9304643, printed 9304633 (difference -10)
  - sgt1934 Totaux tonnage: entries + exits = combined: cells give 9304643, printed 9304633 (difference -10)
  - sgt1934 R.goods: sum of lines = Totaux: cells give 3571220, printed 3771220 (difference 200000)
  - sgt1934 La Goulette goods: entries + exits = combined: cells give 538682, printed 338682 (difference -200000)
  - sgt1935 R.ships: sum of lines = Totaux: cells give 14049, printed 14149 (difference 100)
  - sgt1935 Houmt-Souk ships: entries + exits = combined: cells give 1201, printed 1101 (difference -100)
  - sgt1935 E.tonnage: sum of lines = Totaux: cells give 4748638, printed 4748633 (difference -5)
  - sgt1935 Aghir tonnage: entries + exits = combined: cells give 2414, printed 2409 (difference -5)
  - sgt1935 R.goods: sum of lines = Totaux: cells give 3626584, printed 3626607 (difference 23)
  - sgt1935 La Chebba goods: entries + exits = combined: cells give 317, printed 314 (difference -3)
  - sgt1935 Gabès goods: entries + exits = combined: cells give 24658, printed 24638 (difference -20)
  - sgt1935 E.livestock: sum of lines = Totaux: cells give 2587, printed 2588 (difference 1)
  - sgt1935 R.livestock: sum of lines = Totaux: cells give 4087, printed 3084 (difference -1003)
  - sgt1935 Adjim livestock: entries + exits = combined: cells give 968, printed 969 (difference 1)
  - sgt1935 Aghir livestock: entries + exits = combined: cells give 154, printed 157 (difference 3)
  - sgt1935 Totaux livestock: entries + exits = combined: cells give 4084, printed 3084 (difference -1000)
  - sgt1936 R.tonnage: sum of lines = Totaux: cells give 9781006, printed 9743006 (difference -38000)
  - sgt1936 Bizerte tonnage: entries + exits = combined: cells give 1454497, printed 1490497 (difference 36000)
  - sgt1936 Tunis tonnage: entries + exits = combined: cells give 3761932, printed 3763932 (difference 2000)
  - sgt1936 S.goods: sum of lines = Totaux: cells give 3053195, printed 305195 (difference -2748000)
  - sgt1936 R.goods: sum of lines = Totaux: cells give 3983080, printed 3980680 (difference -2400)
  - sgt1936 Kélibia goods: entries + exits = combined: cells give 769, printed 669 (difference -100)
  - sgt1936 Sfax goods: entries + exits = combined: cells give 1418025, printed 1420025 (difference 2000)
  - sgt1936 Marsa-Ksiba goods: entries + exits = combined: cells give 7373, printed 7873 (difference 500)
  - sgt1936 Totaux goods: entries + exits = combined: cells give 1232680, printed 3980680 (difference 2748000)
  - sgt1936 E.passengers: sum of lines = Totaux: cells give 71409, printed 71425 (difference 16)
  - sgt1936 R.passengers: sum of lines = Totaux: cells give 147183, printed 147450 (difference 267)
  - sgt1936 Sousse passengers: entries + exits = combined: cells give 96, printed 0 (difference -96)
  - sgt1936 Monastir passengers: entries + exits = combined: cells give 0, printed 96 (difference 96)
  - sgt1936 Mahdia passengers: entries + exits = combined: cells give 4, printed 0 (difference -4)
  - sgt1936 La Chebba passengers: entries + exits = combined: cells give 0, printed 4 (difference 4)
  - sgt1936 Sfax passengers: entries + exits = combined: cells give 227, printed 0 (difference -227)
  - sgt1936 Gabès passengers: entries + exits = combined: cells give 10, printed 0 (difference -10)
  - sgt1936 Zarzis passengers: entries + exits = combined: cells give 3, printed 0 (difference -3)
  - sgt1936 Houmt-Souk passengers: entries + exits = combined: cells give 201, printed 0 (difference -201)
  - sgt1936 Adjim passengers: entries + exits = combined: cells give 1, printed 0 (difference -1)
  - sgt1936 El-Kantara passengers: entries + exits = combined: cells give 10, printed 201 (difference 191)
  - sgt1937 E.tonnage: sum of lines = Totaux: cells give 4735297, printed 4735325 (difference 28)
  - sgt1937 R.tonnage: sum of lines = Totaux: cells give 9472803, printed 9472771 (difference -32)
  - sgt1937 Nabeul tonnage: entries + exits = combined: cells give 124, printed 184 (difference 60)
  - sgt1937 S.goods: sum of lines = Totaux: cells give 3714479, printed 3714446 (difference -33)
  - sgt1937 Nabeul goods: entries + exits = combined: cells give 91, printed 58 (difference -33)
  - sgt1937 R.passengers: sum of lines = Totaux: cells give 170948, printed 170978 (difference 30)
  - sgt1937 Nabeul passengers: entries + exits = combined: cells give 30, printed 0 (difference -30)
  - sgt1938 R.ships: sum of lines = Totaux: cells give 14576, printed 14676 (difference 100)
  - sgt1938 La Galite ships: entries + exits = combined: cells give 114, printed 14 (difference -100)
  - sgt1938 E.tonnage: sum of lines = Totaux: cells give 5066868, printed 5066873 (difference 5)
  - sgt1938 S.tonnage: sum of lines = Totaux: cells give 4470539, printed 5060102 (difference 589563)
  - sgt1938 R.tonnage: sum of lines = Totaux: cells give 10126970, printed 10126975 (difference 5)
  - sgt1938 Sousse tonnage: entries + exits = combined: cells give 718156, printed 1307719 (difference 589563)
  - sgt1938 S.goods: sum of lines = Totaux: cells give 3114793, printed 3164793 (difference 50000)
  - sgt1938 Totaux goods: entries + exits = combined: cells give 4110197, printed 4060197 (difference -50000)
  - sgt1938 E.passengers: sum of lines = Totaux: cells give 78606, printed 78326 (difference -280)
  - sgt1938 S.passengers: sum of lines = Totaux: cells give 77932, printed 77675 (difference -257)
  - sgt1938 R.passengers: sum of lines = Totaux: cells give 156011, printed 256011 (difference 100000)
  - sgt1938 Tunis passengers: entries + exits = combined: cells give 103205, printed 102935 (difference -270)
  - sgt1938 Sidi-Daoud passengers: entries + exits = combined: cells give 245, printed 0 (difference -245)
  - sgt1938 Nabeul passengers: entries + exits = combined: cells give 12, printed 0 (difference -12)
  - sgt1938 Totaux passengers: entries + exits = combined: cells give 156001, printed 256011 (difference 100010)
  - sgt1938 S.livestock: sum of lines = Totaux: cells give 7284, printed 7292 (difference 8)
  - sgt1938 Sidi-Daoud livestock: entries + exits = combined: cells give 0, printed 2 (difference 2)
  - sgt1938 La Chebba livestock: entries + exits = combined: cells give 178, printed 0 (difference -178)
  - sgt1938 Sfax livestock: entries + exits = combined: cells give 0, printed 1691 (difference 1691)
  - sgt1938 Kerkennah livestock: entries + exits = combined: cells give 0, printed 3 (difference 3)
  - sgt1938 La Skhira livestock: entries + exits = combined: cells give 0, printed 32 (difference 32)
  - sgt1938 Gabès livestock: entries + exits = combined: cells give 0, printed 69 (difference 69)
  - sgt1938 Zarzis livestock: entries + exits = combined: cells give 0, printed 3256 (difference 3256)
  - sgt1938 Houmt-Souk livestock: entries + exits = combined: cells give 0, printed 8565 (difference 8565)
  - sgt1938 Adjim livestock: entries + exits = combined: cells give 0, printed 316 (difference 316)
  - sgt1938 El-Kantara livestock: entries + exits = combined: cells give 0, printed 3 (difference 3)
  - sgt1938 Aghir livestock: entries + exits = combined: cells give 0, printed 120 (difference 120)
  - sgt1938 Marsa-Ksiba livestock: entries + exits = combined: cells give 0, printed 48 (difference 48)
  - sgt1938 Totaux livestock: entries + exits = combined: cells give 7706, printed 21625 (difference 13919)
  - sgt1939 E.tonnage: sum of lines = Totaux: cells give 4210375, printed 4210411 (difference 36)
  - sgt1939 S.tonnage: sum of lines = Totaux: cells give 4209786, printed 4209822 (difference 36)
  - sgt1939 R.tonnage: sum of lines = Totaux: cells give 8420156, printed 8420233 (difference 77)
  - sgt1939 Bizerte tonnage: entries + exits = combined: cells give 1286229, printed 1286224 (difference -5)
  - sgt1939 R.passengers: sum of lines = Totaux: cells give 136505, printed 134493 (difference -2012)
  - sgt1939 Bizerte passengers: entries + exits = combined: cells give 28071, printed 30071 (difference 2000)
  - sgt1939 El-Kantara passengers: entries + exits = combined: cells give 0, printed 12 (difference 12)
  - sgt1939 R.livestock: sum of lines = Totaux: cells give 11421, printed 11386 (difference -35)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: total_mismatch: 16.

  - sgt1922 p.405 1922 Tunis-Goulette / exits / tonnage / tons register = 1454848 (total_mismatch)
  - sgt1923 p.417 1923 Tabarka / exits / goods / tonnes = 9550 (total_mismatch)
  - sgt1924 p.433 1924 Sfax / exits / tonnage / tons register = 353802 (total_mismatch)
  - sgt1924 p.432 1924 Bizerte / entries / passengers / persons = 3303 (total_mismatch)
  - sgt1925 p.466 1925 Sousse / entries / ships / ships = 569 (total_mismatch)
  - sgt1927 p.435 1927 Bizerte / exits / ships / ships = 600 (total_mismatch)
  - sgt1927 p.435 1927 Mahdia / exits / passengers / persons = 167 (total_mismatch)
  - sgt1927 p.434 1927 Houmt-Souk / entries / tonnage / tons register = 89064 (total_mismatch)
  - sgt1927 p.435 1927 Houmt-Souk / exits / ships / ships = 667 (total_mismatch)
  - sgt1927 p.435 1927 Aghir / exits / passengers / persons = 509 (total_mismatch)
  - sgt1928 p.439 1928 Tabarka / exits / tonnage / tons register = 33852 (total_mismatch)
  - sgt1928 p.438 1928 La Chebba / entries / tonnage / tons register = 763 (total_mismatch)
  - sgt1935 p.264 1935 Adjim / entries / livestock / head = 968 (total_mismatch)
  - sgt1935 p.264 1935 Aghir / entries / tonnage / tons register = 1268 (total_mismatch)
  - sgt1937 p.139 1937 Nabeul / exits / goods / tonnes = 58 (total_mismatch)
  - sgt1938 p.141 1938 Sousse / exits / tonnage / tons register = 65507 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (52 printings): sgt1913 f141, sgt1914 f193, sgt1915 f169, sgt1915 f169, sgt1916 f174, sgt1916 f174, sgt1917 f179, sgt1917 f179, sgt1918 f171, sgt1918 f171, sgt1919 f192, sgt1919 f192, sgt1920 f207, sgt1920 f207, sgt1921 f213, sgt1921 f213, sgt1922 f428, sgt1922 f429, sgt1923 f918, sgt1923 f919, sgt1924 f1422, sgt1924 f1423, sgt1925 f490, sgt1925 f491, sgt1926 f1000, sgt1926 f1001, sgt1927 f462, sgt1927 f463, sgt1928 f990, sgt1928 f991, sgt1929 f468, sgt1929 f469, sgt1930 f1004, sgt1930 f1005, sgt1931 f356, sgt1931 f356, sgt1932 f235, sgt1932 f235, sgt1933 f147, sgt1933 f147, sgt1934 f145, sgt1934 f145, sgt1935 f284, sgt1935 f285, sgt1936 f165, sgt1936 f166, sgt1937 f72, sgt1937 f72, sgt1938 f73, sgt1938 f73, sgt1939 f144, sgt1939 f145.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
