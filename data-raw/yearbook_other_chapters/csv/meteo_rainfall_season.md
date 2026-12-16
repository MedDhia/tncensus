# Relevé pluviométrique de l'année agricole : pluies totales par saison et pour l'année

*Rainfall of the agricultural year: total rainfall by season and station.*

Source: *Statistique générale de la Tunisie*, *Météorologie*, editions sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views: sgt1919 p. 205, f113; sgt1919 p. 206, f114; sgt1919 p. 207, f114; sgt1920 p. 211, f117; sgt1920 p. 212, f118; sgt1920 p. 213, f118; sgt1920 p. 214, f119; sgt1920 p. 215, f119; sgt1921 p. 231, f126; sgt1921 p. 232, f127; sgt1921 p. 233, f127; sgt1922 p. 231, f255; sgt1922 p. 232, f256; sgt1922 p. 233, f257; sgt1922 p. 234, f258; sgt1922 p. 235, f259; sgt1923 p. 243, f745; sgt1923 p. 244, f746; sgt1923 p. 245, f747; sgt1923 p. 246, f748; sgt1923 p. 247, f749; sgt1924 p. 257, f1247; sgt1924 p. 258, f1248; sgt1924 p. 259, f1249; sgt1924 p. 260, f1250; sgt1924 p. 261, f1251; sgt1925 p. 285, f309; sgt1925 p. 286, f310; sgt1925 p. 287, f311; sgt1925 p. 288, f312; sgt1925 p. 289, f313; sgt1925 p. 290, f314; sgt1925 p. 291, f315; sgt1926 p. 255, f819; sgt1926 p. 256, f820; sgt1926 p. 257, f821; sgt1926 p. 258, f822; sgt1926 p. 259, f823; sgt1926 p. 260, f824; sgt1926 p. 261, f825; sgt1927 p. 254, f282; sgt1927 p. 255, f283; sgt1927 p. 256, f284; sgt1927 p. 257, f285; sgt1927 p. 258, f286; sgt1927 p. 259, f287; sgt1928 p. 254, f806; sgt1928 p. 255, f807; sgt1928 p. 256, f808; sgt1928 p. 257, f809; sgt1928 p. 258, f810; sgt1928 p. 259, f811; sgt1928 p. 260, f812; sgt1929 p. 256, f284; sgt1929 p. 257, f285; sgt1929 p. 258, f286; sgt1929 p. 259, f287; sgt1929 p. 260, f288; sgt1929 p. 261, f289; sgt1929 p. 262, f290; sgt1930 p. 260, f818; sgt1930 p. 261, f819; sgt1930 p. 262, f820; sgt1930 p. 263, f821; sgt1930 p. 264, f822; sgt1930 p. 265, f823; sgt1930 p. 266, f824; sgt1930 p. 267, f825; sgt1931 p. 266, f231; sgt1931 p. 267, f232; sgt1931 p. 268, f233; sgt1931 p. 269, f234; sgt1931 p. 270, f235; sgt1931 p. 271, f236; sgt1931 p. 272, f237; sgt1931 p. 273, f238; sgt1932 p. 260, f144; sgt1932 p. 261, f144; sgt1932 p. 262, f145; sgt1932 p. 263, f145; sgt1932 p. 264, f146; sgt1932 p. 265, f146; sgt1932 p. 266, f147; sgt1932 p. 267, f147.

Transcriptions: `../transcribed/meteo_<edition>.txt`; rebuild with `python3 -I data-raw/yearbook_other_chapters/extract_meteo.py build`.

Rows: 13076 (one per station and season of the agricultural year, plus one row per printed normal annual rainfall). The agricultural year runs September-August (Automne = September-November, Hiver = December-February, Printemps = March-May, Eté = June-August) and is coded in `year` as the year it ends (1929-1930 = 1930). The printed annual total of the year (*Année 1929-30*) is a check, not a row. The printed normal (*Année 1901-1925*) exists only as a mean: it is stored with `season` = `year`, `measure` = `rainfall_mean`, `period` = `1901-1925` and `year` NA, only where a value is printed.

Partial coverage: Transcribed: sgt1936 f123-f144 (complete), sgt1935 f166-f183 (complete), sgt1930 f818-f849 (parts a)-d), complete), sgt1929 f284-f312 (complete), sgt1928 f806-f835 (complete; f832-f835 humidity means in meteo_humidity_means), sgt1927 f282-f307, sgt1926 f819-f845 (f842-f845 temperature means in meteo_temperature_means), sgt1925 f309-f334 (parts a)-d), complete; f332-f334 five-year agricultural means in meteo_means). NOT YET TRANSCRIBED: every Météorologie page of sgt1924 (f1247-f1268), sgt1923 (f745-f764) and sgt1922 f255-f271 (sgt1922 f272|f273, part d temperature means 1911-1920, transcribed in meteo_temperature_means).

