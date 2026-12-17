# Forêts. a) Superficie des terrains domaniaux boisés ; délimitations

*Forests: area of the wooded state lands, delimitation and boundary-marking (bornage), by region, 1903-1930.*

Source: *Statistique générale de la Tunisie*, chapter *Agriculture*, editions sgt1918, sgt1930, sgt1931, sgt1932, sgt1934, sgt1937, sgt1938. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1918 (`bc6p06xkhhr`): p. 179, f100; sgt1930 (`bpt6k9105652d`): p. 258, f816; sgt1931 (`bc6p06z32h3`): p. 264, f229; sgt1932 (`bc6p06xpg03`): p. 258, f143; sgt1934 (`bc6p06xk6pp`): p. 138, f82; sgt1937 (`bc6p06xjj40`): p. 106, f56; sgt1938 (`bc6p06xkf8q`): p. 106, f56.

Transcriptions: `../transcribed/agriculture_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_agriculture.py build`.

Rows: 392. Years: 1891, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938.

Units: hectares (`unit`); value_type: area.

Printed for overlapping year windows: each year is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition); every other printing, read independently on its own page image, is compared below.

## Columns

- `census`: edition the value is taken from (rule 4 series: the latest edition printing that year; rule 5 tables: the edition)
- `table_id`: transcription section
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: last year covered by the line (`period` 1903-1910: 1910; `before_1931`: 1930; `before_1932`: 1931)
- `period`: printed line: a year, the group 1903-1910, or `before_1931` / `before_1932` (Antérieures à 1931 / 1932)
- `period_fr`: printed line heading
- `region`: `north` (Région Nord), `high_plateaux` (Région des Hauts plateaux) or `both` (the two regions)
- `region_fr`: printed region heading
- `measure`: measure code (English)
- `measure_fr`: printed column heading
- `unit`: `hectares`
- `value`: printed value (» = 0)
- `flag`: empty, or `illegible`, `not_applicable`, `total_mismatch` (cell identified as the faulty one of a failed check, printed value kept), `reprint_corrected`

