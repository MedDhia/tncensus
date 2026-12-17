# Finances municipales : a) Budget des communes

*Municipal finances: receipts and expenditure of each commune.*

Source: *Statistique générale de la Tunisie*, chapter II *Communes*, editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1914 (`bc6p06z32vj`): p. 34, f40; sgt1915 (`bc6p06xjjwk`): p. 26, f24; sgt1916 (`bc6p06xk9vb`): p. 26, f25; sgt1917 (`bc6p06xm9zn`): p. 28, f25; sgt1918 (`bc6p06xkhhr`): p. 28, f25; sgt1919 (`bc6p06x1hp2`): p. 28, f25; sgt1920 (`bc6p06xn9c2`): p. 28, f26; sgt1921 (`bc6p06x1hnq`): p. 28, f25; sgt1922 (`bpt6k9105649x`): p. 28, f52, p. 29, f53; sgt1923 (`bpt6k9105649x`): p. 28, f530; sgt1924 (`bpt6k9105649x`): p. 28, f1018; sgt1925 (`bpt6k9105650k`): p. 26, f50; sgt1926 (`bpt6k9105650k`): p. 34, f598; sgt1927 (`bpt6k91056510`): p. 34, f62; sgt1928 (`bpt6k91056510`): p. 34, f586; sgt1929 (`bpt6k9105652d`): p. 34, f62; sgt1930 (`bpt6k9105652d`): p. 34, f592; sgt1931 (`bc6p06z32h3`): p. 38, f55, p. 39, f55; sgt1932 (`bc6p06xpg03`): p. 38, f32; sgt1933 (`bc6p06xpt1j`): p. 24, f25; sgt1935 (`bpt6k9105653t`): p. 24, f44, p. 25, f45; sgt1936 (`bpt6k91056547`): p. 19, f30; sgt1937 (`bc6p06xjj40`): p. 19, f12; sgt1938 (`bc6p06xkf8q`): p. 19, f12; sgt1939 (`bpt6k9105739w`): p. 20, f26.

