# Navigation : mouvement des navires, b) par pavillons

*Navigation: movement of ships, by flag.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 152, f142; sgt1914 (`bc6p06z32vj`): p. 239, f194; sgt1915 (`bc6p06xjjwk`): p. 318, f170, p. 319, f170; sgt1916 (`bc6p06xk9vb`): p. 326, f175, p. 327, f175; sgt1917 (`bc6p06xm9zn`): p. 338, f180, p. 339, f180; sgt1918 (`bc6p06xkhhr`): p. 322, f172, p. 323, f172; sgt1919 (`bc6p06x1hp2`): p. 364, f193, p. 365, f193; sgt1920 (`bc6p06xn9c2`): p. 392, f208, p. 393, f208; sgt1921 (`bc6p06x1hnq`): p. 406, f214, p. 407, f214; sgt1922 (`bpt6k9105649x`): p. 406, f430, p. 407, f431; sgt1923 (`bpt6k9105649x`): p. 418, f920, p. 419, f921; sgt1924 (`bpt6k9105649x`): p. 434, f1424, p. 435, f1425; sgt1925 (`bpt6k9105650k`): p. 468, f492, p. 469, f493; sgt1926 (`bpt6k9105650k`): p. 438, f1002, p. 439, f1003; sgt1927 (`bpt6k91056510`): p. 436, f464, p. 437, f465; sgt1928 (`bpt6k91056510`): p. 440, f992, p. 441, f993; sgt1929 (`bpt6k9105652d`): p. 442, f470, p. 443, f471; sgt1930 (`bpt6k9105652d`): p. 448, f1006, p. 449, f1007.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 4950. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930.

Units: as printed (ships, tonneaux de jauge, tonnes, passengers, head). value_type: count.

Selection: each edition prints a single year; no overlap.

## Columns

- `census`: edition (each edition prints one year, its reference year)
- `table_id`: `navigation_b` (Mouvement des navires, b) Par pavillons)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the movement (not printed in the heading; the reference year of the edition, confirmed by c) sur le littoral)
- `ship_flag`: flag (nationality) of the ships, English code
- `ship_flag_fr`: pavillon as printed
- `propulsion`: `steam`, `sail`, `mixed`; `all` for a flag printed on one line (sgt1927)
- `propulsion_fr`: vapeurs, voiliers, mixtes (as printed); ensemble (no split printed)
- `movement`: `entries` or `exits`
- `movement_fr`: as printed
- `measure`: `ships`, `tonnage`, `goods`, `passengers`, `livestock`
- `measure_fr`: column as printed
- `unit`: `ships`, `tons register` (tonneaux de jauge), `tonnes`, `persons`, `head`
- `value`: as printed (» stored as 0)
- `flag`: empty or `total_mismatch` (see notes)

Movement of ships by flag (pavillon, in order of importance) and propulsion (vapeurs = steam, voiliers = sail, mixtes = mixed): ships, register tonnage, tonnes of goods, passengers, head of livestock, entries and exits. Only the flag / propulsion lines printed are stored (27 lines in sgt1922, 35 in sgt1923, 36 in sgt1924, 26 in sgt1925, 25 in sgt1926, 28 in sgt1927; a line printed with » throughout, e.g. Canadien entries 1924, is stored as 0). The *Entrées et sorties réunies* block and the TOTAUX are checks only; the TOTAUX are also compared with those of a) par port.

Labels: sgt1922-1924 print the flags as adjectives (Français, Italien, Anglais ...), sgt1925-1927 as country names (France, Italie, Grande-Bretagne ...; sgt1927 heads the table *Par puissances*); `ship_flag_fr` keeps the printed form and `ship_flag` one code for both. sgt1927 splits only Italie, France, Espagne and Tunisie by propulsion and prints every other flag on one line, stored with propulsion `all` (`propulsion_fr` *ensemble*).

Year: not printed; the reference year of each edition (1922 to 1927), as for a) par port. No overlap between editions.

Gutter: the entries livestock column lies against the binding; every cell read on the crop and equal to combined minus exits. sgt1925: the combined livestock 11 of France voiliers is printed half a line low (between France voiliers and Italie vapeurs) and belongs to France voiliers.

