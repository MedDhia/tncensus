# Habous. Cessions par substitution aux droits du domaine. a) Propriétés cédées

*Habous: properties ceded by substitution for the rights of the Domaine, by year, with and without a colonisation clause.*

Source: *Statistique générale de la Tunisie*, chapter *Colonisation*, editions sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1917 (`bc6p06xm9zn`): p. 369, f195; sgt1918 (`bc6p06xkhhr`): p. 342, f182; sgt1919 (`bc6p06x1hp2`): p. 384, f203; sgt1920 (`bc6p06xn9c2`): p. 414, f219; sgt1921 (`bc6p06x1hnq`): p. 428, f225; sgt1922 (`bpt6k9105649x`): p. 428, f452; sgt1923 (`bpt6k9105649x`): p. 440, f942.

Transcriptions: `../transcribed/colonisation_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_colonisation.py build`.

Rows: 200. Years: 1899, 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923.

Units: count, hectares and francs (`unit`); suggested value_type: mixed.

Printed for overlapping year windows: each year is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition); every other printing, read independently on its own page image, is compared below.

## Columns

- `census`: edition the value is taken from (rule 4 tables: the latest edition printing that year)
- `table_id`: transcription section
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures (yearly lists) or the edition year (cumulative recapitulations: state at the edition date, period in `period_fr`)
- `clause`: `without_colonisation_clause` / `with_colonisation_clause`
- `clause_fr`: printed column heading
- `measure`: measure code (English)
- `measure_fr`: printed column heading
- `unit`: unit of `value`
- `value`: printed value (» = 0)
- `flag`: empty, or `row_realigned` (printed on the neighbouring line, stored on its own line)

Old layout printed only in sgt1922 and sgt1923 (chapter XIII); from sgt1924 the chapter is reorganised (installation / planting / urban lists, recapitulation by origin of the land) and this table is no longer printed. Printed total lines and total columns are checks only (not stored); » = 0.

sgt1922 f452 (1913-1922), sgt1923 f942 (1914-1923). The printed valeur globale des immeubles (= valeur foncière + valeur des constructions) is a check only. 1920 sans clause: 3 properties, 532 ha, valeur foncière 48.388 fr. but valeur globale printed » in both editions.

Every failed check below was re-read on a native-resolution crop: the printed values are kept. 1920 sans clause de colonisation: valeur globale printed » for valeur foncière 48.388 and constructions » (both editions; the valeur globale column is a check only).

Survey of the whole chapter in every edition: `colonisation_survey.md`.

## Validation

- Checks against printed totals and identities: 194; passed: 190; failed: 4.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1920 p.414 (f219) hab_sub 1920: s_tot = s_land + s_build: cells give 48388, printed 0 (difference -48388)
  - sgt1921 p.428 (f225) hab_sub 1920: s_tot = s_land + s_build: cells give 48388, printed 0 (difference -48388)
  - sgt1922 p.428 (f452) hab_sub 1920: s_tot = s_land + s_build: cells give 48388, printed 0 (difference -48388)
  - sgt1923 p.440 (f942) hab_sub 1920: s_tot = s_land + s_build: cells give 48388, printed 0 (difference -48388)

