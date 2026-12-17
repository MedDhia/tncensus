# Mouvement général d'entrée et de sortie. Effectif au 31 décembre

*Prison population movement by prison: population at 1 January, entries and exits by kind, population at 31 December, days of detention (men and boys; women and girls).*

Source: *Statistique générale de la Tunisie*, chapter *Établissements pénitentiaires*, editions sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1918 (`bc6p06xkhhr`): p. 74, f48, p. 75, f48, p. 76, f49, p. 77, f49; sgt1919 (`bc6p06x1hp2`): p. 74, f48, p. 75, f48, p. 76, f49, p. 77, f49; sgt1920 (`bc6p06xn9c2`): p. 74, f49, p. 75, f49, p. 76, f50, p. 77, f50; sgt1921 (`bc6p06x1hnq`): p. 74, f48, p. 75, f48, p. 76, f49, p. 77, f50; sgt1922 (`bpt6k9105649x`): p. 74, f98, p. 75, f99, p. 76, f100, p. 77, f101; sgt1923 (`bpt6k9105649x`): p. 80, f582, p. 81, f583, p. 82, f584, p. 83, f585; sgt1924 (`bpt6k9105649x`): p. 82, f1072, p. 83, f1073, p. 84, f1074, p. 85, f1075; sgt1925 (`bpt6k9105650k`): p. 84, f108, p. 85, f109, p. 86, f110, p. 87, f111; sgt1926 (`bpt6k9105650k`): p. 96, f660, p. 97, f661; sgt1927 (`bpt6k91056510`): p. 94, f122, p. 95, f123; sgt1928 (`bpt6k91056510`): p. 94, f646, p. 95, f647; sgt1929 (`bpt6k9105652d`): p. 96, f124, p. 97, f125; sgt1930 (`bpt6k9105652d`): p. 100, f658, p. 101, f659; sgt1931 (`bc6p06z32h3`): p. 106, f109, p. 107, f109; sgt1932 (`bc6p06xpg03`): p. 106, f66, p. 107, f66; sgt1933 (`bc6p06xpt1j`): p. 76, f51, p. 77, f51; sgt1934 (`bc6p06xk6pp`): p. 72, f49, p. 73, f49; sgt1935 (`bpt6k9105653t`): p. 66, f86, p. 67, f87; sgt1936 (`bpt6k91056547`): p. 48, f59, p. 49, f60; sgt1937 (`bc6p06xjj40`): p. 48, f27, p. 49, f27; sgt1938 (`bc6p06xkf8q`): p. 46, f26, p. 47, f26; sgt1939 (`bpt6k9105739w`): p. 48, f54, p. 49, f55.

Transcriptions: `../transcribed/prisons_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_prisons.py build`.

Rows: 11641. Years: 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Units: persons; days of detention.

Printed once per edition for the edition year (SPEC_ADDENDUM rule 5): every edition is kept, with `year`; no year is printed by two editions.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section: `movement_men` (*Hommes et jeunes garçons*), `movement_women` (*Femmes et jeunes filles*)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number (the table is a two-page spread; each cell has its own page)
- `gallica_view`: Gallica view of the page the cell is printed on
- `year`: year of the figures (the edition year: each edition prints the table for its own year)
- `sex_group`: `men_boys` or `women_girls` (one table each)
- `sex_group_fr`: as printed in the table heading
- `establishment`: prison as printed
- `flow`: `stock` (population at 31 December of the previous year / of the year), `entry`, `exit`, `days`
- `measure`: column code: `start`, entries (`in_free`, `in_other_prisons`, `re_escape`, `re_colons`, `re_hospital`, `re_conditional`, `re_provisional`), exits (`out_sentence`, `out_pardon_amnesty`, `out_pardon`, `out_provisional`, `out_acquittal`, `out_conditional`, `out_administrative`, transfers `tr_central`, `tr_correction`, `tr_convict_depots`, `tr_other_prisons`, `tr_work_sites`, `tr_various`, `tr_hospitals`, `out_colons_controles`, `out_escaped`, `out_died`, `out_executed`), `end`, `detention_days`
- `measure_fr`: printed column heading (group heading, then column)
- `value`: persons (stocks, entries, exits) or days of detention
- `flag`: empty, `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable` (SPEC.md)

Two tables per edition, printed in every edition sgt1922-sgt1939 (a) and b) of *Mouvement de la population* sgt1922-sgt1924, e) and f) sgt1925-sgt1935, without a letter in sgt1936 and sgt1939, inside chapter IV): men and boys, women and girls, by prison. Each is a two-page spread (sgt1926-sgt1939: both tables on the same spread, men above, women below); every cell has the page and view it is printed on. sgt1936 and sgt1939 keep sgt1935's layout (transfers split en Algérie / en Tunisie; sgt1936-sgt1939 add *par amnistie* and *dépôt de forçats* en Algérie).

The columns are recast several times; each printed column has its own code and heading (`measure`, `measure_fr`), and a column not printed in an edition has no rows: réintégrés colons and *colons et contrôles* (sgt1922-sgt1923, men), transfers to *diverses localités* and *expulsés dirigés sur la frontière algérienne* (sgt1923-sgt1925), *maisons de correction* / *dépôts de forçats* / *chantiers extérieurs* / *diverses destinations* (sgt1926-sgt1930), the Algeria / Tunisia split of transfers and *venant des hôpitaux* (sgt1935). The prisons also change: La Goulette up to sgt1927 (sgt1927: all transferred out, no days), an "Hôpitaux" line with days only (sgt1930), Détachements extérieurs (sgt1935); the women's tables print only the nine prisons holding women from sgt1926.

