# Céréales : a) Importation et exportation par campagne commerciale

*Cereals: imports and exports by commercial campaign.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1914 (`bc6p06z32vj`): p. 230, f187; sgt1915 (`bc6p06xjjwk`): p. 290, f156, p. 291, f156; sgt1916 (`bc6p06xk9vb`): p. 302, f163; sgt1917 (`bc6p06xm9zn`): p. 314, f168; sgt1918 (`bc6p06xkhhr`): p. 298, f160; sgt1919 (`bc6p06x1hp2`): p. 342, f182; sgt1920 (`bc6p06xn9c2`): p. 370, f197; sgt1921 (`bc6p06x1hnq`): p. 384, f203; sgt1922 (`bpt6k9105649x`): p. 384, f408; sgt1923 (`bpt6k9105649x`): p. 396, f898; sgt1924 (`bpt6k9105649x`): p. 412, f1402; sgt1925 (`bpt6k9105650k`): p. 446, f470; sgt1926 (`bpt6k9105650k`): p. 416, f980; sgt1927 (`bpt6k91056510`): p. 414, f442; sgt1928 (`bpt6k91056510`): p. 418, f970; sgt1929 (`bpt6k9105652d`): p. 420, f448; sgt1930 (`bpt6k9105652d`): p. 426, f984; sgt1931 (`bc6p06z32h3`): p. 430, f341; sgt1932 (`bc6p06xpg03`): p. 420, f224, p. 421, f224.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 684. Years: 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932.

Unit: metric quintals, as printed. value_type: count (quantity).

Selection (SPEC_ADDENDUM rule 4): each edition prints the last ten campaigns (sgt1922 1912-1913 to 1921-1922, sgt1923 to 1922-1923, ..., sgt1927 to 1926-1927); each campaign is stored once, from the latest edition printing it legibly; every other printing is compared and the differences listed below.

## Columns

- `census`: edition (each prints the last ten campaigns)
- `table_id`: `cereals` (Céréales : a) Importation et exportation par campagne commerciale)
- `gallica_ark`: Gallica volume ark
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year in which the commercial campaign ends (campaign 1912-1913 -> 1913)
- `campaign`: commercial campaign as printed (e.g. `1912-1913`)
- `product`: `wheat`, `flour`, `semolina_groats`, `semolina_pasta`, `barley`, `oats`, `maize`
- `product_fr`: line heading as printed
- `flow`: `import`, `export`, `balance` (balance = import - export, printed with its sign: + = excess of imports, - = excess of exports)
- `flow_fr`: Importation, Exportation, Balance
- `measure`: `quantity`
- `measure_fr`: quantité
- `unit`: `quintals` (printed *quint*, metric quintals)
- `value`: quantity as printed (» stored as 0); balances signed as printed
- `flag`: empty, `total_mismatch` or `row_realigned` (see notes)

Imports, exports and balance of cereals and cereal products by commercial campaign (quintals). Full printed title: *Céréales (blé dur et dérivés, blé tendre et dérivés, orge, avoine, maïs) : a) Importation et exportation par campagne commerciale*. Footnote (1) (translated): the sign + indicates the excess of imports over exports; the sign -, the excess of exports over imports. The balance line is printed and is stored as printed (signed), and also used as a check (balance = import - export). The three printed averages (*Moyenne des années*, two five-campaign and one ten-campaign average) were transcribed as checks and are not stored.

Gutter: the fourth campaign of each spread lies against the binding. sgt1922 1915-1916 maize (three cells) and sgt1923 1916-1917 (whole column) have digits hidden in the fold and were typed `?`; sgt1923 flour export 1914-1915 has its first digit under an ink blot (`?`). Each of these campaigns is legible in another printing, from which it is stored (latest legible printing). sgt1922 prints the flour import of 1912-1913 (596.204) one line too high, above *Importation*; stored on the import line (the balance 596.204 - 33.024 = 563.180 agrees), flagged `row_realigned`. sgt1925 (1918-1919), sgt1926 (1919-1920) and sgt1927 (1920-1921) print their binding column legibly.

Explanation of the failed balance checks (each cell re-read on native-resolution crops of every printing; every one recurs identically in every printing of the campaign, up to six, each typed from its own image): maize 1916-1917 is printed *+ 16.720* in sgt1922-1926 while exports (18.663) exceed imports (1.943); the printed five-campaign averages of sgt1924 (+57.407, i.e. the mean with - 16.720) confirm the negative value, so the cell is flagged `total_mismatch` (printed sign kept). Wheat 1919-1920 (703 - 311.077, printed - 311.374), wheat 1920-1921 (printed 497.996 for 498.096) and maize 1920-1921 (463.985 for 472.985): the printed averages of the balance that include these campaigns are higher by exactly (1.000 + 100) / 5 = 220 (wheat, sgt1922-1924 and again sgt1926 1916-17/1920-21 and sgt1927 1917-18/1921-22; the ten-campaign averages by 110) and 9.000 / 5 = 1.800 (maize, sgt1923, sgt1924 and sgt1927; sgt1922 2.400; the sgt1927 ten-campaign average by 900), i.e. they were computed from the correct balances; the three cells are flagged `total_mismatch` (printed value kept) in every printing. Flour 1920-1921 (850 for 855), semolina in pasta 1913-1914 (2.843 for 2.793) and 1915-1916 (2.099 for 2.100): the import and export lines and the balance are each clearly printed and the averages do not decide; so nothing is flagged. The maize balance 1921-1922 is printed 8.673 by sgt1923 and sgt1925 (sgt1925 re-read at 3x zoom) and 8.678 by sgt1922, sgt1924, sgt1926 and sgt1927, which agrees with 9.113 - 435; the value stored (sgt1927, rule 4) is the correct one. New in sgt1925-1927: semolina in pasta 1926-1927 (sgt1927) printed *+ 878* while 1.061 - 1.183 = -122, and the printed 1922-23/1926-27 and 1917-18/1926-27 balance averages (+515, -2.194) are lower by exactly 1.000 / 5 and 1.000 / 10, i.e. computed with -122: flagged `total_mismatch` (printed value kept). Semolina in groats 1925-1926 (sgt1926 and sgt1927): export 19.645 (clear in both printings) and balance -18.722, while 743 - 19.645 = -18.902; the sgt1926 export averages imply 19.465 (transposed digits, balance right), but the sgt1927 balance averages imply -18.902 (export right), so the two editions' averages point to different cells; not located, nothing flagged.

