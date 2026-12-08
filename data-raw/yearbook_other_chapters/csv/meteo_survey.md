# Meteorology: survey of every edition

Survey of the meteorology pages of the *Statistique générale de la Tunisie*, view by view. Extraction: `extract_meteo.py`. Agricultural years run September-August and are coded by the year they end (1921-1922 = 1922).

| edition | ark | views |
|---|---|---|
| sgt1922 | `bpt6k9105649x` | 255-273 |
| sgt1923 | `bpt6k9105649x` | 745-764 |
| sgt1924 | `bpt6k9105649x` | 1247-1268 |
| sgt1925 | `bpt6k9105650k` | 309-334 |
| sgt1926 | `bpt6k9105650k` | 819-845 |
| sgt1927 | `bpt6k91056510` | 282-307 |
| sgt1928 | `bpt6k91056510` | 806-835 |
| sgt1929 | `bpt6k9105652d` | 284-312 |
| sgt1930 | `bpt6k9105652d` | 818-849 |
| sgt1935 | `bpt6k9105653t` | 166-183 |
| sgt1936 | `bpt6k91056547` | 123-144 |

## Parts per edition (newest first)

- **sgt1939** (`bpt6k9105739w`, 190 views): no meteorology or rainfall page. All 190 views checked on the page images: chapter XI Institutions d'enseignement et de recherches is f115-f121 (f122 blank, f123 chapter XII Commerce), with no relevé pluviométrique after it; the volume ends with chapter XV Travail (f163-f175), the table analytique (f176-f177), the table alphabétique (f178-f187, no entry Météorologie, Pluies or Pluviométrie) and the binding. Nothing to transcribe.
- **sgt1936**: f116-f122 research institutions (extract_research.py). f123-f144 *Relevé pluviométrique - année 1936*, eleven two-page spreads (left page: stations and mm January-September; right page: mm October-December, Année, then nombre de jours January-December, Année), stations grouped by region and contrôle; N.B. signes conventionnels: — pas d'observation, × nombre de jours non observés, O.I. observations incomplètes; "gttes" = gouttes. Only part b) (solar year) is printed. f145 blank.
- **sgt1935**: f165 (p. 145) Laboratoire de chimie (Sfax), analyses 1935 (not meteorology). f166-f183 *b) Relevé pluviométrique de l'année 1935*, nine two-page spreads (left page: stations and mm January-November, December in the binding gutter; right page: Total mm, then nombre de jours January-December, Total), same signes conventionnels as sgt1936; only part b) printed. The binding gutter hides the decimals of the November column on most spreads (cells derived from the annual total, flagged `derived_from_totals`). f184 blank.
- **sgt1930**: Météorologie at the end of chapter XI Agriculture, printed pages 260-291. f818-f825 (p. 260-267) *a) Relevé pluviométrique de l'année agricole (1929-1930)*, one table per page: Automne, Hiver, Printemps, Eté, Année 1929-30, Année 1901-1925 (p. 266 head misprinted "1901-1905"), stations grouped by natural region (Kroumirie ... Extrême Sud), no contrôle headings; transcribed (meteo_rainfall_season). f826-f843 (p. 268-285) *b) Relevé pluviométrique de l'année 1930*, nine two-page spreads (left page: stations and Millimètres de pluie January-November; right page: December and Total, then Nombre de jours January-December and Total), key "Signes conventionnels : — pas d'observation; × le nombre de jours manque; O gouttes; O. I. observations incomplètes" across the top of the spread; transcribed (meteo_rainfall_monthly, meteo_rain_days). f844|f845 (p. 286-287) *c) Données climatologiques essentielles fournies par les principales régions tunisiennes (année 1930)*, one spread: localités grouped by region, Pluies (millimètres, nombre de jours), Température moyenne du mois le plus chaud / le plus froid (moyennes, maxima, minima), Température absolue (maxima, minima, with dates), nombre de jours au cours de l'année pendant lesquels le vent a soufflé de N, NE, E, SE, S, SW, W, NW, calme, vent dominant; footnotes (1)-(5) on missing months; transcribed (meteo_climate, meteo_sgt1930_cd.txt). f846-f849 (p. 288-291) *Pluies moyennes mensuelles, par saison et annuelles pour les périodes : 1926-1930 et 1901-1930*, two lines (1926-1930, 1901-1930) per station (Tabarka ... Tatahouine), columns Septembre-Août, Automne, Hiver, Printemps, Eté, Année, 39 stations; transcribed (means only: meteo_means, meteo_sgt1930_cd.txt).
- **sgt1929**: Météorologie at the end of the Agriculture chapter, printed pages 256-284 (same volume and ark as sgt1930). f284-f290 (p. 256-262) *a) Relevé pluviométrique de l'année agricole (1928-1929)*, one table per page: Automne, Hiver, Printemps, Eté, Année 1928-29, Année 1901-1925; the station groups are separated by blank lines only (no region headings printed: the sgt1930 region names are supplied); transcribed (meteo_rainfall_season). f291 blank. f292-f309 (p. 264-281) *b) Relevé pluviométrique* of 1929, nine two-page spreads (left page: stations and mm January-November, November at the binding gutter; right page: December, Total, Nombre de jours January-December, Total), key "— pas d'observation; × le nombre de jours manque; O gouttes; O. I. observations incomplètes" (a bare "0" in a mm column = gouttes); transcribed (meteo_rainfall_monthly, meteo_rain_days). f310|f311 (p. 282-283) *c) Données climatologiques essentielles fournies par les principales régions tunisiennes (année 1929)*, one spread, same columns as sgt1930, 30 localités, footnotes (1)-(2); transcribed (meteo_climate, meteo_sgt1929_cd.txt). f312 (p. 284) *Station centrale de la Manoubia de Tunis, année 1929*: rainfall (mm) and frequency of rainy winds by wind direction and month, direction of the dominant wind on days without rain, each with an Année line; transcribed (meteo_rain_by_wind, meteo_sgt1929_wind.txt). No part d) (means) is printed.
- **sgt1928**: f806-f835 Météorologie, printed pages 254-283. f806-f812 (p. 254-260) a) relevé pluviométrique de l'année agricole 1927-1928; f813 blank; f814-f829 (p. 262-277) b) année 1928, eight mm | jours spreads; f830|f831 (p. 278-279) c) données climatologiques essentielles 1928; f832-f835 (p. 280-283) *Humidité relative. Moyennes et extrêmes mensuelles et annuelles observées durant la période 1901-1925*, 31 stations under region headings (Kroumirie ... Extrême Sud), three lines each (Moyennes, Minima, Maxima), columns Janvier-Décembre, Année, Hiver, Printemps, Eté, Automne; transcribed (meteo_humidity_means, meteo_sgt1928_hum.txt).
- **sgt1927**: f282-f287 a) relevé pluviométrique de l'année agricole 1926-1927; f288-f303 b) année solaire 1927 (mm | jours spreads); f304|f305 c) données climatologiques essentielles 1927; f306|f307 d) période 1901-1925, pluies moyennes mensuelles, saisonnières et annuelles (année agricole à partir de septembre).
- **sgt1926**: f819-f825 a) année agricole 1925-1926; f826-f839 b) année solaire 1926; f840|f841 c) données climatologiques essentielles 1926; f842-f845 (p. 278-281) d) *Températures moyennes et extrêmes mensuelles, saisonnales et annuelles de la période 1901-1925*, five stations per page, 20 stations, five lines each (Minima, Maxima, Moyennes, Extrêmes Minima, Extrêmes Maxima), columns J-D, Année, Hiver, Print., Eté, Autom.; transcribed (meteo_temperature_means, meteo_sgt1926_d.txt).
- **sgt1925**: f309-f315 a) année agricole 1924-1925; f316-f329 b) année solaire 1925; f330|f331 c) données climatologiques 1925; f332-f334 (p. 308-310) d) *Pluviométrie agricole des années 1900-1901 à 1924-1925*, comparative tables of the seasonal and annual means of the five five-year periods, 27 stations, six lines each (five periods and Moyenne générale), columns A, H, P, E, Année; transcribed (meteo_means, `#d` lines of meteo_sgt1925_cd.txt).
- **sgt1924**: f1247-f1251 a) année agricole 1923-1924; f1252-f1263 b) année solaire 1924; f1264|f1265 c) données climatologiques 1924; f1266-f1268 d) moyennes pluviométriques mensuelles, saisonnières et annuelles de la période décennale 1911-1920.
- **sgt1923**: f745-f749 a) année agricole 1922-1923 (with the 1901-1910 normal); f750-f759 b) année solaire 1923; f760|f761 c) données climatologiques essentielles 1923; f762-f764 d) pluviométrie agricole 1900-1901 à 1919-1920 (five-year means).
- **sgt1922**: f255-f259 a) année agricole 1921-1922; f260-f269 b) année solaire 1922; f270|f271 c) données climatologiques 1922; f272|f273 d) statistique thermométrique 1911-1920 (seasons and year, 20 stations); part d transcribed (meteo_temperature_means, `#t` lines of meteo_sgt1922_cd.txt).