- Overlapping printings: 576 cell comparisons with other editions printing the same cell; 46 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| 1899 / without_colonisation_clause / properties_ceded | sgt1916 | 1 | sgt1917 | 5 |
| 1899 / without_colonisation_clause / area | sgt1916 | 240 | sgt1917 | 1197 |
| 1899 / without_colonisation_clause / land_value | sgt1916 | 63600 | sgt1917 | 200533 |
| 1899 / without_colonisation_clause / buildings_value | sgt1916 | 0 | sgt1917 | 53000 |
| 1899 / with_colonisation_clause / land_value | sgt1916 | 23120 | sgt1917 | 23420 |
| 1900 / with_colonisation_clause / properties_ceded | sgt1916 | 0 | sgt1917 | 1 |
| 1900 / with_colonisation_clause / area | sgt1916 | 0 | sgt1917 | 113 |
| 1900 / with_colonisation_clause / land_value | sgt1916 | 0 | sgt1917 | 21000 |
| 1900 / with_colonisation_clause / buildings_value | sgt1916 | 0 | sgt1917 | 4000 |
| 1901 / without_colonisation_clause / properties_ceded | sgt1916 | 14 | sgt1917 | 15 |
| 1901 / without_colonisation_clause / area | sgt1916 | 3044 | sgt1917 | 3404 |
| 1901 / without_colonisation_clause / land_value | sgt1916 | 312975 | sgt1917 | 341775 |
| 1901 / without_colonisation_clause / buildings_value | sgt1916 | 27000 | sgt1917 | 47000 |
| 1902 / without_colonisation_clause / properties_ceded | sgt1916 | 17 | sgt1917 | 20 |
| 1902 / without_colonisation_clause / area | sgt1916 | 3084 | sgt1917 | 3600 |
| 1902 / without_colonisation_clause / land_value | sgt1916 | 372617 | sgt1917 | 400517 |
| 1902 / without_colonisation_clause / buildings_value | sgt1916 | 4000 | sgt1917 | 74000 |
| 1902 / with_colonisation_clause / properties_ceded | sgt1916 | 0 | sgt1917 | 1 |
| 1902 / with_colonisation_clause / area | sgt1916 | 0 | sgt1917 | 118 |
| 1902 / with_colonisation_clause / land_value | sgt1916 | 0 | sgt1917 | 8750 |
| 1902 / with_colonisation_clause / buildings_value | sgt1916 | 0 | sgt1917 | 5000 |
| 1903 / with_colonisation_clause / properties_ceded | sgt1916 | 7 | sgt1917 | 10 |
| 1903 / with_colonisation_clause / area | sgt1916 | 1330 | sgt1917 | 2246 |
| 1903 / with_colonisation_clause / land_value | sgt1916 | 127250 | sgt1917 | 286870 |
| 1903 / with_colonisation_clause / buildings_value | sgt1916 | 49000 | sgt1917 | 102000 |
| 1904 / with_colonisation_clause / properties_ceded | sgt1916 | 6 | sgt1917 | 11 |
| 1904 / with_colonisation_clause / area | sgt1916 | 388 | sgt1917 | 940 |
| 1904 / with_colonisation_clause / land_value | sgt1916 | 93826 | sgt1917 | 205806 |
| 1904 / with_colonisation_clause / buildings_value | sgt1916 | 38000 | sgt1917 | 146000 |
| 1905 / with_colonisation_clause / properties_ceded | sgt1916 | 7 | sgt1917 | 10 |
| 1905 / with_colonisation_clause / area | sgt1916 | 1358 | sgt1917 | 1749 |
| 1905 / with_colonisation_clause / land_value | sgt1916 | 126547 | sgt1917 | 192227 |
| 1905 / with_colonisation_clause / buildings_value | sgt1916 | 31000 | sgt1917 | 48700 |
| 1906 / with_colonisation_clause / properties_ceded | sgt1916 | 5 | sgt1917 | 7 |
| 1906 / with_colonisation_clause / area | sgt1916 | 696 | sgt1917 | 898 |
| 1906 / with_colonisation_clause / land_value | sgt1916 | 89880 | sgt1917 | 130655 |
| 1906 / with_colonisation_clause / buildings_value | sgt1916 | 36000 | sgt1917 | 64000 |
| 1907 / with_colonisation_clause / properties_ceded | sgt1916 | 4 | sgt1917 | 5 |
| 1907 / with_colonisation_clause / area | sgt1916 | 517 | sgt1917 | 577 |
| 1907 / with_colonisation_clause / land_value | sgt1916 | 48545 | sgt1917 | 62345 |
| 1907 / with_colonisation_clause / buildings_value | sgt1916 | 15000 | sgt1917 | 23000 |
| 1910 / with_colonisation_clause / properties_ceded | sgt1916 | 1 | sgt1919 | 2 |
| 1910 / with_colonisation_clause / area | sgt1916 | 30 | sgt1919 | 444 |
| 1910 / with_colonisation_clause / land_value | sgt1916 | 10680 | sgt1919 | 83130 |
| 1910 / with_colonisation_clause / buildings_value | sgt1916 | 0 | sgt1919 | 20000 |
| 1920 / without_colonisation_clause / area | sgt1920 | 522 | sgt1923 | 532 |

- Flagged cells: none.

## Image versus OCR

- Read cell by cell on the page images (6 printings): sgt1918 f182, sgt1919 f203, sgt1920 f219, sgt1921 f225, sgt1922 f452, sgt1923 f942.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (2 printings): sgt1916 f189, sgt1917 f195.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
