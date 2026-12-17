# Conservation foncière. Titres délivrés : nombre, contenances et valeurs définitives

*Land registry: land titles issued (total, from subdivisions, after a registration judgment, with final area and value), by year.*

Source: *Statistique générale de la Tunisie*, chapter *Propriété immobilière / Tribunal mixte / Propriété foncière*, editions sgt1917, sgt1918, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1917 (`bc6p06xm9zn`): p. 83, f52; sgt1918 (`bc6p06xkhhr`): p. 87, f54; sgt1931 (`bc6p06z32h3`): p. 118, f120; sgt1932 (`bc6p06xpg03`): p. 118, f72; sgt1933 (`bc6p06xpt1j`): p. 87, f56; sgt1934 (`bc6p06xk6pp`): p. 83, f54; sgt1935 (`bpt6k9105653t`): p. 77, f97; sgt1936 (`bpt6k91056547`): p. 56, f67; sgt1939 (`bpt6k9105739w`): p. 56, f62.

Transcriptions: `../transcribed/property_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_property.py build`.

Rows: 310. Years: 1886, 1887, 1888, 1889, 1890, 1891, 1892, 1893, 1894, 1895, 1896, 1897, 1898, 1899, 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 18861909.

Units: titles (`count`), hectares as a decimal with four places (`hectares`; printed h. a. c.), francs (`francs`). Mixed table.

Printed for overlapping year windows: each year (and the opening multi-year period) is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition); every other printing is compared below. Each single year is printed by every edition from its own year to sgt1930 (up to nine printings, 1910-1930); 1931 and 1932 are printed only inside the opening periods; 1933-1936 are printed by one to three of sgt1935, sgt1936 and sgt1939, 1937-1939 by sgt1939 only; the opening multi-year periods differ between edition groups and are each stored once.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: `titles`
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures; empty for the opening multi-year period
- `period`: year, or the opening multi-year period as printed
- `period_fr`: as printed
- `measure`: `total_titles`, `subdivision` (titres provenant de lotissements), `judgment` (titles issued after a registration judgment), `area` (their final area), `value` (their final value)
- `measure_fr`: printed column heading
- `unit`: `count`, `hectares` or `francs`
- `value`: titles, hectares or francs
- `flag`: empty, or `total_mismatch` (printed value kept), `derived_from_totals`, `row_realigned`, `not_applicable` (nothing printed)

Periods as in property_requisitions (overlapping opening periods). Areas in hectares with four decimals.