## Columns

- `census`: Source edition (`sgt1936` = *Statistique générale de la Tunisie*, 1936 edition).
- `table_id`: `rainfall_agricultural_year` = *a) Relevé pluviométrique de l'année agricole*.
- `gallica_ark`: Gallica ark of the volume (views are only unique within a volume).
- `source_page`: Printed page number (one page per table).
- `gallica_view`: Gallica view of `source_page`.
- `year`: Year in which the agricultural year (September-August) ends (1928-1929 = 1929, 1929-1930 = 1930); NA for the normals.
- `region`: Natural-region heading as printed in sgt1930 part a) (sgt1929 prints no headings in part a): the sgt1930 names are supplied for the same groups) (e.g. `Kroumirie`, `Mogods`, `Golfe de Tunis`, `Région de Dakla`), without roman numerals, in title case with accents restored as in the solar-year tables. The part a) regions differ from the part b) regions.
- `controle`: Empty (part a) has no contrôle headings).
- `station`: Rain-gauge station exactly as printed.
- `period`: `1928-1929` / `1929-1930` for the observations of the agricultural year; `1901-1925` for the printed normal annual rainfall.
- `season`: `autumn`, `winter`, `spring`, `summer`, or `year` (normal annual rainfall).
- `season_fr`: Column heading as printed.
- `measure`: `rainfall` (total rainfall of the season) or `rainfall_mean` (normal annual rainfall, mean of the period).
- `measure_fr`: Table heading as printed.
- `unit`: `mm` (millimètres, one decimal).
- `value`: Value as printed; NA when nothing was printed (`—`).
- `obs`: `traces` ("gouttes": value 0); `no_observation` ("—", value NA). Empty otherwise.
- `flag`: Empty, `not_applicable` (dash printed: see `obs`), `illegible`, `derived_from_totals` (sgt1929: damaged digit typed as the printed Année minus the other seasons), `total_mismatch` (sgt1930 Menzel-Temime Printemps).

## Validation

- Année of the agricultural year = sum of the four seasons, for every line whose four seasons are printed and whose Année is printed: 2281 checks; passed 2167; failed 114.

