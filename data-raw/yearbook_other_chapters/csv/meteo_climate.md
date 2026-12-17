# Données climatologiques essentielles fournies par les principales régions tunisiennes

*Essential climatological data of the main Tunisian regions: rainfall, temperatures and winds by station.*

Source: *Statistique générale de la Tunisie*, *Météorologie*, editions sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1937, sgt1938. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views: sgt1916 p. 174, f99; sgt1916 p. 175, f100; sgt1917 p. 176, f99; sgt1917 p. 177, f100; sgt1918 p. 190, f106; sgt1918 p. 191, f107; sgt1919 p. 214, f118; sgt1919 p. 215, f119; sgt1920 p. 226, f125; sgt1920 p. 227, f126; sgt1921 p. 242, f132; sgt1921 p. 243, f133; sgt1922 p. 246, f270; sgt1922 p. 247, f271; sgt1923 p. 258, f760; sgt1923 p. 259, f761; sgt1924 p. 274, f1264; sgt1924 p. 275, f1265; sgt1925 p. 306, f330; sgt1925 p. 307, f331; sgt1926 p. 276, f840; sgt1926 p. 277, f841; sgt1927 p. 276, f304; sgt1927 p. 277, f305; sgt1928 p. 278, f830; sgt1928 p. 279, f831; sgt1929 p. 282, f310; sgt1929 p. 283, f311; sgt1930 p. 286, f844; sgt1930 p. 287, f845; sgt1931 p. 292, f248; sgt1931 p. 293, f249; sgt1932 p. 286, f157; sgt1932 p. 287, f158; sgt1937 p. 114, f60; sgt1938 p. 116, f61.

Transcriptions: `../transcribed/meteo_<edition>.txt`; rebuild with `python3 -I data-raw/yearbook_other_chapters/extract_meteo.py build`.

Rows: 13072 (one per station and measure: rainfall and rainy days of the year; maxima, minima and moyenne of the hottest and of the coldest month; absolute (extrême annuelle) maxima and minima with their dates; annual mean maxima, minima and moyenne; days of the year by dominant wind direction N ... NW and calm; plus one `dominant_wind` row per station). The dominant wind (*vent dominant*) is a direction, not a number: its row has `value` NA, flag `not_applicable`, and the printed direction in `text_fr` (e.g. `NW`, `SE - SW`).

Partial coverage: Transcribed: sgt1936 f123-f144 (complete), sgt1935 f166-f183 (complete), sgt1930 f818-f849 (parts a)-d), complete), sgt1929 f284-f312 (complete), sgt1928 f806-f835 (complete; f832-f835 humidity means in meteo_humidity_means), sgt1927 f282-f307, sgt1926 f819-f845 (f842-f845 temperature means in meteo_temperature_means), sgt1925 f309-f334 (parts a)-d), complete; f332-f334 five-year agricultural means in meteo_means). NOT YET TRANSCRIBED: every Météorologie page of sgt1924 (f1247-f1268), sgt1923 (f745-f764) and sgt1922 f255-f271 (sgt1922 f272|f273, part d temperature means 1911-1920, transcribed in meteo_temperature_means).

## Columns