Explanation of the remaining failed average checks (besides those explained above by the four flagged balances): the printed averages were evidently computed from figures differing slightly from the yearly lines (differences of a few units to a few hundred quintals on most lines, larger on balances, which the printer averaged from balances that do not always equal import - export). A few are grossly wrong (sgt1922 semolina in groats export 1912-13/1916-17 printed 55.405 where the five campaigns average 1.494; sgt1923 oats import 1918-19/1922-23 5.465 for 3.465; sgt1924 semolina in pasta export 1919-20/1923-24 3.090 for 6.091). The yearly cells concerned were re-read and stand as transcribed; averages are not stored, so nothing is flagged on their account. sgt1925-1927: the sgt1925 ten-campaign balance averages of semolina in groats, semolina in pasta and maize (29.254, -2.708, 86.044) equal the mean of the absolute values of the two printed five-campaign averages (the compiler ignored their signs); sgt1926 flour import and balance 1921-22/1925-26 are 2.000 below the mean of the printed campaigns (10.000 on the sum), and its maize balance averages 1916-17/1920-21 and 1916-17/1925-26 are 4.888 and 2.444 below that mean (24.440 on the sums), which no single campaign explains; sgt1927 barley import and balance averages differ by 9-18, oats import 1922-23/1926-27 by 70 (8.210 for 8.280); none of these locates a cell.

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 2321; passed: 2072; failed: 249.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1916 1915-1916 semolina_pasta: balance = import - export: cells give 2100, printed 2099 (difference -1)
  - sgt1917 1916-1917 maize: balance = import - export: cells give -16720, printed 16720 (difference 33440)
  - sgt1917 1915-1916 semolina_pasta: balance = import - export: cells give 2100, printed 2099 (difference -1)
  - sgt1918 1916-1917 maize: balance = import - export: cells give -16720, printed 16720 (difference 33440)
  - sgt1918 1915-1916 semolina_pasta: balance = import - export: cells give 2100, printed 2099 (difference -1)
  - sgt1919 1916-1917 maize: balance = import - export: cells give -16720, printed 16720 (difference 33440)
  - sgt1919 1915-1916 semolina_pasta: balance = import - export: cells give 2100, printed 2099 (difference -1)
  - sgt1920 1916-1917 maize: balance = import - export: cells give -16720, printed 16720 (difference 33440)
  - sgt1920 1915-1916 semolina_pasta: balance = import - export: cells give 2100, printed 2099 (difference -1)
  - sgt1921 1920-1921 flour: balance = import - export: cells give 855, printed 850 (difference -5)
  - sgt1921 1916-1917 maize: balance = import - export: cells give -16720, printed 16720 (difference 33440)
  - sgt1921 1920-1921 maize: balance = import - export: cells give 472985, printed 463985 (difference -9000)
  - sgt1921 1915-1916 semolina_pasta: balance = import - export: cells give 2100, printed 2099 (difference -1)
  - sgt1921 1919-1920 wheat: balance = import - export: cells give -310374, printed -311374 (difference -1000)
  - sgt1921 1920-1921 wheat: balance = import - export: cells give 498096, printed 497996 (difference -100)
  - sgt1922 1920-1921 flour: balance = import - export: cells give 855, printed 850 (difference -5)
  - sgt1922 1916-1917 maize: balance = import - export: cells give -16720, printed 16720 (difference 33440)
  - sgt1922 1920-1921 maize: balance = import - export: cells give 472985, printed 463985 (difference -9000)
  - sgt1922 1913-1914 semolina_pasta: balance = import - export: cells give 2793, printed 2843 (difference 50)
  - sgt1922 1915-1916 semolina_pasta: balance = import - export: cells give 2100, printed 2099 (difference -1)
  - sgt1922 1919-1920 wheat: balance = import - export: cells give -310374, printed -311374 (difference -1000)
  - sgt1922 1920-1921 wheat: balance = import - export: cells give 498096, printed 497996 (difference -100)
  - sgt1923 1920-1921 flour: balance = import - export: cells give 855, printed 850 (difference -5)
  - sgt1923 1920-1921 maize: balance = import - export: cells give 472985, printed 463985 (difference -9000)
  - sgt1923 1921-1922 maize: balance = import - export: cells give 8678, printed 8673 (difference -5)
  - sgt1923 1913-1914 semolina_pasta: balance = import - export: cells give 2793, printed 2843 (difference 50)
  - sgt1923 1915-1916 semolina_pasta: balance = import - export: cells give 2100, printed 2099 (difference -1)
  - sgt1923 1919-1920 wheat: balance = import - export: cells give -310374, printed -311374 (difference -1000)
  - sgt1923 1920-1921 wheat: balance = import - export: cells give 498096, printed 497996 (difference -100)
  - sgt1924 1920-1921 flour: balance = import - export: cells give 855, printed 850 (difference -5)
  - sgt1924 1916-1917 maize: balance = import - export: cells give -16720, printed 16720 (difference 33440)
  - sgt1924 1920-1921 maize: balance = import - export: cells give 472985, printed 463985 (difference -9000)
  - sgt1924 1915-1916 semolina_pasta: balance = import - export: cells give 2100, printed 2099 (difference -1)
  - sgt1924 1919-1920 wheat: balance = import - export: cells give -310374, printed -311374 (difference -1000)
  - sgt1924 1920-1921 wheat: balance = import - export: cells give 498096, printed 497996 (difference -100)
  - sgt1925 1920-1921 flour: balance = import - export: cells give 855, printed 850 (difference -5)
  - sgt1925 1916-1917 maize: balance = import - export: cells give -16720, printed 16720 (difference 33440)
  - sgt1925 1920-1921 maize: balance = import - export: cells give 472985, printed 463985 (difference -9000)
  - sgt1925 1921-1922 maize: balance = import - export: cells give 8678, printed 8673 (difference -5)
  - sgt1925 1915-1916 semolina_pasta: balance = import - export: cells give 2100, printed 2099 (difference -1)
  - sgt1925 1919-1920 wheat: balance = import - export: cells give -310374, printed -311374 (difference -1000)
  - sgt1925 1920-1921 wheat: balance = import - export: cells give 498096, printed 497996 (difference -100)
  - sgt1926 1920-1921 flour: balance = import - export: cells give 855, printed 850 (difference -5)
  - sgt1926 1916-1917 maize: balance = import - export: cells give -16720, printed 16720 (difference 33440)
  - sgt1926 1920-1921 maize: balance = import - export: cells give 472985, printed 463985 (difference -9000)
  - sgt1926 1925-1926 semolina_groats: balance = import - export: cells give -18902, printed -18722 (difference 180)
  - sgt1926 1919-1920 wheat: balance = import - export: cells give -310374, printed -311374 (difference -1000)
  - sgt1926 1920-1921 wheat: balance = import - export: cells give 498096, printed 497996 (difference -100)
  - sgt1927 1920-1921 flour: balance = import - export: cells give 855, printed 850 (difference -5)
  - sgt1927 1920-1921 maize: balance = import - export: cells give 472985, printed 463985 (difference -9000)
  - sgt1927 1925-1926 semolina_groats: balance = import - export: cells give -18902, printed -18722 (difference 180)
  - sgt1927 1926-1927 semolina_pasta: balance = import - export: cells give -122, printed 878 (difference 1000)
  - sgt1927 1919-1920 wheat: balance = import - export: cells give -310374, printed -311374 (difference -1000)
  - sgt1927 1920-1921 wheat: balance = import - export: cells give 498096, printed 497996 (difference -100)
  - sgt1928 1920-1921 flour: balance = import - export: cells give 855, printed 850 (difference -5)
  - sgt1928 1920-1921 maize: balance = import - export: cells give 472985, printed 463985 (difference -9000)
  - sgt1928 1925-1926 semolina_groats: balance = import - export: cells give -18902, printed -18722 (difference 180)
  - sgt1928 1926-1927 semolina_pasta: balance = import - export: cells give -122, printed 878 (difference 1000)
  - sgt1928 1919-1920 wheat: balance = import - export: cells give -310374, printed -311374 (difference -1000)
  - sgt1928 1920-1921 wheat: balance = import - export: cells give 498096, printed 497996 (difference -100)
  - sgt1929 1920-1921 flour: balance = import - export: cells give 855, printed 850 (difference -5)
  - sgt1929 1920-1921 maize: balance = import - export: cells give 472985, printed 463985 (difference -9000)
  - sgt1929 1925-1926 semolina_groats: balance = import - export: cells give -18902, printed -18722 (difference 180)
  - sgt1929 1926-1927 semolina_pasta: balance = import - export: cells give -122, printed -878 (difference -756)
  - sgt1929 1919-1920 wheat: balance = import - export: cells give -310374, printed -311374 (difference -1000)
  - sgt1929 1920-1921 wheat: balance = import - export: cells give 498096, printed 497996 (difference -100)
  - sgt1930 1920-1921 flour: balance = import - export: cells give 855, printed 850 (difference -5)
  - sgt1930 1920-1921 maize: balance = import - export: cells give 472985, printed 463985 (difference -9000)
  - sgt1930 1925-1926 semolina_groats: balance = import - export: cells give -18902, printed -18722 (difference 180)
  - sgt1930 1929-1930 semolina_groats: balance = import - export: cells give -9651, printed -9654 (difference -3)
  - sgt1930 1926-1927 semolina_pasta: balance = import - export: cells give -122, printed -878 (difference -756)
  - sgt1930 1920-1921 wheat: balance = import - export: cells give 498096, printed 497996 (difference -100)
  - sgt1931 1925-1926 semolina_groats: balance = import - export: cells give -18902, printed -18722 (difference 180)
  - sgt1931 1926-1927 semolina_pasta: balance = import - export: cells give -122, printed -878 (difference -756)
  - sgt1932 1931-1932 flour: balance = import - export: cells give -40322, printed -39322 (difference 1000)
  - sgt1932 1925-1926 semolina_groats: balance = import - export: cells give -18902, printed -18722 (difference 180)
  - sgt1932 1929-1930 semolina_groats: balance = import - export: cells give -9651, printed -9654 (difference -3)
  - sgt1932 1926-1927 semolina_pasta: balance = import - export: cells give -122, printed -878 (difference -756)
  - sgt1914 barley export: printed average 1904-1905/1908-1909 = mean of the years: cells give 508402, printed 598394 (difference 89992)
  - sgt1914 barley export: printed average 1904-1905/1913-1914 = mean of the years: cells give 586824, printed 586820 (difference -4)
  - sgt1914 barley import: printed average 1904-1905/1908-1909 = mean of the years: cells give 91966, printed 93760 (difference 1794)
  - sgt1914 barley import: printed average 1904-1905/1913-1914 = mean of the years: cells give 81704, printed 82601 (difference 897)
  - sgt1914 barley_flour import: printed average 1904-1905/1913-1914 = mean of the years: cells give 15, printed 19 (difference 4)
  - sgt1914 barley_flour import: printed average 1909-1910/1913-1914 = mean of the years: cells give 18, printed 30 (difference 12)
  - sgt1914 maize_flour import: printed average 1904-1905/1913-1914 = mean of the years: cells give 77, printed 87 (difference 10)
  - sgt1914 maize_flour import: printed average 1909-1910/1913-1914 = mean of the years: cells give 54, printed 95 (difference 41)
  - sgt1914 oats export: printed average 1904-1905/1908-1909 = mean of the years: cells give 318624, printed 318804 (difference 180)
  - sgt1914 oats export: printed average 1904-1905/1913-1914 = mean of the years: cells give 367998, printed 368088 (difference 90)
  - sgt1914 oats_flour import: printed average 1904-1905/1913-1914 = mean of the years: cells give 11, printed 15 (difference 4)
  - sgt1914 oats_flour import: printed average 1909-1910/1913-1914 = mean of the years: cells give 13, printed 22 (difference 9)
  - sgt1914 rye_flour import: printed average 1909-1910/1913-1914 = mean of the years: cells give 6, printed 10 (difference 4)
  - sgt1915 barley export: printed average 1905-1906/1914-1915 = mean of the years: cells give 515281, printed 15281 (difference -500000)
  - sgt1915 oats import: printed average 1905-1906/1914-1915 = mean of the years: cells give 625, printed 7 (difference -618)
  - sgt1916 maize balance: printed average 1906-1907/1910-1911 = mean of the years: cells give 73192, printed 71192 (difference -2000)
  - sgt1916 maize balance: printed average 1906-1907/1915-1916 = mean of the years: cells give 156692, printed 155692 (difference -1000)
  - sgt1916 maize export: printed average 1906-1907/1915-1916 = mean of the years: cells give 4527, printed 4496 (difference -31)
  - sgt1916 maize export: printed average 1911-1912/1915-1916 = mean of the years: cells give 5518, printed 5458 (difference -60)
  - sgt1916 maize import: printed average 1906-1907/1910-1911 = mean of the years: cells give 76728, printed 74727 (difference -2001)
  - sgt1916 maize import: printed average 1906-1907/1915-1916 = mean of the years: cells give 161218, printed 160188 (difference -1030)
  - sgt1916 maize import: printed average 1911-1912/1915-1916 = mean of the years: cells give 245709, printed 245649 (difference -60)
  - sgt1916 semolina_pasta export: printed average 1906-1907/1915-1916 = mean of the years: cells give 381, printed 3882 (difference 3501)
  - sgt1917 maize balance: printed average 1907-1908/1916-1917 = mean of the years: cells give 157217, printed 153872 (difference -3345)
  - sgt1917 maize balance: printed average 1912-1913/1916-1917 = mean of the years: cells give 244947, printed 238259 (difference -6688)
  - sgt1917 wheat export: printed average 1907-1908/1911-1912 = mean of the years: cells give 256504, printed 256840 (difference 336)
  - sgt1917 wheat export: printed average 1912-1913/1916-1917 = mean of the years: cells give 92697, printed 98696 (difference 5999)
  - sgt1918 maize balance: printed average 1908-1909/1917-1918 = mean of the years: cells give 156849, printed 121505 (difference -35344)
  - sgt1918 maize balance: printed average 1913-1914/1917-1918 = mean of the years: cells give 93087, printed 22399 (difference -70688)
  - sgt1918 maize export: printed average 1908-1909/1912-1913 = mean of the years: cells give 5429, printed 5368 (difference -61)
  - sgt1918 maize export: printed average 1908-1909/1917-1918 = mean of the years: cells give 6310, printed 38279 (difference 31969)
  - sgt1918 maize export: printed average 1913-1914/1917-1918 = mean of the years: cells give 7192, printed 71191 (difference 63999)
  - sgt1918 maize import: printed average 1908-1909/1912-1913 = mean of the years: cells give 226039, printed 225979 (difference -60)
  - sgt1918 maize import: printed average 1908-1909/1917-1918 = mean of the years: cells give 159815, printed 159784 (difference -31)
  - sgt1919 maize balance: printed average 1909-1910/1918-1919 = mean of the years: cells give 139360, printed 136016 (difference -3344)
  - sgt1919 maize balance: printed average 1914-1915/1918-1919 = mean of the years: cells give 64095, printed 57407 (difference -6688)
  - sgt1920 maize balance: printed average 1910-1911/1919-1920 = mean of the years: cells give 137596, printed 134252 (difference -3344)
  - sgt1920 maize balance: printed average 1915-1916/1919-1920 = mean of the years: cells give -2823, printed -9511 (difference -6688)
  - sgt1920 semolina_groats balance: printed average 1910-1911/1919-1920 = mean of the years: cells give 40776, printed 40781 (difference 5)
  - sgt1920 semolina_groats import: printed average 1910-1911/1919-1920 = mean of the years: cells give 46813, printed 46818 (difference 5)
  - sgt1921 barley import: printed average 1916-1917/1920-1921 = mean of the years: cells give 16107, printed 46107 (difference 30000)
  - sgt1921 flour import: printed average 1916-1917/1920-1921 = mean of the years: cells give 19204, printed 19207 (difference 3)
  - sgt1921 maize balance: printed average 1911-1912/1920-1921 = mean of the years: cells give 166086, printed 162744 (difference -3342)
  - sgt1921 maize balance: printed average 1916-1917/1920-1921 = mean of the years: cells give 91982, printed 85294 (difference -6688)
  - sgt1921 maize import: printed average 1911-1912/1920-1921 = mean of the years: cells give 170651, printed 169752 (difference -899)
  - sgt1921 maize import: printed average 1916-1917/1920-1921 = mean of the years: cells give 95652, printed 93852 (difference -1800)
  - sgt1921 wheat export: printed average 1911-1912/1920-1921 = mean of the years: cells give 237600, printed 237700 (difference 100)
  - sgt1921 wheat export: printed average 1916-1917/1920-1921 = mean of the years: cells give 238787, printed 238986 (difference 199)
  - sgt1921 wheat import: printed average 1911-1912/1920-1921 = mean of the years: cells give 203306, printed 203295 (difference -11)
  - sgt1921 wheat import: printed average 1916-1917/1920-1921 = mean of the years: cells give 117419, printed 117399 (difference -20)
  - sgt1922 flour balance: printed average 1912-1913/1916-1917 = mean of the years: cells give 209156, printed 200150 (difference -9006)
  - sgt1922 flour balance: printed average 1912-1913/1921-1922 = mean of the years: cells give 121675, printed 121673 (difference -2)
  - sgt1922 flour import: printed average 1912-1913/1916-1917 = mean of the years: cells give 227626, printed 227620 (difference -6)
  - sgt1922 flour import: printed average 1912-1913/1921-1922 = mean of the years: cells give 141443, printed 141440 (difference -3)
  - sgt1922 maize balance: printed average 1917-1918/1921-1922 = mean of the years: cells give 90373, printed 92773 (difference 2400)
  - sgt1922 semolina_groats balance: printed average 1912-1913/1916-1917 = mean of the years: cells give 57366, printed 3455 (difference -53911)
  - sgt1922 semolina_groats balance: printed average 1912-1913/1921-1922 = mean of the years: cells give 24517, printed -2438 (difference -26955)
  - sgt1922 semolina_groats export: printed average 1912-1913/1916-1917 = mean of the years: cells give 1494, printed 55405 (difference 53911)
  - sgt1922 semolina_groats export: printed average 1912-1913/1921-1922 = mean of the years: cells give 7602, printed 34557 (difference 26955)
  - sgt1922 semolina_pasta import: printed average 1912-1913/1916-1917 = mean of the years: cells give 2320, printed 2330 (difference 10)
  - sgt1922 semolina_pasta import: printed average 1912-1913/1921-1922 = mean of the years: cells give 1866, printed 1871 (difference 5)
  - sgt1922 wheat balance: printed average 1912-1913/1916-1917 = mean of the years: cells give 208497, printed 208297 (difference -200)
  - sgt1922 wheat balance: printed average 1912-1913/1921-1922 = mean of the years: cells give 2100, printed 2210 (difference 110)
  - sgt1922 wheat balance: printed average 1917-1918/1921-1922 = mean of the years: cells give -204298, printed -204078 (difference 220)
  - sgt1923 maize balance: printed average 1918-1919/1922-1923 = mean of the years: cells give 132376, printed 134177 (difference 1801)
  - sgt1923 oats import: printed average 1918-1919/1922-1923 = mean of the years: cells give 3465, printed 5465 (difference 2000)
  - sgt1923 wheat balance: printed average 1918-1919/1922-1923 = mean of the years: cells give -92621, printed -92401 (difference 220)
  - sgt1924 flour balance: printed average 1914-1915/1923-1924 = mean of the years: cells give 68995, printed 67998 (difference -997)
  - sgt1924 flour balance: printed average 1919-1920/1923-1924 = mean of the years: cells give 74542, printed 74545 (difference 3)
  - sgt1924 flour import: printed average 1914-1915/1923-1924 = mean of the years: cells give 90697, printed 90699 (difference 2)
  - sgt1924 flour import: printed average 1919-1920/1923-1924 = mean of the years: cells give 104449, printed 104451 (difference 2)
  - sgt1924 maize balance: printed average 1914-1915/1918-1919 = mean of the years: cells give 64095, printed 57407 (difference -6688)
  - sgt1924 maize balance: printed average 1914-1915/1923-1924 = mean of the years: cells give 96816, printed 94373 (difference -2443)
  - sgt1924 maize balance: printed average 1919-1920/1923-1924 = mean of the years: cells give 129538, printed 131338 (difference 1800)
  - sgt1924 maize import: printed average 1919-1920/1923-1924 = mean of the years: cells give 138896, printed 138806 (difference -90)
  - sgt1924 oats export: printed average 1919-1920/1923-1924 = mean of the years: cells give 241590, printed 241582 (difference -8)
  - sgt1924 semolina_pasta export: printed average 1919-1920/1923-1924 = mean of the years: cells give 6091, printed 3090 (difference -3001)
  - sgt1924 wheat balance: printed average 1914-1915/1918-1919 = mean of the years: cells give -138176, printed -138162 (difference 14)
  - sgt1924 wheat balance: printed average 1914-1915/1923-1924 = mean of the years: cells give -126491, printed -126374 (difference 117)
  - sgt1924 wheat balance: printed average 1919-1920/1923-1924 = mean of the years: cells give -114806, printed -114586 (difference 220)
  - sgt1924 wheat import: printed average 1914-1915/1918-1919 = mean of the years: cells give 78946, printed 78959 (difference 13)
  - sgt1924 wheat import: printed average 1914-1915/1923-1924 = mean of the years: cells give 180654, printed 180660 (difference 6)
  - sgt1925 maize balance: printed average 1915-1916/1924-1925 = mean of the years: cells give 83221, printed 86044 (difference 2823)
  - sgt1925 semolina_groats balance: printed average 1915-1916/1924-1925 = mean of the years: cells give 22318, printed 29254 (difference 6936)
  - sgt1925 semolina_pasta balance: printed average 1915-1916/1924-1925 = mean of the years: cells give -1953, printed -2708 (difference -755)
  - sgt1926 flour balance: printed average 1921-1922/1925-1926 = mean of the years: cells give 95125, printed 93125 (difference -2000)
  - sgt1926 flour import: printed average 1921-1922/1925-1926 = mean of the years: cells give 128062, printed 126062 (difference -2000)
  - sgt1926 maize balance: printed average 1916-1917/1920-1921 = mean of the years: cells give 91982, printed 87094 (difference -4888)
  - sgt1926 maize balance: printed average 1916-1917/1925-1926 = mean of the years: cells give 90628, printed 88184 (difference -2444)
  - sgt1926 semolina_groats export: printed average 1916-1917/1925-1926 = mean of the years: cells give 9524, printed 9505 (difference -19)
  - sgt1926 semolina_groats export: printed average 1921-1922/1925-1926 = mean of the years: cells give 8628, printed 8592 (difference -36)
  - sgt1926 wheat balance: printed average 1916-1917/1920-1921 = mean of the years: cells give -121588, printed -121368 (difference 220)
  - sgt1926 wheat balance: printed average 1916-1917/1925-1926 = mean of the years: cells give -211251, printed -211141 (difference 110)
  - sgt1927 barley balance: printed average 1917-1918/1921-1922 = mean of the years: cells give -610942, printed -610924 (difference 18)
  - sgt1927 barley balance: printed average 1917-1918/1926-1927 = mean of the years: cells give -557766, printed -557757 (difference 9)
  - sgt1927 barley import: printed average 1917-1918/1921-1922 = mean of the years: cells give 23819, printed 23837 (difference 18)
  - sgt1927 barley import: printed average 1917-1918/1926-1927 = mean of the years: cells give 65442, printed 65451 (difference 9)
  - sgt1927 maize balance: printed average 1917-1918/1921-1922 = mean of the years: cells give 90373, printed 92174 (difference 1801)
  - sgt1927 maize balance: printed average 1917-1918/1926-1927 = mean of the years: cells give 106451, printed 107352 (difference 901)
  - sgt1927 oats import: printed average 1922-1923/1926-1927 = mean of the years: cells give 8280, printed 8210 (difference -70)
  - sgt1927 semolina_groats balance: printed average 1917-1918/1926-1927 = mean of the years: cells give 16222, printed 16203 (difference -19)
  - sgt1927 semolina_groats balance: printed average 1922-1923/1926-1927 = mean of the years: cells give 40775, printed 40738 (difference -37)
  - sgt1927 semolina_pasta balance: printed average 1917-1918/1926-1927 = mean of the years: cells give -2094, printed -2194 (difference -100)
  - sgt1927 semolina_pasta balance: printed average 1922-1923/1926-1927 = mean of the years: cells give 715, printed 515 (difference -200)
  - sgt1927 wheat balance: printed average 1917-1918/1921-1922 = mean of the years: cells give -204298, printed -204078 (difference 220)
  - sgt1927 wheat balance: printed average 1917-1918/1926-1927 = mean of the years: cells give -235165, printed -235055 (difference 110)
  - sgt1928 maize balance: printed average 1918-1919/1922-1923 = mean of the years: cells give 132377, printed 134197 (difference 1820)
  - sgt1928 maize balance: printed average 1918-1919/1927-1928 = mean of the years: cells give 128285, printed 129195 (difference 910)
  - sgt1928 maize import: printed average 1918-1919/1922-1923 = mean of the years: cells give 138826, printed 138846 (difference 20)
  - sgt1928 maize import: printed average 1918-1919/1927-1928 = mean of the years: cells give 134878, printed 134888 (difference 10)
  - sgt1928 semolina_groats balance: printed average 1918-1919/1927-1928 = mean of the years: cells give 17521, printed 17503 (difference -18)
  - sgt1928 semolina_groats balance: printed average 1923-1924/1927-1928 = mean of the years: cells give 39675, printed 39639 (difference -36)
  - sgt1928 semolina_pasta balance: printed average 1918-1919/1927-1928 = mean of the years: cells give -1769, printed -1869 (difference -100)
  - sgt1928 semolina_pasta balance: printed average 1923-1924/1927-1928 = mean of the years: cells give 1200, printed 999 (difference -201)
  - sgt1928 wheat balance: printed average 1918-1919/1922-1923 = mean of the years: cells give -92621, printed -92419 (difference 202)
  - sgt1928 wheat balance: printed average 1918-1919/1927-1928 = mean of the years: cells give -216791, printed -216682 (difference 109)
  - sgt1928 wheat balance: printed average 1923-1924/1927-1928 = mean of the years: cells give -340961, printed -340963 (difference -2)
  - sgt1928 wheat import: printed average 1923-1924/1927-1928 = mean of the years: cells give 187658, printed 187656 (difference -2)
  - sgt1929 barley import: printed average 1919-1920/1928-1929 = mean of the years: cells give 99662, printed 99062 (difference -600)
  - sgt1929 maize balance: printed average 1919-1920/1923-1924 = mean of the years: cells give 129538, printed 131338 (difference 1800)
  - sgt1929 maize balance: printed average 1919-1920/1928-1929 = mean of the years: cells give 128118, printed 128918 (difference 800)
  - sgt1929 oats balance: printed average 1919-1920/1928-1929 = mean of the years: cells give -197555, printed -196555 (difference 1000)
  - sgt1929 semolina_groats balance: printed average 1919-1920/1928-1929 = mean of the years: cells give 20131, printed 20113 (difference -18)
  - sgt1929 semolina_groats balance: printed average 1924-1925/1928-1929 = mean of the years: cells give -6944, printed 6980 (difference 13924)
  - sgt1929 semolina_pasta balance: printed average 1919-1920/1928-1929 = mean of the years: cells give -1673, printed -1597 (difference 76)
  - sgt1929 semolina_pasta balance: printed average 1924-1925/1928-1929 = mean of the years: cells give 769, printed 920 (difference 151)
  - sgt1929 wheat balance: printed average 1919-1920/1923-1924 = mean of the years: cells give -114806, printed -114586 (difference 220)
  - sgt1929 wheat balance: printed average 1919-1920/1928-1929 = mean of the years: cells give -271421, printed -271311 (difference 110)
  - sgt1930 barley balance: printed average 1920-1921/1924-1925 = mean of the years: cells give -433679, printed 0 (difference 433679)
  - sgt1930 barley balance: printed average 1920-1921/1929-1930 = mean of the years: cells give -645355, printed 0 (difference 645355)
  - sgt1930 barley balance: printed average 1925-1926/1929-1930 = mean of the years: cells give -857032, printed 0 (difference 857032)
  - sgt1930 barley export: printed average 1920-1921/1929-1930 = mean of the years: cells give 746628, printed 746634 (difference 6)
  - sgt1930 barley export: printed average 1925-1926/1929-1930 = mean of the years: cells give 953578, printed 953590 (difference 12)
  - sgt1930 maize balance: printed average 1920-1921/1924-1925 = mean of the years: cells give 169266, printed 171066 (difference 1800)
  - sgt1930 maize balance: printed average 1920-1921/1929-1930 = mean of the years: cells give 129273, printed 130173 (difference 900)
  - sgt1930 oats balance: printed average 1920-1921/1929-1930 = mean of the years: cells give -203698, printed -203597 (difference 101)
  - sgt1930 oats balance: printed average 1925-1926/1929-1930 = mean of the years: cells give -214478, printed -214278 (difference 200)
  - sgt1930 oats import: printed average 1920-1921/1929-1930 = mean of the years: cells give 8201, printed 8301 (difference 100)
  - sgt1930 oats import: printed average 1925-1926/1929-1930 = mean of the years: cells give 9522, printed 9722 (difference 200)
  - sgt1930 semolina_groats balance: printed average 1920-1921/1929-1930 = mean of the years: cells give 21117, printed 51099 (difference 29982)
  - sgt1930 semolina_groats balance: printed average 1925-1926/1929-1930 = mean of the years: cells give -9339, printed -9375 (difference -36)
  - sgt1930 semolina_groats import: printed average 1920-1921/1929-1930 = mean of the years: cells give 31584, printed 61584 (difference 30000)
  - sgt1930 semolina_pasta balance: printed average 1920-1921/1924-1925 = mean of the years: cells give 755, printed 764 (difference 9)
  - sgt1930 semolina_pasta balance: printed average 1920-1921/1929-1930 = mean of the years: cells give 912, printed 987 (difference 75)
  - sgt1930 semolina_pasta balance: printed average 1925-1926/1929-1930 = mean of the years: cells give 1070, printed 1201 (difference 131)
  - sgt1930 semolina_pasta export: printed average 1920-1921/1924-1925 = mean of the years: cells give 1460, printed 1450 (difference -10)
  - sgt1930 semolina_pasta import: printed average 1925-1926/1929-1930 = mean of the years: cells give 2239, printed 2219 (difference -20)
  - sgt1930 wheat balance: printed average 1920-1921/1924-1925 = mean of the years: cells give -45460, printed -45440 (difference 20)
  - sgt1930 wheat balance: printed average 1920-1921/1929-1930 = mean of the years: cells give -393096, printed -393085 (difference 11)
  - sgt1930 wheat import: printed average 1925-1926/1929-1930 = mean of the years: cells give 162288, printed 162283 (difference -5)
  - sgt1931 barley balance: printed average 1921-1922/1930-1931 = mean of the years: cells give -643674, printed -644674 (difference -1000)
  - sgt1931 barley export: printed average 1921-1922/1930-1931 = mean of the years: cells give 757784, printed 758784 (difference 1000)
  - sgt1931 flour balance: printed average 1921-1922/1925-1926 = mean of the years: cells give 95125, printed 95025 (difference -100)
  - sgt1931 maize balance: printed average 1926-1927/1930-1931 = mean of the years: cells give 108612, printed 108614 (difference 2)
  - sgt1931 maize export: printed average 1926-1927/1930-1931 = mean of the years: cells give 4028, printed 4026 (difference -2)
  - sgt1931 semolina_groats balance: printed average 1921-1922/1925-1926 = mean of the years: cells give 44017, printed 43981 (difference -36)
  - sgt1931 semolina_groats balance: printed average 1921-1922/1930-1931 = mean of the years: cells give 18445, printed 18428 (difference -17)
  - sgt1931 semolina_pasta balance: printed average 1921-1922/1930-1931 = mean of the years: cells give 1303, printed 1379 (difference 76)
  - sgt1931 semolina_pasta balance: printed average 1926-1927/1930-1931 = mean of the years: cells give 1183, printed 1335 (difference 152)
  - sgt1931 wheat export: printed average 1921-1922/1925-1926 = mean of the years: cells give 536692, printed 536651 (difference -41)
  - sgt1931 wheat export: printed average 1921-1922/1930-1931 = mean of the years: cells give 785674, printed 785653 (difference -21)
  - sgt1931 wheat import: printed average 1921-1922/1925-1926 = mean of the years: cells give 235778, printed 235738 (difference -40)
  - sgt1931 wheat import: printed average 1921-1922/1930-1931 = mean of the years: cells give 212534, printed 212514 (difference -20)
  - sgt1932 flour balance: printed average 1922-1923/1931-1932 = mean of the years: cells give -1975, printed -2075 (difference -100)
  - sgt1932 flour balance: printed average 1927-1928/1931-1932 = mean of the years: cells give -51536, printed -51736 (difference -200)
  - sgt1932 semolina_groats balance: printed average 1922-1923/1926-1927 = mean of the years: cells give 40775, printed 40738 (difference -37)
  - sgt1932 semolina_groats balance: printed average 1922-1923/1931-1932 = mean of the years: cells give 18206, printed 18189 (difference -17)
  - sgt1932 semolina_pasta balance: printed average 1922-1923/1926-1927 = mean of the years: cells give 364, printed 575 (difference 211)
  - sgt1932 semolina_pasta balance: printed average 1922-1923/1931-1932 = mean of the years: cells give 1030, printed 1086 (difference 56)
  - sgt1932 semolina_pasta export: printed average 1922-1923/1926-1927 = mean of the years: cells give 796, printed 835 (difference 39)
  - sgt1932 semolina_pasta export: printed average 1922-1923/1931-1932 = mean of the years: cells give 929, printed 949 (difference 20)