Identity total = lotissements + jugement fails on three lines printed alike by every edition sgt1922-sgt1930 (re-read on crops): 1886-1909 15.171 for 6.514 + 8.654 = 15.168, 1910 922 for 571 + 363 = 934, 1912 1.126 for 715 + 402 = 1.117 (the errors cancel out in the Totaux); and on the sgt1939 Totaux line (53.778 for 34.409 + 19.349; with the lines' 19.369 it holds).

Failed checks: sgt1924 Totaux valeur printed 232.114.176 for lines summing to 222.114.176 (the récapitulation prints 222.114.176); sgt1935 1886-1932 printed 1.398.823 02 59 ha and 359.173.670 fr., where the Totaux need 1.389.922 46 58 and 383.173.670 (sgt1936's 1886-1933 figures equal these plus 1933); sgt1939 Totaux titres délivrés en suite d'un jugement printed 19.349 for lines summing to 19.369 (the récapitulation prints 19.369), valeur 621.233.714 for lines summing to 621.234.214.

Flagged cells: sgt1935 titles 1886-1932 / area: printed 1.398.823 02 59 ha; the Totaux (1.449.008 42 15) need 1.389.922 46 58, which is also sgt1936's 1886-1933 (1.399.899 11 41) less 1933 (9.976 64 83); printed value kept; sgt1935 titles 1886-1932 / value: printed 359.173.670 fr.; the Totaux (513.080.640) need 383.173.670, which is also sgt1936's 1886-1933 (413.337.722) less 1933 (30.164.052); printed value kept; sgt1936 titles 1886-1933 / area: ares and centiares printed "1· 11"; 11 a 41 c from the Totaux 1.474.945 22 57.

Survey of the whole chapter in every edition: `property_survey.md`.

Overlap comparison: every printing of sgt1922-sgt1930 (and of sgt1935, sgt1936) was read independently on its own page image. The single years 1910-1930 are printed from the same standing type in every edition (the 1924 value "17.872 50" and the Tunisians 450 recur unchanged), so the printings agree cell for cell; the only differences between editions lie in the opening multi-year periods, which are distinct periods (1886-1909, 1886-1932, 1886-1933, 1886-1934) and are stored separately.

## Validation

- Checks against printed totals and identities: 569; passed: 502; failed: 67.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.171 (f161) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1913 p.171 (f161) titles 1912: total_titles = subdivision + judgment: cells give 1147, printed 1126 (difference -21)
  - sgt1913 p.171 (f161) titles 1913: total_titles = subdivision + judgment: cells give 908, printed 1108 (difference 200)
  - sgt1914 p.79 (f82) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1914 p.79 (f82) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1915 p.79 (f50) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1915 p.79 (f50) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1915 p.79 (f50) titles TOTAUX: total_titles = subdivision + judgment: cells give 20597, printed 20594 (difference -3)
  - sgt1916 p.79 (f51) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1916 p.79 (f51) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1917 p.83 (f52) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1917 p.83 (f52) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1918 p.87 (f54) titles 1886-1908: total_titles = subdivision + judgment: cells give 14308, printed 14311 (difference 3)
  - sgt1918 p.87 (f54) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1918 p.87 (f54) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1919 p.87 (f54) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1919 p.87 (f54) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1919 p.87 (f54) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1920 p.87 (f55) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1920 p.87 (f55) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1920 p.87 (f55) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1920 p.87 (f55) titles value: lines vs Totaux: cells give 192133543, printed 21543543 (difference -170590000)
  - sgt1921 p.87 (f54) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1921 p.87 (f54) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1921 p.87 (f54) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1922 p.87 (f111) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1922 p.87 (f111) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1922 p.87 (f111) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1923 p.93 (f595) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1923 p.93 (f595) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1923 p.93 (f595) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1924 p.95 (f1085) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1924 p.95 (f1085) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1924 p.95 (f1085) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1924 p.95 (f1085) titles value: lines vs Totaux: cells give 222114176, printed 232114176 (difference 10000000)
  - sgt1925 p.97 (f121) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1925 p.97 (f121) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1925 p.97 (f121) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1926 p.108 (f672) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1926 p.108 (f672) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1926 p.108 (f672) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1927 p.106 (f134) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1927 p.106 (f134) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1927 p.106 (f134) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1928 p.106 (f658) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1928 p.106 (f658) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1928 p.106 (f658) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1929 p.108 (f136) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1929 p.108 (f136) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1929 p.108 (f136) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1930 p.112 (f670) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1930 p.112 (f670) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1930 p.112 (f670) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1931 p.118 (f120) titles 1886-1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1931 p.118 (f120) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1931 p.118 (f120) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1932 p.118 (f72) titles 1886_1909: total_titles = subdivision + judgment: cells give 15168, printed 15171 (difference 3)
  - sgt1932 p.118 (f72) titles 1910: total_titles = subdivision + judgment: cells give 934, printed 922 (difference -12)
  - sgt1932 p.118 (f72) titles 1912: total_titles = subdivision + judgment: cells give 1117, printed 1126 (difference 9)
  - sgt1934 p.83 (f54) titles area: lines vs Totaux: cells give 1437130.9639, printed 1427131.9639 (difference -9999.0000)
  - sgt1935 p.77 (f97) titles area: lines vs Totaux: cells give 1457908.9816, printed 1449008.4215 (difference -8900.5601)
  - sgt1935 p.77 (f97) titles value: lines vs Totaux: cells give 489080640, printed 513080640 (difference 24000000)
  - sgt1937 p.56 (f31) titles area: lines vs Totaux: cells give 1506433.0453, printed 1506433.0483 (difference 0.0030)
  - sgt1937 p.56 (f31) titles value: lines vs Totaux: cells give 577498213, printed 577498207 (difference -6)
  - sgt1939 p.56 (f62) titles Totaux: total_titles = subdivision + judgment: cells give 53758, printed 53778 (difference 20)
  - sgt1939 p.56 (f62) titles judgment: lines vs Totaux: cells give 19369, printed 19349 (difference -20)
  - sgt1939 p.56 (f62) titles value: lines vs Totaux: cells give 621234214, printed 621233714 (difference -500)

- Overlapping printings: 1875 cell comparisons with other editions printing the same cell; 19 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1893 / value | sgt1913 | 3516808 | sgt1917 | 3516803 |
| 1898 / area | sgt1913 | 113517.8715 | sgt1917 | 113517.8745 |
| 1898 / area | sgt1914 | 113517.8715 | sgt1917 | 113517.8745 |
| 1898 / area | sgt1915 | 113517.8715 | sgt1917 | 113517.8745 |
| 1898 / area | sgt1916 | 113517.8715 | sgt1917 | 113517.8745 |
| 1906 / subdivision | sgt1915 | 471 | sgt1917 | 571 |
| 1906 / judgment | sgt1915 | 473 | sgt1917 | 373 |
| 1910 / value | sgt1913 | 5218068 | sgt1932 | 5213063 |
| 1912 / subdivision | sgt1913 | 745 | sgt1932 | 715 |
| 1912 / area | sgt1913 | 17857.0446 | sgt1932 | 17837.0446 |
| 1913 / judgment | sgt1913 | 191 | sgt1932 | 391 |
| 1914 / value | sgt1914 | 5208913 | sgt1932 | 5208013 |
| 1914 / value | sgt1915 | 5208913 | sgt1932 | 5208013 |
| 1914 / value | sgt1916 | 5208913 | sgt1932 | 5208013 |
| 1914 / value | sgt1917 | 5208913 | sgt1932 | 5208013 |
| 1886-1934 / area | sgt1937 | 1427131.9609 | sgt1939 | 1427131.9639 |
| 1886-1934 / value | sgt1937 | 465873829 | sgt1939 | 465873823 |
| 1937 / value | sgt1937 | 39645120 | sgt1939 | 39645420 |
| 1937 / value | sgt1938 | 39645120 | sgt1939 | 39645420 |

- Flagged cells: derived_from_totals: 1, total_mismatch: 2.

  - sgt1935 p.77 None 1886-1932 / area / hectares = 1398823.0259 (total_mismatch)
  - sgt1935 p.77 None 1886-1932 / value / francs = 359173670 (total_mismatch)
  - sgt1936 p.56 None 1886-1933 / area / hectares = 1399899.1141 (derived_from_totals)

## Image versus OCR

- Read cell by cell on the page images (22 printings): sgt1918 f54, sgt1919 f54, sgt1920 f55, sgt1921 f54, sgt1922 f111, sgt1923 f595, sgt1924 f1085, sgt1925 f121, sgt1926 f672, sgt1927 f134, sgt1928 f658, sgt1929 f136, sgt1930 f670, sgt1931 f120, sgt1932 f72, sgt1933 f56, sgt1934 f54, sgt1935 f97, sgt1936 f67, sgt1937 f31, sgt1938 f30, sgt1939 f62.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (5 printings): sgt1913 f161, sgt1914 f82, sgt1915 f50, sgt1916 f51, sgt1917 f52.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