Transcriptions: `../transcribed/communes_<edition>.txt`, section `@budget`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_communes.py build`. Per-check output: `communes_validation.json`.

Rows: 3482. Years: 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938.

Unit: francs (French/Tunisian franc), as printed, centimes kept.

Printed for overlapping five-year windows: each year is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition) and every other printing of the same cell is compared below.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section (`budget`, `property`, `gas`)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: budget year (exercice) / year of the 31 December valuation
- `commune`: commune name exactly as printed in the edition the value is taken from (footnote calls such as `Kram (Le) (1)` kept)
- `measure`: `receipts` (Recettes) or `expenditure` (Dépenses)
- `measure_fr`: column heading as printed
- `value`: francs, centimes kept (two decimals); printed » = 0.00. Gas: consumption in cubic metres (integer), receipts in francs with centimes
- `flag`: empty, `reprint_corrected`, `row_realigned`, `illegible` or `not_applicable` (see below)

Table a) "Budget des communes" of the *Finances municipales* (a two-page spread from sgt1922 to sgt1935, one page in sgt1936 and sgt1939): for every commune, the receipts (*Recettes*) and expenditure (*Dépenses*) of the budget year, for five years (sgt1922–sgt1935) or three years (sgt1936: 1933–1935; sgt1939: 1936–1938). No budget lines are printed, only the two totals per commune. sgt1936 and sgt1939 head the receipts column "Recettes y compris excédents laissés par les exercices antérieurs" (receipts including surpluses carried over from earlier years); the 1933 and 1934 figures are identical in sgt1935 (headed "Recettes") and sgt1936, so the heading changed, not the definition. The printed TOTAUX row is not stored. Printed » is stored as 0.00: it is printed for communes that had no budget yet (e.g. El-Djem, Hadjeb-el-Aïoun, Ksour-Essaf before 1923) or no longer (Kram (Le) from 1926, Pêcherie (La) from 1928) and for the Syndicat in some years.

Years 1931–1932 are printed only in sgt1935 and 1935–1938 only in sgt1936 / sgt1939 (there are no 1931–1934 or 1937–1938 yearbooks in the series).

**Lines printed one row out of place.** (1) In all five printings of 1923 (sgt1923–sgt1927, the same type) the receipts and expenditure from the line of the Syndicat des Communes de la Banlieue Nord de Tunis to the line of Zaghouan belong one line lower: Tozeur's line carries 10.483.423,50 / 7.065.936,84 (Tunis's budget; Tozeur has 125.715 in 1925), Tunis's line 60.716,43, and the line of Zarzis a ». Assigned by content (SHIFT in the script; the stored cells are flagged `row_realigned`): Syndicat 0, Tabarka 76.911,56 / 32.073,33 … Zarzis 42.900,01 / 25.617,81; every moved cell is listed below. (2) sgt1923 and sgt1924 print the 1920 expenditure of Ferryville, Gabès, Gafsa, Ghardimaou, Goulette (La) and Grombalia one line too low (Ferryville », Gabès 208.247,74 …, Grombalia 132.138,19); sgt1922 prints them on their own lines (Ferryville 208.247,74 … Goulette 132.138,19, Grombalia »), which fits the receipts. These six cells are taken from sgt1922 (`reprint_corrected`).

**1931 expenditure** (sgt1935 only): the centimes of the whole column are hidden in the binding (only the first digit of some is visible). The 59 cells are stored with value NA and flag `illegible`; their franc parts, which are legible, are listed below. Check: the franc parts sum to 60.171.942, the printed total is 60.171.965,80 (difference 23,80 for 59 hidden centimes amounts, consistent). In sgt1922 the centimes of the 1919 expenditure are hidden in the same way; 1919 is stored from sgt1923, where they are legible, and only the franc parts of the sgt1922 printing were compared.

Footnotes: sgt1926–sgt1930 "Kram (Le) (1)": (1) *Commune rattachée à celle de la Goulette à dater du 1er juin 1926* (merged with La Goulette from 1 June 1926); sgt1928–sgt1930, Pêcherie (La), 1928 column "(2) »": (2) *Commune rattachée à celle de Bizerte à dater du 1er août 1928*; sgt1935, the 1933 and 1934 expenditure of El-Djem, Kalla-Kebira and M'saken carry "(1)": (1) *Chiffres de 1933* (figures of 1933; El-Djem and Kalla-Kebira 1933 also nearly repeat 1932). sgt1922 prints "Soliman (1)" with no footnote on the page.

Failed total checks (below) were re-read on the images; most are repeated identically in every printing of the year (e.g. 1922 receipts 235.190,61 short of the printed total in all five printings), so they are in the print. No cell could be identified, so none is flagged. Large ones: 1918 receipts (−99.109,90), 1927 receipts (600.090,00; Ebba-Ksour prints receipts 144.669,40 and expenditure 644.386,16 in all four printings), 1929 receipts (409.989,80), 1932–1934 (sgt1935 / sgt1936, e.g. 1934 expenditure −1.125.155,10), 1938 receipts (−300.000).

## Validation

- Checks against printed totals: 253; passed: 59; failed: 194.

Failed checks (printed values kept):

  - sgt1914 p.34 rec_1907: communes vs TOTAUX: cells give 6195380.98, printed 6194314.97 (difference -1066.01)
  - sgt1914 p.34 dep_1907: communes vs TOTAUX: cells give 4723482.16, printed 4723492.16 (difference 10.00)
  - sgt1914 p.34 rec_1908: communes vs TOTAUX: cells give 6598182.35, printed 6597182.08 (difference -1000.27)
  - sgt1914 p.34 dep_1908: communes vs TOTAUX: cells give 4557764.36, printed 4532539.36 (difference -25225.00)
  - sgt1914 p.34 rec_1909: communes vs TOTAUX: cells give 6830206.69, printed 6830153.69 (difference -53.00)
  - sgt1914 p.34 dep_1909: communes vs TOTAUX: cells give 4669935.08, printed 4660974.08 (difference -8961.00)
  - sgt1914 p.34 rec_1910: communes vs TOTAUX: cells give 9787403.33, printed 9786573.03 (difference -830.30)
  - sgt1914 p.34 dep_1910: communes vs TOTAUX: cells give 7991376.49, printed 7991236.39 (difference -140.10)
  - sgt1914 p.34 rec_1911: communes vs TOTAUX: cells give 7621256.76, printed 7630310.14 (difference 9053.38)
  - sgt1914 p.34 dep_1911: communes vs TOTAUX: cells give 5826458.53, printed 5826092.43 (difference -366.10)
  - sgt1914 p.34 rec_1912: communes vs TOTAUX: cells give 8609738.42, printed 8739468.42 (difference 129730.00)
  - sgt1914 p.34 dep_1912: communes vs TOTAUX: cells give 5403484.86, printed 5403514.86 (difference 30.00)
  - sgt1914 p.34 rec_1913: communes vs TOTAUX: cells give 9276122.75, printed 9375142.74 (difference 99019.99)
  - sgt1914 p.34 dep_1913: communes vs TOTAUX: cells give 6125037.15, printed 6125037.66 (difference 0.51)
  - sgt1914 p.34 rec_1914: communes vs TOTAUX: cells give 10960945.62, printed 10869698.56 (difference -91247.06)
  - sgt1914 p.34 dep_1914: communes vs TOTAUX: cells give 7985392.41, printed 7967159.62 (difference -18232.79)
  - sgt1915 p.26 rec_1908: communes vs TOTAUX: cells give 6598182.35, printed 6597182.08 (difference -1000.27)
  - sgt1915 p.26 dep_1908: communes vs TOTAUX: cells give 4557764.36, printed 4532539.36 (difference -25225.00)
  - sgt1915 p.26 rec_1909: communes vs TOTAUX: cells give 6830196.69, printed 6830153.69 (difference -43.00)
  - sgt1915 p.26 dep_1909: communes vs TOTAUX: cells give 4669935.08, printed 4660974.08 (difference -8961.00)
  - sgt1915 p.26 rec_1910: communes vs TOTAUX: cells give 9787383.33, printed 9786573.03 (difference -810.30)
  - sgt1915 p.26 dep_1910: communes vs TOTAUX: cells give 7991376.49, printed 7991236.39 (difference -140.10)
  - sgt1915 p.26 rec_1911: communes vs TOTAUX: cells give 7621256.76, printed 7630310.14 (difference 9053.38)
  - sgt1915 p.26 dep_1911: communes vs TOTAUX: cells give 5856893.68, printed 5826092.43 (difference -30801.25)
  - sgt1915 p.26 rec_1912: communes vs TOTAUX: cells give 8606758.42, printed 8739468.42 (difference 132710.00)
  - sgt1915 p.26 dep_1912: communes vs TOTAUX: cells give 5403484.86, printed 5403514.86 (difference 30.00)
  - sgt1915 p.26 rec_1913: communes vs TOTAUX: cells give 9275814.05, printed 9375142.74 (difference 99328.69)
  - sgt1915 p.26 dep_1913: communes vs TOTAUX: cells give 6125037.15, printed 6125037.66 (difference 0.51)
  - sgt1915 p.26 rec_1914: communes vs TOTAUX: cells give 10960945.62, printed 10869698.56 (difference -91247.06)
  - sgt1915 p.26 dep_1914: communes vs TOTAUX: cells give 7985392.32, printed 7967159.62 (difference -18232.70)
  - sgt1915 p.26 rec_1915: communes vs TOTAUX: cells give 8703406.41, printed 8703405.32 (difference -1.09)
  - sgt1915 p.26 dep_1915: communes vs TOTAUX: cells give 5483002.80, printed 5479527.90 (difference -3474.90)
  - sgt1916 p.26 rec_1912: communes vs TOTAUX: cells give 8709438.42, printed 8709468.42 (difference 30.00)
  - sgt1916 p.26 rec_1913: communes vs TOTAUX: cells give 9275143.08, printed 9375142.74 (difference 99999.66)
  - sgt1916 p.26 dep_1913: communes vs TOTAUX: cells give 6125037.27, printed 6125037.66 (difference 0.39)
  - sgt1916 p.26 rec_1914: communes vs TOTAUX: cells give 10947855.62, printed 10860698.56 (difference -87157.06)
  - sgt1916 p.26 dep_1914: communes vs TOTAUX: cells give 7985092.32, printed 7967159.62 (difference -17932.70)
  - sgt1916 p.26 rec_1915: communes vs TOTAUX: cells give 8703706.41, printed 8703405.32 (difference -301.09)
  - sgt1916 p.26 dep_1915: communes vs TOTAUX: cells give 5483092.80, printed 5479527.90 (difference -3564.90)
  - sgt1916 p.26 rec_1916: communes vs TOTAUX: cells give 9925328.19, printed 9925029.19 (difference -299.00)
  - sgt1917 p.28 rec_1913: communes vs TOTAUX: cells give 9275141.78, printed 9375142.74 (difference 100000.96)
  - sgt1917 p.28 dep_1913: communes vs TOTAUX: cells give 6125037.27, printed 6125037.66 (difference 0.39)
  - sgt1917 p.28 rec_1914: communes vs TOTAUX: cells give 10947855.62, printed 10860698.56 (difference -87157.06)
  - sgt1917 p.28 dep_1914: communes vs TOTAUX: cells give 7985092.32, printed 7967159.62 (difference -17932.70)
  - sgt1917 p.28 rec_1915: communes vs TOTAUX: cells give 8703706.41, printed 8703405.32 (difference -301.09)
  - sgt1917 p.28 dep_1915: communes vs TOTAUX: cells give 5483392.80, printed 5479527.90 (difference -3864.90)
  - sgt1917 p.28 rec_1916: communes vs TOTAUX: cells give 9925329.19, printed 9925029.19 (difference -300.00)
  - sgt1917 p.28 dep_1916: communes vs TOTAUX: cells give 5572576.99, printed 5572576.69 (difference -0.30)
  - sgt1917 p.28 rec_1917: communes vs TOTAUX: cells give 9299238.24, printed 9299337.24 (difference 99.00)
  - sgt1918 p.28 rec_1914: communes vs TOTAUX: cells give 10947855.62, printed 10869698.56 (difference -78157.06)
  - sgt1918 p.28 dep_1914: communes vs TOTAUX: cells give 7985092.41, printed 7967159.62 (difference -17932.79)
  - sgt1918 p.28 rec_1915: communes vs TOTAUX: cells give 8703406.41, printed 8703405.32 (difference -1.09)
  - sgt1918 p.28 dep_1915: franc parts give 5483121.3 (+ up to 37.62 hidden centimes), printed 5479527.9
  - sgt1918 p.28 rec_1916: communes vs TOTAUX: cells give 9934029.21, printed 9925029.19 (difference -9000.02)
  - sgt1918 p.28 dep_1916: communes vs TOTAUX: cells give 5563577.19, printed 5572576.69 (difference 8999.50)
  - sgt1918 p.28 rec_1917: communes vs TOTAUX: cells give 9299238.24, printed 9299337.24 (difference 99.00)
  - sgt1918 p.28 rec_1918: communes vs TOTAUX: cells give 9963031.09, printed 9863021.19 (difference -100009.90)
  - sgt1918 p.28 dep_1918: communes vs TOTAUX: cells give 5119988.20, printed 5118988.23 (difference -999.97)
  - sgt1919 p.28 rec_1915: communes vs TOTAUX: cells give 8703406.41, printed 8703405.32 (difference -1.09)
  - sgt1919 p.28 dep_1915: communes vs TOTAUX: cells give 5483122.80, printed 5479527.90 (difference -3594.90)
  - sgt1919 p.28 rec_1916: communes vs TOTAUX: cells give 9934029.21, printed 9925029.19 (difference -9000.02)
  - sgt1919 p.28 rec_1917: communes vs TOTAUX: cells give 9299238.24, printed 9299337.24 (difference 99.00)
  - sgt1919 p.28 rec_1918: communes vs TOTAUX: cells give 9962131.09, printed 9863021.19 (difference -99109.90)
  - sgt1919 p.28 dep_1918: communes vs TOTAUX: cells give 5119988.18, printed 5118988.23 (difference -999.95)
  - sgt1919 p.28 rec_1919: communes vs TOTAUX: cells give 11748107.25, printed 11775107.15 (difference 26999.90)
  - sgt1919 p.28 dep_1919: communes vs TOTAUX: cells give 6558935.06, printed 6579955.01 (difference 21019.95)
  - sgt1920 p.28 rec_1916: communes vs TOTAUX: cells give 9934029.21, printed 9925029.19 (difference -9000.02)
  - sgt1920 p.28 dep_1916: communes vs TOTAUX: cells give 5540576.72, printed 5572576.69 (difference 31999.97)
  - sgt1920 p.28 rec_1917: communes vs TOTAUX: cells give 9299238.24, printed 9299337.24 (difference 99.00)
  - sgt1920 p.28 rec_1918: communes vs TOTAUX: cells give 9962131.09, printed 9863021.19 (difference -99109.90)
  - sgt1920 p.28 dep_1918: communes vs TOTAUX: cells give 5119988.18, printed 5118988.23 (difference -999.95)
  - sgt1920 p.28 rec_1919: communes vs TOTAUX: cells give 11748107.25, printed 11775107.15 (difference 26999.90)
  - sgt1920 p.28 dep_1919: communes vs TOTAUX: cells give 6558935.06, printed 6579955.01 (difference 21019.95)
  - sgt1921 p.28 rec_1917: communes vs TOTAUX: cells give 9299238.24, printed 9299337.24 (difference 99.00)
  - sgt1921 p.28 rec_1918: communes vs TOTAUX: cells give 9962131.09, printed 9863021.19 (difference -99109.90)
  - sgt1921 p.28 dep_1918: communes vs TOTAUX: cells give 5119988.18, printed 5118988.23 (difference -999.95)
  - sgt1921 p.28 rec_1919: communes vs TOTAUX: cells give 11748107.25, printed 11775107.15 (difference 26999.90)
  - sgt1921 p.28 dep_1919: communes vs TOTAUX: cells give 6558935.06, printed 6579955.01 (difference 21019.95)
  - sgt1921 p.28 rec_1921: communes vs TOTAUX: cells give 17973097.96, printed 17973097.36 (difference -0.60)
  - sgt1922 p.28 rec_1918: communes vs TOTAUX: cells give 9962131.09, printed 9863021.19 (difference -99109.90)
  - sgt1922 p.28 dep_1918: communes vs TOTAUX: cells give 5149988.18, printed 5118988.23 (difference -30999.95)
  - sgt1922 p.28 rec_1919: communes vs TOTAUX: cells give 11748107.25, printed 11775107.15 (difference 26999.90)
  - sgt1922 p.28 dep_1919: franc parts give 6558917 (+ up to 39.60 hidden centimes), printed 6579955
  - sgt1922 p.29 rec_1921: communes vs TOTAUX: cells give 17973097.96, printed 17973097.36 (difference -0.60)
  - sgt1922 p.29 rec_1922: communes vs TOTAUX: cells give 24572043.42, printed 24807234.03 (difference 235190.61)
  - sgt1922 p.29 dep_1922: communes vs TOTAUX: cells give 17252004.11, printed 17233770.52 (difference -18233.59)
  - sgt1923 p.28 rec_1919: communes vs TOTAUX: cells give 11748107.25, printed 11775107.15 (difference 26999.90)
  - sgt1923 p.28 dep_1919: communes vs TOTAUX: cells give 6558934.91, printed 6579955.01 (difference 21020.10)
  - sgt1923 p.29 rec_1921: communes vs TOTAUX: cells give 17973097.96, printed 17973097.36 (difference -0.60)
  - sgt1923 p.29 rec_1922: communes vs TOTAUX: cells give 24572043.42, printed 24807234.03 (difference 235190.61)
  - sgt1923 p.29 dep_1922: communes vs TOTAUX: cells give 17252004.11, printed 17233770.52 (difference -18233.59)
  - sgt1923 p.29 rec_1923: communes vs TOTAUX: cells give 23903858.14, printed 23903857.34 (difference -0.80)
  - sgt1923 p.29 dep_1923: communes vs TOTAUX: cells give 13860466.28, printed 13861367.28 (difference 901.00)
  - sgt1924 p.28 rec_1921: communes vs TOTAUX: cells give 17973097.96, printed 17973097.36 (difference -0.60)
  - sgt1924 p.29 rec_1922: communes vs TOTAUX: cells give 24572043.42, printed 24807234.03 (difference 235190.61)
  - sgt1924 p.29 dep_1922: communes vs TOTAUX: cells give 17252004.11, printed 17233770.52 (difference -18233.59)
  - sgt1924 p.29 rec_1923: communes vs TOTAUX: cells give 23903858.14, printed 23903857.34 (difference -0.80)
  - sgt1924 p.29 dep_1923: communes vs TOTAUX: cells give 13860466.28, printed 13861367.28 (difference 901.00)
  - sgt1924 p.29 dep_1924: communes vs TOTAUX: cells give 23510909.10, printed 23510914.10 (difference 5.00)
  - sgt1925 p.26 rec_1921: communes vs TOTAUX: cells give 17973097.96, printed 17973097.36 (difference -0.60)
  - sgt1925 p.26 rec_1922: communes vs TOTAUX: cells give 24572043.42, printed 24807234.03 (difference 235190.61)
  - sgt1925 p.26 dep_1922: communes vs TOTAUX: cells give 17252004.11, printed 17233770.52 (difference -18233.59)
  - sgt1925 p.27 rec_1923: communes vs TOTAUX: cells give 23903858.14, printed 23903857.34 (difference -0.80)
  - sgt1925 p.27 dep_1923: communes vs TOTAUX: cells give 13860466.28, printed 13861367.28 (difference 901.00)
  - sgt1925 p.27 dep_1924: communes vs TOTAUX: cells give 23510909.10, printed 23510914.10 (difference 5.00)
  - sgt1925 p.27 rec_1925: communes vs TOTAUX: cells give 35195852.51, printed 35195852.50 (difference -0.01)
  - sgt1926 p.34 rec_1922: communes vs TOTAUX: cells give 24572043.42, printed 24807234.03 (difference 235190.61)
  - sgt1926 p.34 dep_1922: communes vs TOTAUX: cells give 17252004.11, printed 17233770.52 (difference -18233.59)
  - sgt1926 p.34 rec_1923: communes vs TOTAUX: cells give 23903858.14, printed 23903857.34 (difference -0.80)
  - sgt1926 p.34 dep_1923: communes vs TOTAUX: cells give 13860466.28, printed 13861367.28 (difference 901.00)
  - sgt1926 p.35 dep_1924: communes vs TOTAUX: cells give 23510909.10, printed 23510914.10 (difference 5.00)
  - sgt1926 p.35 rec_1925: communes vs TOTAUX: cells give 35195852.51, printed 35195852.50 (difference -0.01)
  - sgt1927 p.34 rec_1923: communes vs TOTAUX: cells give 23903858.14, printed 23903857.34 (difference -0.80)
  - sgt1927 p.34 dep_1923: communes vs TOTAUX: cells give 13860466.28, printed 13861367.28 (difference 901.00)
  - sgt1927 p.34 dep_1924: communes vs TOTAUX: cells give 23510909.10, printed 23510914.10 (difference 5.00)
  - sgt1927 p.35 rec_1925: communes vs TOTAUX: cells give 35195852.51, printed 35195852.50 (difference -0.01)
  - sgt1927 p.35 rec_1927: communes vs TOTAUX: cells give 50416493.11, printed 51016583.11 (difference 600090.00)
  - sgt1927 p.35 dep_1927: communes vs TOTAUX: cells give 36591477.02, printed 36591472.02 (difference -5.00)
  - sgt1928 p.34 dep_1924: communes vs TOTAUX: cells give 23510909.10, printed 23510914.10 (difference 5.00)
  - sgt1928 p.34 rec_1925: communes vs TOTAUX: cells give 35195852.51, printed 35195852.50 (difference -0.01)
  - sgt1928 p.35 rec_1927: communes vs TOTAUX: cells give 50416493.11, printed 51016583.11 (difference 600090.00)
  - sgt1928 p.35 dep_1927: communes vs TOTAUX: cells give 36591477.02, printed 36591472.02 (difference -5.00)
  - sgt1928 p.35 rec_1928: communes vs TOTAUX: cells give 58033203.44, printed 58039203.44 (difference 6000.00)
  - sgt1928 p.35 dep_1928: communes vs TOTAUX: cells give 42593020.38, printed 42594020.28 (difference 999.90)
  - sgt1929 p.34 rec_1925: communes vs TOTAUX: cells give 35195852.51, printed 35195852.50 (difference -0.01)
  - sgt1929 p.35 rec_1927: communes vs TOTAUX: cells give 50416493.11, printed 51016583.11 (difference 600090.00)
  - sgt1929 p.35 dep_1927: communes vs TOTAUX: cells give 36591477.02, printed 36591472.02 (difference -5.00)
  - sgt1929 p.35 rec_1928: communes vs TOTAUX: cells give 58033203.44, printed 58039203.44 (difference 6000.00)
  - sgt1929 p.35 dep_1928: communes vs TOTAUX: cells give 42593020.38, printed 42594020.28 (difference 999.90)
  - sgt1929 p.35 rec_1929: communes vs TOTAUX: cells give 71176039.09, printed 71586028.89 (difference 409989.80)
  - sgt1929 p.35 dep_1929: communes vs TOTAUX: cells give 47136394.38, printed 47136394.40 (difference 0.02)
  - sgt1930 p.34 rec_1927: communes vs TOTAUX: cells give 50416493.11, printed 51016583.11 (difference 600090.00)
  - sgt1930 p.34 dep_1927: communes vs TOTAUX: cells give 36591477.02, printed 36591472.02 (difference -5.00)
  - sgt1930 p.35 rec_1928: communes vs TOTAUX: cells give 58033203.44, printed 58039203.44 (difference 6000.00)
  - sgt1930 p.35 dep_1928: communes vs TOTAUX: cells give 42593020.38, printed 42594020.28 (difference 999.90)
  - sgt1930 p.35 rec_1929: communes vs TOTAUX: cells give 71176039.09, printed 71586028.89 (difference 409989.80)
  - sgt1930 p.35 dep_1929: communes vs TOTAUX: cells give 47136394.38, printed 47136394.40 (difference 0.02)
  - sgt1931 p.38 rec_1927: communes vs TOTAUX: cells give 50416493.11, printed 51016583.11 (difference 600090.00)
  - sgt1931 p.38 dep_1927: communes vs TOTAUX: cells give 36591476.92, printed 36591472.02 (difference -4.90)
  - sgt1931 p.38 rec_1928: communes vs TOTAUX: cells give 58033203.44, printed 58039203.44 (difference 6000.00)
  - sgt1931 p.38 dep_1928: communes vs TOTAUX: cells give 42593020.38, printed 42594020.28 (difference 999.90)
  - sgt1931 p.39 rec_1929: communes vs TOTAUX: cells give 71176039.09, printed 71586028.89 (difference 409989.80)
  - sgt1931 p.39 dep_1929: communes vs TOTAUX: cells give 47136394.38, printed 47136394.40 (difference 0.02)
  - sgt1931 p.39 rec_1931: communes vs TOTAUX: cells give 88794005.65, printed 88984491.08 (difference 190485.43)
  - sgt1931 p.39 dep_1931: communes vs TOTAUX: cells give 60203987.79, printed 60171965.80 (difference -32021.99)
  - sgt1932 p.38 rec_1928: communes vs TOTAUX: cells give 58033203.44, printed 58039203.44 (difference 6000.00)
  - sgt1932 p.38 dep_1928: communes vs TOTAUX: cells give 42593020.41, printed 42594020.28 (difference 999.87)
  - sgt1932 p.38 rec_1929: communes vs TOTAUX: cells give 71176039.09, printed 71586028.89 (difference 409989.80)
  - sgt1932 p.38 dep_1929: franc parts give 47128157 (+ up to 58.41 hidden centimes), printed 47136
  - sgt1932 p.39 rec_1930: communes vs TOTAUX: cells give 104036058.24, printed 104036058.26 (difference 0.02)
  - sgt1932 p.39 dep_1930: communes vs TOTAUX: cells give 77260964.29, printed 77266954.29 (difference 5990.00)
  - sgt1932 p.39 rec_1931: communes vs TOTAUX: cells give 88964491.30, printed 88964491.08 (difference -0.22)
  - sgt1932 p.39 dep_1931: communes vs TOTAUX: cells give 60246074.11, printed 60171965.80 (difference -74108.31)
  - sgt1932 p.39 rec_1932: communes vs TOTAUX: cells give 97983986.06, printed 97935564.52 (difference -48421.54)
  - sgt1932 p.39 dep_1932: communes vs TOTAUX: cells give 62807745.61, printed 63346533.74 (difference 538788.13)
  - sgt1933 p.24 rec_1929: communes vs TOTAUX: cells give 71176039.09, printed 71586028.89 (difference 409989.80)
  - sgt1933 p.24 dep_1929: communes vs TOTAUX: cells give 47136394.38, printed 47136394.40 (difference 0.02)
  - sgt1933 p.24 dep_1930: communes vs TOTAUX: cells give 77266926, printed 77266954 (difference 28)
  - sgt1933 p.25 rec_1931: communes vs TOTAUX: cells give 88691768.96, printed 88964491.08 (difference 272722.12)
  - sgt1933 p.25 dep_1931: communes vs TOTAUX: cells give 60024954.29, printed 60171965.80 (difference 147011.51)
  - sgt1933 p.25 rec_1932: communes vs TOTAUX: cells give 97657176.75, printed 97935564.52 (difference 278387.77)
  - sgt1933 p.25 dep_1932: communes vs TOTAUX: cells give 62633442.21, printed 63346533.74 (difference 713091.53)
  - sgt1933 p.25 rec_1933: communes vs TOTAUX: cells give 119540950.99, printed 120462324.53 (difference 921373.54)
  - sgt1933 p.25 dep_1933: communes vs TOTAUX: cells give 67272514.39, printed 67494607.09 (difference 222092.70)
  - sgt1934 p.24 dep_1931: communes vs TOTAUX: cells give 60171942, printed 60171965 (difference 23)
  - sgt1934 p.25 rec_1932: communes vs TOTAUX: cells give 97657176.75, printed 97935564.52 (difference 278387.77)
  - sgt1934 p.25 dep_1932: communes vs TOTAUX: cells give 62633442.21, printed 63346533.74 (difference 713091.53)
  - sgt1934 p.25 rec_1933: communes vs TOTAUX: cells give 119540950.99, printed 120462324.53 (difference 921373.54)
  - sgt1934 p.25 dep_1933: communes vs TOTAUX: cells give 67272514.39, printed 67494607.09 (difference 222092.70)
  - sgt1934 p.25 rec_1934: communes vs TOTAUX: cells give 118690154.83, printed 118937645.31 (difference 247490.48)
  - sgt1934 p.25 dep_1934: communes vs TOTAUX: cells give 67464787.66, printed 66514834.18 (difference -949953.48)
  - sgt1935 p.25 rec_1932: communes vs TOTAUX: cells give 97909613.81, printed 97935564.52 (difference 25950.71)
  - sgt1935 p.25 dep_1932: communes vs TOTAUX: cells give 62790526.74, printed 63346533.74 (difference 556007.00)
  - sgt1935 p.25 rec_1933: communes vs TOTAUX: cells give 119861744.24, printed 120462324.53 (difference 600580.29)
  - sgt1935 p.25 dep_1933: communes vs TOTAUX: cells give 67414606.94, printed 67494607.09 (difference 80000.15)
  - sgt1935 p.25 rec_1934: communes vs TOTAUX: cells give 118985646.21, printed 118937645.31 (difference -48000.90)
  - sgt1935 p.25 dep_1934: communes vs TOTAUX: cells give 67639989.28, printed 66514834.18 (difference -1125155.10)
  - sgt1936 p.19 rec_1933: communes vs TOTAUX: cells give 119861744.24, printed 120462324.53 (difference 600580.29)
  - sgt1936 p.19 dep_1933: communes vs TOTAUX: cells give 67414606.94, printed 67494607.09 (difference 80000.15)
  - sgt1936 p.19 rec_1934: communes vs TOTAUX: cells give 118985646.21, printed 118937645.31 (difference -48000.90)
  - sgt1936 p.19 dep_1934: communes vs TOTAUX: cells give 67639989.28, printed 66514834.18 (difference -1125155.10)
  - sgt1937 p.19 rec_1934: communes vs TOTAUX: cells give 118985646.21, printed 118937645.31 (difference -48000.90)
  - sgt1937 p.19 dep_1934: communes vs TOTAUX: cells give 67639989.67, printed 66514834.18 (difference -1125155.49)
  - sgt1937 p.19 rec_1935: communes vs TOTAUX: cells give 114380779.84, printed 114380779.79 (difference -0.05)
  - sgt1937 p.19 rec_1936: communes vs TOTAUX: cells give 112331081.45, printed 112281081.45 (difference -50000.00)
  - sgt1937 p.19 dep_1936: communes vs TOTAUX: cells give 66882706.96, printed 66882705.96 (difference -1.00)
  - sgt1938 p.19 rec_1935: communes vs TOTAUX: cells give 114380779.84, printed 114380779.79 (difference -0.05)
  - sgt1938 p.19 rec_1936: communes vs TOTAUX: cells give 112331081.45, printed 112281081.45 (difference -50000.00)
  - sgt1938 p.19 dep_1936: communes vs TOTAUX: cells give 66882706.96, printed 66882705.96 (difference -1.00)
  - sgt1938 p.19 rec_1937: communes vs TOTAUX: cells give 115351984.32, printed 115349984.32 (difference -2000.00)
  - sgt1939 p.20 dep_1936: communes vs TOTAUX: cells give 66882706.96, printed 66882705.96 (difference -1.00)
  - sgt1939 p.20 rec_1937: communes vs TOTAUX: cells give 115349984.81, printed 115349984.32 (difference -0.49)
  - sgt1939 p.20 rec_1938: communes vs TOTAUX: cells give 117541294.62, printed 117241294.62 (difference -300000.00)
  - sgt1939 p.20 dep_1938: communes vs TOTAUX: cells give 88819091.39, printed 88819085.39 (difference -6.00)

- Overlapping printings: 10067 cell comparisons between editions; 351 differences.

| year | commune | column | edition | printed | latest edition | printed |
|---|---|---|---|---|---|---|
| 1909 | Nabeul | rec | sgt1914 | 47392.92 | sgt1915 | 47332.92 |
| 1909 | Téboursouk | rec | sgt1914 | 26035.90 | sgt1915 | 26085.90 |
| 1910 | Philippe-Thomas | rec | sgt1914 | 9039.78 | sgt1915 | 9019.78 |
| 1911 | El-Ariana | dep | sgt1914 | 7403.18 | sgt1915 | 8838.33 |
| 1911 | Maxula-Radès | dep | sgt1914 | 16404.59 | sgt1915 | 46404.59 |
| 1911 | Sousse | dep | sgt1914 | 616439.87 | sgt1915 | 615439.87 |
| 1912 | Kairouan | rec | sgt1914 | 252506.52 | sgt1916 | 352506.52 |
| 1912 | Kairouan | rec | sgt1915 | 252506.52 | sgt1916 | 352506.52 |
| 1912 | Souk-El-Khémis | rec | sgt1914 | 66418.68 | sgt1915 | 63418.68 |
| 1912 | Sousse | rec | sgt1915 | 497586.77 | sgt1916 | 497566.77 |
| 1912 | Tunis | dep | sgt1914 | 3174058.50 | sgt1916 | 3174088.50 |
| 1912 | Tunis | dep | sgt1915 | 3174058.50 | sgt1916 | 3174088.50 |
| 1913 | Kef (Le) | rec | sgt1915 | 40878.45 | sgt1917 | 40878.15 |
| 1913 | Maxula-Radès | dep | sgt1914 | 53652.90 | sgt1917 | 53652.99 |
| 1913 | Maxula-Radès | dep | sgt1915 | 53652.90 | sgt1917 | 53652.99 |
| 1913 | Philippe-Thomas | rec | sgt1915 | 15558.94 | sgt1917 | 15858.94 |
| 1913 | Saint-Germain | rec | sgt1914 | 10926.26 | sgt1917 | 10925.26 |
| 1913 | Saint-Germain | rec | sgt1915 | 10921.26 | sgt1917 | 10925.26 |
| 1913 | Saint-Germain | rec | sgt1916 | 10926.26 | sgt1917 | 10925.26 |
| 1913 | Sidi-Bou-Saïd | dep | sgt1914 | 8473.33 | sgt1916 | 8473.36 |
| 1913 | Sidi-Bou-Saïd | dep | sgt1915 | 8473.33 | sgt1916 | 8473.36 |
| 1913 | Téboursouk | rec | sgt1914 | 30854.61 | sgt1917 | 30864.61 |
| 1913 | Téboursouk | rec | sgt1915 | 30854.61 | sgt1917 | 30864.61 |
| 1913 | Tozeur | rec | sgt1914 | 21945.72 | sgt1917 | 20945.72 |
| 1913 | Tozeur | rec | sgt1915 | 21945.72 | sgt1917 | 20945.72 |
| 1913 | Tunis | rec | sgt1914 | 4616440.18 | sgt1917 | 4616449.18 |
| 1913 | Tunis | rec | sgt1915 | 4616440.18 | sgt1917 | 4616449.18 |
| 1913 | Tunis | rec | sgt1916 | 4616449.48 | sgt1917 | 4616449.18 |
| 1913 | Zaghouan | rec | sgt1914 | 14825.11 | sgt1917 | 14826.11 |
| 1913 | Zaghouan | rec | sgt1915 | 14821.11 | sgt1917 | 14826.11 |
| 1913 | Zarzis | rec | sgt1914 | 19474.63 | sgt1917 | 19474.66 |
| 1913 | Zarzis | rec | sgt1915 | 19474.63 | sgt1917 | 19474.66 |
| 1914 | Gabès | rec | sgt1914 | 99811.47 | sgt1918 | 90811.47 |
| 1914 | Gabès | rec | sgt1915 | 99811.47 | sgt1918 | 90811.47 |
| 1914 | Mahdia | dep | sgt1914 | 41437.81 | sgt1918 | 41137.81 |
| 1914 | Mahdia | dep | sgt1915 | 41437.81 | sgt1918 | 41137.81 |
| 1914 | Mahdia | rec | sgt1914 | 59980.91 | sgt1918 | 50980.91 |
| 1914 | Mahdia | rec | sgt1915 | 59980.91 | sgt1918 | 50980.91 |
| 1914 | Maxula-Radès | rec | sgt1914 | 33182.06 | sgt1918 | 38182.06 |
| 1914 | Maxula-Radès | rec | sgt1915 | 33182.06 | sgt1918 | 38182.06 |
| 1914 | Monastir | dep | sgt1915 | 31853.13 | sgt1918 | 39767.69 |
| 1914 | Monastir | dep | sgt1916 | 39767.60 | sgt1918 | 39767.69 |
| 1914 | Monastir | dep | sgt1917 | 39767.60 | sgt1918 | 39767.69 |
| 1914 | Souk-El-Arba | dep | sgt1915 | 39767.60 | sgt1918 | 31853.13 |
| 1914 | Tozeur | rec | sgt1914 | 30893.23 | sgt1918 | 30803.23 |
| 1914 | Tozeur | rec | sgt1915 | 30893.23 | sgt1918 | 30803.23 |
| 1915 | Gabès | dep | sgt1915 | 36006.21 | sgt1919 | 36096.21 |
| 1915 | Ghardimaou | rec | sgt1916 | 7474.46 | sgt1919 | 7174.46 |
| 1915 | Ghardimaou | rec | sgt1917 | 7474.46 | sgt1919 | 7174.46 |
| 1915 | Nabeul | dep | sgt1915 | 40465.92 | sgt1919 | 40495.92 |
| 1915 | Nabeul | dep | sgt1916 | 40465.92 | sgt1919 | 40495.92 |
| 1915 | Nabeul | dep | sgt1917 | 40465.92 | sgt1919 | 40495.92 |
| 1915 | Zarzis | dep | sgt1917 | 11497.76 | sgt1919 | 11197.76 |
| 1916 | Bardo (Le) | rec | sgt1916 | 11493.48 | sgt1920 | 11193.48 |
| 1916 | Bardo (Le) | rec | sgt1917 | 11493.48 | sgt1920 | 11193.48 |
| 1916 | Kairouan | dep | sgt1918 | 138968.69 | sgt1920 | 138968.09 |
| 1916 | Kef (Le) | dep | sgt1916 | 50147.81 | sgt1920 | 50147.84 |
| 1916 | Kef (Le) | dep | sgt1917 | 50147.81 | sgt1920 | 50147.84 |
| 1916 | Kef (Le) | dep | sgt1918 | 50147.81 | sgt1920 | 50147.84 |
| 1916 | Nabeul | rec | sgt1916 | 60063.86 | sgt1920 | 69063.86 |
| 1916 | Nabeul | rec | sgt1917 | 60063.86 | sgt1920 | 69063.86 |
| 1916 | Philippe-Thomas | rec | sgt1916 | 15489.46 | sgt1920 | 15489.48 |
| 1916 | Philippe-Thomas | rec | sgt1917 | 15489.46 | sgt1920 | 15489.48 |
| 1916 | Sfax | dep | sgt1916 | 1789018.47 | sgt1920 | 1780018.47 |
| 1916 | Sfax | dep | sgt1917 | 1789018.47 | sgt1920 | 1780018.47 |
| 1916 | Tébourba | dep | sgt1917 | 25923.50 | sgt1920 | 2923.50 |
| 1916 | Tébourba | dep | sgt1918 | 25923.50 | sgt1920 | 2923.50 |
| 1916 | Souk-El-Khemis | dep | sgt1918 | 15158.47 | sgt1920 | 15158.57 |
| 1916 | Souk-El-Khemis | rec | sgt1916 | 23105.24 | sgt1920 | 23106.24 |
| 1916 | Ariana (El) | dep | sgt1917 | 10913.46 | sgt1920 | 10913.16 |
| 1918 | Ghardimaou | rec | sgt1918 | 10953.80 | sgt1922 | 10053.80 |
| 1918 | Mahdia | dep | sgt1918 | 37178.95 | sgt1922 | 37178.93 |
| 1918 | Souk-el-Khemis | dep | sgt1921 | 10845.98 | sgt1922 | 40845.98 |
| 1919 | Ghardimaou | dep | sgt1919 | 6105.65 | sgt1923 | 6105.50 |
| 1919 | Ghardimaou | dep | sgt1920 | 6105.65 | sgt1923 | 6105.50 |
| 1919 | Ghardimaou | dep | sgt1921 | 6105.65 | sgt1923 | 6105.50 |
| 1920 | Ben-Gardane | dep | sgt1920 | 178384.57 | sgt1924 | 16943.03 |
| 1920 | Ben-Gardane | dep | sgt1921 | 178384.57 | sgt1924 | 16943.03 |
| 1920 | Ben-Gardane | rec | sgt1920 | 420433.81 | sgt1924 | 34447.54 |
| 1920 | Ben-Gardane | rec | sgt1921 | 420433.81 | sgt1924 | 34447.54 |
| 1920 | Bizerte | dep | sgt1920 | 16943.03 | sgt1924 | 178384.57 |
| 1920 | Bizerte | dep | sgt1921 | 16943.03 | sgt1924 | 178384.57 |
| 1920 | Bizerte | rec | sgt1920 | 34447.54 | sgt1924 | 420433.81 |
| 1920 | Bizerte | rec | sgt1921 | 34447.54 | sgt1924 | 420433.81 |
| 1920 | Ferryville | dep | sgt1920 | 208247.74 | sgt1924 | 0 |
| 1920 | Ferryville | dep | sgt1921 | 208247.74 | sgt1924 | 0 |
| 1920 | Ferryville | dep | sgt1922 | 208247.74 | sgt1924 | 0 |
| 1920 | Gabès | dep | sgt1920 | 117620.19 | sgt1924 | 208247.74 |
| 1920 | Gabès | dep | sgt1921 | 117620.19 | sgt1924 | 208247.74 |
| 1920 | Gabès | dep | sgt1922 | 117620.19 | sgt1924 | 208247.74 |
| 1920 | Gafsa | dep | sgt1920 | 45038.99 | sgt1924 | 117620.19 |
| 1920 | Gafsa | dep | sgt1921 | 45038.99 | sgt1924 | 117620.19 |
| 1920 | Gafsa | dep | sgt1922 | 45038.99 | sgt1924 | 117620.19 |
| 1920 | Ghardimaou | dep | sgt1920 | 8022.53 | sgt1924 | 45038.99 |
| 1920 | Ghardimaou | dep | sgt1921 | 8022.53 | sgt1924 | 45038.99 |
| 1920 | Ghardimaou | dep | sgt1922 | 8022.53 | sgt1924 | 45038.99 |
| 1920 | Goulette (La) | dep | sgt1920 | 132138.19 | sgt1924 | 8022.53 |
| 1920 | Goulette (La) | dep | sgt1921 | 132138.19 | sgt1924 | 8022.53 |
| 1920 | Goulette (La) | dep | sgt1922 | 132138.19 | sgt1924 | 8022.53 |
| 1920 | Grombalia | dep | sgt1921 | 0 | sgt1924 | 132138.19 |
| 1920 | Grombalia | dep | sgt1922 | 0 | sgt1924 | 132138.19 |
| 1927 | Feriana | dep | sgt1927 | 7351.32 | sgt1931 | 7351.22 |
| 1927 | Feriana | dep | sgt1928 | 7351.32 | sgt1931 | 7351.22 |
| 1927 | Feriana | dep | sgt1929 | 7351.32 | sgt1931 | 7351.22 |
| 1927 | Feriana | dep | sgt1930 | 7351.32 | sgt1931 | 7351.22 |
| 1928 | Marsa (La) | dep | sgt1928 | 391645.01 | sgt1932 | 391645.04 |
| 1928 | Marsa (La) | dep | sgt1929 | 391645.01 | sgt1932 | 391645.04 |
| 1928 | Marsa (La) | dep | sgt1930 | 391645.01 | sgt1932 | 391645.04 |
| 1928 | Marsa (La) | dep | sgt1931 | 391645.01 | sgt1932 | 391645.04 |
| 1929 | Aïn-Draham | dep | sgt1932 | 40878.? | sgt1933 | 40873.83 |
| 1929 | Béja | dep | sgt1932 | 1043490.? | sgt1933 | 1043426.91 |
| 1929 | Ben-Gardane | dep | sgt1932 | 52305.? | sgt1933 | 52303.64 |
| 1929 | Bizerte | dep | sgt1932 | 1504338.? | sgt1933 | 1504335.04 |
| 1929 | Djerba | dep | sgt1932 | 200138.? | sgt1933 | 200121.50 |
| 1929 | Ferryville | dep | sgt1932 | 525686.? | sgt1933 | 525680.16 |
| 1929 | Gafsa | dep | sgt1932 | 162880.? | sgt1933 | 162882.53 |
| 1929 | Goulette (La) | dep | sgt1932 | 2008360.? | sgt1933 | 2008363.98 |
| 1929 | Kairouan | dep | sgt1932 | 781775.? | sgt1933 | 781733.66 |
| 1929 | Kef (Le) | dep | sgt1932 | 292108.? | sgt1933 | 292100.16 |
| 1929 | Mahdia | dep | sgt1932 | 350966.? | sgt1933 | 350900.47 |
| 1929 | Marsa (La) | dep | sgt1932 | 492684.? | sgt1933 | 492686.19 |
| 1929 | Maxula-Radès | dep | sgt1932 | 194901.? | sgt1933 | 194905.70 |
| 1929 | Médenine | dep | sgt1932 | 73967.? | sgt1933 | 73963.21 |
| 1929 | Monastir | dep | sgt1932 | 161473.? | sgt1933 | 161477.14 |
| 1929 | Nabeul | dep | sgt1932 | 297914.? | sgt1933 | 297219.38 |
| 1929 | Philippe-Thomas | dep | sgt1932 | 11906.? | sgt1933 | 11943.74 |
| 1929 | Sfax | dep | sgt1932 | 3337371.? | sgt1933 | 3337379.24 |
| 1929 | Sousse | dep | sgt1932 | 2060650.? | sgt1933 | 2060697.10 |
| 1929 | Tabarka | dep | sgt1932 | 54855.? | sgt1933 | 54684.85 |
| 1929 | Thala | dep | sgt1932 | 45324.? | sgt1933 | 45328.82 |
| 1929 | Tozeur | dep | sgt1932 | 66097.? | sgt1933 | 66085.46 |
| 1929 | Tunis | dep | sgt1932 | 28402546.? | sgt1933 | 28402574.62 |
| 1929 | Zaghouan | dep | sgt1932 | 79092.? | sgt1933 | 79035.09 |
| 1929 | Zarzis | dep | sgt1932 | 74797.? | sgt1933 | 74709.88 |
| 1929 | Medjez-el-Bab | dep | sgt1932 | 224087.? | sgt1933 | 224081.12 |
| 1929 | Sidi-bou-Saïd | dep | sgt1932 | 138834.? | sgt1933 | 138827.42 |
| 1929 | Carthage | dep | sgt1932 | 248394.? | sgt1933 | 248383.47 |
| 1929 | Souk-el-Arba | dep | sgt1932 | 255464.? | sgt1933 | 255430.68 |
| 1929 | Nefta | dep | sgt1932 | 109356.? | sgt1933 | 109286.11 |
| 1929 | Syndicat des Communes de la Banlieue Nord de Tunis | dep | sgt1932 | 2418.? | sgt1933 | 2411.02 |
| 1929 | Ebba-Ksour | dep | sgt1932 | 193788.? | sgt1933 | 193782.52 |
| 1929 | Grombalia | dep | sgt1932 | 42473.? | sgt1933 | 42475.67 |
| 1929 | Hamma de Gabès (El) | dep | sgt1932 | 39483.? | sgt1933 | 32482.29 |
| 1929 | Kalaa-Kebira | dep | sgt1932 | 77867.? | sgt1933 | 77869.57 |
| 1929 | Maharès | dep | sgt1932 | 17990.? | sgt1933 | 17258.90 |
| 1929 | Menzel-bou-Zelfa | dep | sgt1932 | 59792.? | sgt1933 | 59794.30 |
| 1929 | Menzel-Temime | dep | sgt1932 | 103594.? | sgt1933 | 103534.14 |
| 1929 | Moknine | dep | sgt1932 | 141143.? | sgt1933 | 141140.57 |
| 1929 | M'saken | dep | sgt1932 | 200585.? | sgt1933 | 200382.96 |
| 1929 | Soliman | dep | sgt1932 | 69943.? | sgt1933 | 69914.72 |
| 1929 | Souk-el-Khemis | dep | sgt1932 | 157342.? | sgt1933 | 157344.30 |
| 1929 | Tatahouine | dep | sgt1932 | 82765.? | sgt1933 | 82705.27 |
| 1929 | Tebourba | dep | sgt1932 | 74157.? | sgt1933 | 74138.63 |
| 1929 | Teboursouk | dep | sgt1932 | 91032.? | sgt1933 | 91463.04 |
| 1929 | El-Djem | dep | sgt1932 | 63083.? | sgt1933 | 63088.50 |
| 1929 | Hadjeb-el-Aïoun | dep | sgt1932 | 47388.? | sgt1933 | 47359.13 |
| 1929 | Ksour-Essaf | dep | sgt1932 | 52572.? | sgt1933 | 52577.88 |
| 1929 | Sbeïtla | dep | sgt1932 | 9685.? | sgt1933 | 26823.10 |
| 1930 | Aïn-Draham | dep | sgt1933 | 22027 | sgt1935 | 22027.45 |
| 1930 | Bardo (Le) | dep | sgt1933 | 30428 | sgt1935 | 30428.10 |
| 1930 | Béja | dep | sgt1933 | 666935 | sgt1935 | 666935.84 |
| 1930 | Ben-Gardane | dep | sgt1933 | 67379 | sgt1935 | 67379.45 |
| 1930 | Bizerte | dep | sgt1933 | 1808743 | sgt1935 | 1808743.52 |
| 1930 | Djerba | dep | sgt1933 | 215481 | sgt1935 | 215481.25 |
| 1930 | Ferryville | dep | sgt1933 | 725774 | sgt1935 | 725774.52 |
| 1930 | Gabès | dep | sgt1933 | 577123 | sgt1935 | 577123.14 |
| 1930 | Gafsa | dep | sgt1933 | 212577 | sgt1935 | 212577.16 |
| 1930 | Ghardimaou | dep | sgt1933 | 91839 | sgt1935 | 91839.55 |
| 1930 | Goulette (La) | dep | sgt1933 | 2410075 | sgt1935 | 2410075.61 |
| 1930 | Hammam-Lif | dep | sgt1933 | 596581 | sgt1935 | 596581.83 |
| 1930 | Kairouan | dep | sgt1933 | 1055593 | sgt1935 | 1055593.02 |
| 1930 | Kef (Le) | dep | sgt1933 | 431043 | sgt1935 | 431043.33 |
| 1930 | Mahdia | dep | sgt1933 | 230884 | sgt1935 | 230884.51 |
| 1930 | Marsa (La) | dep | sgt1933 | 345577 | sgt1935 | 345577.19 |
| 1930 | Mateur | dep | sgt1933 | 792899 | sgt1935 | 792899.56 |
| 1930 | Maxula-Radès | dep | sgt1933 | 377241 | sgt1935 | 377241.03 |
| 1930 | Médenine | dep | sgt1933 | 94807 | sgt1935 | 94807.03 |
| 1930 | Monastir | dep | sgt1932 | 220865.04 | sgt1935 | 226855.04 |
| 1930 | Monastir | dep | sgt1933 | 226855 | sgt1935 | 226855.04 |
| 1930 | Philippe-Thomas | dep | sgt1933 | 14075 | sgt1935 | 14075.77 |
| 1930 | Saint-Germain | dep | sgt1933 | 210661 | sgt1935 | 210661.48 |
| 1930 | Saint-Germain | rec | sgt1932 | 283895.44 | sgt1935 | 283895.46 |
| 1930 | Sfax | dep | sgt1933 | 3468776 | sgt1935 | 3468776.86 |
| 1930 | Sousse | dep | sgt1933 | 2466430 | sgt1935 | 2466430.68 |
| 1930 | Tabarka | dep | sgt1933 | 198536 | sgt1935 | 198536.35 |
| 1930 | Thala | dep | sgt1933 | 50228 | sgt1935 | 50228.32 |
| 1930 | Tozeur | dep | sgt1933 | 115498 | sgt1935 | 115498.06 |
| 1930 | Tunis | dep | sgt1933 | 54921346 | sgt1935 | 54921346.52 |
| 1930 | Zaghouan | dep | sgt1933 | 52781 | sgt1935 | 52781.56 |
| 1930 | Zarzis | dep | sgt1933 | 64031 | sgt1935 | 64031.46 |
| 1930 | Medjez-el-Bab | dep | sgt1933 | 170050 | sgt1935 | 170050.02 |
| 1930 | Sidi-bou-Saïd | dep | sgt1933 | 150602 | sgt1935 | 150602.15 |
| 1930 | Carthage | dep | sgt1933 | 415059 | sgt1935 | 415059.28 |
| 1930 | Souk-el-Arba | dep | sgt1933 | 611938 | sgt1935 | 611938.76 |
| 1930 | Nefta | dep | sgt1933 | 37067 | sgt1935 | 37067.91 |
| 1930 | Syndicat des Communes de la Banlieue Nord de Tunis | dep | sgt1933 | 1742 | sgt1935 | 1742.40 |
| 1930 | Ariana | dep | sgt1933 | 282490 | sgt1935 | 282490.70 |
| 1930 | Djemmal | dep | sgt1933 | 133299 | sgt1935 | 133299.19 |
| 1930 | Ebba-Ksour | dep | sgt1933 | 263227 | sgt1935 | 263227.31 |
| 1930 | Feriana | dep | sgt1933 | 48900 | sgt1935 | 48900.84 |
| 1930 | Grombalia | dep | sgt1933 | 56313 | sgt1935 | 56313.58 |
| 1930 | Hamma de Gabès (El) | dep | sgt1933 | 31017 | sgt1935 | 31017.63 |
| 1930 | Kalla-Kebira | dep | sgt1933 | 96845 | sgt1935 | 96845.90 |
| 1930 | Krib (Le) | dep | sgt1933 | 21044 | sgt1935 | 21044.01 |
| 1930 | Maharès | dep | sgt1933 | 19978 | sgt1935 | 19978.35 |
| 1930 | Menzel-bou-Zelfa | dep | sgt1933 | 111060 | sgt1935 | 111060.83 |
| 1930 | Menzel-Temime | dep | sgt1933 | 139159 | sgt1935 | 139159.81 |
| 1930 | Moknine | dep | sgt1933 | 131109 | sgt1935 | 131109.86 |
| 1930 | M'saken | dep | sgt1933 | 220308 | sgt1935 | 220308.77 |
| 1930 | Soliman | dep | sgt1933 | 161837 | sgt1935 | 161837.75 |
| 1930 | Souk-el-Khemis | dep | sgt1933 | 473055 | sgt1935 | 473055.61 |
| 1930 | Tatahouine | dep | sgt1933 | 115117 | sgt1935 | 115117.88 |
| 1930 | Tebourba | dep | sgt1933 | 128428 | sgt1935 | 128428.42 |
| 1930 | Teboursouk | dep | sgt1933 | 90028 | sgt1935 | 90028.72 |
| 1930 | El-Djem | dep | sgt1933 | 68276 | sgt1935 | 68276.97 |
| 1930 | Hadjeb-el-Aioun | dep | sgt1933 | 60078 | sgt1935 | 60078.61 |
| 1930 | Ksour-Essaf | dep | sgt1933 | 83285 | sgt1935 | 83285.05 |
| 1930 | Sbeitla | dep | sgt1933 | 78400 | sgt1935 | 78400.79 |
| 1931 | Aïn-Draham | rec | sgt1931 | 595358.15 | sgt1935 | 595358.14 |
| 1931 | Bardo (Le) | dep | sgt1931 | 32298.81 | sgt1935 | 32998.xx |
| 1931 | Bardo (Le) | rec | sgt1931 | 140622.56 | sgt1935 | 140692.56 |
| 1931 | Ben-Gardane | rec | sgt1931 | 199713.91 | sgt1935 | 199713.21 |
| 1931 | Bizerte | rec | sgt1932 | 3203249.25 | sgt1935 | 3203249.03 |
| 1931 | Ferryville | dep | sgt1931 | 700009.43 | sgt1935 | 700099.xx |
| 1931 | Gafsa | dep | sgt1931 | 242944.46 | sgt1935 | 249044.xx |
| 1931 | Goulette (La) | dep | sgt1932 | 2762048.63 | sgt1935 | 2762043.xx |
| 1931 | Hammam-Lif | rec | sgt1931 | 631452.01 | sgt1935 | 631452.04 |
| 1931 | Kairouan | rec | sgt1931 | 1559247.74 | sgt1935 | 1290247.74 |
| 1931 | Kef (Le) | dep | sgt1931 | 218051.64 | sgt1935 | 318051.xx |
| 1931 | Mahdia | rec | sgt1931 | 1507341.53 | sgt1935 | 1937341.53 |
| 1931 | Marsa (La) | dep | sgt1931 | 767584.75 | sgt1935 | 767543.xx |
| 1931 | Marsa (La) | rec | sgt1931 | 1001803.32 | sgt1935 | 1001903.32 |
| 1931 | Maxula-Radès | dep | sgt1931 | 264005.36 | sgt1935 | 264935.xx |
| 1931 | Monastir | rec | sgt1931 | 392444.48 | sgt1935 | 302444.48 |
| 1931 | Nabeul | rec | sgt1931 | 540562.45 | sgt1935 | 540362.45 |
| 1931 | Philippe-Thomas | dep | sgt1931 | 20036.34 | sgt1935 | 20636.xx |
| 1931 | Saint-Germain | dep | sgt1932 | 159098.43 | sgt1935 | 84995.xx |
| 1931 | Sousse | dep | sgt1931 | 2599642.00 | sgt1935 | 2429842.xx |
| 1931 | Sousse | rec | sgt1931 | 2897003.11 | sgt1935 | 2897088.11 |
| 1931 | Tabarka | dep | sgt1931 | 226369.17 | sgt1935 | 236369.xx |
| 1931 | Tabarka | dep | sgt1933 | 1248.18 | sgt1935 | 236369.xx |
| 1931 | Tabarka | rec | sgt1933 | 70192.00 | sgt1935 | 268713.06 |
| 1931 | Thala | dep | sgt1933 | 205625.66 | sgt1935 | 74445.xx |
| 1931 | Thala | rec | sgt1933 | 328124.67 | sgt1935 | 239579.44 |
| 1931 | Tozeur | dep | sgt1933 | 74445.11 | sgt1935 | 147011.xx |
| 1931 | Tozeur | rec | sgt1933 | 239579.44 | sgt1935 | 272722.12 |
| 1931 | Tunis | rec | sgt1931 | 49927754.28 | sgt1935 | 49927754.98 |
| 1931 | Zaghouan | dep | sgt1931 | 159698.43 | sgt1935 | 159098.xx |
| 1931 | Zarzis | rec | sgt1931 | 144314.79 | sgt1935 | 144344.70 |
| 1931 | Syndicat des Communes de la Banlieue Nord de Tunis | dep | sgt1933 | 0 | sgt1935 | 1248.xx |
| 1931 | Syndicat des Communes de la Banlieue Nord de Tunis | rec | sgt1933 | 0 | sgt1935 | 70192.00 |
| 1931 | Djemmal | dep | sgt1931 | 160089.95 | sgt1935 | 160099.xx |
| 1931 | Ebba-Ksour | dep | sgt1931 | 164160.25 | sgt1935 | 164100.xx |
| 1931 | Feriana | dep | sgt1931 | 14919.39 | sgt1935 | 14910.xx |
| 1931 | Grombalia | dep | sgt1931 | 124554.28 | sgt1935 | 134554.xx |
| 1931 | Kalla-Kebira | rec | sgt1931 | 128299.01 | sgt1935 | 128290.01 |
| 1931 | Moknine | rec | sgt1931 | 464255.23 | sgt1935 | 464255.33 |
| 1931 | Soliman | rec | sgt1931 | 218894.58 | sgt1935 | 218394.58 |
| 1931 | Tatahouine | dep | sgt1933 | 236369.17 | sgt1935 | 141036.xx |
| 1931 | Tatahouine | rec | sgt1931 | 194229.64 | sgt1935 | 194229.04 |
| 1931 | Tatahouine | rec | sgt1933 | 268713.06 | sgt1935 | 194229.04 |
| 1931 | Tebourba | dep | sgt1933 | 141036.87 | sgt1935 | 73235.xx |
| 1931 | Tebourba | rec | sgt1933 | 194229.04 | sgt1935 | 114119.96 |
| 1931 | Teboursouk | dep | sgt1933 | 73235.93 | sgt1935 | 205625.xx |
| 1931 | Teboursouk | rec | sgt1931 | 228124.67 | sgt1935 | 328124.67 |
| 1931 | Teboursouk | rec | sgt1933 | 114119.96 | sgt1935 | 328124.67 |
| 1931 | Hadjeb-el-Aioun | rec | sgt1931 | 268996.64 | sgt1935 | 268906.64 |
| 1931 | Ksour-Essaf | dep | sgt1931 | 103908.34 | sgt1935 | 103968.xx |
| 1931 | Sbeitla | dep | sgt1931 | 22654.84 | sgt1935 | 32654.xx |
| 1932 | Saint-Germain | dep | sgt1932 | 145093.59 | sgt1935 | 127874.72 |
| 1932 | Saint-Germain | rec | sgt1932 | 236539.00 | sgt1935 | 162166.75 |
| 1932 | Tabarka | dep | sgt1933 | 10744.40 | sgt1935 | 143145.36 |
| 1932 | Tabarka | dep | sgt1934 | 10744.40 | sgt1935 | 143145.36 |
| 1932 | Tabarka | rec | sgt1933 | 84443.82 | sgt1935 | 258361.39 |
| 1932 | Tabarka | rec | sgt1934 | 84443.82 | sgt1935 | 258361.39 |
| 1932 | Thala | dep | sgt1933 | 165886.92 | sgt1935 | 101031.05 |
| 1932 | Thala | dep | sgt1934 | 165886.92 | sgt1935 | 101031.05 |
| 1932 | Thala | rec | sgt1933 | 315204.69 | sgt1935 | 245404.07 |
| 1932 | Thala | rec | sgt1934 | 315204.69 | sgt1935 | 245404.07 |
| 1932 | Tozeur | dep | sgt1933 | 101031.05 | sgt1935 | 157084.53 |
| 1932 | Tozeur | dep | sgt1934 | 101031.05 | sgt1935 | 157084.53 |
| 1932 | Tozeur | rec | sgt1933 | 245404.07 | sgt1935 | 252240.06 |
| 1932 | Tozeur | rec | sgt1934 | 245404.07 | sgt1935 | 252240.06 |
| 1932 | Syndicat des Communes de la Banlieue Nord de Tunis | dep | sgt1933 | 0 | sgt1935 | 10744.40 |
| 1932 | Syndicat des Communes de la Banlieue Nord de Tunis | dep | sgt1934 | 0 | sgt1935 | 10744.40 |
| 1932 | Syndicat des Communes de la Banlieue Nord de Tunis | rec | sgt1933 | 0 | sgt1935 | 84443.82 |
| 1932 | Syndicat des Communes de la Banlieue Nord de Tunis | rec | sgt1934 | 0 | sgt1935 | 84443.82 |
| 1932 | Menzel-bou-Zelfa | rec | sgt1933 | 245404.49 | sgt1935 | 245601.49 |
| 1932 | Menzel-bou-Zelfa | rec | sgt1934 | 245404.49 | sgt1935 | 245601.49 |
| 1932 | Tatahouine | dep | sgt1933 | 143145.36 | sgt1935 | 74253.63 |
| 1932 | Tatahouine | dep | sgt1934 | 143145.36 | sgt1935 | 74253.63 |
| 1932 | Tatahouine | rec | sgt1933 | 258361.39 | sgt1935 | 127680.09 |
| 1932 | Tatahouine | rec | sgt1934 | 258361.39 | sgt1935 | 127680.09 |
| 1932 | Tebourba | dep | sgt1933 | 74253.63 | sgt1935 | 65114.15 |
| 1932 | Tebourba | dep | sgt1934 | 74253.63 | sgt1935 | 65114.15 |
| 1932 | Tebourba | rec | sgt1933 | 127680.09 | sgt1935 | 132757.02 |
| 1932 | Tebourba | rec | sgt1934 | 127680.09 | sgt1935 | 132757.02 |
| 1932 | Teboursouk | dep | sgt1933 | 65114.15 | sgt1935 | 165886.92 |
| 1932 | Teboursouk | dep | sgt1934 | 65114.15 | sgt1935 | 165886.92 |
| 1932 | Teboursouk | rec | sgt1933 | 132757.02 | sgt1935 | 315204.69 |
| 1932 | Teboursouk | rec | sgt1934 | 132757.02 | sgt1935 | 315204.69 |
| 1933 | Tabarka | dep | sgt1933 | 4267.63 | sgt1936 | 231841.47 |
| 1933 | Tabarka | dep | sgt1934 | 4267.63 | sgt1936 | 231841.47 |
| 1933 | Tabarka | rec | sgt1933 | 89200.42 | sgt1936 | 351965.64 |
| 1933 | Tabarka | rec | sgt1934 | 89200.42 | sgt1936 | 351965.64 |
| 1933 | Thala | dep | sgt1933 | 138557.76 | sgt1936 | 66982.27 |
| 1933 | Thala | dep | sgt1934 | 138557.76 | sgt1936 | 66982.27 |
| 1933 | Thala | rec | sgt1933 | 310907.99 | sgt1936 | 277606.73 |
| 1933 | Thala | rec | sgt1934 | 310907.99 | sgt1936 | 277606.73 |
| 1933 | Tozeur | dep | sgt1933 | 66982.27 | sgt1936 | 142092.55 |
| 1933 | Tozeur | dep | sgt1934 | 66982.27 | sgt1936 | 142092.55 |
| 1933 | Tozeur | rec | sgt1933 | 277606.73 | sgt1936 | 320793.25 |
| 1933 | Tozeur | rec | sgt1934 | 277606.73 | sgt1936 | 320793.25 |
| 1933 | Syndicat des Communes de la Banlieue Nord de Tunis | dep | sgt1933 | 0 | sgt1936 | 4267.63 |
| 1933 | Syndicat des Communes de la Banlieue Nord de Tunis | dep | sgt1934 | 0 | sgt1936 | 4267.63 |
| 1933 | Syndicat des Communes de la Banlieue Nord de Tunis | rec | sgt1933 | 0 | sgt1936 | 89200.42 |
| 1933 | Syndicat des Communes de la Banlieue Nord de Tunis | rec | sgt1934 | 0 | sgt1936 | 89200.42 |
| 1933 | Tatahouine | dep | sgt1933 | 231841.47 | sgt1936 | 68249.51 |
| 1933 | Tatahouine | dep | sgt1934 | 231841.47 | sgt1936 | 68249.51 |
| 1933 | Tatahouine | rec | sgt1933 | 351965.64 | sgt1936 | 132870.32 |
| 1933 | Tatahouine | rec | sgt1934 | 351965.64 | sgt1936 | 132870.32 |
| 1933 | Tebourba | dep | sgt1933 | 68249.51 | sgt1936 | 105222.23 |
| 1933 | Tebourba | dep | sgt1934 | 68249.51 | sgt1936 | 105222.23 |
| 1933 | Tebourba | rec | sgt1933 | 132870.32 | sgt1936 | 166129.97 |
| 1933 | Tebourba | rec | sgt1934 | 132870.32 | sgt1936 | 166129.97 |
| 1933 | Teboursouk | dep | sgt1933 | 105222.23 | sgt1936 | 138557.76 |
| 1933 | Teboursouk | dep | sgt1934 | 105222.23 | sgt1936 | 138557.76 |
| 1933 | Teboursouk | rec | sgt1933 | 166129.97 | sgt1936 | 310907.99 |
| 1933 | Teboursouk | rec | sgt1934 | 166129.97 | sgt1936 | 310907.99 |
| 1934 | Gafsa | dep | sgt1935 | 212685.08 | sgt1937 | 212685.47 |
| 1934 | Gafsa | dep | sgt1936 | 212685.08 | sgt1937 | 212685.47 |
| 1934 | Tabarka | dep | sgt1934 | 2418.25 | sgt1937 | 267467.08 |
| 1934 | Tabarka | rec | sgt1934 | 95432.79 | sgt1937 | 324226.46 |
| 1934 | Thala | dep | sgt1934 | 230205.64 | sgt1937 | 76542.07 |
| 1934 | Thala | rec | sgt1934 | 412312.92 | sgt1937 | 280010.68 |
| 1934 | Tozeur | dep | sgt1934 | 76542.07 | sgt1937 | 175202.01 |
| 1934 | Tozeur | rec | sgt1934 | 280010.68 | sgt1937 | 295491.38 |
| 1934 | Syndicat des Communes de la Banlieue Nord de Tunis | dep | sgt1934 | 0 | sgt1937 | 2418.25 |
| 1934 | Syndicat des Communes de la Banlieue Nord de Tunis | rec | sgt1934 | 0 | sgt1937 | 95432.79 |
| 1934 | Tatahouine | dep | sgt1934 | 267467.08 | sgt1937 | 68407.45 |
| 1934 | Tatahouine | rec | sgt1934 | 324226.46 | sgt1937 | 156050.58 |
| 1934 | Tebourba | dep | sgt1934 | 68407.45 | sgt1937 | 86875.73 |
| 1934 | Tebourba | rec | sgt1934 | 156050.58 | sgt1937 | 132924.55 |
| 1934 | Teboursouk | dep | sgt1934 | 86875.73 | sgt1937 | 230205.64 |
| 1934 | Teboursouk | rec | sgt1934 | 132924.55 | sgt1937 | 412312.92 |
| 1935 | Syndicat des Communes de la Banlieue Nord de Tunis | rec | sgt1936 | 105830.03 | sgt1938 | 105830.08 |
| 1936 | Kairouan | rec | sgt1937 | 1086059.50 | sgt1939 | 1036059.50 |
| 1936 | Kairouan | rec | sgt1938 | 1086059.50 | sgt1939 | 1036059.50 |
| 1937 | Marsa (La) | rec | sgt1938 | 585525.88 | sgt1939 | 588525.88 |
| 1937 | Tozeur | rec | sgt1938 | 191190.31 | sgt1939 | 191190.80 |
| 1937 | Ksour-Essaf | rec | sgt1938 | 148976.30 | sgt1939 | 143976.30 |

- Cells assigned by content (SHIFT, 100 printed cells in 5 editions): stored cell ← value printed on the line above (edition, year, column, commune, value assigned, value printed on its own line):

  - sgt1923 1923 rec Syndicat des Communes de la Banlieue Nord de Tunis: 0 (own line: 76911.56)
  - sgt1923 1923 rec Tabarka: 76911.56 (own line: 97726.89)
  - sgt1923 1923 rec Tatahouine: 97726.89 (own line: 48065.98)
  - sgt1923 1923 rec Tebourba: 48065.98 (own line: 197822.68)
  - sgt1923 1923 rec Teboursouk: 197822.68 (own line: 71378.86)
  - sgt1923 1923 rec Thala: 71378.86 (own line: 108425.53)
  - sgt1923 1923 rec Tozeur: 108425.53 (own line: 10483423.50)
  - sgt1923 1923 rec Tunis: 10483423.50 (own line: 60716.43)
  - sgt1923 1923 rec Zaghouan: 60716.43 (own line: 42900.01)
  - sgt1923 1923 rec Zarzis: 42900.01 (own line: 0)
  - sgt1923 1923 dep Syndicat des Communes de la Banlieue Nord de Tunis: 0 (own line: 32073.33)
  - sgt1923 1923 dep Tabarka: 32073.33 (own line: 23296.20)
  - sgt1923 1923 dep Tatahouine: 23296.20 (own line: 30372.66)
  - sgt1923 1923 dep Tebourba: 30372.66 (own line: 66193.59)
  - sgt1923 1923 dep Teboursouk: 66193.59 (own line: 14208.14)
  - sgt1923 1923 dep Thala: 14208.14 (own line: 33976.83)
  - sgt1923 1923 dep Tozeur: 33976.83 (own line: 7065936.84)
  - sgt1923 1923 dep Tunis: 7065936.84 (own line: 22305.36)
  - sgt1923 1923 dep Zaghouan: 22305.36 (own line: 25617.81)
  - sgt1923 1923 dep Zarzis: 25617.81 (own line: 0)
  - sgt1924 1923 rec Syndicat des Communes de la Banlieue Nord de Tunis: 0 (own line: 76911.56)
  - sgt1924 1923 rec Tabarka: 76911.56 (own line: 97726.89)
  - sgt1924 1923 rec Tatahouine: 97726.89 (own line: 48065.98)
  - sgt1924 1923 rec Tebourba: 48065.98 (own line: 197822.68)
  - sgt1924 1923 rec Teboursouk: 197822.68 (own line: 71378.86)
  - sgt1924 1923 rec Thala: 71378.86 (own line: 108425.53)
  - sgt1924 1923 rec Tozeur: 108425.53 (own line: 10483423.50)
  - sgt1924 1923 rec Tunis: 10483423.50 (own line: 60716.43)
  - sgt1924 1923 rec Zaghouan: 60716.43 (own line: 42900.01)
  - sgt1924 1923 rec Zarzis: 42900.01 (own line: 0)
  - sgt1924 1923 dep Syndicat des Communes de la Banlieue Nord de Tunis: 0 (own line: 32073.33)
  - sgt1924 1923 dep Tabarka: 32073.33 (own line: 23296.20)
  - sgt1924 1923 dep Tatahouine: 23296.20 (own line: 30372.66)
  - sgt1924 1923 dep Tebourba: 30372.66 (own line: 66193.59)
  - sgt1924 1923 dep Teboursouk: 66193.59 (own line: 14208.14)
  - sgt1924 1923 dep Thala: 14208.14 (own line: 33976.83)
  - sgt1924 1923 dep Tozeur: 33976.83 (own line: 7065936.84)
  - sgt1924 1923 dep Tunis: 7065936.84 (own line: 22305.36)
  - sgt1924 1923 dep Zaghouan: 22305.36 (own line: 25617.81)
  - sgt1924 1923 dep Zarzis: 25617.81 (own line: 0)
  - sgt1925 1923 rec Syndicat des Communes de la Banlieue Nord de Tunis: 0 (own line: 76911.56)
  - sgt1925 1923 rec Tabarka: 76911.56 (own line: 97726.89)
  - sgt1925 1923 rec Tatahouine: 97726.89 (own line: 48065.98)
  - sgt1925 1923 rec Tebourba: 48065.98 (own line: 197822.68)
  - sgt1925 1923 rec Teboursouk: 197822.68 (own line: 71378.86)
  - sgt1925 1923 rec Thala: 71378.86 (own line: 108425.53)
  - sgt1925 1923 rec Tozeur: 108425.53 (own line: 10483423.50)
  - sgt1925 1923 rec Tunis: 10483423.50 (own line: 60716.43)
  - sgt1925 1923 rec Zaghouan: 60716.43 (own line: 42900.01)
  - sgt1925 1923 rec Zarzis: 42900.01 (own line: 0)
  - sgt1925 1923 dep Syndicat des Communes de la Banlieue Nord de Tunis: 0 (own line: 32073.33)
  - sgt1925 1923 dep Tabarka: 32073.33 (own line: 23296.20)
  - sgt1925 1923 dep Tatahouine: 23296.20 (own line: 30372.66)
  - sgt1925 1923 dep Tebourba: 30372.66 (own line: 66193.59)
  - sgt1925 1923 dep Teboursouk: 66193.59 (own line: 14208.14)
  - sgt1925 1923 dep Thala: 14208.14 (own line: 33976.83)
  - sgt1925 1923 dep Tozeur: 33976.83 (own line: 7065936.84)
  - sgt1925 1923 dep Tunis: 7065936.84 (own line: 22305.36)
  - sgt1925 1923 dep Zaghouan: 22305.36 (own line: 25617.81)
  - sgt1925 1923 dep Zarzis: 25617.81 (own line: 0)
  - sgt1926 1923 rec Syndicat des Communes de la Banlieue Nord de Tunis: 0 (own line: 76911.56)
  - sgt1926 1923 rec Tabarka: 76911.56 (own line: 97726.89)
  - sgt1926 1923 rec Tatahouine: 97726.89 (own line: 48065.98)
  - sgt1926 1923 rec Tebourba: 48065.98 (own line: 197822.68)
  - sgt1926 1923 rec Teboursouk: 197822.68 (own line: 71378.86)
  - sgt1926 1923 rec Thala: 71378.86 (own line: 108425.53)
  - sgt1926 1923 rec Tozeur: 108425.53 (own line: 10483423.50)
  - sgt1926 1923 rec Tunis: 10483423.50 (own line: 60716.43)
  - sgt1926 1923 rec Zaghouan: 60716.43 (own line: 42900.01)
  - sgt1926 1923 rec Zarzis: 42900.01 (own line: 0)
  - sgt1926 1923 dep Syndicat des Communes de la Banlieue Nord de Tunis: 0 (own line: 32073.33)
  - sgt1926 1923 dep Tabarka: 32073.33 (own line: 23296.20)
  - sgt1926 1923 dep Tatahouine: 23296.20 (own line: 30372.66)
  - sgt1926 1923 dep Tebourba: 30372.66 (own line: 66193.59)
  - sgt1926 1923 dep Teboursouk: 66193.59 (own line: 14208.14)
  - sgt1926 1923 dep Thala: 14208.14 (own line: 33976.83)
  - sgt1926 1923 dep Tozeur: 33976.83 (own line: 7065936.84)
  - sgt1926 1923 dep Tunis: 7065936.84 (own line: 22305.36)
  - sgt1926 1923 dep Zaghouan: 22305.36 (own line: 25617.81)
  - sgt1926 1923 dep Zarzis: 25617.81 (own line: 0)
  - sgt1927 1923 rec Syndicat des Communes de la Banlieue Nord de Tunis: 0 (own line: 76911.56)
  - sgt1927 1923 rec Tabarka: 76911.56 (own line: 97726.89)
  - sgt1927 1923 rec Tatahouine: 97726.89 (own line: 48065.98)
  - sgt1927 1923 rec Tebourba: 48065.98 (own line: 197822.68)
  - sgt1927 1923 rec Teboursouk: 197822.68 (own line: 71378.86)
  - sgt1927 1923 rec Thala: 71378.86 (own line: 108425.53)
  - sgt1927 1923 rec Tozeur: 108425.53 (own line: 10483423.50)
  - sgt1927 1923 rec Tunis: 10483423.50 (own line: 60716.43)
  - sgt1927 1923 rec Zaghouan: 60716.43 (own line: 42900.01)
  - sgt1927 1923 rec Zarzis: 42900.01 (own line: 0)
  - sgt1927 1923 dep Syndicat des Communes de la Banlieue Nord de Tunis: 0 (own line: 32073.33)
  - sgt1927 1923 dep Tabarka: 32073.33 (own line: 23296.20)
  - sgt1927 1923 dep Tatahouine: 23296.20 (own line: 30372.66)
  - sgt1927 1923 dep Tebourba: 30372.66 (own line: 66193.59)
  - sgt1927 1923 dep Teboursouk: 66193.59 (own line: 14208.14)
  - sgt1927 1923 dep Thala: 14208.14 (own line: 33976.83)
  - sgt1927 1923 dep Tozeur: 33976.83 (own line: 7065936.84)
  - sgt1927 1923 dep Tunis: 7065936.84 (own line: 22305.36)
  - sgt1927 1923 dep Zaghouan: 22305.36 (own line: 25617.81)
  - sgt1927 1923 dep Zarzis: 25617.81 (own line: 0)

- Flagged cells: illegible: 60, reprint_corrected: 6, row_realigned: 20.

  - sgt1919 1916 Souk-El-Arba expenditure = NA (franc part 30960) (illegible)
  - sgt1922 1920 Ferryville expenditure = 208247.74 (reprint_corrected)
  - sgt1922 1920 Gabès expenditure = 117620.19 (reprint_corrected)
  - sgt1922 1920 Gafsa expenditure = 45038.99 (reprint_corrected)
  - sgt1922 1920 Ghardimaou expenditure = 8022.53 (reprint_corrected)
  - sgt1922 1920 Goulette (La) expenditure = 132138.19 (reprint_corrected)
  - sgt1922 1920 Grombalia expenditure = 0.00 (reprint_corrected)
  - sgt1927 1923 Tabarka expenditure = 32073.33 (row_realigned)
  - sgt1927 1923 Tabarka receipts = 76911.56 (row_realigned)
  - sgt1927 1923 Thala expenditure = 14208.14 (row_realigned)
  - sgt1927 1923 Thala receipts = 71378.86 (row_realigned)
  - sgt1927 1923 Tozeur expenditure = 33976.83 (row_realigned)
  - sgt1927 1923 Tozeur receipts = 108425.53 (row_realigned)
  - sgt1927 1923 Tunis expenditure = 7065936.84 (row_realigned)
  - sgt1927 1923 Tunis receipts = 10483423.50 (row_realigned)
  - sgt1927 1923 Zaghouan expenditure = 22305.36 (row_realigned)
  - sgt1927 1923 Zaghouan receipts = 60716.43 (row_realigned)
  - sgt1927 1923 Zarzis expenditure = 25617.81 (row_realigned)
  - sgt1927 1923 Zarzis receipts = 42900.01 (row_realigned)
  - sgt1927 1923 Syndicat des Communes de la Banlieue Nord de Tunis expenditure = 0.00 (row_realigned)
  - sgt1927 1923 Syndicat des Communes de la Banlieue Nord de Tunis receipts = 0.00 (row_realigned)
  - sgt1927 1923 Tatahouine expenditure = 23296.20 (row_realigned)
  - sgt1927 1923 Tatahouine receipts = 97726.89 (row_realigned)
  - sgt1927 1923 Tebourba expenditure = 30372.66 (row_realigned)
  - sgt1927 1923 Tebourba receipts = 48065.98 (row_realigned)
  - sgt1927 1923 Teboursouk expenditure = 66193.59 (row_realigned)
  - sgt1927 1923 Teboursouk receipts = 197822.68 (row_realigned)
  - sgt1935 1931 Aïn-Draham expenditure = NA (franc part 412331) (illegible)
  - sgt1935 1931 Bardo (Le) expenditure = NA (franc part 32998) (illegible)
  - sgt1935 1931 Béja expenditure = NA (franc part 1285522) (illegible)
  - sgt1935 1931 Ben-Gardane expenditure = NA (franc part 131961) (illegible)
  - sgt1935 1931 Bizerte expenditure = NA (franc part 2362015) (illegible)
  - sgt1935 1931 Djerba expenditure = NA (franc part 240559) (illegible)
  - sgt1935 1931 Ferryville expenditure = NA (franc part 700099) (illegible)
  - sgt1935 1931 Gabès expenditure = NA (franc part 659451) (illegible)
  - sgt1935 1931 Gafsa expenditure = NA (franc part 249044) (illegible)
  - sgt1935 1931 Ghardimaou expenditure = NA (franc part 115211) (illegible)
  - sgt1935 1931 Goulette (La) expenditure = NA (franc part 2762043) (illegible)
  - sgt1935 1931 Hammam-Lif expenditure = NA (franc part 561768) (illegible)
  - sgt1935 1931 Kairouan expenditure = NA (franc part 1012287) (illegible)
  - sgt1935 1931 Kef (Le) expenditure = NA (franc part 318051) (illegible)
  - sgt1935 1931 Mahdia expenditure = NA (franc part 355865) (illegible)
  - sgt1935 1931 Marsa (La) expenditure = NA (franc part 767543) (illegible)
  - sgt1935 1931 Mateur expenditure = NA (franc part 560543) (illegible)
  - sgt1935 1931 Maxula-Radès expenditure = NA (franc part 264935) (illegible)
  - sgt1935 1931 Médenine expenditure = NA (franc part 104844) (illegible)
  - sgt1935 1931 Monastir expenditure = NA (franc part 181636) (illegible)
  - sgt1935 1931 Nabeul expenditure = NA (franc part 365858) (illegible)
  - sgt1935 1931 Philippe-Thomas expenditure = NA (franc part 20636) (illegible)
  - sgt1935 1931 Saint-Germain expenditure = NA (franc part 84995) (illegible)
  - sgt1935 1931 Sfax expenditure = NA (franc part 4794601) (illegible)
  - sgt1935 1931 Sousse expenditure = NA (franc part 2429842) (illegible)
  - sgt1935 1931 Tabarka expenditure = NA (franc part 236369) (illegible)
  - sgt1935 1931 Thala expenditure = NA (franc part 74445) (illegible)
  - sgt1935 1931 Tozeur expenditure = NA (franc part 147011) (illegible)
  - sgt1935 1931 Tunis expenditure = NA (franc part 34472540) (illegible)
  - sgt1935 1931 Zaghouan expenditure = NA (franc part 159098) (illegible)
  - sgt1935 1931 Zarzis expenditure = NA (franc part 83236) (illegible)
  - sgt1935 1931 Medjez-el-Bab expenditure = NA (franc part 104927) (illegible)
  - sgt1935 1931 Sidi-bou-Saïd expenditure = NA (franc part 134356) (illegible)
  - sgt1935 1931 Carthage expenditure = NA (franc part 391553) (illegible)
  - sgt1935 1931 Souk-el-Arba expenditure = NA (franc part 720534) (illegible)
  - sgt1935 1931 Nefta expenditure = NA (franc part 41366) (illegible)
  - sgt1935 1931 Syndicat des Communes de la Banlieue Nord de Tunis expenditure = NA (franc part 1248) (illegible)
  - sgt1935 1931 Ariana expenditure = NA (franc part 359064) (illegible)
  - sgt1935 1931 Djemmal expenditure = NA (franc part 160099) (illegible)
  - sgt1935 1931 Ebba-Ksour expenditure = NA (franc part 164100) (illegible)
  - sgt1935 1931 Feriana expenditure = NA (franc part 14910) (illegible)
  - sgt1935 1931 Grombalia expenditure = NA (franc part 134554) (illegible)
  - sgt1935 1931 Hamma de Gabès (El) expenditure = NA (franc part 47918) (illegible)
  - sgt1935 1931 Kalla-Kebira expenditure = NA (franc part 92018) (illegible)
  - sgt1935 1931 Krib (Le) expenditure = NA (franc part 13126) (illegible)
  - sgt1935 1931 Maharès expenditure = NA (franc part 39024) (illegible)
  - sgt1935 1931 Menzel-bou-Zelfa expenditure = NA (franc part 106844) (illegible)
  - sgt1935 1931 Menzel-Temime expenditure = NA (franc part 125514) (illegible)
  - sgt1935 1931 Moknine expenditure = NA (franc part 145545) (illegible)
  - sgt1935 1931 M'saken expenditure = NA (franc part 189940) (illegible)
  - sgt1935 1931 Soliman expenditure = NA (franc part 175118) (illegible)
  - sgt1935 1931 Souk-el-Khemis expenditure = NA (franc part 186268) (illegible)
  - sgt1935 1931 Tatahouine expenditure = NA (franc part 141036) (illegible)
  - sgt1935 1931 Tebourba expenditure = NA (franc part 73235) (illegible)
  - sgt1935 1931 Teboursouk expenditure = NA (franc part 205625) (illegible)
  - sgt1935 1931 El-Djem expenditure = NA (franc part 67915) (illegible)
  - sgt1935 1931 Hadjeb-el-Aioun expenditure = NA (franc part 252146) (illegible)
  - sgt1935 1931 Ksour-Essaf expenditure = NA (franc part 103968) (illegible)
  - sgt1935 1931 Sbeitla expenditure = NA (franc part 32654) (illegible)