- Overlapping printings: 3251 cell comparisons with other editions printing the same cell; 126 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1910-1911 / wheat / import | sgt1914 | 150865 | sgt1920 | 159576 |
| 1910-1911 / wheat / import | sgt1915 | 150865 | sgt1920 | 159576 |
| 1911-1912 / wheat / import | sgt1914 | 33580 | sgt1921 | 6344 |
| 1911-1912 / wheat / import | sgt1915 | 33580 | sgt1921 | 6344 |
| 1912-1913 / wheat / import | sgt1914 | 468839 | sgt1922 | 889184 |
| 1912-1913 / wheat / import | sgt1915 | 468839 | sgt1922 | 889184 |
| 1913-1914 / wheat / import | sgt1914 | 323534 | sgt1923 | 227567 |
| 1913-1914 / wheat / import | sgt1915 | 323534 | sgt1923 | 227567 |
| 1910-1911 / wheat / export | sgt1914 | 141267 | sgt1920 | 66272 |
| 1910-1911 / wheat / export | sgt1915 | 141267 | sgt1920 | 66272 |
| 1911-1912 / wheat / export | sgt1914 | 651196 | sgt1921 | 770300 |
| 1911-1912 / wheat / export | sgt1915 | 651196 | sgt1921 | 770300 |
| 1912-1913 / wheat / export | sgt1914 | 72948 | sgt1922 | 50020 |
| 1912-1913 / wheat / export | sgt1915 | 72943 | sgt1922 | 50020 |
| 1913-1914 / wheat / export | sgt1914 | 81788 | sgt1923 | 142564 |
| 1913-1914 / wheat / export | sgt1915 | 81788 | sgt1923 | 142564 |
| 1910-1911 / flour / import | sgt1914 | 167048 | sgt1920 | 175722 |
| 1910-1911 / flour / import | sgt1915 | 167048 | sgt1920 | 175722 |
| 1911-1912 / flour / import | sgt1914 | 213886 | sgt1921 | 192585 |
| 1911-1912 / flour / import | sgt1915 | 213886 | sgt1921 | 192585 |
| 1912-1913 / flour / import | sgt1914 | 217492 | sgt1922 | 596204 |
| 1912-1913 / flour / import | sgt1915 | 217492 | sgt1922 | 596204 |
| 1913-1914 / flour / import | sgt1914 | 170746 | sgt1923 | 157968 |
| 1913-1914 / flour / import | sgt1915 | 170746 | sgt1923 | 157968 |
| 1910-1911 / flour / export | sgt1914 | 11707 | sgt1920 | 11546 |
| 1910-1911 / flour / export | sgt1915 | 11707 | sgt1920 | 11546 |
| 1911-1912 / flour / export | sgt1914 | 18776 | sgt1921 | 19801 |
| 1911-1912 / flour / export | sgt1915 | 18776 | sgt1921 | 19801 |
| 1912-1913 / flour / export | sgt1914 | 39482 | sgt1922 | 33024 |
| 1912-1913 / flour / export | sgt1915 | 39482 | sgt1922 | 33024 |
| 1913-1914 / flour / export | sgt1914 | 30111 | sgt1923 | 33429 |
| 1913-1914 / flour / export | sgt1915 | 30111 | sgt1923 | 33429 |
| 1907-1908 / barley / import | sgt1914 | 17545 | sgt1917 | 17515 |
| 1910-1911 / barley / import | sgt1914 | 95421 | sgt1920 | 106204 |
| 1910-1911 / barley / import | sgt1915 | 95421 | sgt1920 | 106204 |
| 1911-1912 / barley / import | sgt1914 | 10929 | sgt1921 | 8478 |
| 1911-1912 / barley / import | sgt1915 | 10929 | sgt1921 | 8478 |
| 1912-1913 / barley / import | sgt1914 | 152243 | sgt1922 | 162189 |
| 1912-1913 / barley / import | sgt1915 | 152243 | sgt1922 | 162189 |
| 1913-1914 / barley / import | sgt1914 | 84601 | sgt1923 | 34240 |
| 1913-1914 / barley / import | sgt1915 | 84601 | sgt1923 | 34240 |
| 1907-1908 / barley / export | sgt1914 | 781340 | sgt1917 | 781300 |
| 1910-1911 / barley / export | sgt1914 | 239825 | sgt1920 | 137890 |
| 1910-1911 / barley / export | sgt1915 | 239825 | sgt1920 | 137890 |
| 1911-1912 / barley / export | sgt1914 | 1396847 | sgt1921 | 1644533 |
| 1911-1912 / barley / export | sgt1915 | 1396847 | sgt1921 | 1644533 |
| 1912-1913 / barley / export | sgt1914 | 201085 | sgt1922 | 81833 |
| 1912-1913 / barley / export | sgt1915 | 201085 | sgt1922 | 81833 |
| 1913-1914 / barley / export | sgt1914 | 682078 | sgt1923 | 832892 |
| 1913-1914 / barley / export | sgt1915 | 682078 | sgt1923 | 832892 |
| 1910-1911 / oats / import | sgt1914 | 76 | sgt1920 | 88 |
| 1910-1911 / oats / import | sgt1915 | 76 | sgt1920 | 88 |
| 1911-1912 / oats / import | sgt1914 | 337 | sgt1921 | 313 |
| 1911-1912 / oats / import | sgt1915 | 337 | sgt1921 | 313 |
| 1912-1913 / oats / import | sgt1914 | 581 | sgt1922 | 79 |
| 1912-1913 / oats / import | sgt1915 | 581 | sgt1922 | 79 |
| 1913-1914 / oats / import | sgt1914 | 182 | sgt1923 | 174 |
| 1913-1914 / oats / import | sgt1915 | 182 | sgt1923 | 174 |
| 1910-1911 / oats / export | sgt1914 | 456904 | sgt1920 | 408543 |
| 1910-1911 / oats / export | sgt1915 | 456904 | sgt1920 | 408543 |
| 1911-1912 / oats / export | sgt1914 | 604996 | sgt1921 | 649925 |
| 1911-1912 / oats / export | sgt1915 | 604996 | sgt1921 | 649925 |
| 1912-1913 / oats / export | sgt1914 | 339813 | sgt1922 | 305072 |
| 1912-1913 / oats / export | sgt1915 | 339813 | sgt1922 | 305072 |
| 1913-1914 / oats / export | sgt1914 | 324771 | sgt1923 | 460502 |
| 1913-1914 / oats / export | sgt1915 | 324771 | sgt1923 | 460502 |
| 1906-1907 / maize / import | sgt1914 | 8642 | sgt1916 | 11539 |
| 1906-1907 / maize / import | sgt1915 | 8642 | sgt1916 | 11539 |
| 1907-1908 / maize / import | sgt1914 | 456 | sgt1917 | 4456 |
| 1907-1908 / maize / import | sgt1915 | 456 | sgt1917 | 4456 |
| 1908-1909 / maize / import | sgt1914 | 177793 | sgt1918 | 178900 |
| 1908-1909 / maize / import | sgt1915 | 177793 | sgt1918 | 178900 |
| 1909-1910 / maize / import | sgt1914 | 1011 | sgt1919 | 8931 |
| 1909-1910 / maize / import | sgt1915 | 1011 | sgt1919 | 8931 |
| 1910-1911 / maize / import | sgt1914 | 148416 | sgt1920 | 179812 |
| 1910-1911 / maize / import | sgt1915 | 148416 | sgt1920 | 179812 |
| 1911-1912 / maize / import | sgt1914 | 28672 | sgt1921 | 4103 |
| 1911-1912 / maize / import | sgt1915 | 28672 | sgt1921 | 4103 |
| 1911-1912 / maize / import | sgt1916 | 4403 | sgt1921 | 4103 |
| 1911-1912 / maize / import | sgt1918 | 4403 | sgt1921 | 4103 |
| 1912-1913 / maize / import | sgt1914 | 222642 | sgt1922 | 758150 |
| 1912-1913 / maize / import | sgt1915 | 222642 | sgt1922 | 758150 |
| 1913-1914 / maize / import | sgt1914 | 159575 | sgt1923 | 142843 |
| 1913-1914 / maize / import | sgt1915 | 159575 | sgt1923 | 142843 |
| 1906-1907 / maize / export | sgt1914 | 10 | sgt1916 | 72 |
| 1906-1907 / maize / export | sgt1915 | 10 | sgt1916 | 72 |
| 1907-1908 / maize / export | sgt1914 | 1950 | sgt1917 | 4506 |
| 1907-1908 / maize / export | sgt1915 | 1950 | sgt1917 | 4506 |
| 1908-1909 / maize / export | sgt1914 | 4512 | sgt1918 | 6439 |
| 1908-1909 / maize / export | sgt1915 | 4512 | sgt1918 | 6439 |
| 1909-1910 / maize / export | sgt1914 | 153 | sgt1919 | 5928 |
| 1909-1910 / maize / export | sgt1915 | 153 | sgt1919 | 5928 |
| 1910-1911 / maize / export | sgt1914 | 45 | sgt1920 | 733 |
| 1910-1911 / maize / export | sgt1915 | 45 | sgt1920 | 733 |
| 1911-1912 / maize / export | sgt1914 | 9394 | sgt1921 | 11163 |
| 1911-1912 / maize / export | sgt1915 | 9394 | sgt1921 | 11163 |
| 1911-1912 / maize / export | sgt1916 | 11463 | sgt1921 | 11163 |
| 1911-1912 / maize / export | sgt1918 | 11463 | sgt1921 | 11163 |
| 1912-1913 / maize / export | sgt1914 | 120 | sgt1922 | 2580 |
| 1912-1913 / maize / export | sgt1915 | 120 | sgt1922 | 2580 |
| 1913-1914 / maize / export | sgt1914 | 57 | sgt1923 | 304 |
| 1913-1914 / maize / export | sgt1915 | 57 | sgt1923 | 304 |
| 1914-1915 / wheat / import | sgt1915 | 226004 | sgt1924 | 314929 |
| 1914-1915 / wheat / export | sgt1915 | 32783 | sgt1924 | 3726 |
| 1914-1915 / flour / import | sgt1915 | 174900 | sgt1924 | 187447 |
| 1914-1915 / flour / export | sgt1915 | 579 | sgt1924 | 2298 |
| 1914-1915 / barley / import | sgt1915 | 170410 | sgt1924 | 214609 |
| 1914-1915 / barley / export | sgt1915 | 71700 | sgt1924 | 11835 |
| 1914-1915 / oats / import | sgt1915 | 2977 | sgt1924 | 3010 |
| 1914-1915 / oats / export | sgt1915 | 158098 | sgt1924 | 83344 |
| 1914-1915 / maize / import | sgt1915 | 313379 | sgt1924 | 319947 |
| 1914-1915 / maize / export | sgt1915 | 0 | sgt1924 | 2 |
| 1913-1914 / semolina_pasta / import | sgt1916 | 3188 | sgt1923 | 3138 |
| 1913-1914 / semolina_pasta / import | sgt1917 | 3188 | sgt1923 | 3138 |
| 1913-1914 / semolina_pasta / import | sgt1918 | 3188 | sgt1923 | 3138 |
| 1913-1914 / semolina_pasta / import | sgt1919 | 3188 | sgt1923 | 3138 |
| 1913-1914 / semolina_pasta / import | sgt1920 | 3188 | sgt1923 | 3138 |
| 1913-1914 / semolina_pasta / import | sgt1921 | 3188 | sgt1923 | 3138 |
| 1919-1920 / wheat / export | sgt1920 | 312077 | sgt1929 | 311077 |
| 1921-1922 / maize / balance | sgt1923 | 8673 | sgt1931 | 8678 |
| 1921-1922 / maize / balance | sgt1925 | 8673 | sgt1931 | 8678 |
| 1925-1926 / wheat / import | sgt1931 | 112541 | sgt1932 | 112341 |
| 1925-1926 / wheat / export | sgt1931 | 891813 | sgt1932 | 891613 |
| 1926-1927 / semolina_pasta / balance | sgt1927 | 878 | sgt1932 | -878 |
| 1926-1927 / semolina_pasta / balance | sgt1928 | 878 | sgt1932 | -878 |
| 1929-1930 / semolina_groats / export | sgt1931 | 13798 | sgt1932 | 13795 |