Explanation of the failed checks (every cell re-read on a zoomed native-resolution crop): (i) sgt1922 prints 9.092 as the entries ships TOTAUX, against 9.062 for the sum of the lines, the TOTAUX of a) par port and combined (18.038) - exits (8.976): a misprinted total (not stored). (ii) sgt1924 prints 3.818.475 as the combined tonnage of French steamers, for 2.818.475 = entries + exits, and the combined TOTAUX agrees with 2.818.475: a misprint in the combined block (not stored). (iii) the remaining failures of sgt1922-1924 locate six misprinted sgt1922 cells, flagged `total_mismatch`, and those of sgt1925-1927 three more (line check and column check failing by the same amount): sgt1922 Italien.mixtes E.tonnage: printed 8.534; combined - exits and the column TOTAUX give 6.534; sgt1922 Italien.voiliers S.passengers: printed 667; combined - entries gives 657 (column TOTAUX agrees with the next two corrections); sgt1922 Tunisien.voiliers S.passengers: printed 3.452; combined - entries gives 8.452 (with the previous cell the column TOTAUX 68.349 is reached); sgt1922 Yougo-Slave.vapeurs S.tonnage: printed 58.216; combined - entries and the column TOTAUX give 68.216; sgt1922 Suédois.vapeurs S.goods: printed 14.184; combined - entries gives 14.180; sgt1922 Japonais.vapeurs S.goods: printed 14.726; combined - entries gives 14.720 (with the previous cell the column TOTAUX 3.015.888 is reached); sgt1925 Italie.mixtes E.ships: printed 2; combined - exits (17 - 8) and the column TOTAUX (9.782) give 9; sgt1927 Tunisie.vapeurs S.ships: printed 250; combined - entries (508 - 257) and the column TOTAUX (9.325) give 251; sgt1927 Japon.ensemble S.tonnage: printed 78.382; combined - entries (36.764 - 18.382) and the column TOTAUX (4.377.597) give 18.382. (iv) misprints in the combined block (not stored): sgt1926 Finlande vapeurs combined goods 5.869 (clear on a zoomed crop) for entries » + exits 5.860, hence the combined TOTAUX (4.583.889) 9 below the lines; sgt1927 France vapeurs combined passengers 892 and livestock 764, evidently truncated (entries + exits = 89.280 and 3.764, and the combined TOTAUX 145.439 and 22.953 agree with the full figures). (v) sgt1927 Italie voiliers combined goods 75.743 against entries + exits 75.745 and Japon combined goods 21.355 against 21.353: the two offset in the combined TOTAUX; not located, nothing flagged.

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 3104; passed: 3004; failed: 100.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1915 S.goods: sum of lines = Totaux: cells give 1775320, printed 1780274 (difference 4954)
  - sgt1915 R.goods: sum of lines = Totaux: cells give 2188692, printed 2188682 (difference -10)
  - sgt1915 Norvégien.vapeurs goods: entries + exits = combined: cells give 44576, printed 49576 (difference 5000)
  - sgt1915 Espagnol.vapeurs goods: entries + exits = combined: cells give 99044, printed 99008 (difference -36)
  - sgt1915 E.passengers: sum of lines = Totaux: cells give 56725, printed 56727 (difference 2)
  - sgt1915 S.passengers: sum of lines = Totaux: cells give 68718, printed 68713 (difference -5)
  - sgt1915 R.passengers: sum of lines = Totaux: cells give 125445, printed 125440 (difference -5)
  - sgt1915 Italien.voiliers passengers: entries + exits = combined: cells give 906, printed 908 (difference 2)
  - sgt1915 R.livestock: sum of lines = Totaux: cells give 169078, printed 169105 (difference 27)
  - sgt1915 Italien.vapeurs livestock: entries + exits = combined: cells give 12023, printed 12032 (difference 9)
  - sgt1915 Italien.voiliers livestock: entries + exits = combined: cells give 552, printed 526 (difference -26)
  - sgt1915 Anglais.vapeurs livestock: entries + exits = combined: cells give 3412, printed 3453 (difference 41)
  - sgt1915 Grec.vapeurs livestock: entries + exits = combined: cells give 963, printed 912 (difference -51)
  - sgt1916 S.goods: sum of lines = Totaux: cells give 1821392, printed 1821592 (difference 200)
  - sgt1916 Japonais.vapeurs goods: entries + exits = combined: cells give 5877, printed 6077 (difference 200)
  - sgt1916 S.livestock: sum of lines = Totaux: cells give 86309, printed 86509 (difference 200)
  - sgt1916 Français.vapeurs livestock: entries + exits = combined: cells give 82372, printed 82572 (difference 200)
  - sgt1917 E.tonnage: sum of lines = Totaux: cells give 1147709, printed 1145709 (difference -2000)
  - sgt1917 S.tonnage: sum of lines = Totaux: cells give 1150732, printed 1150727 (difference -5)
  - sgt1917 R.tonnage: sum of lines = Totaux: cells give 2301435, printed 2296436 (difference -4999)
  - sgt1917 Grec.vapeurs tonnage: entries + exits = combined: cells give 95961, printed 98961 (difference 3000)
  - sgt1917 Japonais.vapeurs tonnage: entries + exits = combined: cells give 38571, printed 38565 (difference -6)
  - sgt1918 E.tonnage: sum of lines = Totaux: cells give 1087977, printed 1087976 (difference -1)
  - sgt1918 R.tonnage: sum of lines = Totaux: cells give 2172356, printed 2172346 (difference -10)
  - sgt1918 Danois.voiliers tonnage: entries + exits = combined: cells give 965, printed 974 (difference 9)
  - sgt1918 S.goods: sum of lines = Totaux: cells give 1673224, printed 1673724 (difference 500)
  - sgt1918 Français.vapeurs goods: entries + exits = combined: cells give 306112, printed 306612 (difference 500)
  - sgt1919 E.ships: sum of lines = Totaux: cells give 8664, printed 8615 (difference -49)
  - sgt1919 R.ships: sum of lines = Totaux: cells give 17056, printed 17086 (difference 30)
  - sgt1919 Français.mixtes ships: entries + exits = combined: cells give 52, printed 2 (difference -50)
  - sgt1919 Français.voiliers ships: entries + exits = combined: cells give 96, printed 97 (difference 1)
  - sgt1919 Grec.voiliers ships: entries + exits = combined: cells give 47, printed 17 (difference -30)
  - sgt1919 E.tonnage: sum of lines = Totaux: cells give 1614196, printed 1614355 (difference 159)
  - sgt1919 R.tonnage: sum of lines = Totaux: cells give 3202291, printed 3202332 (difference 41)
  - sgt1919 Français.mixtes tonnage: entries + exits = combined: cells give 3256, printed 3226 (difference -30)
  - sgt1919 Français.voiliers tonnage: entries + exits = combined: cells give 7879, printed 7877 (difference -2)
  - sgt1919 Portugais.vapeurs tonnage: entries + exits = combined: cells give 35210, printed 35410 (difference 200)
  - sgt1919 Grec.voiliers tonnage: entries + exits = combined: cells give 2981, printed 2931 (difference -50)
  - sgt1919 S.goods: sum of lines = Totaux: cells give 1841314, printed 1841414 (difference 100)
  - sgt1919 R.goods: sum of lines = Totaux: cells give 1682038, printed 2182038 (difference 500000)
  - sgt1919 Anglais.vapeurs goods: entries + exits = combined: cells give 841682, printed 341682 (difference -500000)
  - sgt1919 Italien.vapeurs goods: entries + exits = combined: cells give 174021, printed 174121 (difference 100)
  - sgt1919 S.passengers: sum of lines = Totaux: cells give 67088, printed 67083 (difference -5)
  - sgt1919 Italien.voiliers passengers: entries + exits = combined: cells give 1628, printed 1623 (difference -5)
  - sgt1921 R.ships: sum of lines = Totaux: cells give 19539, printed 19542 (difference 3)
  - sgt1921 Anglais.vapeurs ships: entries + exits = combined: cells give 284, printed 281 (difference -3)
  - sgt1922 E.ships: sum of lines = Totaux: cells give 9062, printed 9092 (difference 30)
  - sgt1922 Totaux ships: entries + exits = combined: cells give 18068, printed 18038 (difference -30)
  - sgt1922 E.tonnage: sum of lines = Totaux: cells give 3225861, printed 3223861 (difference -2000)
  - sgt1922 S.tonnage: sum of lines = Totaux: cells give 3197897, printed 3207897 (difference 10000)
  - sgt1922 Italien.mixtes tonnage: entries + exits = combined: cells give 15068, printed 13068 (difference -2000)
  - sgt1922 Yougo-Slave.vapeurs tonnage: entries + exits = combined: cells give 124987, printed 134987 (difference 10000)
  - sgt1922 S.goods: sum of lines = Totaux: cells give 3015898, printed 3015888 (difference -10)
  - sgt1922 Suédois.vapeurs goods: entries + exits = combined: cells give 26927, printed 26923 (difference -4)
  - sgt1922 Japonais.vapeurs goods: entries + exits = combined: cells give 14726, printed 14720 (difference -6)
  - sgt1922 S.passengers: sum of lines = Totaux: cells give 63359, printed 68349 (difference 4990)
  - sgt1922 Italien.voiliers passengers: entries + exits = combined: cells give 1179, printed 1169 (difference -10)
  - sgt1922 Tunisien.voiliers passengers: entries + exits = combined: cells give 12036, printed 17036 (difference 5000)
  - sgt1922 E.ships: TOTAUX by flag = TOTAUX by port: cells give 9062, printed 9092 (difference 30)
  - sgt1924 R.tonnage: sum of lines = Totaux: cells give 7973863, printed 6973863 (difference -1000000)
  - sgt1924 Français.vapeurs tonnage: entries + exits = combined: cells give 2818475, printed 3818475 (difference 1000000)
  - sgt1925 E.ships: sum of lines = Totaux: cells give 9775, printed 9782 (difference 7)
  - sgt1925 Italie.mixtes ships: entries + exits = combined: cells give 10, printed 17 (difference 7)
  - sgt1926 R.goods: sum of lines = Totaux: cells give 4583898, printed 4583889 (difference -9)
  - sgt1926 Finlande.vapeurs goods: entries + exits = combined: cells give 5860, printed 5869 (difference 9)
  - sgt1927 S.ships: sum of lines = Totaux: cells give 9324, printed 9325 (difference 1)
  - sgt1927 Tunisie.vapeurs ships: entries + exits = combined: cells give 507, printed 508 (difference 1)
  - sgt1927 S.tonnage: sum of lines = Totaux: cells give 4437597, printed 4377597 (difference -60000)
  - sgt1927 Japon.ensemble tonnage: entries + exits = combined: cells give 96764, printed 36764 (difference -60000)
  - sgt1927 Italie.voiliers goods: entries + exits = combined: cells give 75745, printed 75743 (difference -2)
  - sgt1927 Japon.ensemble goods: entries + exits = combined: cells give 21353, printed 21355 (difference 2)
  - sgt1927 R.passengers: sum of lines = Totaux: cells give 57051, printed 145439 (difference 88388)
  - sgt1927 France.vapeurs passengers: entries + exits = combined: cells give 89280, printed 892 (difference -88388)
  - sgt1927 R.livestock: sum of lines = Totaux: cells give 19953, printed 22953 (difference 3000)
  - sgt1927 France.vapeurs livestock: entries + exits = combined: cells give 3764, printed 764 (difference -3000)
  - sgt1928 R.ships: sum of lines = Totaux: cells give 17758, printed 17760 (difference 2)
  - sgt1928 Esthonie.vapeurs ships: entries + exits = combined: cells give 4, printed 2 (difference -2)
  - sgt1928 R.goods: sum of lines = Totaux: cells give 5198792, printed 5199392 (difference 600)
  - sgt1928 Hollande.vapeurs goods: entries + exits = combined: cells give 71723, printed 71123 (difference -600)
  - sgt1928 R.livestock: sum of lines = Totaux: cells give 42939, printed 44551 (difference 1612)
  - sgt1928 Belgique.vapeurs livestock: entries + exits = combined: cells give 1679, printed 67 (difference -1612)
  - sgt1929 Italie.voiliers tonnage: entries + exits = combined: cells give 68459, printed 68469 (difference 10)
  - sgt1929 Turquie.vapeurs tonnage: entries + exits = combined: cells give 756, printed 746 (difference -10)
  - sgt1930 R.ships: sum of lines = Totaux: cells give 17106, printed 17070 (difference -36)
  - sgt1930 Yougo-Slavie.vapeurs ships: entries + exits = combined: cells give 212, printed 242 (difference 30)
  - sgt1930 Roumanie.vapeurs ships: entries + exits = combined: cells give 10, printed 16 (difference 6)
  - sgt1930 E.tonnage: sum of lines = Totaux: cells give 4861853, printed 4861829 (difference -24)
  - sgt1930 R.tonnage: sum of lines = Totaux: cells give 9717054, printed 717054 (difference -9000000)
  - sgt1930 France.voiliers tonnage: entries + exits = combined: cells give 3630, printed 3636 (difference 6)
  - sgt1930 Danemark.vapeurs tonnage: entries + exits = combined: cells give 102268, printed 102238 (difference -30)
  - sgt1930 Totaux tonnage: entries + exits = combined: cells give 9717054, printed 717054 (difference -9000000)
  - sgt1930 R.goods: sum of lines = Totaux: cells give 5030823, printed 5088823 (difference 58000)
  - sgt1930 Italie.mixtes goods: entries + exits = combined: cells give 19390, printed 11390 (difference -8000)
  - sgt1930 Grèce.vapeurs goods: entries + exits = combined: cells give 290480, printed 240480 (difference -50000)
  - sgt1930 S.passengers: sum of lines = Totaux: cells give 84300, printed 84310 (difference 10)
  - sgt1930 France.vapeurs passengers: entries + exits = combined: cells give 113594, printed 113604 (difference 10)
  - sgt1930 R.livestock: sum of lines = Totaux: cells give 16979, printed 16985 (difference 6)
  - sgt1930 Tunisie.vapeurs livestock: entries + exits = combined: cells give 2017, printed 2011 (difference -6)
  - sgt1930 R.tonnage: TOTAUX by flag = TOTAUX by port: cells give 9717054, printed 717054 (difference -9000000)
  - sgt1930 R.goods: TOTAUX by flag = TOTAUX by port: cells give 51088823, printed 5088823 (difference -46000000)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: total_mismatch: 9.

  - sgt1922 p.407 1922 italy / sail / exits / passengers / persons = 667 (total_mismatch)
  - sgt1922 p.406 1922 italy / mixed / entries / tonnage / tons register = 8534 (total_mismatch)
  - sgt1922 p.407 1922 yugoslavia / steam / exits / tonnage / tons register = 58216 (total_mismatch)
  - sgt1922 p.407 1922 tunisia / sail / exits / passengers / persons = 3452 (total_mismatch)
  - sgt1922 p.407 1922 sweden / steam / exits / goods / tonnes = 14184 (total_mismatch)
  - sgt1922 p.407 1922 japan / steam / exits / goods / tonnes = 14726 (total_mismatch)
  - sgt1925 p.468 1925 italy / mixed / entries / ships / ships = 2 (total_mismatch)
  - sgt1927 p.437 1927 tunisia / steam / exits / ships / ships = 250 (total_mismatch)
  - sgt1927 p.437 1927 japan / all / exits / tonnage / tons register = 78382 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (34 printings): sgt1913 f142, sgt1914 f194, sgt1915 f170, sgt1915 f170, sgt1916 f175, sgt1916 f175, sgt1917 f180, sgt1917 f180, sgt1918 f172, sgt1918 f172, sgt1919 f193, sgt1919 f193, sgt1920 f208, sgt1920 f208, sgt1921 f214, sgt1921 f214, sgt1922 f430, sgt1922 f431, sgt1923 f920, sgt1923 f921, sgt1924 f1424, sgt1924 f1425, sgt1925 f492, sgt1925 f493, sgt1926 f1002, sgt1926 f1003, sgt1927 f464, sgt1927 f465, sgt1928 f992, sgt1928 f993, sgt1929 f470, sgt1929 f471, sgt1930 f1006, sgt1930 f1007.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
