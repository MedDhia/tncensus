# Juridiction des caïds, kahias ou khalifas délégués et des présidents des tribunaux régionaux : affaires civiles et pénales

*Jurisdiction of the caïds, kahias or khalifas and of the presidents of the regional courts: civil and penal cases.*

Source: *Statistique générale de la Tunisie*, chapter *Justice*, editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 61, f61; sgt1914 (`bc6p06z32vj`): p. 61, f64; sgt1915 (`bc6p06xjjwk`): p. 63, f42; sgt1916 (`bc6p06xk9vb`): p. 63, f43; sgt1917 (`bc6p06xm9zn`): p. 67, f44; sgt1918 (`bc6p06xkhhr`): p. 69, f45; sgt1919 (`bc6p06x1hp2`): p. 69, f45; sgt1920 (`bc6p06xn9c2`): p. 69, f46; sgt1921 (`bc6p06x1hnq`): p. 69, f45; sgt1922 (`bpt6k9105649x`): p. 69, f93; sgt1923 (`bpt6k9105649x`): p. 78, f576; sgt1924 (`bpt6k9105649x`): p. 76, f1066; sgt1925 (`bpt6k9105650k`): p. 77, f101; sgt1926 (`bpt6k9105650k`): p. 87, f651; sgt1927 (`bpt6k91056510`): p. 89, f113; sgt1928 (`bpt6k91056510`): p. 85, f637; sgt1929 (`bpt6k9105652d`): p. 87, f115; sgt1930 (`bpt6k9105652d`): p. 91, f649; sgt1931 (`bc6p06z32h3`): p. 97, f101; sgt1932 (`bc6p06xpg03`): p. 97, f61; sgt1933 (`bc6p06xpt1j`): p. 67, f46; sgt1934 (`bc6p06xk6pp`): p. 63, f45.

Transcriptions: `../transcribed/justice_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_justice.py build`.

Rows: 2980. Years: 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934.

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
- `jurisdiction`: caïdat, kahialik, khalifalik or president of a regional court, as printed
- `measure`: English code of the printed column (see measure_fr)
- `measure_fr`: printed French heading
- `value`: count of cases (integer); money in francs with centimes; percentages as printed
- `flag`: empty, `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected`

Cases judged by the caïds, kahias or khalifas (delegated) and by the presidents of the regional courts, per jurisdiction as printed ("Caïd de Béja", "Kahia de Soliman", "Khalifa des Beni-Zid", "Président de la Driba" …), civil and penal, per year. The TOTAUX line is a check only.

The list of jurisdictions changes almost every edition (new khalifaliks, renamings, Tamerza printed "Supprimé" from 1929, stored NA with flag `not_applicable`). Names are as printed in the edition the value is taken from, normalised to "Caïd de …", "Kahia de …", "Khalifa(t) de …", "Président (du Tribunal) de …" (the printed lines carry a dash for the repeated title). sgt1922-sgt1924 print "Khalifa de Sbeitla" twice (the second line from sgt1923; stored as "Khalifa de Sbeitla (second line)"; its figures continue from sgt1925 as "Khalifat de Sbikha" and are matched to it). Printings are matched on the place name (titles, accents and spelling variants such as Djemal / Djemmal, Djelass / Jlass normalised). In sgt1924 the 1924 column of the khalifas from Beni-Zid to Zarzis is printed one line off the 1923 column (sgt1925 prints the same figures one line lower, on Djemmal … Zarzis, consistent with its new list): 1924 is stored from sgt1925 and the sgt1924 cells appear among the differences below. sgt1924 and sgt1925 also swap the 1924 figures of the presidents of Sousse and Sfax. The "A reporter" / "Report" lines of sgt1925-sgt1930 are checks only.

sgt1925 prints the 1925 figures of the khalifalik of Touazine on the Utique line (Utique 136 / 114, Touazine »); sgt1926 prints them on the Touazine line (Touazine 136 / 114, Utique » / 17): the later printing is stored and the difference is listed below.

The page-by-page survey of the chapter in every edition (every table found, with views) is in `justice_survey.md` and in `justice_validation.json` (`_survey`).

## Validation