- Flagged cells: row_realigned: 1, total_mismatch: 5.

  - sgt1922 p.384 1913 1912-1913 / flour / import / quantity / quintals = 596204 (row_realigned)
  - sgt1926 p.416 1917 1916-1917 / maize / balance / quantity / quintals = 16720 (total_mismatch)
  - sgt1929 p.420 1920 1919-1920 / wheat / balance / quantity / quintals = -311374 (total_mismatch)
  - sgt1930 p.426 1921 1920-1921 / wheat / balance / quantity / quintals = 497996 (total_mismatch)
  - sgt1930 p.426 1921 1920-1921 / maize / balance / quantity / quintals = 463985 (total_mismatch)
  - sgt1932 p.421 1927 1926-1927 / semolina_pasta / balance / quantity / quintals = -878 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (37 printings): sgt1914 f187, sgt1915 f156, sgt1915 f156, sgt1916 f163, sgt1916 f163, sgt1917 f168, sgt1917 f168, sgt1918 f160, sgt1918 f160, sgt1919 f182, sgt1919 f182, sgt1920 f197, sgt1920 f197, sgt1921 f203, sgt1921 f203, sgt1922 f408, sgt1922 f409, sgt1923 f898, sgt1923 f899, sgt1924 f1402, sgt1924 f1403, sgt1925 f470, sgt1925 f471, sgt1926 f980, sgt1926 f981, sgt1927 f442, sgt1927 f443, sgt1928 f970, sgt1928 f971, sgt1929 f448, sgt1929 f449, sgt1930 f984, sgt1930 f985, sgt1931 f341, sgt1931 f341, sgt1932 f224, sgt1932 f224.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
