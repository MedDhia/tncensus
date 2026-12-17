# Biens communaux : valeurs immobilières et mobilières appartenant aux communes au 31 décembre

*Communal property: real estate and movable assets owned by each commune at 31 December.*

Source: *Statistique générale de la Tunisie*, chapter II *Communes*, editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1935, sgt1936, sgt1937, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1914 (`bc6p06z32vj`): p. 33, f39; sgt1915 (`bc6p06xjjwk`): p. 25, f23; sgt1916 (`bc6p06xk9vb`): p. 25, f24; sgt1917 (`bc6p06xm9zn`): p. 27, f24; sgt1918 (`bc6p06xkhhr`): p. 27, f24; sgt1919 (`bc6p06x1hp2`): p. 27, f24; sgt1920 (`bc6p06xn9c2`): p. 27, f25; sgt1921 (`bc6p06x1hnq`): p. 27, f24; sgt1922 (`bpt6k9105649x`): p. 27, f51; sgt1923 (`bpt6k9105649x`): p. 27, f529; sgt1924 (`bpt6k9105649x`): p. 27, f1017; sgt1925 (`bpt6k9105650k`): p. 25, f49; sgt1926 (`bpt6k9105650k`): p. 33, f597; sgt1927 (`bpt6k91056510`): p. 33, f61; sgt1929 (`bpt6k9105652d`): p. 33, f61; sgt1930 (`bpt6k9105652d`): p. 33, f591; sgt1931 (`bc6p06z32h3`): p. 37, f54; sgt1932 (`bc6p06xpg03`): p. 37, f31; sgt1933 (`bc6p06xpt1j`): p. 23, f24; sgt1935 (`bpt6k9105653t`): p. 23, f43; sgt1936 (`bpt6k91056547`): p. 18, f29; sgt1937 (`bc6p06xjj40`): p. 18, f12; sgt1939 (`bpt6k9105739w`): p. 19, f25.