- Checks against printed totals and identities: 98; passed: 64; failed: 34.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.61 (f61) tn_caids penal:1912: lines vs TOTAL: cells give 21656, printed 22000 (difference 344)
  - sgt1913 p.61 (f61) tn_caids penal:1913: lines vs TOTAL: cells give 20858, printed 20860 (difference 2)
  - sgt1914 p.61 (f64) tn_caids penal:1914: lines vs TOTAL: cells give 23181, printed 23189 (difference 8)
  - sgt1915 p.63 (f42) tn_caids penal:1914: lines vs TOTAL: cells give 23181, printed 23189 (difference 8)
  - sgt1917 p.67 (f44) tn_caids civil:1917: lines vs TOTAL: cells give 16360, printed 17990 (difference 1630)
  - sgt1917 p.67 (f44) tn_caids penal:1917: lines vs TOTAL: cells give 23024, printed 22974 (difference -50)
  - sgt1918 p.69 (f45) tn_caids civil:1917: lines vs TOTAUX: cells give 16390, printed 17930 (difference 1540)
  - sgt1918 p.69 (f45) tn_caids penal:1917: lines vs TOTAUX: cells give 23014, printed 22974 (difference -40)
  - sgt1918 p.69 (f45) tn_caids penal:1918: lines vs TOTAUX: cells give 19838, printed 19984 (difference 146)
  - sgt1919 p.69 (f45) tn_caids civil:1918: lines vs TOTAUX: cells give 17344, printed 17353 (difference 9)
  - sgt1919 p.69 (f45) tn_caids civil:1919: lines vs TOTAUX: cells give 12846, printed 12806 (difference -40)
  - sgt1919 p.69 (f45) tn_caids penal:1918: lines vs TOTAUX: cells give 20060, printed 19984 (difference -76)
  - sgt1920 p.69 (f46) tn_caids civil:1919: lines vs TOTAUX: cells give 12846, printed 12806 (difference -40)
  - sgt1921 p.69 (f45) tn_caids civil:1921: lines vs TOTAUX: cells give 14944, printed 14844 (difference -100)
  - sgt1921 p.69 (f45) tn_caids penal:1920: lines vs TOTAUX: cells give 32308, printed 32808 (difference 500)
  - sgt1922 p.69 (f93) tn_caids civil:1921: lines vs TOTAUX: cells give 14939, printed 14844 (difference -95)
  - sgt1922 p.69 (f93) tn_caids civil:1922: lines vs TOTAUX: cells give 13512, printed 13572 (difference 60)
  - sgt1924 p.76 (f1066) tn_caids civil:1924: lines vs TOTAUX: cells give 13210, printed 13220 (difference 10)
  - sgt1924 p.76 (f1066) tn_caids penal:1924: lines vs TOTAUX: cells give 40547, printed 40558 (difference 11)
  - sgt1925 p.77 (f101) tn_caids penal:1924: lines vs TOTAUX: cells give 40557, printed 40547 (difference -10)
  - sgt1926 p.87 (f651) tn_caids penal:1926: lines vs A reporter: cells give 43839, printed 43842 (difference 3)
  - sgt1926 p.87 (f651) tn_caids civil:1926: lines vs TOTAUX: cells give 9324, printed 9334 (difference 10)
  - sgt1927 p.89 (f113) tn_caids penal:1926: lines vs A reporter: cells give 43841, printed 43842 (difference 1)
  - sgt1927 p.89 (f113) tn_caids civil:1926: lines vs TOTAUX: cells give 9328, printed 9334 (difference 6)
  - sgt1927 p.89 (f113) tn_caids penal:1927: lines vs TOTAUX: cells give 53263, printed 53163 (difference -100)
  - sgt1928 p.85 (f637) tn_caids penal:1927: lines vs TOTAUX: cells give 53263, printed 53163 (difference -100)
  - sgt1933 p.67 (f46) tn_caids civil:1932: lines vs TOTAUX: cells give 15193, printed 5913 (difference -9280)
  - sgt1933 p.67 (f46) tn_caids civil:1933: lines vs TOTAUX: cells give 13039, printed 5193 (difference -7846)
  - sgt1933 p.67 (f46) tn_caids penal:1932: lines vs TOTAUX: cells give 130525, printed 50877 (difference -79648)
  - sgt1933 p.67 (f46) tn_caids penal:1933: lines vs TOTAUX: cells give 114637, printed 42863 (difference -71774)
  - sgt1934 p.63 (f45) tn_caids civil:1933: lines vs TOTAUX: cells give 13039, printed 5193 (difference -7846)
  - sgt1934 p.63 (f45) tn_caids civil:1934: lines vs TOTAUX: cells give 10890, printed 4106 (difference -6784)
  - sgt1934 p.63 (f45) tn_caids penal:1933: lines vs TOTAUX: cells give 114637, printed 42863 (difference -71774)
  - sgt1934 p.63 (f45) tn_caids penal:1934: lines vs TOTAUX: cells give 114942, printed 41312 (difference -73630)

