# Station centrale de la Manoubia de Tunis, année 1929 : hauteur de pluie et fréquence des vents pluvieux par direction de vent, direction du vent dominant pendant les jours sans pluie

*Tunis (Manoubia) central station, 1929: rainfall and rainy-wind frequency by wind direction and month, and dominant wind direction on days without rain.*

Source: *Statistique générale de la Tunisie*, *Météorologie*, editions sgt1929. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views: sgt1929 p. 284, f312.

Transcriptions: `../transcribed/meteo_<edition>.txt`; rebuild with `python3 -I data-raw/yearbook_other_chapters/extract_meteo.py build`.

Rows: 288 (one per block, month and wind direction: three blocks x 12 months x 8 directions). The printed Année line of each block is a check, not a row

Partial coverage: Transcribed: sgt1936 f123-f144 (complete), sgt1935 f166-f183 (complete), sgt1930 f818-f849 (parts a)-d), complete), sgt1929 f284-f312 (complete), sgt1928 f806-f835 (complete; f832-f835 humidity means in meteo_humidity_means), sgt1927 f282-f307, sgt1926 f819-f845 (f842-f845 temperature means in meteo_temperature_means), sgt1925 f309-f334 (parts a)-d), complete; f332-f334 five-year agricultural means in meteo_means). NOT YET TRANSCRIBED: every Météorologie page of sgt1924 (f1247-f1268), sgt1923 (f745-f764) and sgt1922 f255-f271 (sgt1922 f272|f273, part d temperature means 1911-1920, transcribed in meteo_temperature_means).

## Columns

- `census`: Source edition (`sgt1936` = *Statistique générale de la Tunisie*, 1936 edition).
- `table_id`: `manoubia_rain_by_wind` = *Station centrale de la Manoubia de Tunis, année 1929* (sgt1929 p. 284).
- `gallica_ark`: Gallica ark of the volume (views are only unique within a volume).
- `source_page`: Printed page number.
- `gallica_view`: Gallica view of `source_page`.
- `year`: Calendar year of the observations (1929).
- `station`: `Tunis (Manoubia)` (the name used for the station in part c).
- `month`: Month (English); `month_fr` as printed.
- `month_fr`: Month as printed.
- `wind_direction`: Wind direction column as printed (N, NE, E, SE, S, SW, W, NW).
- `measure`: `rainfall` (height of rain fallen with that wind), `rainy_wind_frequency` (number of observations of that rainy wind), `dry_day_dominant_wind` (number of days without rain on which that wind was dominant).
- `measure_fr`: Block heading as printed.
- `unit`: `mm`, `observations` or `days`.
- `value`: Value as printed; 0 for a printed "»" (nothing) and for "0" (in the rainfall block the key reads "gouttes = O": traces, value 0).
- `obs`: `nil` ("»" printed: nothing); `traces` ("0" in the rainfall block, gouttes). Empty otherwise.
- `flag`: Empty or `total_mismatch` (rainfall Juillet SE, see Validation).

## Validation

- Année = sum of the twelve months, for each block and direction: 24 checks; passed 23; failed 1.

Failed checks (printed values kept; each re-read on a native-resolution crop):

  - sgt1929 p.284 (f312) rain SE: months vs Année: cells give 27.1, printed 19.1 (difference -8.0)

p. 284 rainfall SE: Juillet printed "8" (no decimal point, unlike every other rainfall cell; clear on a zoomed crop) while the printed Année 19.1 = Février 2.3 + Mai 1.1 + Novembre 15.7: the Juillet cell is evidently a misprint (broken "»" or "0"), kept as printed and flagged `total_mismatch`.

- Flags: total_mismatch: 1.
- Observation signs: nil: 65, traces: 11.

## Image versus OCR

- Every cell typed from native-resolution crops of the page images; the Gallica OCR was not used.
