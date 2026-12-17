# Ventes avec obligation de planter. a) Propriétés livrées à la colonisation (autorisations de planter ; ventes définitives)

*Sales with an obligation to plant: planting authorisations and definitive sales by year, region and nationality of the beneficiaries (1913-1923).*

Source: *Statistique générale de la Tunisie*, chapter *Colonisation*, editions sgt1913, sgt1915, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 161, f151; sgt1915 (`bc6p06xjjwk`): p. 345, f183, p. 347, f184; sgt1917 (`bc6p06xm9zn`): p. 363, f192, p. 365, f193; sgt1918 (`bc6p06xkhhr`): p. 337, f179, p. 339, f180; sgt1919 (`bc6p06x1hp2`): p. 379, f200, p. 381, f201; sgt1920 (`bc6p06xn9c2`): p. 409, f216, p. 411, f217; sgt1921 (`bc6p06x1hnq`): p. 423, f222, p. 425, f223; sgt1922 (`bpt6k9105649x`): p. 425, f449; sgt1923 (`bpt6k9105649x`): p. 435, f937, p. 437, f939.

Transcriptions: `../transcribed/colonisation_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_colonisation.py build`.

Rows: 1725. Years: 1893, 1894, 1895, 1896, 1897, 1898, 1899, 1900, 1901, 1902, 1903, 1904, 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923.

Units: number of concessions / sales and hectares (`unit`); suggested value_type: mixed.

Printed for overlapping year windows: each year is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition); every other printing, read independently on its own page image, is compared below.

## Columns

- `census`: edition the value is taken from (rule 4 tables: the latest edition printing that year)
- `table_id`: transcription section
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures (yearly lists) or the edition year (cumulative recapitulations: state at the edition date, period in `period_fr`)
- `operation`: `planting_authorisation` (autorisations de planter) or `definitive_sale` (ventes définitives)
- `operation_fr`: printed table heading
- `property_fr`: nom de la propriété ou désignation des régions, as printed (`Extrême-Sud : Telmine` for the braced 1919 line; empty for a néant line)
- `controle_civil`: contrôle civil as printed (`Territ. milit.` = territoires militaires; a ditto '—' is resolved to the line above; empty for a néant line)
- `note_fr`: `néant` when the year is printed with » in every cell
- `nationality`: `french`, `other_european`, `indigenous` (concessionaires / buyers)
- `nationality_fr`: printed column heading
- `measure`: measure code (English)
- `measure_fr`: printed column heading
- `unit`: unit of `value`
- `value`: printed value (» = 0)
- `flag`: empty, or `row_realigned` (printed on the neighbouring line, stored on its own line)

Old layout printed only in sgt1922 and sgt1923 (chapter XIII); from sgt1924 the chapter is reorganised (installation / planting / urban lists, recapitulation by origin of the land) and this table is no longer printed. Printed total lines and total columns are checks only (not stored); » = 0.

Autorisations de planter (sgt1922 f446|f447, 1913-1922; sgt1923 f936|f937, 1913-1923) and ventes définitives (sgt1922 f448|f449, 1913-1922; sgt1923 f938|f939, 1914-1923), by année de la concession / de la vente, nom de la propriété ou désignation des régions, contrôle civil, and Français / autres Européens / indigènes (number, hectares). The TOTAL columns are checked on every line. Years printed » in every cell are kept as rows with value 0, empty property and `note_fr` = `néant`.

Relation to `colonisation_planting_lots`: not the same table. That file (sgt1924-sgt1935, *b) Terres à planter*) lists lotissements of land to plant by year with area and number of lots; this one lists authorisations and definitive sales of the old *obligation de planter* regime (mostly terres sialines of Sfax and the South) by nationality, which the later editions no longer print. It is therefore a new file rather than an extension.

Row realignment: in both editions the Français area 99 ha of the 1917 Maknassy sale is printed one line down, on the Sbeïtla line (Maknassy: 1 sale, area », total 1 sale / 99 ha; Sbeïtla: Français », 99; indigènes 1 / 8 ha; total 1 / 8 ha); it is stored on the Maknassy line, flag `row_realigned`.

