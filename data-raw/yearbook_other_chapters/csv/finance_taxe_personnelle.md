# Taxe personnelle. Etat des contribuables imposés à la taxe personnelle

*Personal tax (taxe personnelle): taxpayers by caïdat and nationality.*

Source: *Statistique générale de la Tunisie*, chapter *Finances*, editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1914 (`bc6p06z32vj`): p. 135, f125; sgt1915 (`bc6p06xjjwk`): p. 127, f74; sgt1916 (`bc6p06xk9vb`): p. 127, f75; sgt1917 (`bc6p06xm9zn`): p. 129, f75; sgt1918 (`bc6p06xkhhr`): p. 136, f79; sgt1919 (`bc6p06x1hp2`): p. 139, f80; sgt1920 (`bc6p06xn9c2`): p. 143, f83; sgt1921 (`bc6p06x1hnq`): p. 163, f92; sgt1922 (`bpt6k9105649x`): p. 163, f187; sgt1923 (`bpt6k9105649x`): p. 175, f677; sgt1924 (`bpt6k9105649x`): p. 183, f1173; sgt1925 (`bpt6k9105650k`): p. 194, f218; sgt1926 (`bpt6k9105650k`): p. 210, f774; sgt1927 (`bpt6k91056510`): p. 208, f236; sgt1928 (`bpt6k91056510`): p. 208, f760; sgt1929 (`bpt6k9105652d`): p. 210, f238; sgt1930 (`bpt6k9105652d`): p. 214, f772; sgt1931 (`bc6p06z32h3`): p. 220, f199; sgt1932 (`bc6p06xpg03`): p. 222, f124.

Transcriptions: `../transcribed/finance_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_finance.py build`.

Rows: 3942. Years: 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932.

Unit: number of taxpayers (contribuables imposés); value_type: count.

Printed once per edition, each printing for its own period (cumulative to a later year, or another tax year): every edition is kept (SPEC_ADDENDUM rule 5); `census` is the edition, `year` the year the printing refers to.

## Columns

- `census`: edition (source code; every edition printing the table is kept, rule 5)
- `table_id`: transcription section
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the roll (no year printed: the edition year)
- `region`: région as printed (sgt1925 on; "Territoires militaires du Sud" for the southern caïdats); empty when the table lists caïdats only
- `controle_civil`: contrôle civil as printed (sgt1925 on); empty when the table lists caïdats only
- `caidat`: caïdat as printed; two caïdats joined by ", " = a figure printed once for both (bracket)
- `nationality`: nationality of the taxpayers: `french`, `italian`, `british_maltese` (Anglais et Maltais), `spanish`, `greek`, `other_european`, `tunisian` (sujets tunisiens)
- `nationality_fr`: printed column head
- `value`: number of taxpayers (contribuables imposés)
- `flag`: empty, or `ocr_corrected` (image reading differs from the Gallica OCR), `total_mismatch` (printed value kept; identified by a failed check as the faulty cell, see Validation), `illegible` (value NA), `not_applicable` (nothing printed, value NA), `derived_from_totals` (digits hidden in the binding; value = the printed row total minus the other cells of the row, see the notes)

Printed in every edition sgt1922-sgt1930 (not from sgt1935): one page in sgt1922-sgt1924 ("Etat des contribuables imposés à la taxe personnelle", caïdats only), a two-page spread from sgt1925 (by région, contrôle civil and caïdat; "soumis à" from sgt1926). No year is printed: `year` is the edition year. The list of caïdats changes (Djerba from sgt1923, Djebeniana from sgt1927, Tatahouine from sgt1928; sgt1922-sgt1924 bracket Ouled-Aoun and Ouled-Ayar, with the European columns and the Total printed once for both and the Sujets tunisiens separately: stored as caïdat "Ouled-Aoun, Ouled-Ayar" for the European nationalities and under each caïdat for the Tunisians).

Columns stored: Français, Italiens, Anglais et Maltais, Espagnols, Grecs, Autres Européens, Sujets tunisiens. Total des Européens, Total and the Totaux line are checks, not stored.

