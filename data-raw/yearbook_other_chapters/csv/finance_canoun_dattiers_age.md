# Canoun des dattiers. a) Relevé par caïdat du nombre d'arbres d'après leur âge

*Tax on date palms (canoun des dattiers): trees by caïdat, kind and age.*

Source: *Statistique générale de la Tunisie*, chapter *Finances*, editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1937, sgt1938. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views: sgt1914 (`bc6p06z32vj`): p. 142, f129, p. 143, f129; sgt1915 (`bc6p06xjjwk`): p. 134, f78, p. 135, f78; sgt1916 (`bc6p06xk9vb`): p. 134, f79, p. 135, f79; sgt1917 (`bc6p06xm9zn`): p. 136, f79, p. 137, f79; sgt1918 (`bc6p06xkhhr`): p. 146, f84, p. 147, f84; sgt1919 (`bc6p06x1hp2`): p. 164, f93, p. 165, f93; sgt1920 (`bc6p06xn9c2`): p. 168, f96, p. 169, f96; sgt1921 (`bc6p06x1hnq`): p. 188, f105, p. 189, f105; sgt1922 (`bpt6k9105649x`): p. 188, f212, p. 189, f213; sgt1923 (`bpt6k9105649x`): p. 200, f702, p. 201, f703; sgt1924 (`bpt6k9105649x`): p. 208, f1198, p. 209, f1199; sgt1925 (`bpt6k9105650k`): p. 244, f268, p. 245, f269; sgt1926 (`bpt6k9105650k`): p. 220, f784, p. 221, f785; sgt1927 (`bpt6k91056510`): p. 218, f246, p. 219, f247; sgt1928 (`bpt6k91056510`): p. 218, f770, p. 219, f771; sgt1929 (`bpt6k9105652d`): p. 220, f248, p. 221, f249; sgt1930 (`bpt6k9105652d`): p. 220, f782, p. 221, f783; sgt1931 (`bc6p06z32h3`): p. 230, f208, p. 231, f208; sgt1932 (`bc6p06xpg03`): p. 232, f129, p. 233, f129; sgt1933 (`bc6p06xpt1j`): p. 124, f75, p. 125, f75; sgt1934 (`bc6p06xk6pp`): p. 120, f73, p. 121, f73; sgt1935 (`bpt6k9105653t`): p. 114, f134, p. 115, f135; sgt1937 (`bc6p06xjj40`): p. 102, f54, p. 103, f54; sgt1938 (`bc6p06xkf8q`): p. 102, f54, p. 103, f54.

Transcriptions: `../transcribed/finance_canoun_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_finance_canoun.py build`.

Rows: 5500. Years: 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1937, 1938.

Unit: number of trees; value_type: count.

Printed once per edition, each printing for its own year: every edition is kept (SPEC_ADDENDUM rule 5); `census` is the edition, `year` the year of the tree census (1er novembre <year>, printed in the title of a)).

## Columns