Every failed check below was re-read on a native-resolution crop: the printed values are kept. 1917 Terres sialines (Sfax) ventes définitives: Français 6.313 ha + indigènes 324 ha = 6.637 ha, printed TOTAL 6.037 ha in both editions (zoomed crops); the faulty cell (a Français area 5.713 or the total) cannot be identified, so nothing is flagged.

Survey of the whole chapter in every edition: `colonisation_survey.md`.

## Validation

- Checks against printed totals and identities: 1300; passed: 1295; failed: 5.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1916 p.346 (f185) plant_auth 1902 | Maknassy | Gafsa: tot_n = fr_n + eu_n + ind_n: cells give 10, printed 110 (difference 100)
  - sgt1917 p.362 (f192) plant_auth 1902 | Maknassy | Gafsa: tot_n = fr_n + eu_n + ind_n: cells give 10, printed 110 (difference 100)
  - sgt1917 p.362 (f192) plant_auth 1903 | Terres sialines | Sfax: tot_ha = fr_ha + eu_ha + ind_ha: cells give 4771, printed 4741 (difference -30)
  - sgt1922 p.424 (f448) plant_sale 1917 / Terres sialines / Sfax: tot_ha = fr_ha + eu_ha + ind_ha: cells give 6637, printed 6037 (difference -600)
  - sgt1923 p.436 (f938) plant_sale 1917 / Terres sialines / Sfax: tot_ha = fr_ha + eu_ha + ind_ha: cells give 6637, printed 6037 (difference -600)