- Overlapping printings: 2500 cell comparisons with other editions printing the same cell; 83 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1913 /  / penal /  /  / ouledaoun / cases | sgt1913 | 173 | sgt1914 | 175 |
| 1913 /  / penal /  /  / ouledayar / cases | sgt1913 | 169 | sgt1914 | 160 |
| 1913 /  / penal /  /  / regba / cases | sgt1913 | 145 | sgt1914 | 154 |
| 1914 /  / penal /  /  / eldjem / cases | sgt1914 | 208 | sgt1915 | 203 |
| 1914 /  / penal /  /  / P:kef / cases | sgt1914 | 268 | sgt1915 | 263 |
| 1914 /  / penal /  /  / P:gabes / cases | sgt1914 | 638 | sgt1915 | 648 |
| 1917 /  / civil /  /  / majeur / cases | sgt1917 | 12 | sgt1918 | 42 |
| 1917 /  / penal /  /  / medjezelbab / cases | sgt1917 | 34 | sgt1918 | 24 |
| 1918 /  / penal /  /  / beja / cases | sgt1918 | 395 | sgt1919 | 595 |
| 1918 /  / civil /  /  / mahdia / cases | sgt1918 | 943 | sgt1919 | 934 |
| 1918 /  / penal /  /  / djerba / cases | sgt1918 | 428 | sgt1919 | 423 |
| 1918 /  / penal /  /  / P:gabes / cases | sgt1918 | 647 | sgt1919 | 674 |
| 1920 /  / penal /  /  / monastir / cases | sgt1920 | 818 | sgt1921 | 318 |
| 1921 /  / civil /  /  / monastir / cases | sgt1921 | 608 | sgt1922 | 603 |
| 1922 /  / civil /  /  / zarzis / cases | sgt1922 | 107 | sgt1923 | 167 |
| 1924 /  / civil /  /  / djemmal / cases | sgt1924 | 59 | sgt1925 | 227 |
| 1924 /  / penal /  /  / djemmal / cases | sgt1924 | 84 | sgt1925 | 692 |
| 1924 /  / civil /  /  / jlasselguebala / cases | sgt1924 | 345 | sgt1925 | 59 |
| 1924 /  / penal /  /  / jlasselguebala / cases | sgt1924 | 13 | sgt1925 | 94 |
| 1924 /  / civil /  /  / eldjem / cases | sgt1924 | 39 | sgt1925 | 345 |
| 1924 /  / penal /  /  / eldjem / cases | sgt1924 | 128 | sgt1925 | 13 |
| 1924 /  / civil /  /  / hadjebelaioun / cases | sgt1924 | 30 | sgt1925 | 39 |
| 1924 /  / penal /  /  / hadjebelaioun / cases | sgt1924 | 28 | sgt1925 | 128 |
| 1924 /  / civil /  /  / maknassi / cases | sgt1924 | 20 | sgt1925 | 30 |
| 1924 /  / penal /  /  / maknassi / cases | sgt1924 | 170 | sgt1925 | 28 |
| 1924 /  / civil /  /  / metlaoui / cases | sgt1924 | 0 | sgt1925 | 20 |
| 1924 /  / penal /  /  / metlaoui / cases | sgt1924 | 442 | sgt1925 | 170 |
| 1924 /  / civil /  /  / tebourba / cases | sgt1924 | 168 | sgt1925 | 0 |
| 1924 /  / penal /  /  / tebourba / cases | sgt1924 | 157 | sgt1925 | 442 |
| 1924 /  / civil /  /  / zarzis / cases | sgt1924 | 0 | sgt1925 | 117 |
| 1924 /  / penal /  /  / zarzis / cases | sgt1924 | 0 | sgt1925 | 179 |
| 1924 /  / civil /  /  / P:sousse / cases | sgt1924 | 770 | sgt1925 | 945 |
| 1924 /  / civil /  /  / P:sfax / cases | sgt1924 | 945 | sgt1925 | 770 |
| 1925 /  / civil /  /  / utique / cases | sgt1925 | 136 | sgt1926 | 0 |
| 1925 /  / penal /  /  / utique / cases | sgt1925 | 114 | sgt1926 | 0 |
| 1925 /  / civil /  /  / touazine / cases | sgt1925 | 0 | sgt1926 | 136 |
| 1925 /  / penal /  /  / touazine / cases | sgt1925 | 0 | sgt1926 | 114 |
| 1926 /  / penal /  /  / P:kef / cases | sgt1926 | 622 | sgt1927 | 624 |
| 1926 /  / civil /  /  / ouledouezzez / cases | sgt1926 | 0 | sgt1927 | 4 |
| 1931 /  / penal /  /  / matmata / cases | sgt1931 | 83 | sgt1932 | 85 |
| 1931 /  / penal /  /  / elhamma / cases | sgt1931 | 165 | sgt1932 | 105 |
| 1931 /  / penal /  /  / ksouressaf / cases | sgt1931 | 243 | sgt1932 | 57 |
| 1931 /  / civil /  /  / ousseltia / cases | sgt1931 | 0 | sgt1932 | 11 |
| 1931 /  / penal /  /  / ousseltia / cases | sgt1931 | 23 | sgt1932 | 243 |
| 1931 /  / civil /  /  / ebbaksour / cases | sgt1931 | 9 | sgt1932 | 15 |
| 1931 /  / civil /  /  / kalaakebira / cases | sgt1931 | 50 | sgt1932 | 101 |
| 1931 /  / penal /  /  / kalaakebira / cases | sgt1931 | 338 | sgt1932 | 23 |
| 1932 /  / civil /  /  / hemama / cases | sgt1932 | 21 | sgt1933 | 6 |
| 1932 /  / penal /  /  / regba / cases | sgt1932 | 375 | sgt1933 | 282 |
| 1932 /  / penal /  /  / enfida / cases | sgt1932 | 157 | sgt1933 | 269 |
| 1932 /  / penal /  /  / menzeltemime / cases | sgt1932 | 515 | sgt1933 | 834 |
| 1932 /  / penal /  /  / moknine / cases | sgt1932 | 387 | sgt1933 | 902 |
| 1932 /  / penal /  /  / raseldjebel / cases | sgt1932 | 445 | sgt1933 | 362 |
| 1932 /  / penal /  /  / tabarka / cases | sgt1932 | 259 | sgt1933 | 249 |
| 1932 /  / penal /  /  / tebourba / cases | sgt1932 | 489 | sgt1933 | 347 |
| 1932 /  / penal /  /  / testour / cases | sgt1932 | 246 | sgt1933 | 96 |
| 1932 /  / penal /  /  / bouarada / cases | sgt1932 | 94 | sgt1933 | 101 |
| 1932 /  / penal /  /  / chorbane / cases | sgt1932 | 47 | sgt1933 | 781 |
| 1932 /  / penal /  /  / djemmal / cases | sgt1932 | 581 | sgt1933 | 763 |
| 1932 /  / penal /  /  / eldjem / cases | sgt1932 | 284 | sgt1933 | 196 |
| 1932 /  / penal /  /  / elhamma / cases | sgt1932 | 87 | sgt1933 | 105 |
| 1932 /  / penal /  /  / feriana / cases | sgt1932 | 240 | sgt1933 | 130 |
| 1932 /  / penal /  /  / fahs / cases | sgt1932 | 293 | sgt1933 | 306 |
| 1932 /  / penal /  /  / gafour / cases | sgt1932 | 190 | sgt1933 | 143 |
| 1932 /  / penal /  /  / hadjebelaioun / cases | sgt1932 | 97 | sgt1933 | 89 |
| 1932 /  / penal /  /  / hemarna / cases | sgt1932 | 59 | sgt1933 | 47 |
| 1932 /  / penal /  /  / jlasselguebala / cases | sgt1932 | 42 | sgt1933 | 45 |
| 1932 /  / penal /  /  / kerkena / cases | sgt1932 | 76 | sgt1933 | 0 |
| 1932 /  / penal /  /  / ksour / cases | sgt1932 | 56 | sgt1933 | 57 |
| 1932 /  / penal /  /  / maknassi / cases | sgt1932 | 9 | sgt1933 | 12 |
| 1932 /  / penal /  /  / metlaoui / cases | sgt1932 | 61 | sgt1933 | 96 |
| 1932 /  / penal /  /  / mezzouna / cases | sgt1932 | 74 | sgt1933 | 51 |
| 1932 /  / penal /  /  / msaken / cases | sgt1932 | 878 | sgt1933 | 2239 |
| 1932 /  / penal /  /  / nefta / cases | sgt1932 | 91 | sgt1933 | 65 |
| 1932 /  / penal /  /  / kalaatessenam / cases | sgt1932 | 42 | sgt1933 | 49 |
| 1932 /  / penal /  /  / sbiba / cases | sgt1932 | 230 | sgt1933 | 228 |
| 1932 /  / penal /  /  / sers / cases | sgt1932 | 164 | sgt1933 | 142 |
| 1932 /  / penal /  /  / touazine / cases | sgt1932 | 62 | sgt1933 | 164 |
| 1932 /  / penal /  /  / utique / cases | sgt1932 | 159 | sgt1933 | 262 |
| 1932 /  / penal /  /  / zarzis / cases | sgt1932 | 224 | sgt1933 | 203 |
| 1932 /  / penal /  /  / ousseltia / cases | sgt1932 | 17 | sgt1933 | 0 |
| 1932 /  / penal /  /  / kalaakebira / cases | sgt1932 | 374 | sgt1933 | 23 |
| 1932 /  / penal /  /  / ebbaksour / cases | sgt1932 | 74 | sgt1933 | 82 |