Failed checks (printed values kept; each re-read on a native-resolution crop):

  - sgt1919 p.205 (f113) Le Munchar: seasons vs Année 1918-1919: cells give 632.8, printed 622.8 (difference -10.0)
  - sgt1919 p.205 (f113) Bizerte (La Pêcherie): seasons vs Année 1918-1919: cells give 454.0, printed 555.8 (difference 101.8)
  - sgt1919 p.205 (f113) Mabtouha: seasons vs Année 1918-1919: cells give 450.5, printed 451.5 (difference 1.0)
  - sgt1919 p.205 (f113) Zaouem: seasons vs Année 1918-1919: cells give 419.6, printed 519.6 (difference 100.0)
  - sgt1919 p.205 (f113) Sidi-Abdallah (Ksar): seasons vs Année 1918-1919: cells give 354.3, printed 454.3 (difference 100.0)
  - sgt1919 p.205 (f113) La Marsa (Inst. Perret): seasons vs Année 1918-1919: cells give 220.2, printed 223.2 (difference 3.0)
  - sgt1919 p.205 (f113) Salambô: seasons vs Année 1918-1919: cells give 352.8, printed 351.9 (difference -0.9)
  - sgt1919 p.205 (f113) Radès: seasons vs Année 1918-1919: cells give 420.8, printed 330.3 (difference -90.5)
  - sgt1919 p.205 (f113) Saint-Cyprien: seasons vs Année 1918-1919: cells give 291.9, printed 332.4 (difference 40.5)
  - sgt1919 p.205 (f113) Fedja-Khemakem: seasons vs Année 1918-1919: cells give 432.9, printed 407.3 (difference -25.6)
  - sgt1919 p.206 (f114) Grombalia: seasons vs Année 1918-1919: cells give 436.8, printed 435.8 (difference -1.0)
  - sgt1919 p.206 (f114) Nabeul: seasons vs Année 1918-1919: cells give 371.3, printed 373.3 (difference 2.0)
  - sgt1919 p.206 (f114) Hammamet: seasons vs Année 1918-1919: cells give 318.3, printed 316.3 (difference -2.0)
  - sgt1919 p.206 (f114) Sanièt-el-Bourrah: seasons vs Année 1918-1919: cells give 321.3, printed 322.3 (difference 1.0)
  - sgt1919 p.206 (f114) Moghrane: seasons vs Année 1918-1919: cells give 482.1, printed 481.8 (difference -0.3)
  - sgt1919 p.206 (f114) Zaghouan (contrôle): seasons vs Année 1918-1919: cells give 473.1, printed 473.3 (difference 0.2)
  - sgt1919 p.206 (f114) Aïn-Battaria: seasons vs Année 1918-1919: cells give 394.9, printed 395.1 (difference 0.2)
  - sgt1919 p.206 (f114) Segermès: seasons vs Année 1918-1919: cells give 304.6, printed 301.2 (difference -3.4)
  - sgt1919 p.206 (f114) Bou-Ficha: seasons vs Année 1918-1919: cells give 266.4, printed 267.4 (difference 1.0)
  - sgt1919 p.206 (f114) Enfidaville: seasons vs Année 1918-1919: cells give 249.3, printed 249.0 (difference -0.3)
  - sgt1919 p.206 (f114) Djebibina: seasons vs Année 1918-1919: cells give 271.7, printed 371.7 (difference 100.0)
  - sgt1919 p.206 (f114) Henchir-Kasbat: seasons vs Année 1918-1919: cells give 418.9, printed 419.3 (difference 0.4)
  - sgt1919 p.206 (f114) Loukanda: seasons vs Année 1918-1919: cells give 616.9, printed 617.0 (difference 0.1)
  - sgt1919 p.206 (f114) Djebel-Mansour: seasons vs Année 1918-1919: cells give 528.0, printed 654.0 (difference 126.0)
  - sgt1919 p.206 (f114) Saadia-du-Bargou: seasons vs Année 1918-1919: cells give 654.7, printed 654.2 (difference -0.5)
  - sgt1919 p.206 (f114) Mactar: seasons vs Année 1918-1919: cells give 513.3, printed 513.5 (difference 0.2)
  - sgt1919 p.206 (f114) Rohia: seasons vs Année 1918-1919: cells give 323.9, printed 324.1 (difference 0.2)
  - sgt1919 p.206 (f114) Sakiet-Mine: seasons vs Année 1918-1919: cells give 500.2, printed 700.2 (difference 200.0)
  - sgt1919 p.206 (f114) Kalaa-Djerda: seasons vs Année 1918-1919: cells give 425.8, printed 426.8 (difference 1.0)
  - sgt1919 p.207 (f114) Kairouan: seasons vs Année 1918-1919: cells give 270.8, printed 241.5 (difference -29.3)
  - sgt1919 p.207 (f114) Akouda: seasons vs Année 1918-1919: cells give 356.1, printed 346.5 (difference -9.6)
  - sgt1919 p.207 (f114) Sousse: seasons vs Année 1918-1919: cells give 271.5, printed 320.8 (difference 49.3)
  - sgt1919 p.207 (f114) Mahdia: seasons vs Année 1918-1919: cells give 357.1, printed 257.1 (difference -100.0)
  - sgt1919 p.207 (f114) La Chebba: seasons vs Année 1918-1919: cells give 341.5, printed 311.5 (difference -30.0)
  - sgt1919 p.207 (f114) Triaga: seasons vs Année 1918-1919: cells give 223.5, printed 233.5 (difference 10.0)
  - sgt1919 p.207 (f114) Sfax: seasons vs Année 1918-1919: cells give 262.5, printed 260.5 (difference -2.0)
  - sgt1919 p.207 (f114) Gabès: seasons vs Année 1918-1919: cells give 210.4, printed 210.0 (difference -0.4)
  - sgt1919 p.207 (f114) Zarzis: seasons vs Année 1918-1919: cells give 214.1, printed 234.1 (difference 20.0)
  - sgt1919 p.207 (f114) Dolfus: seasons vs Année 1918-1919: cells give 207.0, printed 200.0 (difference -7.0)
  - sgt1919 p.207 (f114) de Nervo: seasons vs Année 1918-1919: cells give 248.7, printed 240.7 (difference -8.0)
  - sgt1919 p.207 (f114) Mirabeau: seasons vs Année 1918-1919: cells give 146.0, printed 142.6 (difference -3.4)
  - sgt1919 p.207 (f114) Metlaoui: seasons vs Année 1918-1919: cells give 230.0, printed 230.6 (difference 0.6)
  - sgt1919 p.207 (f114) Matmata: seasons vs Année 1918-1919: cells give 417.0, printed 412.0 (difference -5.0)
  - sgt1919 p.207 (f114) Médenine: seasons vs Année 1918-1919: cells give 179.2, printed 178.2 (difference -1.0)
  - sgt1919 p.207 (f114) Déhibat: seasons vs Année 1918-1919: cells give 84.1, printed 85.1 (difference 1.0)
  - sgt1920 p.211 (f117) Beauce Tunisienne: seasons vs Année 1919-1920: cells give 463.1, printed 363.1 (difference -100.0)
  - sgt1920 p.213 (f118) Djebel-Mansour: seasons vs Année 1919-1920: cells give 482.0, printed 481.0 (difference -1.0)
  - sgt1920 p.213 (f118) Mactar: seasons vs Année 1919-1920: cells give 352.3, printed 317.3 (difference -35.0)
  - sgt1920 p.214 (f119) Mahédia: seasons vs Année 1919-1920: cells give 489.0, printed 479.0 (difference -10.0)
  - sgt1920 p.215 (f119) Chaffar: seasons vs Année 1919-1920: cells give 143.0, printed 144.0 (difference 1.0)
  - sgt1921 p.231 (f126) Sedjenane (gare): seasons vs Année 1920-1921: cells give 1093.5, printed 1094.0 (difference 0.5)
  - sgt1921 p.231 (f126) Bizerte (La Pêcherie): seasons vs Année 1920-1921: cells give 595.5, printed 595.0 (difference -0.5)
  - sgt1921 p.231 (f126) Porto-Farina: seasons vs Année 1920-1921: cells give 594.6, printed 594.5 (difference -0.1)
  - sgt1921 p.231 (f126) Téboursouk: seasons vs Année 1920-1921: cells give 674.1, printed 673.8 (difference -0.3)
  - sgt1921 p.232 (f127) Henchir-Kasbat: seasons vs Année 1920-1921: cells give 512.0, printed 250.4 (difference -261.6)
  - sgt1921 p.233 (f127) Djerba: seasons vs Année 1920-1921: cells give 461.4, printed 416.4 (difference -45.0)
  - sgt1922 p.231 (f255) Sauvage: seasons vs Année 1921-1922: cells give 1044.5, printed 1048.0 (difference 3.5)
  - sgt1922 p.231 (f255) Québar-Labiod: seasons vs Année 1921-1922: cells give 385.8, printed 384.8 (difference -1.0)
  - sgt1922 p.232 (f256) Henchir-Frendj: seasons vs Année 1921-1922: cells give 346.4, printed 364.4 (difference 18.0)
  - sgt1922 p.234 (f258) Rohia: seasons vs Année 1921-1922: cells give 263.1, printed 263.0 (difference -0.1)
  - sgt1922 p.234 (f258) Kalaa-Djerda: seasons vs Année 1921-1922: cells give 294.1, printed 294.0 (difference -0.1)
  - sgt1922 p.234 (f258) Kasserine: seasons vs Année 1921-1922: cells give 273.1, printed 251.1 (difference -22.0)
  - sgt1922 p.235 (f259) Saint-Michel: seasons vs Année 1921-1922: cells give 118.4, printed 108.4 (difference -10.0)
  - sgt1923 p.243 (f745) Bordj-Hadida: seasons vs Année 1922-1923: cells give 427.1, printed 437.1 (difference 10.0)
  - sgt1923 p.243 (f745) Québar-Labiod: seasons vs Année 1922-1923: cells give 407.0, printed 406.0 (difference -1.0)
  - sgt1923 p.243 (f745) Mabtouha (Saint-Victor): seasons vs Année 1922-1923: cells give 467.8, printed 477.8 (difference 10.0)
  - sgt1923 p.244 (f746) Souk-el-Arba: seasons vs Année 1922-1923: cells give 484.5, printed 483.5 (difference -1.0)
  - sgt1923 p.244 (f746) Le Thibar: seasons vs Année 1922-1923: cells give 819.0, printed 818.1 (difference -0.9)
  - sgt1923 p.245 (f747) Moghrane: seasons vs Année 1922-1923: cells give 364.8, printed 264.8 (difference -100.0)
  - sgt1923 p.245 (f747) Henchir-Kasbate: seasons vs Année 1922-1923: cells give 343.7, printed 143.6 (difference -200.1)
  - sgt1923 p.246 (f748) La Kessera: seasons vs Année 1922-1923: cells give 630.2, printed 635.2 (difference 5.0)
  - sgt1923 p.247 (f749) Salakta: seasons vs Année 1922-1923: cells give 525.0, printed 425.0 (difference -100.0)
  - sgt1925 p.285 (f309) Bordj-Hadida: seasons vs Année 1924-1925: cells give 333.7, printed 333.1 (difference -0.6)
  - sgt1925 p.287 (f311) Grombalia: seasons vs Année 1924-1925: cells give 428.6, printed 422.6 (difference -6.0)
  - sgt1925 p.287 (f311) Soliman: seasons vs Année 1924-1925: cells give 350.5, printed 350.4 (difference -0.1)
  - sgt1925 p.287 (f311) Beni Deraj: seasons vs Année 1924-1925: cells give 384.5, printed 384.3 (difference -0.2)
  - sgt1925 p.287 (f311) Bou-Ficha: seasons vs Année 1924-1925: cells give 283.7, printed 383.7 (difference 100.0)
  - sgt1925 p.289 (f313) Kalaa-Djerda: seasons vs Année 1924-1925: cells give 273.5, printed 370.6 (difference 97.1)
  - sgt1926 p.257 (f821) Aïn-Kettan: seasons vs Année 1925-1926: cells give 674.3, printed 674.4 (difference 0.1)
  - sgt1926 p.258 (f822) Sainte-Marie-du-Zit: seasons vs Année 1925-1926: cells give 485.3, printed 545.3 (difference 60.0)
  - sgt1926 p.259 (f823) Coucha: seasons vs Année 1925-1926: cells give 515.1, printed 509.1 (difference -6.0)
  - sgt1926 p.259 (f823) Sbeïtla: seasons vs Année 1925-1926: cells give 251.1, printed 251.3 (difference 0.2)
  - sgt1926 p.259 (f823) La Fauconnerie: seasons vs Année 1925-1926: cells give 211.2, printed 211.3 (difference 0.1)
  - sgt1927 p.255 (f283) Tunis (Manoubia): seasons vs Année 1926-1927: cells give 233.4, printed 233.3 (difference -0.1)
  - sgt1927 p.256 (f284) Aïn-Tebornok: seasons vs Année 1926-1927: cells give 305.8, printed 305.0 (difference -0.8)
  - sgt1927 p.257 (f285) Dhomda: seasons vs Année 1926-1927: cells give 291.4, printed 391.4 (difference 100.0)
  - sgt1928 p.254 (f806) La Forestière: seasons vs Année 1927-1928: cells give 825.5, printed 825.0 (difference -0.5)
  - sgt1928 p.255 (f807) Mengoub: seasons vs Année 1927-1928: cells give 542.7, printed 537.7 (difference -5.0)
  - sgt1928 p.256 (f808) Bahara (Henchir-el-Meya): seasons vs Année 1927-1928: cells give 584.7, printed 581.1 (difference -3.6)
  - sgt1928 p.260 (f812) Métlaoui: seasons vs Année 1927-1928: cells give 128.1, printed 128.0 (difference -0.1)
  - sgt1929 p.261 (f289) El-Alem (Henriville): seasons vs Année 1928-1929: cells give 508.0, printed 507.5 (difference -0.5)
  - sgt1929 p.261 (f289) Mahédia: seasons vs Année 1928-1929: cells give 447.5, printed 447.3 (difference -0.2)
  - sgt1929 p.262 (f290) Bordj-Lacroix: seasons vs Année 1928-1929: cells give 233.4, printed 233.7 (difference 0.3)
  - sgt1929 p.262 (f290) Maknassy (Saint-Félix): seasons vs Année 1928-1929: cells give 301.7, printed 305.7 (difference 4.0)
  - sgt1929 p.262 (f290) Gabès: seasons vs Année 1928-1929: cells give 118.9, printed 119.5 (difference 0.6)
  - sgt1930 p.260 (f818) Aïn-Sebaâ: seasons vs Année 1929-1930: cells give 1152.6, printed 1152.0 (difference -0.6)
  - sgt1930 p.262 (f820) Menzel-Temime: seasons vs Année 1929-1930: cells give 516.0, printed 410.3 (difference -105.7)
  - sgt1930 p.263 (f821) Le Kef I: seasons vs Année 1929-1930: cells give 510.9, printed 511.1 (difference 0.2)
  - sgt1930 p.265 (f823) Djebel-Mansour (Sainte-Gilberte): seasons vs Année 1929-1930: cells give 540.8, printed 510.8 (difference -30.0)
  - sgt1930 p.265 (f823) Sainte Maurice de Djebibina: seasons vs Année 1929-1930: cells give 475.0, printed 475.1 (difference 0.1)
  - sgt1930 p.265 (f823) Kundar: seasons vs Année 1929-1930: cells give 311.0, printed 311.9 (difference 0.9)
  - sgt1931 p.267 (f232) Oudna (gare): seasons vs Année 1930-1931: cells give 384.0, printed 384.7 (difference 0.7)
  - sgt1931 p.268 (f233) Aïn-Garsa: seasons vs Année 1930-1931: cells give 629.2, printed 630.0 (difference 0.8)
  - sgt1931 p.269 (f234) Les Salines (gare): seasons vs Année 1930-1931: cells give 374.2, printed 374.0 (difference -0.2)
  - sgt1931 p.269 (f234) Le Kef (Ste-Marie): seasons vs Année 1930-1931: cells give 494.3, printed 494.2 (difference -0.1)
  - sgt1932 p.262 (f145) Téboursouk: seasons vs Année 1931-1932: cells give 367.4, printed 567.4 (difference 200.0)
  - sgt1932 p.263 (f145) Sakiet Mine: seasons vs Année 1931-1932: cells give 518.0, printed 460.0 (difference -58.0)
  - sgt1932 p.263 (f145) Le Ksour: seasons vs Année 1931-1932: cells give 546.5, printed 489.3 (difference -57.2)
  - sgt1932 p.263 (f145) Aïn-Mesria (gare): seasons vs Année 1931-1932: cells give 430.2, printed 426.0 (difference -4.2)
  - sgt1932 p.263 (f145) Ben Arar: seasons vs Année 1931-1932: cells give 539.2, printed 416.3 (difference -122.9)
  - sgt1932 p.266 (f147) Oued-Laya: seasons vs Année 1931-1932: cells give 847.5, printed 847.4 (difference -0.1)
  - sgt1932 p.266 (f147) La Forestière de Sfax: seasons vs Année 1931-1932: cells give 587.5, printed 587.0 (difference -0.5)
  - sgt1932 p.267 (f147) Maknassy (Gare): seasons vs Année 1931-1932: cells give 546.5, printed 546.2 (difference -0.3)
  - sgt1932 p.267 (f147) Gafsa II (Dne de Bonne Entente): seasons vs Année 1931-1932: cells give 230.4, printed 530.4 (difference 300.0)