- `census`: Source edition (`sgt1936` = *Statistique générale de la Tunisie*, 1936 edition).
- `table_id`: `climate_essentials` = *c) Données climatologiques essentielles fournies par les principales régions tunisiennes*.
- `gallica_ark`: Gallica ark of the volume (views are only unique within a volume).
- `source_page`: Printed page of the cell (rainfall and the hottest / coldest month on the left page, the rest on the right page).
- `gallica_view`: Gallica view of `source_page`.
- `year`: Calendar year of the observations.
- `region`: Region heading as printed (vertical, without accents in print: `REGION DES OASIS`), typed with accents restored (`Région du Nord`, `Région du Nord-Est`, `Région Centrale`, `Sahel`, `Région des Oasis`, `Extrême Sud`, `Sahara`).
- `station`: Localité as printed, without its footnote marker.
- `note_fr`: Footnote of the station as printed (missing months), empty otherwise.
- `measure`: `rainfall`, `rain_days`, `temp_hottest_month_max|min|mean`, `temp_coldest_month_max|min|mean`, `temp_absolute_max|min`, `temp_annual_mean_max|min`, `temp_annual_mean`, `wind_days_n` ... `wind_days_nw`, `calm_days`, `dominant_wind`.
- `measure_fr`: Column heading as printed (group : column).
- `unit`: `mm`, `days`, `degC` (degrees Celsius, one decimal) or `direction`.
- `date_fr`: For `temp_absolute_max|min`: month(s) of the extreme as printed (`Juil.`, `J. F.` = janvier and février, `J. D.` = janvier and décembre); empty otherwise.
- `text_fr`: For `dominant_wind`: the printed direction; empty otherwise.
- `value`: Value as printed; NA when a dash is printed and for `dominant_wind`.
- `obs`: `no_observation` ("—" printed, value NA); `traces` (sgt1929 Fort Saint rainfall printed "0" = gouttes, value 0). Empty otherwise.
- `flag`: Empty, `not_applicable` (dash printed, or the text row `dominant_wind`), `derived_from_totals` (sgt1930 Fort Saint coldest-month moyenne: decimal smudged, typed (maxima + minima) / 2), `illegible` (sgt1929 Tabarca annual moyenne printed "18°" without its decimal), `row_realigned` (sgt1929 Ben-Gardane extrême maxima, printed one line low).

## Validation

- moyenne = (maxima + minima) / 2 within 0.3 degree (an approximate identity: at 0.1 degree eleven sgt1930 cells differ by 0.15-0.3, so the printed moyenne is not exactly the midpoint; in sgt1929 the hottest-month moyenne is printed systematically below the midpoint), for the hottest month, the coldest month and the annual mean, where both are printed; wind days N ... NW + calm at most the days of the year (sgt1930: they add to exactly 365 at only 17 of the 31 stations: days without observation are not counted, so equality is not an identity); printed vent dominant = direction(s) with the most days (calm aside): 2475 checks; passed 2336; failed 139.

