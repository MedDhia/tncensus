# Humidité relative. Moyennes et extrêmes mensuelles et annuelles observées durant la période 1901-1925

*Relative humidity: mean and extremes by month, season and year, 1901-1925, by station.*

Source: *Statistique générale de la Tunisie*, *Météorologie*, editions sgt1928. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views: sgt1928 p. 280, f832; sgt1928 p. 281, f833; sgt1928 p. 282, f834; sgt1928 p. 283, f835.

Transcriptions: `../transcribed/meteo_<edition>.txt`; rebuild with `python3 -I data-raw/yearbook_other_chapters/extract_meteo.py build`.

Rows: 1581 (one per station, printed line and printed column: twelve months, the Année and four seasons; three lines per station: moyennes, minima, maxima). This retrospective table exists only as means and extremes of the period 1901-1925, so the means are stored: every printed cell, the seasons and the Année included; `year` is NA

Partial coverage: Transcribed: sgt1936 f123-f144 (complete), sgt1935 f166-f183 (complete), sgt1930 f818-f849 (parts a)-d), complete), sgt1929 f284-f312 (complete), sgt1928 f806-f835 (complete; f832-f835 humidity means in meteo_humidity_means), sgt1927 f282-f307, sgt1926 f819-f845 (f842-f845 temperature means in meteo_temperature_means), sgt1925 f309-f334 (parts a)-d), complete; f332-f334 five-year agricultural means in meteo_means). NOT YET TRANSCRIBED: every Météorologie page of sgt1924 (f1247-f1268), sgt1923 (f745-f764) and sgt1922 f255-f271 (sgt1922 f272|f273, part d temperature means 1911-1920, transcribed in meteo_temperature_means).

## Columns

- `census`: Source edition (`sgt1936` = *Statistique générale de la Tunisie*, 1936 edition).
- `table_id`: `humidity_means` = *Humidité relative. Moyennes et extrêmes mensuelles et annuelles observées durant la période 1901-1925* (sgt1928).
- `gallica_ark`: Gallica ark of the volume (views are only unique within a volume).
- `source_page`: Printed page number (one page per view).
- `gallica_view`: Gallica view of `source_page`.
- `year`: NA (means of a period: see `period`).
- `region`: Region heading as printed (capitals on the page, typed in title case), e.g. `Kroumirie`.
- `station`: Station heading as printed.
- `period`: `1901-1925`.
- `level`: `month`, `season` or `year`.
- `month`: Month (English), season (`winter` = December-February, `spring`, `summer`, `autumn` = September-November) or `year`.
- `month_fr`: Column heading as printed.
- `measure`: `humidity_mean` (mean relative humidity), `humidity_min` / `humidity_max` (lowest / highest relative humidity observed over the period).
- `measure_fr`: Line label as printed.
- `unit`: `percent` (relative humidity, whole percent).
- `value`: Value as printed; NA when a dash is printed.
- `obs`: `no_observation` ("—", value NA). Empty otherwise.
- `flag`: Empty, `not_applicable` (dash printed: see `obs`).

## Validation

- for the moyennes, each season and the Année = the mean of its three / twelve months within 1 percent (whole-percent rounding); the minima / maxima of a season or the Année = the lowest / highest of its months; in every column minima <= moyenne <= maxima: 1507 checks; passed 1504; failed 3.

Failed checks (printed values kept; each re-read on a native-resolution crop):

  - sgt1928 p.280 (f832) Souk-el-Arba mean: mean of months vs win: cells give 72.333, printed 71 (difference -1.333)
  - sgt1928 p.281 (f833) Marsa min: min of months vs sum: cells give 33, printed 39 (difference 6)
  - sgt1928 p.283 (f835) Tatahouine min: min of months vs aut: cells give 17, printed 27 (difference 10)

Every failure re-read on zoomed native-resolution crops; printed values kept (every digit clear, printed inconsistencies, cell not identifiable): p. 280 Souk-el-Arba Moyennes Hiver printed 71 (Décembre 71, Janvier 73, Février 73 give 72.3); p. 281 Marsa Minima Eté printed 39 (Juin 34, Juillet 33, Août 36); p. 283 Tatahouine Minima Automne printed 27 (Septembre 17, Octobre 31, Novembre 23).

- Flags: not_applicable: 8.
- Observation signs: no_observation: 8.

## Image versus OCR

- Every cell typed from native-resolution crops of the page images; the Gallica OCR was not used.