- Flagged cells: not_applicable: 8, ocr_corrected: 3.

  - sgt1930 p.91 1929 civil / Khalifat de Tamerza / cases = NA (not_applicable)
  - sgt1931 p.97 1930 civil / Khalifat de Tamerza / cases = NA (not_applicable)
  - sgt1932 p.97 1931 civil / Khalifat de Tamerza / cases = NA (not_applicable)
  - sgt1932 p.97 1932 civil / Khalifat de Tamerza / cases = NA (not_applicable)
  - sgt1929 p.87 1928 civil / Président du Tribunal de Gabès / cases = 149 (ocr_corrected)
  - sgt1930 p.91 1929 penal / Khalifat de Tamerza / cases = NA (not_applicable)
  - sgt1931 p.97 1930 penal / Khalifat de Tamerza / cases = NA (not_applicable)
  - sgt1932 p.97 1931 penal / Khalifat de Tamerza / cases = NA (not_applicable)
  - sgt1932 p.97 1932 penal / Khalifat de Tamerza / cases = NA (not_applicable)
  - sgt1929 p.87 1928 penal / Président du Tribunal de Gabès / cases = 806 (ocr_corrected)
  - sgt1930 p.91 1929 penal / Président du Tribunal de la Driba / cases = 19380 (ocr_corrected)

## Image versus OCR

- Read cell by cell on the page images (14 printings): sgt1918 f45, sgt1919 f45, sgt1920 f46, sgt1921 f45, sgt1923 f576, sgt1924 f1066, sgt1925 f101, sgt1926 f651, sgt1927 f113, sgt1928 f637, sgt1931 f101, sgt1932 f61, sgt1933 f46, sgt1934 f45.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (8 printings): sgt1913 f61, sgt1914 f64, sgt1915 f42, sgt1916 f43, sgt1917 f44, sgt1922 f93 (civil 1921 column (whole column re-read on the image: sum 14.939, printed 14.844)), sgt1929 f115, sgt1930 f649 (Kairouan to Mateur; the rest OCR).
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 8.