Several headings print a wrong year (sgt1922-sgt1923 women "Entrées pendant l'année 1921 / 1922"; sgt1927 every heading one year behind; sgt1928-sgt1929 "Sorties pendant l'année 1927 / 1928", "Population au 31 décembre 1926"); the figures are those of the edition year (the starting population equals the previous edition's population at 31 December, below). sgt1929: the two halves of p. 97 carry each other's headings (Femmes above, Hommes below); stored by content.

Not stored: the "Total des entrées" and "Total des sorties" columns and the "Totaux" lines; they are the checks. Stored: population at 31 December of the previous year (`start`) and of the year (`end`), each kind of entry and exit, and the days of detention.

Checks: Total des entrées = the entry columns and Total des sorties = the exit columns on every line (Totaux included); population at 31 December = previous population + entries − exits on every line; every column against the Totaux line; per edition, men's + women's Totaux against the récapitulation's line for the year (start, entries, exits, end, days); per edition and prison, men's + women's days of detention against the days of table d) (*prisons_expenditure*; sgt1930: the "Hôpitaux" line is counted with Tunis, whose table d) days include it).

Failures involving only printed totals (not stored; re-read on enlarged crops): sgt1922 Totaux, transférés dans les maisons centrales printed 695 for lines summing to 605 (the Totaux line's Total des sorties 14.890 needs 605); sgt1928 and sgt1929 Totaux, par expiration de peine printed 7.468 and 6.459 for lines summing to 7.168 and 6.159 (both Totaux lines' Total des sorties need the sums); sgt1929 Totaux, de l'état de liberté printed 19.325 for 10.325; sgt1935 Sfax, Total des entrées printed 1.669 for cells summing to 1.569 (which gives Sfax's 31 December population and the column's printed 19.557).

sgt1935 men, unlocated: the bagnes tunisiens column prints 51 on the Tunis line and » on every other line, but 2.557 on the Totaux line; and six lines are short of their printed Total des sorties (Sousse 2, Tunis 18, Le Bardo 3, Porto-Farina 14, Djebel Djougar 8, Détachements extérieurs 6: 51 in all) while their 31 December populations check with the printed totals. The printed cells are kept, unflagged.

sgt1936 men, Tunis, transférés dans les maisons d'arrêt printed 345 where the line and the column total need 145 (flagged). sgt1939 men: the Totaux line's days of detention (1.267.582) are the men's lines (1.245.734) plus the women's (21.848), and the récapitulation prints the same 1.267.582 for 1939; the two failures this causes (men's days column, men + women days against the récapitulation) are the printing, not a cell.

Cross-table finding outside this file: sgt1924 Porto-Farina, men's days of detention 133.096 here against 133.086 in table d), whose days column is 10 short of its printed Totaux (an unlocated difference in *prisons_expenditure*): the table d) figure is the misprint; it is left as printed and unflagged there.

Every cell of every edition was read on the native-resolution page images (one crop per page half, the binding columns on separate enlarged crops), and each failing line or column re-read on a separate enlarged crop.

Cells flagged `total_mismatch` (printed value kept, re-read on a native-resolution crop): sgt1923: Béja / re_provisional (printed »: the Béja Total des entrées (256) and the column total (97) are both 5 more than the cells); sgt1925: Sousse / end (printed 183; 193 + 1.711 − 1.715 = 189, and the column total 3.094 (with the women's 70 the récapitulation's 3.164) needs 189); sgt1925: Sousse / out_provisional (printed »: the Sousse Total des sorties (38) and the column total (66) are both 7 more than the cells); sgt1929: Kairouan / out_provisional (printed 32: the Kairouan exits sum to 824 for a printed Total des sorties 866 (which gives the 31 December population), Le Kef's to 1.102 for 1.120, and the libération provisoire column to 960 for a printed 1.020 = 960 + 42 + 18; no other column is short); sgt1929: Le Kef / out_provisional (printed »: see Kairouan (Le Kef is 18 short)); sgt1929: Gabès / end (printed 57; 89 + 584 − 606 = 67, and the column total 1.921 needs 67); sgt1929: Bizerte / detention_days (printed 7.657: the days column sums to 927.134 for a printed 927.135, and men's + women's days (7.657 + 166) are 1 short of the 7.824 days of table d)); sgt1936: Tunis / tr_tun_remand (printed 345 (clear on an enlarged crop): the Tunis Total des sorties (9.782, which gives the 31 December population) and the column total (3.386) both need 145); sgt1929: Gabès / in_free (printed 3: the Gabès Total des entrées (10) and the column total (335) are both 6 more than the cells); sgt1935: Kairouan / detention_days (printed 12.986: the days column sums to 1.057.661 for a printed 1.077.661, and men's + women's days (12.986 + 2.101) are 20.000 short of the 35.087 days of table d)); sgt1929: Gabès / end, Gafsa / end, Kairouan / end, Le Kef / end, Sfax / end, Sousse / end, Tunis / end (the "Population au 31 décembre 1929" column repeats the "au 31 décembre 1928" column on every line (Totaux 67 for both); start + entries − exits gives 58 for all prisons, which with the men's 1.921 is the récapitulation's 1.979).

Continuity (each edition's population at 31 December of the previous year against the previous edition's population at 31 December, per table and prison, Totaux included): 528 comparisons, 35 differences (the stored cells among them are flagged `total_mismatch` in the earlier printing): men_boys Gabès: sgt1919 prints 43 at 31 December 1918, sgt1918 printed 39; men_boys Le Kef: sgt1919 prints 118 at 31 December 1918, sgt1918 printed 117; men_boys Kairouan: sgt1919 prints 89 at 31 December 1918, sgt1918 printed 88; men_boys Totaux: sgt1919 prints 2594 at 31 December 1918, sgt1918 printed 2588; men_boys Le Bardo: sgt1920 prints 176 at 31 December 1919, sgt1919 printed 172; men_boys Le Kef: sgt1920 prints 125 at 31 December 1919, sgt1919 printed 128; men_boys Kairouan: sgt1920 prints 88 at 31 December 1919, sgt1919 printed 89; men_boys Tunis: sgt1920 prints 1059 at 31 December 1919, sgt1919 printed 1078; men_boys Pénitencier Agricole du Djebel-Djougar: sgt1920 prints 385 at 31 December 1919, sgt1919 printed 401; men_boys Totaux: sgt1920 prints 2645 at 31 December 1919, sgt1919 printed 2680; men_boys Totaux: sgt1921 prints 3370 at 31 December 1920, sgt1920 printed 3353; men_boys Totaux: sgt1922 prints 3214 at 31 December 1921, sgt1921 printed 3227; men_boys Sousse: sgt1926 prints 189 at 31 December 1925, sgt1925 printed 183; men_boys Gabès: sgt1930 prints 67 at 31 December 1929, sgt1929 printed 57; men_boys Totaux: sgt1931 prints 2804 at 31 December 1930, sgt1930 printed 2285; men_boys Le Kef: sgt1932 prints 106 at 31 December 1931, sgt1931 printed 105; men_boys Gafsa: sgt1937 prints 50 at 31 December 1936, sgt1936 printed 49; men_boys Tunis: sgt1937 prints 1329 at 31 December 1936, sgt1936 printed 1328; men_boys TOTAUX: sgt1937 prints 3183 at 31 December 1936, sgt1936 printed 3181; women_girls Gabès: sgt1919 prints 2 at 31 December 1918, sgt1918 printed 6; women_girls Totaux: sgt1919 prints 138 at 31 December 1918, sgt1918 printed 142; women_girls Gabès: sgt1930 prints 0 at 31 December 1929, sgt1929 printed 2; women_girls Gafsa: sgt1930 prints 0 at 31 December 1929, sgt1929 printed 3; women_girls Kairouan: sgt1930 prints 4 at 31 December 1929, sgt1929 printed 0; women_girls Le Kef: sgt1930 prints 5 at 31 December 1929, sgt1929 printed 4; women_girls Sfax: sgt1930 prints 4 at 31 December 1929, sgt1929 printed 3; women_girls Sousse: sgt1930 prints 5 at 31 December 1929, sgt1929 printed 2; women_girls Tunis: sgt1930 prints 40 at 31 December 1929, sgt1929 printed 53; women_girls Totaux: sgt1930 prints 58 at 31 December 1929, sgt1929 printed 67; women_girls Tunis: sgt1932 prints 38 at 31 December 1931, sgt1931 printed 28; women_girls Totaux: sgt1932 prints 54 at 31 December 1931, sgt1931 printed 44; women_girls Gabès: sgt1935 prints 0 at 31 December 1934, sgt1934 printed 2; women_girls Gafsa: sgt1937 prints 1 at 31 December 1936, sgt1936 printed 2; women_girls Le Kef: sgt1937 prints 9 at 31 December 1936, sgt1936 printed 10; women_girls TOTAUX: sgt1937 prints 60 at 31 December 1936, sgt1936 printed 62.

Cells flagged `derived_from_totals`: sgt1939 movement_men / out_amnesty, 13 lines (column hidden under the fold of the binding (heading and figures; sgt1936 prints "par amnistie" at this place): each line's Total des sorties less its other printed exits (Béja 2, Bizerte 2, Sousse 18, Tunis 116, Djebel-Djougar 1, the other lines 0; 139 in all, the difference between the Totaux line's Total des sorties 19.724 and the sum of the printed column totals 19.585)).

Cells flagged `row_realigned` (stored on the line their content belongs to): sgt1922 Tunis / out_conditional: the 9 is printed on the line below (Pénitencier Agricole du Djebel-Djougar, whose label takes two lines); with it there neither line gives its printed Total des sorties, with it here both do; sgt1929 Tunis / out_died: the 97 is printed on the Sousse line (Sousse stored 0); with it there neither line gives its Total des sorties (1.454 for 1.357, 5.902 for 5.999), with it here both do.

## Validation

- Checks against printed totals and identities: 3073; passed: 2927; failed: 146.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1919 p.74 (f48) movement_men Sfax: in_total = in_free + in_other_prisons + re_escape + re_hospital + re_provisional: cells give 1940, printed 1943 (difference 3)
  - sgt1919 p.74 (f48) movement_men Kairouan: out_total = out_sentence + out_pardon_amnesty + out_provisional + out_acquittal + out_administrative + tr_central + tr_other_prisons + tr_convict_depots + tr_hospitals + out_escaped + out_died + out_executed: cells give 1129, printed 1132 (difference 3)
  - sgt1919 p.74 (f48) movement_men Pénitencier Agricole du Djebel-Djougar: out_total = out_sentence + out_pardon_amnesty + out_provisional + out_acquittal + out_administrative + tr_central + tr_other_prisons + tr_convict_depots + tr_hospitals + out_escaped + out_died + out_executed: cells give 442, printed 440 (difference -2)
  - sgt1919 p.74 (f48) movement_men in_other_prisons: lines vs Totaux: cells give 4192, printed 4195 (difference 3)
  - sgt1919 p.74 (f48) movement_men out_administrative: lines vs Totaux: cells give 759, printed 760 (difference 1)
  - sgt1921 p.74 (f48) movement_men Tunis: out_total = out_sentence + out_pardon_amnesty + out_provisional + out_acquittal + out_administrative + tr_central + tr_other_prisons + tr_convict_depots + tr_hospitals + out_escaped + out_died + out_executed: cells give 6514, printed 7604 (difference 1090)
  - sgt1921 p.74 (f48) movement_men out_provisional: lines vs Totaux: cells give 529, printed 1529 (difference 1000)
  - sgt1921 p.74 (f48) movement_men tr_hospitals: lines vs Totaux: cells give 29, printed 119 (difference 90)
  - sgt1922 p.74 (f98) movement_men Totaux: out_total = out_sentence + out_pardon_amnesty + out_provisional + out_acquittal + out_conditional + out_administrative + tr_central + tr_other_prisons + tr_convict_depots + tr_hospitals + out_colons_controles + out_escaped + out_died + out_executed: cells give 14980, printed 14890 (difference -90)
  - sgt1922 p.74 (f98) movement_men tr_central: lines vs Totaux: cells give 605, printed 695 (difference 90)
  - sgt1923 p.80 (f582) movement_men Béja: in_total = in_free + in_other_prisons + re_escape + re_colons + re_hospital + re_provisional: cells give 251, printed 256 (difference 5)
  - sgt1923 p.80 (f582) movement_men re_provisional: lines vs Totaux: cells give 92, printed 97 (difference 5)
  - sgt1925 p.84 (f108) movement_men Sousse: end = start + in_total + -out_total: cells give 189, printed 183 (difference -6)
  - sgt1925 p.84 (f108) movement_men end: lines vs Totaux: cells give 3088, printed 3094 (difference 6)
  - sgt1928 p.94 (f646) movement_men Totaux: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_central + tr_correction + tr_convict_depots + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 16365, printed 16065 (difference -300)
  - sgt1928 p.94 (f646) movement_men out_sentence: lines vs Totaux: cells give 7168, printed 7468 (difference 300)
  - sgt1929 p.96 (f124) movement_men Totaux: in_total = in_free + in_other_prisons + re_escape + re_conditional + re_provisional: cells give 22642, printed 13642 (difference -9000)
  - sgt1929 p.96 (f124) movement_men Kairouan: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_central + tr_correction + tr_convict_depots + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 824, printed 866 (difference 42)
  - sgt1929 p.96 (f124) movement_men Le Kef: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_central + tr_correction + tr_convict_depots + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 1102, printed 1120 (difference 18)
  - sgt1929 p.96 (f124) movement_men Totaux: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_central + tr_correction + tr_convict_depots + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 14654, printed 14354 (difference -300)
  - sgt1929 p.96 (f124) movement_men Gabès: end = start + in_total + -out_total: cells give 67, printed 57 (difference -10)
  - sgt1929 p.96 (f124) movement_men in_free: lines vs Totaux: cells give 10325, printed 19325 (difference 9000)
  - sgt1929 p.96 (f124) movement_men out_sentence: lines vs Totaux: cells give 6159, printed 6459 (difference 300)
  - sgt1929 p.96 (f124) movement_men out_provisional: lines vs Totaux: cells give 960, printed 1020 (difference 60)
  - sgt1929 p.96 (f124) movement_men end: lines vs Totaux: cells give 1911, printed 1921 (difference 10)
  - sgt1929 p.96 (f124) movement_men detention_days: lines vs Totaux: cells give 927134, printed 927135 (difference 1)
  - sgt1931 p.106 (f109) movement_men Gafsa: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_central + tr_correction + tr_convict_depots + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 406, printed 407 (difference 1)
  - sgt1931 p.106 (f109) movement_men Kairouan: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_central + tr_correction + tr_convict_depots + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 757, printed 767 (difference 10)
  - sgt1931 p.106 (f109) movement_men Sfax: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_central + tr_correction + tr_convict_depots + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 1501, printed 1498 (difference -3)
  - sgt1931 p.106 (f109) movement_men Sousse: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_central + tr_correction + tr_convict_depots + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 1520, printed 1511 (difference -9)
  - sgt1931 p.106 (f109) movement_men Totaux: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_central + tr_correction + tr_convict_depots + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 14430, printed 14530 (difference 100)
  - sgt1931 p.106 (f109) movement_men Le Kef: end = start + in_total + -out_total: cells give 96, printed 105 (difference 9)
  - sgt1931 p.106 (f109) movement_men in_free: lines vs Totaux: cells give 10324, printed 10323 (difference -1)
  - sgt1931 p.106 (f109) movement_men re_escape: lines vs Totaux: cells give 17, printed 18 (difference 1)
  - sgt1931 p.106 (f109) movement_men out_sentence: lines vs Totaux: cells give 6590, printed 6578 (difference -12)
  - sgt1931 p.106 (f109) movement_men out_provisional: lines vs Totaux: cells give 1291, printed 1282 (difference -9)
  - sgt1931 p.106 (f109) movement_men out_acquittal: lines vs Totaux: cells give 1393, printed 1404 (difference 11)
  - sgt1931 p.106 (f109) movement_men tr_other_prisons: lines vs Totaux: cells give 2368, printed 2268 (difference -100)
  - sgt1931 p.106 (f109) movement_men out_total: lines vs Totaux: cells give 14539, printed 14530 (difference -9)
  - sgt1931 p.106 (f109) movement_men detention_days: lines vs Totaux: cells give 1049200, printed 1048590 (difference -610)
  - sgt1932 p.106 (f66) movement_men Tunis: in_total = in_free + in_other_prisons + in_hospitals + re_escape + re_conditional + re_provisional: cells give 5605, printed 5625 (difference 20)
  - sgt1932 p.106 (f66) movement_men Béja: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 546, printed 556 (difference 10)
  - sgt1932 p.106 (f66) movement_men Gabès: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 493, printed 496 (difference 3)
  - sgt1932 p.106 (f66) movement_men Le Kef: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 673, printed 684 (difference 11)
  - sgt1932 p.106 (f66) movement_men Sfax: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 1375, printed 1376 (difference 1)
  - sgt1932 p.106 (f66) movement_men Sousse: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 1315, printed 1319 (difference 4)
  - sgt1932 p.106 (f66) movement_men Tunis: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 5497, printed 5523 (difference 26)
  - sgt1932 p.106 (f66) movement_men Pénitencier Agricole du Djebel Djougar: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 533, printed 543 (difference 10)
  - sgt1932 p.106 (f66) movement_men Détachements extérieurs: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 654, printed 666 (difference 12)
  - sgt1932 p.106 (f66) movement_men Totaux: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 13076, printed 13149 (difference 73)
  - sgt1932 p.106 (f66) movement_men Le Kef: end = start + in_total + -out_total: cells give 107, printed 106 (difference -1)
  - sgt1932 p.106 (f66) movement_men start: lines vs Totaux: cells give 2571, printed 2570 (difference -1)
  - sgt1932 p.106 (f66) movement_men in_hospitals: lines vs Totaux: cells give 6, printed 28 (difference 22)
  - sgt1932 p.106 (f66) movement_men re_escape: lines vs Totaux: cells give 10, printed 17 (difference 7)
  - sgt1932 p.106 (f66) movement_men re_conditional: lines vs Totaux: cells give 9, printed 0 (difference -9)
  - sgt1932 p.106 (f66) movement_men out_sentence: lines vs Totaux: cells give 5873, printed 5877 (difference 4)
  - sgt1932 p.106 (f66) movement_men tr_various: lines vs Totaux: cells give 480, printed 430 (difference -50)
  - sgt1932 p.106 (f66) movement_men out_escaped: lines vs Totaux: cells give 8, printed 59 (difference 51)
  - sgt1932 p.106 (f66) movement_men out_died: lines vs Totaux: cells give 31, printed 30 (difference -1)
  - sgt1933 p.76 (f51) movement_men re_escape: lines vs TOTAUX: cells give 10, printed 11 (difference 1)
  - sgt1933 p.76 (f51) movement_men re_provisional: lines vs TOTAUX: cells give 72, printed 71 (difference -1)
  - sgt1934 p.72 (f49) movement_men Gafsa: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 579, printed 569 (difference -10)
  - sgt1934 p.72 (f49) movement_men Tunis: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_correction + tr_tun_bagnes + tr_other_prisons + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 7703, printed 7701 (difference -2)
  - sgt1934 p.72 (f49) movement_men Gafsa: end = start + in_total + -out_total: cells give 100, printed 90 (difference -10)
  - sgt1934 p.72 (f49) movement_men out_acquittal: lines vs TOTAUX: cells give 1683, printed 1681 (difference -2)
  - sgt1934 p.72 (f49) movement_men out_escaped: lines vs TOTAUX: cells give 25, printed 24 (difference -1)
  - sgt1934 p.72 (f49) movement_men out_died: lines vs TOTAUX: cells give 56, printed 57 (difference 1)
  - sgt1934 p.72 (f49) movement_men out_total: lines vs TOTAUX: cells give 16953, printed 16963 (difference 10)
  - sgt1935 p.66 (f86) movement_men Sfax: in_total = in_free + in_other_prisons + in_hospitals + re_escape + re_conditional + re_provisional: cells give 1569, printed 1669 (difference 100)
  - sgt1935 p.66 (f86) movement_men Sousse: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_tun_remand + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 2082, printed 2084 (difference 2)
  - sgt1935 p.66 (f86) movement_men Tunis: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_tun_remand + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 9152, printed 9170 (difference 18)
  - sgt1935 p.66 (f86) movement_men Le Bardo: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_tun_remand + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 246, printed 249 (difference 3)
  - sgt1935 p.66 (f86) movement_men Porto-Farina: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_tun_remand + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 169, printed 183 (difference 14)
  - sgt1935 p.66 (f86) movement_men Pénitencier Agricole du Djebel Djougar: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_tun_remand + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 663, printed 671 (difference 8)
  - sgt1935 p.66 (f86) movement_men Détachements extérieurs: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_tun_remand + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 648, printed 654 (difference 6)
  - sgt1935 p.66 (f86) movement_men Totaux: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_el_harrach + tr_tun_remand + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 21656, printed 19201 (difference -2455)
  - sgt1935 p.66 (f86) movement_men Sfax: end = start + in_total + -out_total: cells give 213, printed 113 (difference -100)
  - sgt1935 p.66 (f86) movement_men in_total: lines vs Totaux: cells give 19657, printed 19557 (difference -100)
  - sgt1935 p.66 (f86) movement_men tr_tun_bagnes: lines vs Totaux: cells give 51, printed 2557 (difference 2506)
  - sgt1935 p.66 (f86) movement_men detention_days: lines vs Totaux: cells give 1057661, printed 1077661 (difference 20000)
  - sgt1936 p.48 (f59) movement_men Tunis: out_total = out_sentence + out_pardon + out_conditional + out_amnesty + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_convict_depot + tr_tun_remand + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 9982, printed 9782 (difference -200)
  - sgt1936 p.48 (f59) movement_men tr_tun_remand: lines vs Totaux: cells give 3586, printed 3386 (difference -200)
  - sgt1937 p.48 (f27) movement_men Gabès: in_total = in_free + in_other_prisons + in_hospitals + re_escape + re_conditional + re_provisional: cells give 1132, printed 1129 (difference -3)
  - sgt1937 p.48 (f27) movement_men TOTAUX: in_total = in_free + in_other_prisons + in_hospitals + re_escape + re_conditional + re_provisional: cells give 21611, printed 24311 (difference 2700)
  - sgt1937 p.48 (f27) movement_men Gabès: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 1124, printed 1125 (difference 1)
  - sgt1937 p.48 (f27) movement_men Kairouan: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 761, printed 762 (difference 1)
  - sgt1937 p.48 (f27) movement_men Sousse: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 2669, printed 2670 (difference 1)
  - sgt1937 p.48 (f27) movement_men Tunis: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 9979, printed 9982 (difference 3)
  - sgt1937 p.48 (f27) movement_men TOTAUX: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 21511, printed 21487 (difference -24)
  - sgt1937 p.48 (f27) movement_men TOTAUX: end = start + in_total + -out_total: cells give 6007, printed 3007 (difference -3000)
  - sgt1937 p.48 (f27) movement_men in_free: lines vs TOTAUX: cells give 14854, printed 14851 (difference -3)
  - sgt1937 p.48 (f27) movement_men in_other_prisons: lines vs TOTAUX: cells give 6162, printed 6462 (difference 300)
  - sgt1937 p.48 (f27) movement_men in_total: lines vs TOTAUX: cells give 21311, printed 24311 (difference 3000)
  - sgt1937 p.48 (f27) movement_men out_sentence: lines vs TOTAUX: cells give 8019, printed 8049 (difference 30)
  - sgt1938 p.46 (f26) movement_men Gafsa: in_total = in_free + in_other_prisons + in_hospitals + re_escape + re_conditional + re_provisional: cells give 806, printed 773 (difference -33)
  - sgt1938 p.46 (f26) movement_men Bizerte: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 1012, printed 1013 (difference 1)
  - sgt1938 p.46 (f26) movement_men Le Kef: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 1256, printed 1226 (difference -30)
  - sgt1938 p.46 (f26) movement_men Sousse: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 2825, printed 2827 (difference 2)
  - sgt1938 p.46 (f26) movement_men Tunis: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 10928, printed 10642 (difference -286)
  - sgt1938 p.46 (f26) movement_men Porto-Farina: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 300, printed 302 (difference 2)
  - sgt1938 p.46 (f26) movement_men Pénitencier agricole du Djebel-Djougar: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 499, printed 501 (difference 2)
  - sgt1938 p.46 (f26) movement_men TOTAUX: out_total = out_sentence + out_pardon + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_alg_bagne + tr_other_prisons + tr_correction + tr_tun_bagnes + tr_work_sites + tr_various + out_escaped + out_died + out_executed: cells give 23362, printed 23383 (difference 21)
  - sgt1938 p.46 (f26) movement_men in_other_prisons: lines vs TOTAUX: cells give 7583, printed 7553 (difference -30)
  - sgt1938 p.46 (f26) movement_men re_escape: lines vs TOTAUX: cells give 23, printed 20 (difference -3)
  - sgt1938 p.46 (f26) movement_men tr_work_sites: lines vs TOTAUX: cells give 843, printed 813 (difference -30)
  - sgt1938 p.46 (f26) movement_men tr_various: lines vs TOTAUX: cells give 3547, printed 3247 (difference -300)
  - sgt1939 p.48 (f54) movement_men detention_days: lines vs Totaux: cells give 1245734, printed 1267582 (difference 21848)
  - sgt1925 p.86 (f110) movement_women Sousse: out_total = out_sentence + out_pardon + out_provisional + out_conditional + out_acquittal + out_administrative + tr_central + tr_other_prisons + tr_convict_depots + tr_localities + tr_expelled_algeria + out_evacuated_hospitals + out_escaped + out_died + out_executed: cells give 31, printed 38 (difference 7)
  - sgt1925 p.86 (f110) movement_women out_provisional: lines vs Totaux: cells give 59, printed 66 (difference 7)
  - sgt1929 p.96 (f124) movement_women Gabès: in_total = in_free + in_other_prisons + re_escape + re_conditional + re_provisional: cells give 4, printed 10 (difference 6)
  - sgt1929 p.96 (f124) movement_women Gabès: end = start + in_total + -out_total: cells give 0, printed 2 (difference 2)
  - sgt1929 p.96 (f124) movement_women Gafsa: end = start + in_total + -out_total: cells give 0, printed 3 (difference 3)
  - sgt1929 p.96 (f124) movement_women Kairouan: end = start + in_total + -out_total: cells give 4, printed 0 (difference -4)
  - sgt1929 p.96 (f124) movement_women Le Kef: end = start + in_total + -out_total: cells give 5, printed 4 (difference -1)
  - sgt1929 p.96 (f124) movement_women Sfax: end = start + in_total + -out_total: cells give 4, printed 3 (difference -1)
  - sgt1929 p.96 (f124) movement_women Sousse: end = start + in_total + -out_total: cells give 5, printed 2 (difference -3)
  - sgt1929 p.96 (f124) movement_women Tunis: end = start + in_total + -out_total: cells give 40, printed 53 (difference 13)
  - sgt1929 p.96 (f124) movement_women Totaux: end = start + in_total + -out_total: cells give 58, printed 67 (difference 9)
  - sgt1929 p.96 (f124) movement_women in_free: lines vs Totaux: cells give 329, printed 335 (difference 6)
  - sgt1931 p.106 (f109) movement_women Tunis: end = start + in_total + -out_total: cells give 38, printed 28 (difference -10)
  - sgt1931 p.106 (f109) movement_women Totaux: end = start + in_total + -out_total: cells give 54, printed 44 (difference -10)
  - sgt1934 p.72 (f49) movement_women in_hospitals: lines vs TOTAUX: cells give 10, printed 8 (difference -2)
  - sgt1934 p.72 (f49) movement_women in_total: lines vs TOTAUX: cells give 314, printed 312 (difference -2)
  - sgt1934 p.72 (f49) movement_women end: lines vs TOTAUX: cells give 50, printed 48 (difference -2)
  - sgt1937 p.48 (f27) movement_women Tunis: out_total = out_sentence + out_amnesty + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_other_prisons + tr_correction + tr_various + out_escaped + out_died + out_executed: cells give 277, printed 278 (difference 1)
  - sgt1937 p.48 (f27) movement_women TOTAUX: out_total = out_sentence + out_amnesty + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_other_prisons + tr_correction + tr_various + out_escaped + out_died + out_executed: cells give 497, printed 498 (difference 1)
  - sgt1938 p.46 (f26) movement_women Bizerte: out_total = out_sentence + out_amnesty + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_other_prisons + tr_correction + tr_various + out_escaped + out_died + out_executed: cells give 41, printed 44 (difference 3)
  - sgt1938 p.46 (f26) movement_women Le Kef: out_total = out_sentence + out_amnesty + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_other_prisons + tr_correction + tr_various + out_escaped + out_died + out_executed: cells give 27, printed 28 (difference 1)
  - sgt1938 p.46 (f26) movement_women Tunis: out_total = out_sentence + out_amnesty + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_other_prisons + tr_correction + tr_various + out_escaped + out_died + out_executed: cells give 367, printed 366 (difference -1)
  - sgt1938 p.46 (f26) movement_women TOTAUX: out_total = out_sentence + out_amnesty + out_conditional + out_provisional + out_acquittal + out_administrative + tr_alg_appellants + tr_alg_central + tr_other_prisons + tr_correction + tr_various + out_escaped + out_died + out_executed: cells give 600, printed 601 (difference 1)
  - sgt1938 p.46 (f26) movement_women Bizerte: end = start + in_total + -out_total: cells give 0, printed 3 (difference 3)
  - sgt1938 p.46 (f26) movement_women tr_other_prisons: lines vs TOTAUX: cells give 50, printed 49 (difference -1)
  - sgt1938 p.46 (f26) movement_women out_total: lines vs TOTAUX: cells give 604, printed 601 (difference -3)
  - sgt1918 1918 detention_days: men's + women's Totaux vs the récapitulation (sgt1918 p.78 (f50) recap): cells give 1017670, printed 1017672 (difference 2)
  - sgt1929 1929 end: men's + women's Totaux vs the récapitulation (sgt1929 p.99 (f127) recap): cells give 1988, printed 1979 (difference -9)
  - sgt1931 1931 end: men's + women's Totaux vs the récapitulation (sgt1931 p.109 (f111) recap): cells give 2614, printed 2896 (difference 282)
  - sgt1937 1937 in_total: men's + women's Totaux vs the récapitulation (sgt1937 p.50 (f28) recap): cells give 24814, printed 21814 (difference -3000)
  - sgt1937 1937 detention_days: men's + women's Totaux vs the récapitulation (sgt1937 p.50 (f28) recap): cells give 1185710, printed 1186434 (difference 724)
  - sgt1939 1939 detention_days: men's + women's Totaux vs the récapitulation (sgt1939 p.50 (f56) recap): cells give 1289430, printed 1267582 (difference -21848)
  - sgt1918 Sfax: men's + women's days of detention vs table d) (sgt1918 p.75 (f48) expenditure): cells give 40793, printed 40795 (difference 2)
  - sgt1919 Sousse: men's + women's days of detention vs table d) (sgt1919 p.75 (f48) expenditure): cells give 63818, printed 63848 (difference 30)
  - sgt1921 Tunis: men's + women's days of detention vs table d) (sgt1921 p.75 (f48) expenditure): cells give 536157, printed 541065 (difference 4908)
  - sgt1924 Porto-Farina: men's + women's days of detention vs table d) (sgt1924 p.83 (f1073) expenditure): cells give 133096, printed 133086 (difference -10)
  - sgt1929 Bizerte: men's + women's days of detention vs table d) (sgt1929 p.94 (f122) expenditure): cells give 7823, printed 7824 (difference 1)
  - sgt1931 Sfax: men's + women's days of detention vs table d) (sgt1931 p.104 (f108) expenditure): cells give 36307, printed 35697 (difference -610)
  - sgt1935 Kairouan: men's + women's days of detention vs table d) (sgt1935 p.64 (f84) expenditure): cells give 15087, printed 35087 (difference 20000)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: derived_from_totals: 13, row_realigned: 2, total_mismatch: 17.

  - sgt1922 p.75 1922 men_boys / Tunis / exit / out_conditional = 9 (row_realigned)
  - sgt1923 p.80 1923 men_boys / Béja / entry / re_provisional = 0 (total_mismatch)
  - sgt1925 p.85 1925 men_boys / Sousse / stock / end = 183 (total_mismatch)
  - sgt1925 p.86 1925 women_girls / Sousse / exit / out_provisional = 0 (total_mismatch)
  - sgt1929 p.97 1929 men_boys / Bizerte / days / detention_days = 7657 (total_mismatch)
  - sgt1929 p.97 1929 men_boys / Gabès / stock / end = 57 (total_mismatch)
  - sgt1929 p.97 1929 men_boys / Kairouan / exit / out_provisional = 32 (total_mismatch)
  - sgt1929 p.97 1929 men_boys / Le Kef / exit / out_provisional = 0 (total_mismatch)
  - sgt1929 p.97 1929 men_boys / Tunis / exit / out_died = 97 (row_realigned)
  - sgt1929 p.96 1929 women_girls / Gabès / entry / in_free = 3 (total_mismatch)
  - sgt1929 p.97 1929 women_girls / Gabès / stock / end = 2 (total_mismatch)
  - sgt1929 p.97 1929 women_girls / Gafsa / stock / end = 3 (total_mismatch)
  - sgt1929 p.97 1929 women_girls / Kairouan / stock / end = 0 (total_mismatch)
  - sgt1929 p.97 1929 women_girls / Le Kef / stock / end = 4 (total_mismatch)
  - sgt1929 p.97 1929 women_girls / Sfax / stock / end = 3 (total_mismatch)
  - sgt1929 p.97 1929 women_girls / Sousse / stock / end = 2 (total_mismatch)
  - sgt1929 p.97 1929 women_girls / Tunis / stock / end = 53 (total_mismatch)
  - sgt1935 p.67 1935 men_boys / Kairouan / days / detention_days = 12986 (total_mismatch)
  - sgt1936 p.49 1936 men_boys / Tunis / exit / tr_tun_remand = 345 (total_mismatch)
  - sgt1939 p.48 1939 men_boys / Béja / exit / out_amnesty = 2 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Bizerte / exit / out_amnesty = 2 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Gabès / exit / out_amnesty = 0 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Gafsa / exit / out_amnesty = 0 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Kairouan / exit / out_amnesty = 0 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Le Kef / exit / out_amnesty = 0 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Sfax / exit / out_amnesty = 0 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Sousse / exit / out_amnesty = 18 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Tunis / exit / out_amnesty = 116 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Le Bardo / exit / out_amnesty = 0 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Porto-Farina / exit / out_amnesty = 0 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Pénitencier agricole du Djebel-Djougar / exit / out_amnesty = 1 (derived_from_totals)
  - sgt1939 p.48 1939 men_boys / Détachements extérieurs / exit / out_amnesty = 0 (derived_from_totals)

## Image versus OCR

- Read cell by cell on the page images (44 printings): sgt1918 f48, sgt1919 f48, sgt1920 f49, sgt1921 f48, sgt1922 f98, sgt1923 f582, sgt1924 f1072, sgt1925 f108, sgt1926 f660, sgt1927 f122, sgt1928 f646, sgt1929 f124, sgt1930 f658, sgt1931 f109, sgt1932 f66, sgt1933 f51, sgt1934 f49, sgt1935 f86, sgt1936 f59, sgt1937 f27, sgt1938 f26, sgt1939 f54, sgt1918 f49, sgt1919 f49, sgt1920 f50, sgt1921 f49, sgt1922 f100, sgt1923 f584, sgt1924 f1074, sgt1925 f110, sgt1926 f660, sgt1927 f122, sgt1928 f646, sgt1929 f124, sgt1930 f658, sgt1931 f109, sgt1932 f66, sgt1933 f51, sgt1934 f49, sgt1935 f86, sgt1936 f59, sgt1937 f27, sgt1938 f26, sgt1939 f54.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