- Overlapping printings: 2625 cell comparisons with other editions printing the same cell; 38 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| planting_authorisation / 1903 / Terres sialines / Sfax / french / area | sgt1916 | 2615 | sgt1917 | 2645 |
| planting_authorisation / 1905 / Enchir Cherahil / Kairouan / french / area | sgt1916 | 9405 | sgt1917 | 9105 |
| planting_authorisation / 1906 / Enchir Cherahil / Kairouan / french / area | sgt1916 | 3450 | sgt1917 | 3150 |
| definitive_sale / 1895 / Terres sialines / Sfax / french / price | sgt1916 | 5637 | sgt1917 |  |
| definitive_sale / 1896 / Terres sialines / Sfax / french / price | sgt1916 | 36 | sgt1917 |  |
| definitive_sale / 1897 / Terres sialines / Sfax / french / price | sgt1916 | 7100 | sgt1917 |  |
| definitive_sale / 1898 / Terres sialines / Sfax / french / price | sgt1916 | 17807 | sgt1917 |  |
| definitive_sale / 1899 / Terres sialines / Sfax / french / price | sgt1916 | 64369 | sgt1917 |  |
| definitive_sale / 1900 / Terres sialines / Sfax / french / price | sgt1916 | 37244 | sgt1917 |  |
| definitive_sale / 1901 / Terres sialines / Sfax / french / price | sgt1916 | 6994 | sgt1917 |  |
| definitive_sale / 1901 / Terres sialines / Sfax / other_european / sales | sgt1916 | 1 | sgt1917 | 4 |
| definitive_sale / 1902 / Terres sialines / Sfax / french / price | sgt1916 | 19559 | sgt1917 |  |
| definitive_sale / 1903 / Terres sialines / Sfax / french / price | sgt1916 | 21157 | sgt1917 |  |
| definitive_sale / 1904 / Terres sialines / Sfax / french / price | sgt1916 | 14315 | sgt1917 |  |
| definitive_sale / 1904 / Maknassy / Gafsa / french / price | sgt1916 | 980 | sgt1917 |  |
| definitive_sale / 1905 / Terres sialines / Sfax / french / price | sgt1916 | 21301 | sgt1917 |  |
| definitive_sale / 1905 / Terres sialines / Sfax / indigenous / price | sgt1916 | 25525 | sgt1917 | 35525 |
| definitive_sale / 1906 / Terres sialines / Sfax / french / price | sgt1916 | 57749 | sgt1917 |  |
| definitive_sale / 1906 / Tozeur / Gafsa / indigenous / sales | sgt1916 | 1 | sgt1917 | 4 |
| definitive_sale / 1907 / Terres sialines / Sfax / french / price | sgt1916 | 19354 | sgt1917 |  |
| definitive_sale / 1908 / Terres sialines / Sfax / french / price | sgt1916 | 43743 | sgt1917 |  |
| definitive_sale / 1908 / Tozeur / Gafsa / french / price | sgt1916 | 593 | sgt1917 |  |
| definitive_sale / 1909 / Terres sialines / Sfax / french / price | sgt1917 |  | sgt1918 | 1750 |
| definitive_sale / 1909 / Terres sialines / Sfax / indigenous / price | sgt1917 | 10482 | sgt1918 | 10182 |
| definitive_sale / 1909 / Maknassy / Gafsa / french / price | sgt1917 |  | sgt1918 | 4550 |
| definitive_sale / 1910 / Terres sialines / Sfax / french / price | sgt1917 |  | sgt1918 | 71369 |
| definitive_sale / 1910 / Maknassy / Gafsa / french / price | sgt1917 |  | sgt1918 | 550 |
| definitive_sale / 1911 / Terres sialines / Sfax / french / price | sgt1917 |  | sgt1918 | 53525 |
| definitive_sale / 1912 / Terres sialines / Sfax / french / price | sgt1917 |  | sgt1918 | 4799 |
| definitive_sale / 1912 / Maknassy / Gafsa / french / price | sgt1917 |  | sgt1918 | 4850 |
| definitive_sale / 1913 / Terres sialines / Sfax / french / price | sgt1917 |  | sgt1918 | 81144 |
| definitive_sale / 1914 / Terres sialines / Sfax / french / price | sgt1917 |  | sgt1918 | 8468 |
| definitive_sale / 1914 / Extrême-Sud / Territ. milit. / french / price | sgt1917 |  | sgt1918 | 22 |
| definitive_sale / 1915 / Terres sialines / Sfax / french / price | sgt1917 |  | sgt1918 | 68384 |
| definitive_sale / 1915 / Kasserine / Thala / french / price | sgt1917 |  | sgt1918 | 3500 |
| definitive_sale / 1916 / Terres sialines / Sfax / french / price | sgt1917 |  | sgt1918 | 18729 |
| definitive_sale / 1917 / Terres sialines / Sfax / french / price | sgt1917 |  | sgt1918 | 72575 |
| definitive_sale / 1917 / Maknassy / Gafsa / french / price | sgt1917 |  | sgt1918 | 998 |

- Flagged cells: illegible: 16, row_realigned: 1.

  - sgt1917 p.365 1895 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1896 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1897 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1898 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1899 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1900 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1901 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1902 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1903 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1904 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1904 definitive_sale / Gafsa / french / price / francs = NA (illegible)
  - sgt1917 p.365 1905 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1906 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1907 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1908 definitive_sale / Sfax / french / price / francs = NA (illegible)
  - sgt1917 p.365 1908 definitive_sale / Gafsa / french / price / francs = NA (illegible)
  - sgt1923 p.437 1917 definitive_sale / Gafsa / french / area / hectares = 99 (row_realigned)

## Image versus OCR

- Read cell by cell on the page images (12 printings): sgt1918 f179, sgt1918 f180, sgt1919 f200, sgt1919 f201, sgt1920 f216, sgt1920 f217, sgt1921 f222, sgt1921 f223, sgt1922 f446, sgt1922 f448, sgt1923 f936, sgt1923 f938.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (8 printings): sgt1913 f151, sgt1913 f151, sgt1915 f182, sgt1915 f184, sgt1916 f185, sgt1916 f186, sgt1917 f192, sgt1917 f193.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