Transcriptions: `../transcribed/communes_<edition>.txt`, section `@property`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_communes.py build`. Per-check output: `communes_validation.json`.

Rows: 3612. Years: 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937.

Unit: francs (French/Tunisian franc), as printed, centimes kept.

Printed once per edition (rule 5), for 31 December of the year in the heading; the 1928 table printed twice is taken from the later edition.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section (`budget`, `property`, `gas`)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: budget year (exercice) / year of the 31 December valuation
- `commune`: commune name exactly as printed in the edition the value is taken from (footnote calls such as `Kram (Le) (1)` kept)
- `category`: `public_domain_real_estate`, `private_domain_real_estate`, `movable_assets`
- `category_fr`: column heading (French)
- `value`: francs, centimes kept (two decimals); printed » = 0.00. Gas: consumption in cubic metres (integer), receipts in francs with centimes
- `flag`: empty, `reprint_corrected`, `row_realigned`, `illegible` or `not_applicable` (see below)

"Biens communaux — Valeurs immobilières et mobilières appartenant aux Communes au 31 décembre …": per commune, real estate of the public domain (*Immeubles du domaine public*), real estate of the private domain (*Immeubles du domaine privé*), movable assets (*Valeurs mobilières*) and their sum (*Total général*, not stored; used for the row check). No column totals are printed.

Valuation dates: sgt1922 → 31.12.1922 … sgt1928 → 31.12.1928; **sgt1929 reprints the 1928 table** (heading "au 31 décembre 1928", every cell equal to sgt1928): 1928 is stored from sgt1929 and the sgt1928 printing compared (rule 4); sgt1930 → 1930; sgt1935 → 1934; sgt1936 → 1935; sgt1939 → 1937. The years 1929, 1931–1933 and 1936 are not printed.

The commune list follows the page (sgt1929, sgt1930 and sgt1935 have no Sbeïtla row; Kram and Pêcherie are listed until sgt1930). Values are often printed half a line below their label; rows were assigned by counting lines, and the row totals confirm the assignment. Printed » is stored as 0.00.

Row-check failures (below) were re-read on native-resolution crops and agree with the Gallica OCR; the print is inconsistent and no cell can be singled out, so none is flagged. Some repeat across editions (Medjez-el-Bab 38.000 + 22.000 = 60.000 printed 70.000, sgt1925–sgt1930; Maxula-Radès 99.743,97 + 10.810,40 printed 104.554,37 in sgt1924–sgt1926, corrected to 110.554,37 from sgt1927; Zarzis 142.043,59 + 9.243,65 printed 151.337,24, sgt1927–sgt1930). sgt1923: the 0,20 of Tunis's movable assets (188.475,20) is printed on Tozeur's total (102.650,20) instead of Tunis's (11.215.475 »).

## Validation

- Checks against printed totals: 1381; passed: 1326; failed: 55.

Failed checks (printed values kept):

  - sgt1914 p.33 Sfax: public + private + movable vs total: cells give 1003548.60, printed 1003549.60 (difference 1.00)
  - sgt1914 p.33 Sousse: public + private + movable vs total: cells give 988600, printed 988690 (difference 90)
  - sgt1915 p.25 Djerba: public + private + movable vs total: cells give 103850, printed 143850 (difference 40000)
  - sgt1915 p.25 Medjez-el-Bab: public + private + movable vs total: cells give 43271.15, printed 43471.15 (difference 200.00)
  - sgt1915 p.25 Zarzis: public + private + movable vs total: cells give 63820, printed 43820 (difference -20000)
  - sgt1915 p.25 Tunis: public + private + movable vs total: cells give 8492894.20, printed 8456894.20 (difference -36000.00)
  - sgt1916 p.25 Djerba: public + private + movable vs total: cells give 103850, printed 113850 (difference 10000)
  - sgt1916 p.25 Medjez-el-Bab: public + private + movable vs total: cells give 43271.15, printed 43471.15 (difference 200.00)
  - sgt1916 p.25 Zarzis: public + private + movable vs total: cells give 63820, printed 43820 (difference -20000)
  - sgt1916 p.25 Tunis: public + private + movable vs total: cells give 8492894.20, printed 8156894.20 (difference -336000.00)
  - sgt1918 p.27 Mahdia: public + private + movable vs total: cells give 339525.00, printed 939525.00 (difference 600000.00)
  - sgt1919 p.27 Mahdia: public + private + movable vs total: cells give 339525.00, printed 939525.00 (difference 600000.00)
  - sgt1922 p.27 Monastir: public + private + movable vs total: cells give 88500.00, printed 78500.00 (difference -10000.00)
  - sgt1923 p.27 Tozeur: public + private + movable vs total: cells give 102650.00, printed 102650.20 (difference 0.20)
  - sgt1923 p.27 Tunis: public + private + movable vs total: cells give 11215475.20, printed 11215475.00 (difference -0.20)
  - sgt1924 p.27 Gabès: public + private + movable vs total: cells give 105009.00, printed 104009.00 (difference -1000.00)
  - sgt1924 p.27 Maxula-Radès: public + private + movable vs total: cells give 110554.37, printed 104554.37 (difference -6000.00)
  - sgt1924 p.27 Sfax: public + private + movable vs total: cells give 1111767.00, printed 1111767.10 (difference 0.10)
  - sgt1924 p.27 Tozeur: public + private + movable vs total: cells give 12650.00, printed 12050.00 (difference -600.00)
  - sgt1925 p.25 Maxula-Radès: public + private + movable vs total: cells give 110554.37, printed 104554.37 (difference -6000.00)
  - sgt1925 p.25 Medjez-el-Bab: public + private + movable vs total: cells give 60000.00, printed 70000.00 (difference 10000.00)
  - sgt1925 p.25 Monastir: public + private + movable vs total: cells give 42000.00, printed 92000.00 (difference 50000.00)
  - sgt1925 p.25 Nabeul: public + private + movable vs total: cells give 706000.00, printed 106000.00 (difference -600000.00)
  - sgt1925 p.25 Tebourba: public + private + movable vs total: cells give 32483.16, printed 32483.15 (difference -0.01)
  - sgt1925 p.25 Zaghouan: public + private + movable vs total: cells give 6625.00, printed 9625.00 (difference 3000.00)
  - sgt1926 p.33 Maxula-Radès: public + private + movable vs total: cells give 110554.37, printed 104554.37 (difference -6000.00)
  - sgt1926 p.33 Medjez-el-Bab: public + private + movable vs total: cells give 60000.00, printed 70000.00 (difference 10000.00)
  - sgt1927 p.33 Medjez-el-Bab: public + private + movable vs total: cells give 60000.00, printed 70000.00 (difference 10000.00)
  - sgt1927 p.33 Zarzis: public + private + movable vs total: cells give 151287.24, printed 151337.24 (difference 50.00)
  - sgt1928 p.33 Bardo (Le): public + private + movable vs total: cells give 36000.00, printed 35000.00 (difference -1000.00)
  - sgt1928 p.33 Medjez-el-Bab: public + private + movable vs total: cells give 60000.00, printed 70000.00 (difference 10000.00)
  - sgt1928 p.33 Zarzis: public + private + movable vs total: cells give 151287.24, printed 151337.24 (difference 50.00)
  - sgt1929 p.33 Bardo (Le): public + private + movable vs total: cells give 36000.00, printed 35000.00 (difference -1000.00)
  - sgt1929 p.33 Medjez-el-Bab: public + private + movable vs total: cells give 60000.00, printed 70000.00 (difference 10000.00)
  - sgt1929 p.33 Zarzis: public + private + movable vs total: cells give 151287.24, printed 151337.24 (difference 50.00)
  - sgt1930 p.33 Medjez-el-Bab: public + private + movable vs total: cells give 60000.00, printed 70000.00 (difference 10000.00)
  - sgt1930 p.33 M'saken: public + private + movable vs total: cells give 59248.40, printed 58048.40 (difference -1200.00)
  - sgt1930 p.33 Sfax: public + private + movable vs total: cells give 1101629.95, printed 1116781.95 (difference 15152.00)
  - sgt1930 p.33 Zarzis: public + private + movable vs total: cells give 151287.24, printed 151337.24 (difference 50.00)
  - sgt1931 p.37 Medjez-el-Bab: public + private + movable vs total: cells give 60000.00, printed 70000.00 (difference 10000.00)
  - sgt1931 p.37 M'saken: public + private + movable vs total: cells give 59248.40, printed 58048.40 (difference -1200.00)
  - sgt1931 p.37 Sfax: public + private + movable vs total: cells give 1101629.95, printed 1116781.95 (difference 15152.00)
  - sgt1932 p.37 M'saken: public + private + movable vs total: cells give 59248.40, printed 58048.40 (difference -1200.00)
  - sgt1932 p.37 Sfax: public + private + movable vs total: cells give 4576281.95, printed 4576581.95 (difference 300.00)
  - sgt1932 p.37 Zarzis: public + private + movable vs total: cells give 151283.24, printed 151337.24 (difference 54.00)
  - sgt1933 p.23 Gabès: public + private + movable vs total: cells give 222012.95, printed 222000 (difference -12.95)
  - sgt1933 p.23 M'saken: public + private + movable vs total: cells give 59248.40, printed 58048.40 (difference -1200.00)
  - sgt1934 p.23 Souk-el-Arba: public + private + movable vs total: cells give 1594000, printed 1594811 (difference 811)
  - sgt1934 p.23 Tozeur: public + private + movable vs total: cells give 86000, printed 80000 (difference -6000)
  - sgt1934 p.23 Zarzis: public + private + movable vs total: cells give 92803.14, printed 93006.14 (difference 203.00)
  - sgt1935 p.23 Souk-el-Arba: public + private + movable vs total: cells give 1594000.00, printed 1594811.00 (difference 811.00)
  - sgt1935 p.23 Tozeur: public + private + movable vs total: cells give 86000.00, printed 80000.00 (difference -6000.00)
  - sgt1935 p.23 Zarzis: public + private + movable vs total: cells give 92803.14, printed 93006.14 (difference 203.00)
  - sgt1937 p.18 Mahdia: public + private + movable vs total: cells give 2581365.50, printed 2581295.50 (difference -70.00)
  - sgt1938 p.18 Zarzis: public + private + movable vs total: cells give 117084.84, printed 117084.85 (difference 0.01)

- Overlapping printings: 708 cell comparisons between editions; 43 differences.

| year | commune | column | edition | printed | latest edition | printed |
|---|---|---|---|---|---|---|
| 1937 | Ariana | public | sgt1938 | 73276.53 | sgt1939 | 498400.83 |
| 1937 | Ariana | private | sgt1938 | 376369.30 | sgt1939 | 0 |
| 1937 | Ariana | total | sgt1938 | 449645.83 | sgt1939 | 498400.83 |
| 1937 | Bizerte | public | sgt1938 | 3306800 | sgt1939 | 3391434.00 |
| 1937 | Bizerte | total | sgt1938 | 3306800 | sgt1939 | 3391434.00 |
| 1937 | Ebba-Ksour | public | sgt1938 | 253020 | sgt1939 | 278920.00 |
| 1937 | Ebba-Ksour | total | sgt1938 | 253020 | sgt1939 | 278920.00 |
| 1937 | Ferryville | public | sgt1938 | 1403537 | sgt1939 | 1403437.00 |
| 1937 | Ferryville | total | sgt1938 | 1403537 | sgt1939 | 1403437.00 |
| 1937 | Gabès | public | sgt1938 | 273156 | sgt1939 | 0 |
| 1937 | Gabès | movable | sgt1938 | 12.95 | sgt1939 | 0 |
| 1937 | Gabès | total | sgt1938 | 273168.95 | sgt1939 | 0 |
| 1937 | Gafsa | public | sgt1938 | 634745 | sgt1939 | 689745.00 |
| 1937 | Gafsa | total | sgt1938 | 634745 | sgt1939 | 689745.00 |
| 1937 | Hadjeb-el-Aioun | public | sgt1938 | 154400.49 | sgt1939 | 194400.49 |
| 1937 | Hadjeb-el-Aioun | total | sgt1938 | 154400.49 | sgt1939 | 194400.49 |
| 1937 | Mahdia | public | sgt1938 | 738000 | sgt1939 | 633000.00 |
| 1937 | Mahdia | private | sgt1938 | 526000 | sgt1939 | 577000.00 |
| 1937 | Mahdia | movable | sgt1938 | 1317295.50 | sgt1939 | 1211041.22 |
| 1937 | Mahdia | total | sgt1938 | 2581295.50 | sgt1939 | 2421041.22 |
| 1937 | Marsa (La) | public | sgt1938 | 937389.41 | sgt1939 | 1094848.41 |
| 1937 | Marsa (La) | total | sgt1938 | 937389.41 | sgt1939 | 1094848.41 |
| 1937 | Maxula-Radès | public | sgt1938 | 175137.97 | sgt1939 | 244947.97 |
| 1937 | Maxula-Radès | private | sgt1938 | 104810 | sgt1939 | 65000.00 |
| 1937 | Maxula-Radès | total | sgt1938 | 279947.97 | sgt1939 | 309947.97 |
| 1937 | Médenine | private | sgt1938 | 59150 | sgt1939 | 63650.00 |
| 1937 | Médenine | total | sgt1938 | 282850 | sgt1939 | 287350.00 |
| 1937 | Menzel-Temime | public | sgt1938 | 108451.05 | sgt1939 | 169239.43 |
| 1937 | Menzel-Temime | total | sgt1938 | 108451.05 | sgt1939 | 169239.43 |
| 1937 | Nefta | public | sgt1938 | 0 | sgt1939 | 207800.00 |
| 1937 | Nefta | total | sgt1938 | 0 | sgt1939 | 207800.00 |
| 1937 | Sidi-bou-Saïd | public | sgt1938 | 90740 | sgt1939 | 99240.00 |
| 1937 | Sidi-bou-Saïd | total | sgt1938 | 90740 | sgt1939 | 99240.00 |
| 1937 | Soliman | public | sgt1938 | 25000 | sgt1939 | 70000.00 |
| 1937 | Soliman | total | sgt1938 | 25000 | sgt1939 | 70000.00 |
| 1937 | Tebourba | private | sgt1938 | 32800 | sgt1939 | 32799.50 |
| 1937 | Tebourba | total | sgt1938 | 51711.15 | sgt1939 | 51710.65 |
| 1937 | Tunis | public | sgt1938 | 228315000 | sgt1939 | 228388000.00 |
| 1937 | Tunis | private | sgt1938 | 36207700 | sgt1939 | 40987700.00 |
| 1937 | Tunis | movable | sgt1938 | 258791 | sgt1939 | 178791.00 |
| 1937 | Tunis | total | sgt1938 | 264781491 | sgt1939 | 269554491.00 |
| 1937 | Zarzis | public | sgt1938 | 110771.19 | sgt1939 | 92770.99 |
| 1937 | Zarzis | total | sgt1938 | 117084.85 | sgt1939 | 99084.64 |

- Flagged cells: none.