Printed in sgt1922-sgt1930 (f253, f743, f1245, f307, f817, f280, f804, f282, f816), one line for 1903-1910 and one per year to the edition year; nine independent printings, each typed from its own page image. Columns: Région Nord (forêts de chênes-liège) and Région des Hauts plateaux (forêts de pins d'Alep, chênes verts, genévriers), each with the hectares délimités in the period and the superficie totale; superficie totale délimitée dans les deux régions; hectares bornés dans l'année (Nord, Hauts plateaux); superficie totale bornée au 31 décembre. The total columns are printed columns of the table (not total lines) and are stored; they are also used as checks.

From 1926 the three superficie columns are printed » (no stock printed any more): stored NA, `not_applicable`; the hectares délimités printed » are stored 0. From 1927 the last column holds the hectares bornés in the year (11.200 = 4.200 + 7.000 in 1927), not the cumulative total (143.161 at the end of 1926): the check changes accordingly; the values are stored as printed (`measure` stays `bounded_total`, see `measure_fr`).

Checks: superficie totale Nord + Hauts plateaux = total of the two regions; each superficie totale = previous line + hectares délimités of the line (not on the first line: the 1903-1910 delimitations, 49.019 and 82.846, do not account for the superficies 246.976 and 561.394); total bornée = previous line + hectares bornés of the line to 1926, = hectares bornés of the line from 1927.

The sgt1935-sgt1939 layout (domaine soumis au régime forestier, with surfaces déclassées and a first line for all earlier years, from 1931) is a different table: `agriculture_forest_domain`. It does not continue these columns (its Région Nord surface, 220.587 ha before 1931, is not the 246.976 ha délimités here; its bornages start again at 176.746 ha), so it is kept apart rather than coded as extra columns.

Every failed check below was re-read on a zoomed native-resolution crop: they are printed inconsistencies (printed values kept). sgt1924 prints the 1915 Région Nord bornage 2.460 (2.160 in the eight other printings, and its own cumulative 15.823 needs 2.160; flagged in that printing, value stored from sgt1930) and the 1924 total bornée 88.843 (87.843 = 80.343 + 7.500 in every later printing; flagged, stored from sgt1930). Both are failures of the sgt1924 printing only.

Survey of the whole chapter in every edition: `agriculture_survey.md`.

## Validation

- Checks against printed totals and identities: 1098; passed: 1016; failed: 82.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.126 (f120) forest_a 1913: hp_total = previous line + hp_delim: cells give 1137078, printed 849236 (difference -287842)
  - sgt1914 p.166 (f145) forest_a 1913: hp_total = previous line + hp_delim: cells give 1137078, printed 849236 (difference -287842)
  - sgt1914 p.166 (f145) forest_a 1914: hp_total = previous line + hp_delim: cells give 1137078, printed 849236 (difference -287842)
  - sgt1915 p.164 (f93) forest_a 1913: hp_total = previous line + hp_delim: cells give 1137078, printed 849236 (difference -287842)
  - sgt1915 p.164 (f93) forest_a 1914: hp_total = previous line + hp_delim: cells give 1137078, printed 849236 (difference -287842)
  - sgt1918 p.179 (f100) forest_a 1908: hp_total = previous line + hp_delim: cells give 272660, printed 272661 (difference 1)
  - sgt1924 p.255 (f1245) forest_a 1915: bornage_total = previous line + n_bornage + hp_bornage: cells give 16123, printed 15823 (difference -300)
  - sgt1924 p.255 (f1245) forest_a 1924: bornage_total = previous line + n_bornage + hp_bornage: cells give 87843, printed 88843 (difference 1000)
  - sgt1931 p.264 (f229) forest_a 1921: n_total = previous line + n_delim: cells give 246976, printed 0 (difference -246976)
  - sgt1931 p.264 (f229) forest_a 1921: hp_total = previous line + hp_delim: cells give 849236, printed 0 (difference -849236)
  - sgt1931 p.264 (f229) forest_a 1927: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 11200, printed 154361 (difference 143161)
  - sgt1931 p.264 (f229) forest_a 1928: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 11682, printed 166043 (difference 154361)
  - sgt1931 p.264 (f229) forest_a 1929: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 10703, printed 176746 (difference 166043)
  - sgt1931 p.264 (f229) forest_a 1930: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 13349, printed 191095 (difference 177746)
  - sgt1931 p.264 (f229) forest_a 1931: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 7320, printed 198415 (difference 191095)
  - sgt1932 p.258 (f143) forest_a 1881-1891: total = Nord + Hauts plateaux: cells give 0, printed 615230 (difference 615230)
  - sgt1932 p.258 (f143) forest_a 1892-1902: total = Nord + Hauts plateaux: cells give 676505, printed 676205 (difference -300)
  - sgt1932 p.258 (f143) forest_a 1892-1902: n_total = previous line + n_delim: cells give 0, printed 197957 (difference 197957)
  - sgt1932 p.258 (f143) forest_a 1892-1902: hp_total = previous line + hp_delim: cells give 0, printed 478548 (difference 478548)
  - sgt1932 p.258 (f143) forest_a 1920-1929: n_total = previous line + n_delim: cells give 246976, printed 226189 (difference -20787)
  - sgt1932 p.258 (f143) forest_a 1920-1929: hp_total = previous line + hp_delim: cells give 849236, printed 790168 (difference -59068)
  - sgt1932 p.258 (f143) forest_a 1920-1929: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 111953, printed 176746 (difference 64793)
  - sgt1932 p.258 (f143) forest_a 1930: n_total = previous line + n_delim: cells give 226189, printed 220587 (difference -5602)
  - sgt1932 p.258 (f143) forest_a 1930: hp_total = previous line + hp_delim: cells give 790168, printed 790018 (difference -150)
  - sgt1932 p.258 (f143) forest_a 1930: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 0, printed 176746 (difference 176746)
  - sgt1932 p.258 (f143) forest_a 1931: n_total = previous line + n_delim: cells give 220587, printed 219050 (difference -1537)
  - sgt1932 p.258 (f143) forest_a 1931: hp_total = previous line + hp_delim: cells give 790018, printed 781990 (difference -8028)
  - sgt1932 p.258 (f143) forest_a 1931: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 7320, printed 198415 (difference 191095)
  - sgt1932 p.258 (f143) forest_a 1932: n_total = previous line + n_delim: cells give 219050, printed 217993 (difference -1057)
  - sgt1932 p.258 (f143) forest_a 1932: hp_total = previous line + hp_delim: cells give 781990, printed 780954 (difference -1036)
  - sgt1932 p.258 (f143) forest_a 1932: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 10110, printed 208515 (difference 198405)
  - sgt1933 p.142 (f84) forest_a Antérieures à 1931: total = Nord + Hauts plateaux: cells give 4608049, printed 5212979 (difference 604930)
  - sgt1933 p.142 (f84) forest_a Antérieures à 1931: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 176746, printed 418265 (difference 241519)
  - sgt1933 p.142 (f84) forest_a 1931: n_total = previous line + n_delim: cells give 1138685, printed 219050 (difference -919635)
  - sgt1933 p.142 (f84) forest_a 1931: hp_total = previous line + hp_delim: cells give 3469364, printed 781990 (difference -2687374)
  - sgt1933 p.142 (f84) forest_a 1931: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 7320, printed 198415 (difference 191095)
  - sgt1933 p.142 (f84) forest_a 1932: n_total = previous line + n_delim: cells give 219050, printed 217993 (difference -1057)
  - sgt1933 p.142 (f84) forest_a 1932: hp_total = previous line + hp_delim: cells give 781990, printed 780954 (difference -1036)
  - sgt1933 p.142 (f84) forest_a 1932: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 10110, printed 208225 (difference 198115)
  - sgt1933 p.142 (f84) forest_a 1933: n_total = previous line + n_delim: cells give 217993, printed 217960 (difference -33)
  - sgt1933 p.142 (f84) forest_a 1933: hp_total = previous line + hp_delim: cells give 780954, printed 778700 (difference -2254)
  - sgt1933 p.142 (f84) forest_a 1933: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 5665, printed 214190 (difference 208525)
  - sgt1934 p.138 (f82) forest_a Antérieures à 1931: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 0, printed 176746 (difference 176746)
  - sgt1934 p.138 (f82) forest_a 1931: n_total = previous line + n_delim: cells give 220587, printed 219050 (difference -1537)
  - sgt1934 p.138 (f82) forest_a 1931: hp_total = previous line + hp_delim: cells give 790018, printed 781990 (difference -8028)
  - sgt1934 p.138 (f82) forest_a 1931: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 7320, printed 198415 (difference 191095)
  - sgt1934 p.138 (f82) forest_a 1932: n_total = previous line + n_delim: cells give 219050, printed 217993 (difference -1057)
  - sgt1934 p.138 (f82) forest_a 1932: hp_total = previous line + hp_delim: cells give 781990, printed 780954 (difference -1036)
  - sgt1934 p.138 (f82) forest_a 1932: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 10110, printed 208525 (difference 198415)
  - sgt1934 p.138 (f82) forest_a 1933: n_total = previous line + n_delim: cells give 217993, printed 217960 (difference -33)
  - sgt1934 p.138 (f82) forest_a 1933: hp_total = previous line + hp_delim: cells give 780954, printed 778700 (difference -2254)
  - sgt1934 p.138 (f82) forest_a 1933: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 5665, printed 214190 (difference 208525)
  - sgt1934 p.138 (f82) forest_a 1934: hp_total = previous line + hp_delim: cells give 778700, printed 778302 (difference -398)
  - sgt1934 p.138 (f82) forest_a 1934: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 1290, printed 215480 (difference 214190)
  - sgt1937 p.106 (f56) forest_a Antérieures à 1932: total = Nord + Hauts plateaux: cells give 1948645, printed 2011645 (difference 63000)
  - sgt1937 p.106 (f56) forest_a Antérieures à 1932: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 0, printed 375161 (difference 375161)
  - sgt1937 p.106 (f56) forest_a 1932: n_total = previous line + n_delim: cells give 439637, printed 217993 (difference -221644)
  - sgt1937 p.106 (f56) forest_a 1932: hp_total = previous line + hp_delim: cells give 1509008, printed 780954 (difference -728054)
  - sgt1937 p.106 (f56) forest_a 1932: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 10110, printed 208525 (difference 198415)
  - sgt1937 p.106 (f56) forest_a 1933: n_total = previous line + n_delim: cells give 217993, printed 217960 (difference -33)
  - sgt1937 p.106 (f56) forest_a 1933: hp_total = previous line + hp_delim: cells give 780954, printed 778700 (difference -2254)
  - sgt1937 p.106 (f56) forest_a 1933: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 5665, printed 214190 (difference 208525)
  - sgt1937 p.106 (f56) forest_a 1934: hp_total = previous line + hp_delim: cells give 778700, printed 778302 (difference -398)
  - sgt1937 p.106 (f56) forest_a 1934: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 1290, printed 215480 (difference 214190)
  - sgt1937 p.106 (f56) forest_a 1935: hp_total = previous line + hp_delim: cells give 778302, printed 778054 (difference -248)
  - sgt1937 p.106 (f56) forest_a 1935: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 0, printed 215480 (difference 215480)
  - sgt1937 p.106 (f56) forest_a 1936: hp_total = previous line + hp_delim: cells give 778054, printed 777740 (difference -314)
  - sgt1937 p.106 (f56) forest_a 1936: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 0, printed 215480 (difference 215480)
  - sgt1937 p.106 (f56) forest_a 1937: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 0, printed 215480 (difference 215480)
  - sgt1938 p.106 (f56) forest_a 1932: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 10110, printed 208525 (difference 198415)
  - sgt1938 p.106 (f56) forest_a 1933: n_total = previous line + n_delim: cells give 217993, printed 217960 (difference -33)
  - sgt1938 p.106 (f56) forest_a 1933: hp_total = previous line + hp_delim: cells give 780954, printed 778700 (difference -2254)
  - sgt1938 p.106 (f56) forest_a 1933: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 5665, printed 214190 (difference 208525)
  - sgt1938 p.106 (f56) forest_a 1934: hp_total = previous line + hp_delim: cells give 778700, printed 778302 (difference -398)
  - sgt1938 p.106 (f56) forest_a 1934: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 1290, printed 215480 (difference 214190)
  - sgt1938 p.106 (f56) forest_a 1935: hp_total = previous line + hp_delim: cells give 778302, printed 778054 (difference -248)
  - sgt1938 p.106 (f56) forest_a 1935: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 0, printed 215480 (difference 215480)
  - sgt1938 p.106 (f56) forest_a 1936: hp_total = previous line + hp_delim: cells give 778054, printed 777740 (difference -314)
  - sgt1938 p.106 (f56) forest_a 1936: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 0, printed 215480 (difference 215480)
  - sgt1938 p.106 (f56) forest_a 1937: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 0, printed 215480 (difference 215480)
  - sgt1938 p.106 (f56) forest_a 1938: hp_total = previous line + hp_delim: cells give 777740, printed 774526 (difference -3214)
  - sgt1938 p.106 (f56) forest_a 1938: bornage_total = n_bornage + hp_bornage (hectares bornés in the year, from 1927): cells give 3892, printed 219372 (difference 215480)

- Overlapping printings: 2005 cell comparisons with other editions printing the same cell; 162 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1908 / 1908 / high_plateaux / delimited | sgt1913 | 71836 | sgt1918 | 71835 |
| 1908 / 1908 / high_plateaux / delimited | sgt1914 | 71836 | sgt1918 | 71835 |
| 1908 / 1908 / high_plateaux / delimited | sgt1915 | 71836 | sgt1918 | 71835 |
| 1908 / 1908 / high_plateaux / delimited | sgt1916 | 71836 | sgt1918 | 71835 |
| 1908 / 1908 / high_plateaux / delimited | sgt1917 | 71836 | sgt1918 | 71835 |
| 1913 / 1913 / high_plateaux / delimited | sgt1913 | 287842 | sgt1930 | 0 |
| 1913 / 1913 / high_plateaux / delimited | sgt1914 | 287842 | sgt1930 | 0 |
| 1913 / 1913 / high_plateaux / delimited | sgt1915 | 287842 | sgt1930 | 0 |
| 1914 / 1914 / high_plateaux / delimited | sgt1914 | 287842 | sgt1930 | 0 |
| 1914 / 1914 / high_plateaux / delimited | sgt1915 | 287842 | sgt1930 | 0 |
| 1915 / 1915 / north / bounded_in_year | sgt1924 | 2460 | sgt1930 | 2160 |
| 1921 / 1921 / north / total_area | sgt1921 | 246976 | sgt1931 | 0 |
| 1921 / 1921 / north / total_area | sgt1922 | 246976 | sgt1931 | 0 |
| 1921 / 1921 / north / total_area | sgt1923 | 246976 | sgt1931 | 0 |
| 1921 / 1921 / north / total_area | sgt1924 | 246976 | sgt1931 | 0 |
| 1921 / 1921 / north / total_area | sgt1925 | 246976 | sgt1931 | 0 |
| 1921 / 1921 / north / total_area | sgt1926 | 246976 | sgt1931 | 0 |
| 1921 / 1921 / north / total_area | sgt1927 | 246976 | sgt1931 | 0 |
| 1921 / 1921 / north / total_area | sgt1928 | 246976 | sgt1931 | 0 |
| 1921 / 1921 / north / total_area | sgt1929 | 246976 | sgt1931 | 0 |
| 1921 / 1921 / north / total_area | sgt1930 | 246976 | sgt1931 | 0 |
| 1921 / 1921 / high_plateaux / total_area | sgt1921 | 849236 | sgt1931 | 0 |
| 1921 / 1921 / high_plateaux / total_area | sgt1922 | 849236 | sgt1931 | 0 |
| 1921 / 1921 / high_plateaux / total_area | sgt1923 | 849236 | sgt1931 | 0 |
| 1921 / 1921 / high_plateaux / total_area | sgt1924 | 849236 | sgt1931 | 0 |
| 1921 / 1921 / high_plateaux / total_area | sgt1925 | 849236 | sgt1931 | 0 |
| 1921 / 1921 / high_plateaux / total_area | sgt1926 | 849236 | sgt1931 | 0 |
| 1921 / 1921 / high_plateaux / total_area | sgt1927 | 849236 | sgt1931 | 0 |
| 1921 / 1921 / high_plateaux / total_area | sgt1928 | 849236 | sgt1931 | 0 |
| 1921 / 1921 / high_plateaux / total_area | sgt1929 | 849236 | sgt1931 | 0 |
| 1921 / 1921 / high_plateaux / total_area | sgt1930 | 849236 | sgt1931 | 0 |
| 1921 / 1921 / both / total_delimited | sgt1921 | 1096212 | sgt1931 | 0 |
| 1921 / 1921 / both / total_delimited | sgt1922 | 1096212 | sgt1931 | 0 |
| 1921 / 1921 / both / total_delimited | sgt1923 | 1096212 | sgt1931 | 0 |
| 1921 / 1921 / both / total_delimited | sgt1924 | 1096212 | sgt1931 | 0 |
| 1921 / 1921 / both / total_delimited | sgt1925 | 1096212 | sgt1931 | 0 |
| 1921 / 1921 / both / total_delimited | sgt1926 | 1096212 | sgt1931 | 0 |
| 1921 / 1921 / both / total_delimited | sgt1927 | 1096212 | sgt1931 | 0 |
| 1921 / 1921 / both / total_delimited | sgt1928 | 1096212 | sgt1931 | 0 |
| 1921 / 1921 / both / total_delimited | sgt1929 | 1096212 | sgt1931 | 0 |
| 1921 / 1921 / both / total_delimited | sgt1930 | 1096212 | sgt1931 | 0 |
| 1922 / 1922 / north / total_area | sgt1922 | 246976 | sgt1931 | 0 |
| 1922 / 1922 / north / total_area | sgt1923 | 246976 | sgt1931 | 0 |
| 1922 / 1922 / north / total_area | sgt1924 | 246976 | sgt1931 | 0 |
| 1922 / 1922 / north / total_area | sgt1925 | 246976 | sgt1931 | 0 |
| 1922 / 1922 / north / total_area | sgt1926 | 246976 | sgt1931 | 0 |
| 1922 / 1922 / north / total_area | sgt1927 | 246976 | sgt1931 | 0 |
| 1922 / 1922 / north / total_area | sgt1928 | 246976 | sgt1931 | 0 |
| 1922 / 1922 / north / total_area | sgt1929 | 246976 | sgt1931 | 0 |
| 1922 / 1922 / north / total_area | sgt1930 | 246976 | sgt1931 | 0 |
| 1922 / 1922 / high_plateaux / total_area | sgt1922 | 849236 | sgt1931 | 0 |
| 1922 / 1922 / high_plateaux / total_area | sgt1923 | 849236 | sgt1931 | 0 |
| 1922 / 1922 / high_plateaux / total_area | sgt1924 | 849236 | sgt1931 | 0 |
| 1922 / 1922 / high_plateaux / total_area | sgt1925 | 849236 | sgt1931 | 0 |
| 1922 / 1922 / high_plateaux / total_area | sgt1926 | 849236 | sgt1931 | 0 |
| 1922 / 1922 / high_plateaux / total_area | sgt1927 | 849236 | sgt1931 | 0 |
| 1922 / 1922 / high_plateaux / total_area | sgt1928 | 849236 | sgt1931 | 0 |
| 1922 / 1922 / high_plateaux / total_area | sgt1929 | 849236 | sgt1931 | 0 |
| 1922 / 1922 / high_plateaux / total_area | sgt1930 | 849236 | sgt1931 | 0 |
| 1922 / 1922 / both / total_delimited | sgt1922 | 1096212 | sgt1931 | 0 |
| 1922 / 1922 / both / total_delimited | sgt1923 | 1096212 | sgt1931 | 0 |
| 1922 / 1922 / both / total_delimited | sgt1924 | 1096212 | sgt1931 | 0 |
| 1922 / 1922 / both / total_delimited | sgt1925 | 1096212 | sgt1931 | 0 |
| 1922 / 1922 / both / total_delimited | sgt1926 | 1096212 | sgt1931 | 0 |
| 1922 / 1922 / both / total_delimited | sgt1927 | 1096212 | sgt1931 | 0 |
| 1922 / 1922 / both / total_delimited | sgt1928 | 1096212 | sgt1931 | 0 |
| 1922 / 1922 / both / total_delimited | sgt1929 | 1096212 | sgt1931 | 0 |
| 1922 / 1922 / both / total_delimited | sgt1930 | 1096212 | sgt1931 | 0 |
| 1923 / 1923 / north / total_area | sgt1923 | 246976 | sgt1931 | 0 |
| 1923 / 1923 / north / total_area | sgt1924 | 246976 | sgt1931 | 0 |
| 1923 / 1923 / north / total_area | sgt1925 | 246976 | sgt1931 | 0 |
| 1923 / 1923 / north / total_area | sgt1926 | 246976 | sgt1931 | 0 |
| 1923 / 1923 / north / total_area | sgt1927 | 246976 | sgt1931 | 0 |
| 1923 / 1923 / north / total_area | sgt1928 | 246976 | sgt1931 | 0 |
| 1923 / 1923 / north / total_area | sgt1929 | 246976 | sgt1931 | 0 |
| 1923 / 1923 / north / total_area | sgt1930 | 246976 | sgt1931 | 0 |
| 1923 / 1923 / high_plateaux / total_area | sgt1923 | 849236 | sgt1931 | 0 |
| 1923 / 1923 / high_plateaux / total_area | sgt1924 | 849236 | sgt1931 | 0 |
| 1923 / 1923 / high_plateaux / total_area | sgt1925 | 849236 | sgt1931 | 0 |
| 1923 / 1923 / high_plateaux / total_area | sgt1926 | 849236 | sgt1931 | 0 |
| 1923 / 1923 / high_plateaux / total_area | sgt1927 | 849236 | sgt1931 | 0 |
| 1923 / 1923 / high_plateaux / total_area | sgt1928 | 849236 | sgt1931 | 0 |
| 1923 / 1923 / high_plateaux / total_area | sgt1929 | 849236 | sgt1931 | 0 |
| 1923 / 1923 / high_plateaux / total_area | sgt1930 | 849236 | sgt1931 | 0 |
| 1923 / 1923 / both / total_delimited | sgt1923 | 1096212 | sgt1931 | 0 |
| 1923 / 1923 / both / total_delimited | sgt1924 | 1096212 | sgt1931 | 0 |
| 1923 / 1923 / both / total_delimited | sgt1925 | 1096212 | sgt1931 | 0 |
| 1923 / 1923 / both / total_delimited | sgt1926 | 1096212 | sgt1931 | 0 |
| 1923 / 1923 / both / total_delimited | sgt1927 | 1096212 | sgt1931 | 0 |
| 1923 / 1923 / both / total_delimited | sgt1928 | 1096212 | sgt1931 | 0 |
| 1923 / 1923 / both / total_delimited | sgt1929 | 1096212 | sgt1931 | 0 |
| 1923 / 1923 / both / total_delimited | sgt1930 | 1096212 | sgt1931 | 0 |
| 1924 / 1924 / north / total_area | sgt1924 | 246976 | sgt1931 | 0 |
| 1924 / 1924 / north / total_area | sgt1925 | 246976 | sgt1931 | 0 |
| 1924 / 1924 / north / total_area | sgt1926 | 246976 | sgt1931 | 0 |
| 1924 / 1924 / north / total_area | sgt1927 | 246976 | sgt1931 | 0 |
| 1924 / 1924 / north / total_area | sgt1928 | 246976 | sgt1931 | 0 |
| 1924 / 1924 / north / total_area | sgt1929 | 246976 | sgt1931 | 0 |
| 1924 / 1924 / north / total_area | sgt1930 | 246976 | sgt1931 | 0 |
| 1924 / 1924 / high_plateaux / total_area | sgt1924 | 849236 | sgt1931 | 0 |
| 1924 / 1924 / high_plateaux / total_area | sgt1925 | 849236 | sgt1931 | 0 |
| 1924 / 1924 / high_plateaux / total_area | sgt1926 | 849236 | sgt1931 | 0 |
| 1924 / 1924 / high_plateaux / total_area | sgt1927 | 849236 | sgt1931 | 0 |
| 1924 / 1924 / high_plateaux / total_area | sgt1928 | 849236 | sgt1931 | 0 |
| 1924 / 1924 / high_plateaux / total_area | sgt1929 | 849236 | sgt1931 | 0 |
| 1924 / 1924 / high_plateaux / total_area | sgt1930 | 849236 | sgt1931 | 0 |
| 1924 / 1924 / both / total_delimited | sgt1924 | 1096212 | sgt1931 | 0 |
| 1924 / 1924 / both / total_delimited | sgt1925 | 1096212 | sgt1931 | 0 |
| 1924 / 1924 / both / total_delimited | sgt1926 | 1096212 | sgt1931 | 0 |
| 1924 / 1924 / both / total_delimited | sgt1927 | 1096212 | sgt1931 | 0 |
| 1924 / 1924 / both / total_delimited | sgt1928 | 1096212 | sgt1931 | 0 |
| 1924 / 1924 / both / total_delimited | sgt1929 | 1096212 | sgt1931 | 0 |
| 1924 / 1924 / both / total_delimited | sgt1930 | 1096212 | sgt1931 | 0 |
| 1924 / 1924 / both / bounded_total | sgt1924 | 88843 | sgt1931 | 87843 |
| 1925 / 1925 / north / total_area | sgt1925 | 246976 | sgt1931 | 0 |
| 1925 / 1925 / north / total_area | sgt1926 | 246976 | sgt1931 | 0 |
| 1925 / 1925 / north / total_area | sgt1927 | 246976 | sgt1931 | 0 |
| 1925 / 1925 / north / total_area | sgt1928 | 246976 | sgt1931 | 0 |
| 1925 / 1925 / north / total_area | sgt1929 | 246976 | sgt1931 | 0 |
| 1925 / 1925 / north / total_area | sgt1930 | 246976 | sgt1931 | 0 |
| 1925 / 1925 / high_plateaux / total_area | sgt1925 | 849236 | sgt1931 | 0 |
| 1925 / 1925 / high_plateaux / total_area | sgt1926 | 849236 | sgt1931 | 0 |
| 1925 / 1925 / high_plateaux / total_area | sgt1927 | 849236 | sgt1931 | 0 |
| 1925 / 1925 / high_plateaux / total_area | sgt1928 | 849236 | sgt1931 | 0 |
| 1925 / 1925 / high_plateaux / total_area | sgt1929 | 849236 | sgt1931 | 0 |
| 1925 / 1925 / high_plateaux / total_area | sgt1930 | 849236 | sgt1931 | 0 |
| 1925 / 1925 / both / total_delimited | sgt1925 | 1096212 | sgt1931 | 0 |
| 1925 / 1925 / both / total_delimited | sgt1926 | 1096212 | sgt1931 | 0 |
| 1925 / 1925 / both / total_delimited | sgt1927 | 1096212 | sgt1931 | 0 |
| 1925 / 1925 / both / total_delimited | sgt1928 | 1096212 | sgt1931 | 0 |
| 1925 / 1925 / both / total_delimited | sgt1929 | 1096212 | sgt1931 | 0 |
| 1925 / 1925 / both / total_delimited | sgt1930 | 1096212 | sgt1931 | 0 |
| 1927 / 1927 / both / bounded_total | sgt1927 | 11200 | sgt1931 | 154361 |
| 1927 / 1927 / both / bounded_total | sgt1928 | 11200 | sgt1931 | 154361 |
| 1927 / 1927 / both / bounded_total | sgt1929 | 11200 | sgt1931 | 154361 |
| 1927 / 1927 / both / bounded_total | sgt1930 | 11200 | sgt1931 | 154361 |
| 1928 / 1928 / both / bounded_total | sgt1928 | 11682 | sgt1931 | 166043 |
| 1928 / 1928 / both / bounded_total | sgt1929 | 11682 | sgt1931 | 166043 |
| 1928 / 1928 / both / bounded_total | sgt1930 | 11682 | sgt1931 | 166043 |
| 1929 / 1929 / both / bounded_total | sgt1929 | 10703 | sgt1931 | 176746 |
| 1929 / 1929 / both / bounded_total | sgt1930 | 10703 | sgt1931 | 176746 |
| 1930 / 1930 / north / total_area | sgt1931 | 0 | sgt1932 | 220587 |
| 1930 / 1930 / high_plateaux / total_area | sgt1931 | 0 | sgt1932 | 790018 |
| 1930 / 1930 / both / total_delimited | sgt1931 | 0 | sgt1932 | 1010605 |
| 1930 / 1930 / north / bounded_in_year | sgt1930 | 14349 | sgt1932 | 0 |
| 1930 / 1930 / north / bounded_in_year | sgt1931 | 13349 | sgt1932 | 0 |
| 1930 / 1930 / both / bounded_total | sgt1930 | 14349 | sgt1932 | 176746 |
| 1930 / 1930 / both / bounded_total | sgt1931 | 191095 | sgt1932 | 176746 |
| 1931 / 1931 / north / total_area | sgt1931 | 0 | sgt1934 | 219050 |
| 1931 / 1931 / high_plateaux / total_area | sgt1931 | 0 | sgt1934 | 781990 |
| 1931 / 1931 / both / total_delimited | sgt1931 | 0 | sgt1934 | 1001040 |
| 1932 / 1932 / both / bounded_total | sgt1932 | 208515 | sgt1938 | 208525 |
| 1932 / 1932 / both / bounded_total | sgt1933 | 208225 | sgt1938 | 208525 |
| 1930 / before_1931 / north / declassified | sgt1933 | 26389 | sgt1934 | 5602 |
| 1930 / before_1931 / north / total_area | sgt1933 | 1138685 | sgt1934 | 220587 |
| 1930 / before_1931 / high_plateaux / delimited | sgt1933 | 370688 | sgt1934 | 0 |
| 1930 / before_1931 / high_plateaux / declassified | sgt1933 | 59218 | sgt1934 | 150 |
| 1930 / before_1931 / high_plateaux / total_area | sgt1933 | 3469364 | sgt1934 | 790018 |
| 1930 / before_1931 / both / total_delimited | sgt1933 | 5212979 | sgt1934 | 1010605 |
| 1930 / before_1931 / north / bounded_in_year | sgt1933 | 73152 | sgt1934 | 0 |
| 1930 / before_1931 / high_plateaux / bounded_in_year | sgt1933 | 103594 | sgt1934 | 0 |
| 1930 / before_1931 / both / bounded_total | sgt1933 | 418265 | sgt1934 | 176746 |

- Flagged cells: none.

## Image versus OCR

- Read cell by cell on the page images (19 printings): sgt1918 f100, sgt1919 f112, sgt1920 f116, sgt1921 f125, sgt1922 f253, sgt1923 f743, sgt1924 f1245, sgt1925 f307, sgt1926 f817, sgt1927 f280, sgt1928 f804, sgt1929 f282, sgt1930 f816, sgt1931 f229, sgt1932 f143, sgt1933 f84, sgt1934 f82, sgt1937 f56, sgt1938 f56.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (5 printings): sgt1913 f120, sgt1914 f145, sgt1915 f93, sgt1916 f93, sgt1917 f93.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