Failed checks, each re-read on zoomed native-resolution crops. sgt1930 La Skhira: Français printed 49 (legible on both sides of the gutter), the Total des Européens 56, the Total 7.667 and the Totaux of the Français column (24.490) all require 40: the Français cell is flagged `total_mismatch` (printed value kept). Misprinted check figures, no stored cell involved: sgt1925 Total of Zaghouan printed 11.166 for 11.156 and of L'Arad 18.504 for 18.514 (the two errors cancel in the Totaux); sgt1929 Total of Sfax printed 26.350 for 26.530 (the Totaux 623.943 is right).

Survey of the whole chapter in every edition: `finance_survey.md`.

## Validation

- Checks against printed totals and identities: 1342; passed: 1305; failed: 37.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1914 p.135 (f125) taxe Kairouan: Total des Européens = six nationalities: cells give 214, printed 224 (difference 10)
  - sgt1914 p.135 (f125) taxe Kairouan: Total = Européens + Sujets tunisiens: cells give 15941, printed 15931 (difference -10)
  - sgt1914 p.135 (f125) taxe TOTAUX fr: Totaux = sum of the lines: cells give 14829, printed 14826 (difference -3)
  - sgt1914 p.135 (f125) taxe TOTAUX eur: Totaux = sum of the lines: cells give 47517, printed 47504 (difference -13)
  - sgt1914 p.135 (f125) taxe TOTAUX tot: Totaux = sum of the lines: cells give 553601, printed 553598 (difference -3)
  - sgt1915 p.127 (f74) taxe TOTAUX: Total des Européens = six nationalities: cells give 39819, printed 39809 (difference -10)
  - sgt1915 p.127 (f74) taxe TOTAUX it: Totaux = sum of the lines: cells give 24714, printed 24724 (difference 10)
  - sgt1916 p.127 (f75) taxe Gafsa: Total des Européens = six nationalities: cells give 800, printed 796 (difference -4)
  - sgt1916 p.127 (f75) taxe TOTAUX oth: Totaux = sum of the lines: cells give 1331, printed 1327 (difference -4)
  - sgt1917 p.129 (f75) taxe Sousse: Total des Européens = six nationalities: cells give 1510, printed 1508 (difference -2)
  - sgt1917 p.129 (f75) taxe TOTAUX gr: Totaux = sum of the lines: cells give 278, printed 276 (difference -2)
  - sgt1918 p.136 (f79) taxe Kairouan: Total des Européens = six nationalities: cells give 117, printed 118 (difference 1)
  - sgt1918 p.136 (f79) taxe Djelass: Total des Européens = six nationalities: cells give 105, printed 104 (difference -1)
  - sgt1918 p.136 (f79) taxe Kef: Total des Européens = six nationalities: cells give 389, printed 391 (difference 2)
  - sgt1918 p.136 (f79) taxe Tadjerouine: Total des Européens = six nationalities: cells give 979, printed 977 (difference -2)
  - sgt1919 p.139 (f80) taxe L'Arad: Total des Européens = six nationalities: cells give 309, printed 312 (difference 3)
  - sgt1919 p.139 (f80) taxe Sousse: Total des Européens = six nationalities: cells give 1258, printed 1288 (difference 30)
  - sgt1919 p.139 (f80) taxe Totaux fr: Totaux = sum of the lines: cells give 7635, printed 7668 (difference 33)
  - sgt1921 p.163 (f92) taxe Mateur: Total des Européens = six nationalities: cells give 769, printed 739 (difference -30)
  - sgt1921 p.163 (f92) taxe Nefzaoua: Total = Européens + Sujets tunisiens: cells give 8523, printed 8623 (difference 100)
  - sgt1921 p.163 (f92) taxe Totaux: Total des Européens = six nationalities: cells give 41107, printed 41407 (difference 300)
  - sgt1921 p.163 (f92) taxe Totaux uk: Totaux = sum of the lines: cells give 3889, printed 3559 (difference -330)
  - sgt1921 p.163 (f92) taxe Totaux tun: Totaux = sum of the lines: cells give 479535, printed 479635 (difference 100)
  - sgt1925 p.194 (f218) taxe 2me Région ; Zaghouan ; Zaghouan: Total = Européens + Sujets tunisiens: cells give 11156, printed 11166 (difference 10)
  - sgt1925 p.194 (f218) taxe 5me Région ; Gabès ; L'Arad: Total = Européens + Sujets tunisiens: cells give 18514, printed 18504 (difference -10)
  - sgt1929 p.210 (f238) taxe 5me Région ; Sfax ; Sfax: Total = Européens + Sujets tunisiens: cells give 26530, printed 26350 (difference -180)
  - sgt1929 p.210 (f238) taxe Totaux tot: Totaux = sum of the lines: cells give 623763, printed 623943 (difference 180)
  - sgt1930 p.214 (f772) taxe 5me Région ; Sfax ; La Skhira: Total des Européens = six nationalities: cells give 65, printed 56 (difference -9)
  - sgt1930 p.214 (f772) taxe Totaux fr: Totaux = sum of the lines: cells give 24499, printed 24490 (difference -9)
  - sgt1931 p.220 (f199) taxe 3me Région ; Mactar ; Oulad Ayar: Total des Européens = six nationalities: cells give 62, printed 65 (difference 3)
  - sgt1931 p.220 (f199) taxe 3me Région ; Mactar ; Oulad Ayar: Total = Européens + Sujets tunisiens: cells give 10702, printed 10703 (difference 1)
  - sgt1931 p.220 (f199) taxe Totaux it: Totaux = sum of the lines: cells give 24024, printed 24028 (difference 4)
  - sgt1931 p.220 (f199) taxe Totaux eur: Totaux = sum of the lines: cells give 54259, printed 54260 (difference 1)
  - sgt1932 p.222 (f124) taxe 2me Région ; Zaghouan ; Zaghouan: Total = Européens + Sujets tunisiens: cells give 13486, printed 13386 (difference -100)
  - sgt1932 p.222 (f124) taxe 3me Région ; Medjez-el-Bab ; Medjez-el-Bab: Total = Européens + Sujets tunisiens: cells give 13503, printed 13513 (difference 10)
  - sgt1932 p.222 (f124) taxe Totaux eur: Totaux = sum of the lines: cells give 55765, printed 55768 (difference 3)
  - sgt1932 p.222 (f124) taxe Totaux tot: Totaux = sum of the lines: cells give 660294, printed 660387 (difference 93)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: ocr_corrected: 79, total_mismatch: 1.

  - sgt1922 p.163 1922  /  / Djérid / tunisian = 9408 (ocr_corrected)
  - sgt1922 p.163 1922  /  / Kef / tunisian = 15263 (ocr_corrected)
  - sgt1922 p.163 1922  /  / Nefzaoua / tunisian = 8828 (ocr_corrected)
  - sgt1923 p.175 1923  /  / L'Arad / french = 168 (ocr_corrected)
  - sgt1923 p.175 1923  /  / Kef / tunisian = 14668 (ocr_corrected)
  - sgt1923 p.175 1923  /  / Souk-el-Arba / tunisian = 23998 (ocr_corrected)
  - sgt1924 p.183 1924  /  / L'Arad / italian = 80 (ocr_corrected)
  - sgt1924 p.183 1924  /  / Mateur / french = 284 (ocr_corrected)
  - sgt1924 p.183 1924  /  / Monastir / british_maltese = 41 (ocr_corrected)
  - sgt1924 p.183 1924  /  / Sousse / tunisian = 29451 (ocr_corrected)
  - sgt1924 p.183 1924  /  / Tunis et Banlieue / french = 8470 (ocr_corrected)
  - sgt1924 p.183 1924  /  / Tunis et Banlieue / british_maltese = 2225 (ocr_corrected)
  - sgt1925 p.194 1925 1re Région / Béja / Béja / french = 384 (ocr_corrected)
  - sgt1925 p.194 1925 1re Région / Bizerte / Mateur / french = 300 (ocr_corrected)
  - sgt1925 p.194 1925 1re Région / Tabarka / Aïn-Draham / french = 291 (ocr_corrected)
  - sgt1925 p.194 1925 1re Région / Souk-el-Arba / Souk-el-Arba / french = 355 (ocr_corrected)
  - sgt1925 p.194 1925 1re Région / Souk-el-Arba / Souk-el-Arba / tunisian = 24433 (ocr_corrected)
  - sgt1925 p.194 1925 2me Région / Tunis / Banlieue / french = 9943 (ocr_corrected)
  - sgt1925 p.194 1925 5me Région / Sfax / La Skhira / tunisian = 7422 (ocr_corrected)
  - sgt1925 p.194 1925 5me Région / Gabès / L'Arad / french = 167 (ocr_corrected)
  - sgt1926 p.210 1926 1re Région / Béja / Béja / italian = 441 (ocr_corrected)
  - sgt1926 p.210 1926 1re Région / Béja / Béja / tunisian = 18168 (ocr_corrected)
  - sgt1926 p.210 1926 1re Région / Bizerte / Bizerte / italian = 1323 (ocr_corrected)
  - sgt1926 p.210 1926 1re Région / Bizerte / Bizerte / tunisian = 16509 (ocr_corrected)
  - sgt1926 p.210 1926 1re Région / Bizerte / Mateur / french = 282 (ocr_corrected)
  - sgt1926 p.210 1926 1re Région / Tabarka / Aïn-Draham / italian = 216 (ocr_corrected)
  - sgt1926 p.210 1926 1re Région / Souk-el-Arba / Souk-el-Arba / italian = 355 (ocr_corrected)
  - sgt1926 p.210 1926 2me Région / Tunis / Banlieue / spanish = 67 (ocr_corrected)
  - sgt1926 p.210 1926 2me Région / Tunis / Banlieue / other_european = 625 (ocr_corrected)
  - sgt1926 p.210 1926 2me Région / Tunis / Banlieue / tunisian = 45726 (ocr_corrected)
  - sgt1926 p.210 1926 2me Région / Zaghouan / Zaghouan / italian = 423 (ocr_corrected)
  - sgt1926 p.210 1926 2me Région / Grombalia / Cap Bon / italian = 972 (ocr_corrected)
  - sgt1926 p.210 1926 2me Région / Grombalia / Cap Bon / greek = 6 (ocr_corrected)
  - sgt1926 p.210 1926 3me Région / Le Kef / Tadjerouine / italian = 849 (ocr_corrected)
  - sgt1926 p.210 1926 3me Région / Le Kef / Tadjerouine / spanish = 6 (ocr_corrected)
  - sgt1926 p.210 1926 3me Région / Mactar / Oulad Ayar / tunisian = 9694 (ocr_corrected)
  - sgt1926 p.210 1926 4me Région / Sousse / Mahdia / french = 78 (ocr_corrected)
  - sgt1926 p.210 1926 4me Région / Sousse / Monastir / spanish = 6 (ocr_corrected)
  - sgt1926 p.210 1926 5me Région / Sfax / La Skhira / french = 9 (ocr_corrected)
  - sgt1926 p.210 1926 5me Région / Sfax / La Skhira / tunisian = 7549 (ocr_corrected)
  - sgt1926 p.210 1926 5me Région / Sfax / Sfax / other_european = 56 (ocr_corrected)
  - sgt1926 p.210 1926 5me Région / Gabès / L'Arad / tunisian = 19681 (ocr_corrected)
  - sgt1926 p.210 1926 5me Région / Gafsa / Hemmama / italian = 104 (ocr_corrected)
  - sgt1926 p.210 1926 5me Région / Gafsa / Hemmama / tunisian = 16156 (ocr_corrected)
  - sgt1926 p.210 1926 5me Région / Gafsa / Gafsa / italian = 458 (ocr_corrected)
  - sgt1926 p.210 1926 Territoires militaires du Sud /  / Ouerghema / french = 63 (ocr_corrected)
  - sgt1927 p.208 1927 1re Région / Bizerte / Bizerte / italian = 1306 (ocr_corrected)
  - sgt1927 p.208 1927 2me Région / Tunis-Ville et banlieue / Banlieue / french = 12730 (ocr_corrected)
  - sgt1927 p.208 1927 2me Région / Zaghouan / Zaghouan / french = 498 (ocr_corrected)
  - sgt1927 p.208 1927 2me Région / Grombalia / Cap Bon / french = 404 (ocr_corrected)
  - sgt1927 p.208 1927 3me Région / Téboursouk / Téboursouk / italian = 128 (ocr_corrected)
  - sgt1927 p.208 1927 3me Région / Mactar / Oulad Aoun / french = 28 (ocr_corrected)
  - sgt1927 p.208 1927 5me Région / Sfax / Sfax / other_european = 61 (ocr_corrected)
  - sgt1927 p.208 1927 5me Région / Gabès / L'Arad / french = 181 (ocr_corrected)
  - sgt1927 p.208 1927 5me Région / Gafsa / Gafsa / french = 566 (ocr_corrected)
  - sgt1928 p.208 1928 1re Région / Béja / Béja / french = 427 (ocr_corrected)
  - sgt1928 p.208 1928 1re Région / Bizerte / Bizerte / italian = 1344 (ocr_corrected)
  - sgt1928 p.208 1928 1re Région / Bizerte / Mateur / french = 315 (ocr_corrected)
  - sgt1928 p.208 1928 1re Région / Tabarka / Aïn-Draham / french = 236 (ocr_corrected)
  - sgt1928 p.208 1928 1re Région / Souk-el-Arba / Souk-el-Arba / french = 426 (ocr_corrected)
  - sgt1928 p.208 1928 2me Région / Tunis-Ville et banlieue / Banlieue / french = 12393 (ocr_corrected)
  - sgt1928 p.208 1928 2me Région / Zaghouan / Zaghouan / french = 492 (ocr_corrected)
  - sgt1928 p.208 1928 2me Région / Grombalia / Cap Bon / french = 415 (ocr_corrected)
  - sgt1928 p.208 1928 5me Région / Sfax / Djebeniana / tunisian = 11787 (ocr_corrected)
  - sgt1929 p.210 1929 1re Région / Bizerte / Bizerte / italian = 1395 (ocr_corrected)
  - sgt1929 p.210 1929 2me Région / Tunis-Ville et banlieue / Banlieue / french = 13689 (ocr_corrected)
  - sgt1929 p.210 1929 2me Région / Grombalia / Cap Bon / french = 406 (ocr_corrected)
  - sgt1929 p.210 1929 2me Région / Grombalia / Cap Bon / tunisian = 34197 (ocr_corrected)
  - sgt1929 p.210 1929 3me Région / Téboursouk / Téboursouk / french = 415 (ocr_corrected)
  - sgt1929 p.210 1929 4me Région / Thala / Fraichiches-Majeurs / french = 174 (ocr_corrected)
  - sgt1929 p.210 1929 5me Région / Sfax / Sfax / french = 1082 (ocr_corrected)
  - sgt1929 p.210 1929 5me Région / Gabès / L'Arad / tunisian = 18181 (ocr_corrected)
  - sgt1930 p.214 1930 1re Région / Bizerte / Bizerte / italian = 1356 (ocr_corrected)
  - sgt1930 p.214 1930 2me Région / Tunis-Ville et banlieue / Banlieue / french = 13701 (ocr_corrected)
  - sgt1930 p.214 1930 3me Région / Le Kef / Le Kef / french = 390 (ocr_corrected)
  - sgt1930 p.214 1930 3me Région / Medjez-el-Bab / Medjez-el-Bab / french = 665 (ocr_corrected)
  - sgt1930 p.214 1930 4me Région / Sousse / Sousse / french = 1189 (ocr_corrected)
  - sgt1930 p.214 1930 4me Région / Kairouan / Djelass / french = 129 (ocr_corrected)
  - sgt1930 p.214 1930 5me Région / Sfax / La Skhira / french = 49 (total_mismatch)
  - sgt1930 p.214 1930 5me Région / Gafsa / Hemmama / italian = 41 (ocr_corrected)

## Image versus OCR

- Read cell by cell on the page images (15 printings): sgt1918 f79, sgt1919 f80, sgt1920 f83, sgt1921 f92, sgt1922 f187, sgt1923 f677, sgt1924 f1173, sgt1925 f218, sgt1926 f774, sgt1927 f236, sgt1928 f760, sgt1929 f238, sgt1930 f772, sgt1931 f199, sgt1932 f124.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (4 printings): sgt1914 f125, sgt1915 f74, sgt1916 f75, sgt1917 f75.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 79.