Failed checks (printed values kept; each re-read on a native-resolution crop):

  - sgt1916 p.174 (f99) Tabarca: vent dominant printed N, most days S
  - sgt1916 p.174 (f99) Béja: coldest month moyenne vs (maxima + minima) / 2: cells give 9.65, printed 11.7 (difference 2.05)
  - sgt1916 p.174 (f99) Chuiggui: wind days add to 369, more than the 366 days of the year
  - sgt1916 p.174 (f99) Bizerte: hottest month moyenne vs (maxima + minima) / 2: cells give 24.1, printed 26.1 (difference 2.0)
  - sgt1916 p.174 (f99) Tunis: coldest month moyenne vs (maxima + minima) / 2: cells give 6.1, printed 11.1 (difference 5.0)
  - sgt1916 p.174 (f99) Kelibia: hottest month moyenne vs (maxima + minima) / 2: cells give 30.35, printed 27.2 (difference -3.15)
  - sgt1916 p.174 (f99) Kelibia: coldest month moyenne vs (maxima + minima) / 2: cells give 13.5, printed 13.0 (difference -0.5)
  - sgt1916 p.174 (f99) Téboursouk: hottest month moyenne vs (maxima + minima) / 2: cells give 28.85, printed 27.8 (difference -1.05)
  - sgt1916 p.174 (f99) Mactar: hottest month moyenne vs (maxima + minima) / 2: cells give 29.25, printed 29.7 (difference 0.45)
  - sgt1916 p.174 (f99) Thala: hottest month moyenne vs (maxima + minima) / 2: cells give 28.25, printed 28.7 (difference 0.45)
  - sgt1916 p.174 (f99) Fériana: vent dominant printed S, most days N
  - sgt1916 p.174 (f99) Sfax: vent dominant printed NNE, most days E
  - sgt1916 p.174 (f99) Gabès: wind days add to 375, more than the 366 days of the year
  - sgt1916 p.174 (f99) Ben-Gardane: wind days add to 372, more than the 366 days of the year
  - sgt1916 p.174 (f99) Ben-Gardane: vent dominant printed NE, most days S
  - sgt1916 p.174 (f99) Kelibi: hottest month moyenne vs (maxima + minima) / 2: cells give 33.95, printed 33.6 (difference -0.35)
  - sgt1916 p.174 (f99) Medenine: wind days add to 369, more than the 366 days of the year
  - sgt1916 p.174 (f99) Medenine: vent dominant printed SE, most days S
  - sgt1917 p.176 (f99) Bizerte: coldest month moyenne vs (maxima + minima) / 2: cells give 9.45, printed 9.9 (difference 0.45)
  - sgt1917 p.176 (f99) Grombalia: hottest month moyenne vs (maxima + minima) / 2: cells give 27.35, printed 27.8 (difference 0.45)
  - sgt1917 p.176 (f99) Grombalia: annual mean moyenne vs (maxima + minima) / 2: cells give 17.2, printed 17.7 (difference 0.5)
  - sgt1917 p.176 (f99) Hammamet: wind days add to 368, more than the 365 days of the year
  - sgt1917 p.176 (f99) Aïn-el-Asker: annual mean moyenne vs (maxima + minima) / 2: cells give 17.65, printed 17.3 (difference -0.35)
  - sgt1917 p.176 (f99) Sousse: hottest month moyenne vs (maxima + minima) / 2: cells give 27.25, printed 28.2 (difference 0.95)
  - sgt1917 p.176 (f99) El-Djem: hottest month moyenne vs (maxima + minima) / 2: cells give 29.6, printed 29.2 (difference -0.4)
  - sgt1917 p.176 (f99) El-Djem: coldest month moyenne vs (maxima + minima) / 2: cells give 6.35, printed 7.8 (difference 1.45)
  - sgt1917 p.176 (f99) Sfax: hottest month moyenne vs (maxima + minima) / 2: cells give 26.2, printed 28.5 (difference 2.3)
  - sgt1917 p.176 (f99) Sfax: coldest month moyenne vs (maxima + minima) / 2: cells give 10.0, printed 9.5 (difference -0.5)
  - sgt1917 p.176 (f99) Djerba: hottest month moyenne vs (maxima + minima) / 2: cells give 30.4, printed 31.0 (difference 0.6)
  - sgt1917 p.176 (f99) Djerba: coldest month moyenne vs (maxima + minima) / 2: cells give 17.15, printed 12.1 (difference -5.05)
  - sgt1917 p.176 (f99) Djerba: vent dominant printed W, most days E
  - sgt1917 p.176 (f99) Zarzis: coldest month moyenne vs (maxima + minima) / 2: cells give 16.15, printed 11.1 (difference -5.05)
  - sgt1917 p.176 (f99) Gafsa: vent dominant printed N, most days NE
  - sgt1917 p.176 (f99) Metlaoui: wind days add to 366, more than the 365 days of the year
  - sgt1917 p.176 (f99) Tozeur: coldest month moyenne vs (maxima + minima) / 2: cells give 7.4, printed 5.9 (difference -1.5)
  - sgt1917 p.176 (f99) Kebili: vent dominant printed NE, most days E
  - sgt1917 p.176 (f99) Matmata: vent dominant printed NE, most days SW
  - sgt1918 p.190 (f106) Aïn-Draham: vent dominant printed NW, most days W
  - sgt1918 p.190 (f106) Béja: hottest month moyenne vs (maxima + minima) / 2: cells give 24.35, printed 25.8 (difference 1.45)
  - sgt1918 p.190 (f106) Béja: vent dominant printed W, most days N
  - sgt1918 p.190 (f106) Bizerte: hottest month moyenne vs (maxima + minima) / 2: cells give 27.2, printed 27.7 (difference 0.5)
  - sgt1918 p.190 (f106) Aïn-el-Asker: vent dominant printed SE, most days N
  - sgt1918 p.190 (f106) Ben-Gardane: wind days add to 366, more than the 365 days of the year
  - sgt1918 p.190 (f106) Medenine: vent dominant printed E, most days W
  - sgt1919 p.214 (f118) Zaouem: annual mean moyenne vs (maxima + minima) / 2: cells give 17.25, printed 17.7 (difference 0.45)
  - sgt1919 p.214 (f118) Tunis: coldest month moyenne vs (maxima + minima) / 2: cells give 9.95, printed 9.4 (difference -0.55)
  - sgt1919 p.214 (f118) Kelibia: wind days add to 371, more than the 365 days of the year
  - sgt1919 p.214 (f118) Téboursouk: coldest month moyenne vs (maxima + minima) / 2: cells give 8.45, printed 7.1 (difference -1.35)
  - sgt1919 p.214 (f118) Le Kef: vent dominant printed NW, most days E
  - sgt1919 p.214 (f118) Thala: coldest month moyenne vs (maxima + minima) / 2: cells give 0.9, printed 3.9 (difference 3.0)
  - sgt1919 p.214 (f118) Thala: vent dominant printed E, most days N
  - sgt1919 p.214 (f118) Sfax: vent dominant printed NW, most days W
  - sgt1919 p.214 (f118) Ben-Gardane: annual mean moyenne vs (maxima + minima) / 2: cells give 19.4, printed 19.9 (difference 0.5)
  - sgt1919 p.214 (f118) Tozeur: vent dominant printed SE, most days NE
  - sgt1919 p.214 (f118) Matmata: wind days add to 367, more than the 365 days of the year
  - sgt1919 p.214 (f118) Médenine: wind days add to 366, more than the 365 days of the year
  - sgt1919 p.214 (f118) Médenine: vent dominant printed SW, most days W
  - sgt1920 p.226 (f125) Kélibia: vent dominant printed 0, most days N - NE - E - SE - S - SW - W - NW
  - sgt1920 p.226 (f125) Zaghouan: vent dominant printed NW, most days N
  - sgt1920 p.226 (f125) Gabès: wind days add to 368, more than the 366 days of the year
  - sgt1920 p.226 (f125) Djerba: wind days add to 367, more than the 366 days of the year
  - sgt1920 p.226 (f125) Tatahouine: hottest month moyenne vs (maxima + minima) / 2: cells give 31.8, printed 21.8 (difference -10.0)
  - sgt1921 p.242 (f132) Tabarca: hottest month moyenne vs (maxima + minima) / 2: cells give 26.25, printed 26.8 (difference 0.55)
  - sgt1921 p.242 (f132) Zaghouan: wind days add to 368, more than the 365 days of the year
  - sgt1921 p.242 (f132) Kébili: wind days add to 374, more than the 365 days of the year
  - sgt1922 p.246 (f270) Kairouan: hottest month moyenne vs (maxima + minima) / 2: cells give 30.25, printed 39.2 (difference 8.95)
  - sgt1922 p.246 (f270) Gabès: coldest month moyenne vs (maxima + minima) / 2: cells give 9.05, printed 10.5 (difference 1.45)
  - sgt1923 p.258 (f760) Béja: vent dominant printed W, most days NW
  - sgt1923 p.258 (f760) Grombalia: vent dominant printed W, most days NW
  - sgt1923 p.258 (f760) Zaghouan: coldest month moyenne vs (maxima + minima) / 2: cells give 8.35, printed 8.0 (difference -0.35)
  - sgt1923 p.258 (f760) Le Kef: vent dominant printed SE, most days N
  - sgt1923 p.258 (f760) Sfax: vent dominant printed Variable - W à SW, most days SW
  - sgt1923 p.258 (f760) Gafsa: vent dominant printed N, most days NW
  - sgt1923 p.258 (f760) Médenine: vent dominant printed NE, most days SW
  - sgt1923 p.258 (f760) Tatahouine: vent dominant printed N, most days SW
  - sgt1924 p.274 (f1264) Sfax: annual mean moyenne vs (maxima + minima) / 2: cells give 19.0, printed 19.9 (difference 0.9)
  - sgt1924 p.274 (f1264) Médenine: coldest month moyenne vs (maxima + minima) / 2: cells give 11.4, printed 12.4 (difference 1.0)
  - sgt1925 p.306 (f330) Le Kef: hottest month moyenne vs (maxima + minima) / 2: cells give 27.55, printed 26.2 (difference -1.35)
  - sgt1925 p.306 (f330) Mactar: hottest month moyenne vs (maxima + minima) / 2: cells give 26.35, printed 25.6 (difference -0.75)
  - sgt1925 p.306 (f330) Kairouan: hottest month moyenne vs (maxima + minima) / 2: cells give 28.8, printed 28.1 (difference -0.7)
  - sgt1925 p.306 (f330) La Fauconnerie: annual mean moyenne vs (maxima + minima) / 2: cells give 18.75, printed 18.4 (difference -0.35)
  - sgt1926 p.276 (f840) Tabarca: hottest month moyenne vs (maxima + minima) / 2: cells give 26.8, printed 26.0 (difference -0.8)
  - sgt1926 p.276 (f840) Aïn-Draham: hottest month moyenne vs (maxima + minima) / 2: cells give 25.6, printed 25.0 (difference -0.6)
  - sgt1926 p.276 (f840) Béja: hottest month moyenne vs (maxima + minima) / 2: cells give 25.35, printed 25.0 (difference -0.35)
  - sgt1926 p.276 (f840) Bizerte (Contrôle): wind days add to 388, more than the 365 days of the year
  - sgt1926 p.276 (f840) Zaghouan: hottest month moyenne vs (maxima + minima) / 2: cells give 26.85, printed 26.3 (difference -0.55)
  - sgt1926 p.276 (f840) Zaghouan: coldest month moyenne vs (maxima + minima) / 2: cells give 9.7, printed 10.1 (difference 0.4)
  - sgt1926 p.276 (f840) Le Thibar: hottest month moyenne vs (maxima + minima) / 2: cells give 26.6, printed 26.1 (difference -0.5)
  - sgt1926 p.276 (f840) La Smala des Souassi: coldest month moyenne vs (maxima + minima) / 2: cells give 9.85, printed 10.2 (difference 0.35)
  - sgt1926 p.276 (f840) La Fauconnerie: hottest month moyenne vs (maxima + minima) / 2: cells give 28.35, printed 28.0 (difference -0.35)
  - sgt1927 p.276 (f304) Tozeur: wind days add to 369, more than the 365 days of the year
  - sgt1927 p.276 (f304) Médenine: hottest month moyenne vs (maxima + minima) / 2: cells give 32.35, printed 31.6 (difference -0.75)
  - sgt1928 p.278 (f830) Béja: hottest month moyenne vs (maxima + minima) / 2: cells give 23.5, printed 28.5 (difference 5.0)
  - sgt1928 p.278 (f830) Nabeul: hottest month moyenne vs (maxima + minima) / 2: cells give 27.75, printed 27.2 (difference -0.55)
  - sgt1928 p.278 (f830) Thala: coldest month moyenne vs (maxima + minima) / 2: cells give 4.35, printed 4.9 (difference 0.55)
  - sgt1928 p.278 (f830) Kairouan: coldest month moyenne vs (maxima + minima) / 2: cells give 10.25, printed 10.8 (difference 0.55)
  - sgt1928 p.278 (f830) Gabès: coldest month moyenne vs (maxima + minima) / 2: cells give 11.15, printed 11.5 (difference 0.35)
  - sgt1928 p.278 (f830) Zarzis: coldest month moyenne vs (maxima + minima) / 2: cells give 9.75, printed 10.1 (difference 0.35)
  - sgt1928 p.278 (f830) Zarzis: annual mean moyenne vs (maxima + minima) / 2: cells give 20.5, printed 20.9 (difference 0.4)
  - sgt1929 p.282 (f310) Souk-el-Arba: hottest month moyenne vs (maxima + minima) / 2: cells give 29.8, printed 28.6 (difference -1.2)
  - sgt1929 p.282 (f310) Bizerte (Carouba): hottest month moyenne vs (maxima + minima) / 2: cells give 26.2, printed 25.5 (difference -0.7)
  - sgt1929 p.282 (f310) Bizerte (Carouba): coldest month moyenne vs (maxima + minima) / 2: cells give 8.85, printed 9.2 (difference 0.35)
  - sgt1929 p.282 (f310) Tunis (Manoubia): hottest month moyenne vs (maxima + minima) / 2: cells give 25.85, printed 25.5 (difference -0.35)
  - sgt1929 p.282 (f310) Grombalia: hottest month moyenne vs (maxima + minima) / 2: cells give 26.3, printed 25.6 (difference -0.7)
  - sgt1929 p.282 (f310) Medjez-el-Bab: hottest month moyenne vs (maxima + minima) / 2: cells give 27.55, printed 27.1 (difference -0.45)
  - sgt1929 p.282 (f310) Medjez-el-Bab: coldest month moyenne vs (maxima + minima) / 2: cells give 8.15, printed 8.5 (difference 0.35)
  - sgt1929 p.282 (f310) Thala: hottest month moyenne vs (maxima + minima) / 2: cells give 25.1, printed 24.7 (difference -0.4)
  - sgt1929 p.282 (f310) Kairouan: hottest month moyenne vs (maxima + minima) / 2: cells give 27.95, printed 27.6 (difference -0.35)
  - sgt1929 p.282 (f310) Sousse: hottest month moyenne vs (maxima + minima) / 2: cells give 25.15, printed 24.8 (difference -0.35)
  - sgt1929 p.282 (f310) Bou-Thadi: hottest month moyenne vs (maxima + minima) / 2: cells give 28.55, printed 28.1 (difference -0.45)
  - sgt1929 p.282 (f310) Zarzis: hottest month moyenne vs (maxima + minima) / 2: cells give 29.45, printed 28.9 (difference -0.55)
  - sgt1929 p.282 (f310) Kébili: hottest month moyenne vs (maxima + minima) / 2: cells give 34.2, printed 33.7 (difference -0.5)
  - sgt1929 p.282 (f310) Fort Saint: coldest month moyenne vs (maxima + minima) / 2: cells give 6.5, printed 7.5 (difference 1.0)
  - sgt1930 p.286 (f844) Béja: coldest month moyenne vs (maxima + minima) / 2: cells give 9.35, printed 10.3 (difference 0.95)
  - sgt1930 p.286 (f844) Djerba: vent dominant printed W, most days E
  - sgt1931 p.292 (f248) Aïn-Draham: wind days add to 383, more than the 365 days of the year
  - sgt1931 p.292 (f248) Le Kef: hottest month moyenne vs (maxima + minima) / 2: cells give 27.55, printed 27.2 (difference -0.35)
  - sgt1931 p.292 (f248) Feriana: wind days add to 373, more than the 365 days of the year
  - sgt1931 p.292 (f248) Kairouan (1): annual mean moyenne vs (maxima + minima) / 2: cells give 20.2, printed 20.6 (difference 0.4)
  - sgt1931 p.292 (f248) Sfax: vent dominant printed S, most days E
  - sgt1931 p.292 (f248) Djerba: wind days add to 369, more than the 365 days of the year
  - sgt1931 p.292 (f248) Zarzis (2): coldest month moyenne vs (maxima + minima) / 2: cells give 9.4, printed 9.9 (difference 0.5)
  - sgt1931 p.292 (f248) Ben-Gardane: wind days add to 371, more than the 365 days of the year
  - sgt1931 p.292 (f248) Metlaoui: wind days add to 377, more than the 365 days of the year
  - sgt1931 p.292 (f248) Tozeur: vent dominant printed NE, most days E
  - sgt1931 p.292 (f248) Kébili (3): coldest month moyenne vs (maxima + minima) / 2: cells give 9.4, printed 9.8 (difference 0.4)
  - sgt1931 p.292 (f248) Tatahouine: wind days add to 367, more than the 365 days of the year
  - sgt1931 p.292 (f248) Fort Saint: wind days add to 375, more than the 365 days of the year
  - sgt1932 p.286 (f157) Bizerte (Carouba): hottest month moyenne vs (maxima + minima) / 2: cells give 26.55, printed 26.1 (difference -0.45)
  - sgt1932 p.286 (f157) Kélibia: hottest month moyenne vs (maxima + minima) / 2: cells give 26.05, printed 25.7 (difference -0.35)
  - sgt1932 p.286 (f157) Mactar: hottest month moyenne vs (maxima + minima) / 2: cells give 26.25, printed 25.7 (difference -0.55)
  - sgt1932 p.286 (f157) Kairouan: hottest month moyenne vs (maxima + minima) / 2: cells give 27.35, printed 26.8 (difference -0.55)
  - sgt1932 p.286 (f157) Sousse: hottest month moyenne vs (maxima + minima) / 2: cells give 26.6, printed 26.1 (difference -0.5)
  - sgt1932 p.286 (f157) El-Djem: hottest month moyenne vs (maxima + minima) / 2: cells give 27.3, printed 26.6 (difference -0.7)
  - sgt1932 p.286 (f157) El-Djem: coldest month moyenne vs (maxima + minima) / 2: cells give 10.2, printed 10.6 (difference 0.4)
  - sgt1932 p.286 (f157) Gabès: coldest month moyenne vs (maxima + minima) / 2: cells give 10.5, printed 19.5 (difference 9.0)
  - sgt1932 p.286 (f157) Djerba: hottest month moyenne vs (maxima + minima) / 2: cells give 26.85, printed 26.5 (difference -0.35)
  - sgt1932 p.286 (f157) Ben-Gardane: coldest month moyenne vs (maxima + minima) / 2: cells give 8.7, printed 9.1 (difference 0.4)
  - sgt1932 p.286 (f157) Fort Saint: hottest month moyenne vs (maxima + minima) / 2: cells give 33.15, printed 32.6 (difference -0.55)