## Table design

- `meteo_rainfall_season`: a) agricultural-year rainfall by season (autumn, winter, spring, summer, year) per station, sgt1922-sgt1930; `year` = the year the agricultural year (September-August) ends, e.g. 1929-1930 coded 1930; the printed normals stored with `period`.
- `meteo_rainfall_monthly`: b) solar-year rainfall in mm per station and month, every edition.
- `meteo_rain_days`: b) solar-year number of rainy days per station and month, every edition.
- `meteo_climate`: c) données climatologiques essentielles (temperatures, pressure, humidity, wind ... by region/station and month, with `measure`/`measure_fr` and `unit`), sgt1922-sgt1930.
- `meteo_means`: d) retrospective tables that exist only as means (five-year means 1900-1920 / 1900-1925, decade means 1911-1920, rainfall means 1901-1925), stored with `period`.
- `meteo_temperature_means`: d) temperature means and extremes 1901-1925 by station, month, season and year (sgt1926) and 1911-1920 by station, season and year (sgt1922), stored with `period` and `level` (means only).
- `meteo_humidity_means`: relative humidity means and extremes 1901-1925 by station, month, season and year (sgt1928), stored with `period` and `level` (means only).
- `meteo_rain_by_wind`: Tunis (Manoubia) 1929: rainfall, rainy-wind frequency and dry-day dominant wind by wind direction and month (sgt1929 p. 284).