- `census`: edition (source code, see EDITIONS.md)
- `table_id`: transcription section (table a), b) or c))
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN) of the page the cell is printed on
- `year`: year of the census of the trees: the year of the "1er novembre <year>" printed in the title of a) (the edition year, except sgt1925 dattiers, titled 1924); b) and c) take the year of their a)
- `region`: région as printed, with its chef-lieu in brackets for the olive tables (from sgt1925: "1re Région (Bizerte)" ... "5me Région (Sfax)", "Territoires militaires du Sud"; date-palm tables: "5e Région", "Territoires militaires"); empty in sgt1922-sgt1924, which list caïdats only
- `controle_civil`: contrôle civil as printed (olive tables from sgt1925; empty otherwise)
- `caidat`: caïdat as printed in that table (spelling varies between editions and between a), b), c): Majeur / Madjeurs, Hammama / Hemmama, Ouled-Ayar / Oulad Ayar, Kef / Le Kef...); "Cap-Bon - Nabeul" and "Cap-Bon - Soliman" = the two lines printed under the brace of the caïdat Cap-Bon
- `tree_kind`: `degla` (dattiers degla, the deglet nour palms) or `common` (dattiers communs)
- `tree_kind_fr`: printed block / column heading
- `age_class`: `male` (mâles, date palms), `wild` (arbres sauvages, olive trees), `under_1` (moins d'un an), `age_01` .. `age_19` (1 an .. 19 ans: young trees, not taxed), `taxable_20_plus` (20 ans imposables)
- `age_class_fr`: printed column heading
- `value`: printed count (» = 0)
- `flag`: empty, or `total_mismatch` (printed value kept; the line TOTAL and the column Totaux, or the other tables of the same edition, identify it as the faulty cell; see the notes), `row_realigned` (figures printed on the line of another caïdat, stored under the caïdat they belong to; see the notes), `derived_from_totals` (digits lost in the gutter fold; value = line TOTAL minus the other cells of the line)

Two blocks, Dattiers degla and Dattiers communs, each by caïdat (the date-palm caïdats of the south: Nefzaoua, Ouerghemma, L'Arad / Gabès, Gafsa, Djerid / Tozeur) with columns 2 Mâles (male palms, not taxed), 3 Moins d'un an, 4-22 1 an .. 19 ans, 23 Total des jeunes, 24 20 ans imposables, 25 Total des colonnes 2, 23 et 24. Stored: columns 2-22 and 24; Total des jeunes, Total and the Totaux lines are checks. A palm becomes taxable at 20 years; the young trees move one age column per edition. Printed sgt1922-sgt1930 and sgt1935 (from sgt1925 grouped under 5e Région / Territoires militaires; Gabès and Tozeur replace L'Arad and Djerid; Matmata added in sgt1935). The sgt1925 title still reads "1er novembre 1924" (year coded 1924; figures differ from sgt1924).

Footnotes: none printed under these tables.

## Validation

- Checks against printed totals and identities: 1748; passed: 1690; failed: 58.

Every failure was re-read on zoomed native-resolution crops; printed values are kept. Explanation, by edition:

  - sgt1922: Djerid degla Total des jeunes printed 57.352, the ages sum to 56.352; the column Totaux 62.551 follows the misprint (c) non imposés 2.338 + 55.014 = 57.352 also; check column, not stored).
  - sgt1928: Degla Tozeur 18 ans printed 8.138 (Total des jeunes requires 8.183, as in sgt1927): flagged; the column Totaux 9.500 and Total des jeunes 113.524 are 1 off their lines (check line).
  - sgt1925: Communs: Nefzaoua moins d'un an printed 91.022 (Total des jeunes, the column Totaux and c) require 71.022; flagged); Gafsa Total des jeunes printed 18.923 for 12.923 (check column).

Failed checks:

  - sgt1914 dattiers_age communs Totaux m: sum of the lines (f129): cells give 474375, printed 444375 (difference -30000)
  - sgt1915 dattiers_age communs Totaux tj: sum of the lines (f78): cells give 615240, printed 615239 (difference -1)
  - sgt1917 dattiers_age communs Totaux a15: sum of the lines (f79): cells give 197467, printed 87102 (difference -110365)
  - sgt1917 dattiers_age communs Totaux a16: sum of the lines (f79): cells give 10798, printed 121163 (difference 110365)
  - sgt1918 dattiers_age degla Totaux a16: sum of the lines (f84): cells give 3048, printed 2748 (difference -300)
  - sgt1918 dattiers_age degla Totaux tj: sum of the lines (f84): cells give 44600, printed 44300 (difference -300)
  - sgt1918 dattiers_age communs Totaux m: sum of the lines (f84): cells give 474320, printed 444320 (difference -30000)
  - sgt1918 dattiers_age communs Totaux tj: sum of the lines (f84): cells give 615176, printed 615177 (difference 1)
  - sgt1920 dattiers_age communs Totaux tj: sum of the lines (f96): cells give 1040286, printed 1040291 (difference 5)
  - sgt1921 dattiers_age communs Totaux a14: sum of the lines (f105): cells give 117316, printed 14090 (difference -103226)
  - sgt1921 dattiers_age communs Totaux a15: sum of the lines (f105): cells give 8080, printed 111306 (difference 103226)
  - sgt1925 dattiers_age communs Totaux a0: sum of the lines (f268): cells give 551990, printed 531990 (difference -20000)
  - sgt1925 dattiers_age communs Totaux tj: sum of the lines (f269): cells give 1036473, printed 1030473 (difference -6000)
  - sgt1928 dattiers_age degla Totaux a18: sum of the lines (f771): cells give 9456, printed 9500 (difference 44)
  - sgt1931 dattiers_age degla Totaux a6: sum of the lines (f208): cells give 70993, printed 68693 (difference -2300)
  - sgt1934 dattiers_age degla Totaux a3: sum of the lines (f73): cells give 5, printed 0 (difference -5)
  - sgt1934 dattiers_age degla Totaux a4: sum of the lines (f73): cells give 15228, printed 15233 (difference 5)
  - sgt1934 dattiers_age communs Totaux a3: sum of the lines (f73): cells give 980, printed 0 (difference -980)
  - sgt1934 dattiers_age communs Totaux a4: sum of the lines (f73): cells give 1859, printed 2839 (difference 980)
  - sgt1934 dattiers_age communs Totaux a8: sum of the lines (f73): cells give 236373, printed 530752 (difference 294379)
  - sgt1934 dattiers_age communs Totaux a9: sum of the lines (f73): cells give 294379, printed 0 (difference -294379)
  - sgt1937 dattiers_age degla Totaux tj: sum of the lines (f54): cells give 102413, printed 102403 (difference -10)
  - sgt1937 dattiers_age communs Totaux tot: sum of the lines (f54): cells give 2481410, printed 2481110 (difference -300)
  - sgt1914 dattiers_age communs Ouerghemma: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 94247, printed 64247 (difference -30000)
  - sgt1914 dattiers_age communs Gafsa: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 3480, printed 3959 (difference 479)
  - sgt1914 dattiers_age communs Djérid: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 108842, printed 108363 (difference -479)
  - sgt1915 dattiers_age communs Gafsa: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 3480, printed 3959 (difference 479)
  - sgt1915 dattiers_age communs Djérid: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 108842, printed 108363 (difference -479)
  - sgt1915 dattiers_age communs TOTAUX: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 615240, printed 615239 (difference -1)
  - sgt1915 dattiers_age communs TOTAUX: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 2042042, printed 2042043 (difference 1)
  - sgt1918 dattiers_age degla Djérid: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 90500, printed 90200 (difference -300)
  - sgt1918 dattiers_age communs Ouerghemma: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 94247, printed 64247 (difference -30000)
  - sgt1918 dattiers_age communs Totaux: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 615176, printed 615177 (difference 1)
  - sgt1918 dattiers_age communs Totaux: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 2041573, printed 2041572 (difference -1)
  - sgt1920 dattiers_age communs Nefzaoua: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 189451, printed 388850 (difference 199399)
  - sgt1920 dattiers_age communs Nefzaoua: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 772421, printed 573022 (difference -199399)
  - sgt1920 dattiers_age communs Ouerghemma: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 9188, printed 26197 (difference 17009)
  - sgt1920 dattiers_age communs Ouerghemma: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 81256, printed 64247 (difference -17009)
  - sgt1920 dattiers_age communs L'Arad: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 304273, printed 401828 (difference 97555)
  - sgt1920 dattiers_age communs L'Arad: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 771701, printed 674146 (difference -97555)
  - sgt1920 dattiers_age communs Gafsa: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 3958, printed 24353 (difference 20395)
  - sgt1920 dattiers_age communs Gafsa: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 82295, printed 61900 (difference -20395)
  - sgt1920 dattiers_age communs Djérid: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 115072, printed 199058 (difference 83986)
  - sgt1920 dattiers_age communs Djérid: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 725997, printed 642011 (difference -83986)
  - sgt1920 dattiers_age communs Totaux: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 621942, printed 1040291 (difference 418349)
  - sgt1920 dattiers_age communs Totaux: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 2433675, printed 2015326 (difference -418349)
  - sgt1922 dattiers_age degla Djerid: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 56352, printed 57352 (difference 1000)
  - sgt1922 dattiers_age degla Totaux: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 61551, printed 62551 (difference 1000)
  - sgt1925 dattiers_age communs 5e Région ;  ; Gafsa: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 12923, printed 18923 (difference 6000)
  - sgt1925 dattiers_age communs 5e Région ;  ; Gafsa: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 79483, printed 73483 (difference -6000)
  - sgt1925 dattiers_age communs Territoires militaires ;  ; Nefzaoua: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 249311, printed 229311 (difference -20000)
  - sgt1928 dattiers_age degla 5e Région ;  ; Tozeur: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 98190, printed 98235 (difference 45)
  - sgt1928 dattiers_age degla Totaux: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 113523, printed 113524 (difference 1)
  - sgt1931 dattiers_age degla 5e Région ;  ; Tozeur: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 94988, printed 92988 (difference -2000)
  - sgt1931 dattiers_age degla Territoires militaires ;  ; Nefzaoua: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 13518, printed 13218 (difference -300)
  - sgt1937 dattiers_age degla Territoires Militaires ;  ; Nefzaoua: Total des jeunes = moins d'un an + 1 .. 19 ans: cells give 11127, printed 11137 (difference 10)
  - sgt1937 dattiers_age degla Territoires Militaires ;  ; Nefzaoua: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 17269, printed 17259 (difference -10)
  - sgt1937 dattiers_age communs Totaux: Total = col. 2 + Total des jeunes + 20 ans imposables: cells give 2481410, printed 2481110 (difference -300)

- Flagged cells: total_mismatch: 2.

  - sgt1925 p.244 Nefzaoua / common / under_1 = 91022 (total_mismatch)
  - sgt1928 p.219 Tozeur / degla / age_18 = 8138 (total_mismatch)

## Image versus OCR

- Read cell by cell on native-resolution crops of the page images (strips of rows, gutter columns on both views of the spread, every failing check re-read zoomed): sgt1914 f129, sgt1914 f129, sgt1914 f129, sgt1914 f129, sgt1915 f78, sgt1915 f78, sgt1915 f78, sgt1915 f78, sgt1916 f79, sgt1916 f79, sgt1916 f79, sgt1916 f79, sgt1917 f79, sgt1917 f79, sgt1917 f79, sgt1917 f79, sgt1918 f84, sgt1918 f84, sgt1918 f84, sgt1918 f84, sgt1919 f93, sgt1919 f93, sgt1919 f93, sgt1919 f93, sgt1920 f96, sgt1920 f96, sgt1920 f96, sgt1920 f96, sgt1921 f105, sgt1921 f105, sgt1921 f105, sgt1921 f105, sgt1922 f212, sgt1922 f213, sgt1922 f212, sgt1922 f213, sgt1923 f702, sgt1923 f703, sgt1923 f702, sgt1923 f703, sgt1924 f1198, sgt1924 f1199, sgt1924 f1198, sgt1924 f1199, sgt1925 f268, sgt1925 f269, sgt1925 f268, sgt1925 f269, sgt1926 f784, sgt1926 f785, sgt1926 f784, sgt1926 f785, sgt1927 f246, sgt1927 f247, sgt1927 f246, sgt1927 f247, sgt1928 f770, sgt1928 f771, sgt1928 f770, sgt1928 f771, sgt1929 f248, sgt1929 f249, sgt1929 f248, sgt1929 f249, sgt1930 f782, sgt1930 f783, sgt1930 f782, sgt1930 f783, sgt1931 f208, sgt1931 f208, sgt1931 f208, sgt1931 f208, sgt1932 f129, sgt1932 f129, sgt1932 f129, sgt1932 f129, sgt1933 f75, sgt1933 f75, sgt1933 f75, sgt1933 f75, sgt1934 f73, sgt1934 f73, sgt1934 f73, sgt1934 f73, sgt1935 f134, sgt1935 f135, sgt1935 f134, sgt1935 f135, sgt1937 f54, sgt1937 f54, sgt1937 f54, sgt1937 f54, sgt1938 f54, sgt1938 f54, sgt1938 f54, sgt1938 f54.
- The Gallica OCR was not used (no cell is flagged `ocr_corrected`).

Survey of the canoun tables in every edition: `finance_canoun_survey.md`.