Both failures re-read on zoomed native-resolution crops; printed values kept. sgt1930 p. 286 Béja, mois le plus froid: maxima 14.6, minima 4.1, moyenne 10.3, every digit clear (the midpoint is 9.35; misprinted cell not identifiable). p. 287 Djerba: wind days N 41, NE 31, E 108, SE 44, S 27, SW 32, W 44, NW 38, calm 0, vent dominant printed W (E has the most days): printed as such. sgt1929 p. 282 (f310), every cell re-read on native-resolution crops, printed values kept: the hottest-month moyenne is printed 0.35-0.7 below the midpoint of maxima and minima at Bizerte (Carouba), Tunis (Manoubia), Grombalia, Medjez-el-Bab, Thala, Kairouan, Sousse, Bou-Thadi, Zarzis and Kébili, and 1.2 below at Souk-el-Arba (40.1 / 19.5 / 28.6, every digit clear); the coldest-month moyenne is 0.35 above the midpoint at Bizerte (Carouba) and Medjez-el-Bab. In sgt1929 the printed moyenne is evidently computed from the daily means, not the midpoint, so these are not misprints. Fort Saint coldest month: maxima 14.2, minima printed "— 1.2" (dash as at Mactar and Thala, typed -1.2), moyenne 7.5: the midpoint is 6.5 (7.7 if the dash were a stray mark); kept as printed. sgt1928: Béja hottest-month moyenne printed 28.5 (maxima 27.2, minima 19.8 give 23.5); moyenne 0.35-0.55 off the midpoint at Nabeul, Thala, Kairouan, Gabès and Zarzis (twice). sgt1927: Tozeur wind days add to 369 (> 365); Médenine hottest-month moyenne 31.6 vs midpoint 32.35. The 31 sgt1927 coldest-month moyennes lie in the binding gutter with only the integer visible and are derived as the midpoint of maxima and minima (`derived_from_totals`); the printed moyenne is not always the exact midpoint (see sgt1928-sgt1929), so these are approximations. sgt1926: moyenne 0.35-0.8 off the midpoint at Tabarca, Aïn-Draham, Béja, Zaghouan (twice), Le Thibar, La Smala des Souassi, La Fauconnerie; Bizerte (Contrôle) wind days add to 388 (> 365).

- Flags: derived_from_totals: 57, illegible: 7, not_applicable: 915, row_realigned: 1.
- Observation signs: no_observation: 411, rain_not_measured: 2, traces: 1.

## Image versus OCR

- Every cell typed from native-resolution crops of the page images; the Gallica OCR was not used.