Common columns: census, table_id, gallica_ark, source_page, gallica_view, year, region, controle, station (as printed), month/season/period, measure, measure_fr, unit, value, obs, flag.

## Tables built

| CSV | editions | rows | checks | failed |
|---|---|---|---|---|
| `meteo_rainfall_season` | sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930 | 8964 | 1480 | 45 |
| `meteo_rainfall_monthly` | sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1935, sgt1936 | 36060 | 2082 | 89 |
| `meteo_rain_days` | sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1935, sgt1936 | 36060 | 2032 | 79 |
| `meteo_climate` | sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930 | 6187 | 1258 | 50 |
| `meteo_means` | sgt1923, sgt1924, sgt1925, sgt1927, sgt1930 | 4766 | 1526 | 88 |
| `meteo_temperature_means` | sgt1922, sgt1926 | 2200 | 2798 | 27 |
| `meteo_humidity_means` | sgt1928 | 1581 | 1507 | 3 |
| `meteo_rain_by_wind` | sgt1929 | 288 | 24 | 1 |

## Coverage

Transcribed: sgt1936 f123-f144 (complete), sgt1935 f166-f183 (complete), sgt1930 f818-f849 (parts a)-d), complete), sgt1929 f284-f312 (complete), sgt1928 f806-f835 (complete; f832-f835 humidity means in meteo_humidity_means), sgt1927 f282-f307, sgt1926 f819-f845 (f842-f845 temperature means in meteo_temperature_means), sgt1925 f309-f334 (parts a)-d), complete; f332-f334 five-year agricultural means in meteo_means). NOT YET TRANSCRIBED: every Météorologie page of sgt1924 (f1247-f1268), sgt1923 (f745-f764) and sgt1922 f255-f271 (sgt1922 f272|f273, part d temperature means 1911-1920, transcribed in meteo_temperature_means).