Every failure was re-read on a zoomed native-resolution crop of the line; printed values kept. sgt1930 p. 262 Menzel-Temime: Printemps (172.6) is printed identical to Hiver, the Année implies 66.9, so the Printemps cell is flagged `total_mismatch`. p. 265 Djebel-Mansour (Sainte-Gilberte) (540.8 vs 510.8, a difference of exactly 30: one digit misprinted, cell not identifiable). Small differences (p. 260 Aïn-Sebaâ -0.6, p. 263 Le Kef I +0.2, p. 265 Sainte Maurice de Djebibina +0.1, Kundar +0.9): printed inconsistencies, every digit clear. sgt1929 (every digit clear on a zoomed crop, printed inconsistencies): p. 261 El-Alem (Henriville) (seasons 508.0, Année 507.5), Mahédia (447.5 vs 447.3); p. 262 Bordj-Lacroix (233.4 vs 233.7), Maknassy (Saint-Félix) (301.7 vs 305.7), Gabès (118.9 vs 119.5). sgt1928 (1927-28): La Forestière 825.5 vs 825.0, Mengoub 542.7 vs 537.7, Bahara 584.7 vs 581.1, Métlaoui 128.1 vs 128.0 (seasons vs printed Année). sgt1927 (1926-27): Tunis (Manoubia) 233.4 vs 233.3, Aïn-Tebornok 305.8 vs 305.0, Dhomda 291.4 vs 391.4 (the 3 is clear: misprint). sgt1926 (1925-26): Aïn-Kettan (0.1), Sainte-Marie-du-Zit (60.0; Printemps 27.0 probably meant 87.0), Coucha (6.0), Sbeïtla (0.2), La Fauconnerie (0.1).

- Flags: derived_from_totals: 4, illegible: 1, not_applicable: 1528, total_mismatch: 1.
- Observation signs: incomplete: 1, no_observation: 1527, rain_not_measured: 1, traces: 175.

## Image versus OCR

- Every cell typed from native-resolution crops of the page images; the Gallica OCR was not used.
