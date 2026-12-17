# État numérique des décès par prison et par maladie

*Deaths of prisoners by prison and by disease.*

Source: *Statistique générale de la Tunisie*, chapter *Établissements pénitentiaires*, editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 67, f67; sgt1914 (`bc6p06z32vj`): p. 70, f73; sgt1915 (`bc6p06xjjwk`): p. 70, f46; sgt1916 (`bc6p06xk9vb`): p. 70, f47; sgt1917 (`bc6p06xm9zn`): p. 74, f48; sgt1918 (`bc6p06xkhhr`): p. 77, f49; sgt1919 (`bc6p06x1hp2`): p. 77, f49; sgt1920 (`bc6p06xn9c2`): p. 77, f50; sgt1921 (`bc6p06x1hnq`): p. 77, f50; sgt1922 (`bpt6k9105649x`): p. 77, f101; sgt1923 (`bpt6k9105649x`): p. 83, f585; sgt1924 (`bpt6k9105649x`): p. 85, f1075; sgt1925 (`bpt6k9105650k`): p. 87, f111; sgt1926 (`bpt6k9105650k`): p. 98, f662; sgt1927 (`bpt6k91056510`): p. 96, f124; sgt1928 (`bpt6k91056510`): p. 96, f648; sgt1929 (`bpt6k9105652d`): p. 98, f126; sgt1930 (`bpt6k9105652d`): p. 102, f660; sgt1931 (`bc6p06z32h3`): p. 108, f110; sgt1932 (`bc6p06xpg03`): p. 108, f67; sgt1933 (`bc6p06xpt1j`): p. 78, f52; sgt1934 (`bc6p06xk6pp`): p. 74, f50; sgt1935 (`bpt6k9105653t`): p. 68, f88.

Transcriptions: `../transcribed/prisons_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_prisons.py build`.

Rows: 5971. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935.

Unit: deaths.

Printed once per edition for the edition year (SPEC_ADDENDUM rule 5): every edition is kept, with `year`; no year is printed by two editions.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section name (`deaths`); printed as table d) (sgt1922-sgt1924) or h) (sgt1925-sgt1935)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures (the edition year: each edition prints the table for its own year)
- `establishment`: line label as printed; the lines braced under Tunis are stored as "Tunis : <line>" (sgt1924-sgt1925 print the brace without the word Tunis)
- `disease`: code of the printed disease column (snake_case of the French heading, one code per disease; spelling variants of the same heading share a code)
- `disease_fr`: printed column heading of this edition (misprints kept, with the reading in brackets)
- `value`: number of deaths
- `flag`: empty, `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable` (SPEC.md)

Printed once per edition, sgt1922-sgt1935 (sgt1936 and sgt1939 print no such table). The disease columns are recast every edition (17 to 29 columns; only those with a death in the year, plus a few with none); a disease not printed in an edition has no rows. Prison lines change too (the Tunis lines: infirmerie pénitentiaire / de la prison / des femmes sgt1922-sgt1925, infirmerie centrale / de la prison / hôpitaux sgt1926-sgt1927, infirmerie centrale / de la prison and a separate Hôpitaux line sgt1928-sgt1930, infirmerie pénitentiaire / détention et hôpitaux sgt1935; Hôpital Sadiki et hôpital civil sgt1922-sgt1925; Chantiers extérieurs sgt1935).

Not stored: the "TOTAUX" column and line (the checks: each line's cells against its total, each column against the Totaux line).

sgt1930 failures, kept as printed (re-read on enlarged crops): Tunis Infirmerie centrale cells sum to 48 for a printed total 47 (its congestion pulmonaire 1 is printed on that line; the column total 2 counts it); Infirmerie de la prison cells sum to 25 for 22, including an "Affectation cardiaque" 4 whose column total is printed » (flagged). The printed line totals sum to the grand total 95, and so do the printed column totals.

Every cell was read on the native-resolution page images (one crop per half of the table).

Cells flagged `total_mismatch` (printed value kept, re-read on a native-resolution crop): sgt1930: Tunis : Infirmerie de la prison / affection_cardiaque (printed 4 under Affectation cardiaque, whose Totaux is printed »; the line's cells sum to 25 for a printed 22).

Comparison (not a check): deaths (Totaux) against the décédés of the mouvement général tables, men + women Totaux (prisons_movement), per edition: sgt1913 74 / 0; sgt1914 85 / 0; sgt1915 150 / 0; sgt1916 103 / 0; sgt1917 134 / 0; sgt1918 208 / 187; sgt1919 147 / 152; sgt1920 166 / 144; sgt1921 169 / 166; sgt1922 203 / 196; sgt1923 138 / 124; sgt1924 112 / 102; sgt1925 114 / 105; sgt1926 74 / 69; sgt1927 134 / 134; sgt1928 136 / 116; sgt1929 115 / 114; sgt1930 95 / 88; sgt1931 82 / 82; sgt1932 33 / 30; sgt1933 45 / 38; sgt1934 58 / 58; sgt1935 61 / 62. Equal in sgt1927; in sgt1922 and sgt1928 the difference is exactly the hospital line of this table (Hôpital Sadiki et hôpital civil 7; Hôpitaux 20); the other editions are not reconciled.

## Validation

- Checks against printed totals and identities: 789; passed: 768; failed: 21.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1915 p.70 (f46) deaths Bizerte: total = tuberculose + enterite + fievre + dysenterie + maladies_veneriennes + cachexie + bronchite + pleuresie + hemoragie_interne + maladie_coeur + peritonite + congestion_pulmonaire + albuminurie + embolie + divers: cells give 16, printed 15 (difference -1)
  - sgt1915 p.70 (f46) deaths TOTAUX: total = tuberculose + enterite + fievre + dysenterie + maladies_veneriennes + cachexie + bronchite + pleuresie + hemoragie_interne + maladie_coeur + peritonite + congestion_pulmonaire + albuminurie + embolie + divers: cells give 151, printed 150 (difference -1)
  - sgt1918 p.77 (f49) deaths Totaux: total = mort_subite + affections_cardiaques + acces_pernicieux + albumine + meningite + bronchite + cachexie + fievre + grippe + hemorrhagie_cerebrale + infection_urinaire + paratochite + tumeur + typhus + tuberculose + enterite: cells give 198, printed 208 (difference 10)
  - sgt1918 p.77 (f49) deaths bronchite: lines vs Totaux: cells give 24, printed 14 (difference -10)
  - sgt1919 p.77 (f49) deaths typhus: lines vs Totaux: cells give 1, printed 2 (difference 1)
  - sgt1919 p.77 (f49) deaths accident_mort_subite: lines vs Totaux: cells give 4, printed 3 (difference -1)
  - sgt1920 p.77 (f50) deaths syphilis: lines vs Totaux: cells give 3, printed 1 (difference -2)
  - sgt1920 p.77 (f50) deaths enterite_dysenterie: lines vs Totaux: cells give 1, printed 3 (difference 2)
  - sgt1921 p.77 (f50) deaths Tunis : Infirmerie de la Prison: total = paludisme + grippe + tuberculose + cachexie + bronchite + syphilis + enterite_dysenterie + uremie + stomatite + phlegmon + typhus + fievre_typhoide + accident_mort_subite + misere_physiologique + pneumonie + rhumatismes_hemiplegie + nephrite_ascite: cells give 36, printed 40 (difference 4)
  - sgt1921 p.77 (f50) deaths tuberculose: lines vs Totaux: cells give 102, printed 98 (difference -4)
  - sgt1921 p.77 (f50) deaths cachexie: lines vs Totaux: cells give 11, printed 15 (difference 4)
  - sgt1921 p.77 (f50) deaths nephrite_ascite: lines vs Totaux: cells give 2, printed 6 (difference 4)
  - sgt1930 p.102 (f660) deaths Tunis : Infirmerie centrale: total = tuberculose + grippe + pneumonie + bronchite + affection_cardiaque + cachexie + syphilis + fievre_typhoide + paludisme + typhus + dysenterie + nephrite + traumatisme_cranien + pachymeningite + chlorose + enterite_tuberculeuse + pleuresie + congestion_pulmonaire: cells give 48, printed 47 (difference -1)
  - sgt1930 p.102 (f660) deaths Tunis : Infirmerie de la prison: total = tuberculose + grippe + pneumonie + bronchite + affection_cardiaque + cachexie + syphilis + fievre_typhoide + paludisme + typhus + dysenterie + nephrite + traumatisme_cranien + pachymeningite + chlorose + enterite_tuberculeuse + pleuresie + congestion_pulmonaire: cells give 25, printed 22 (difference -3)
  - sgt1930 p.102 (f660) deaths affection_cardiaque: lines vs Totaux: cells give 4, printed 0 (difference -4)
  - sgt1931 p.108 (f110) deaths Tunis: total = tuberculose + grippe + pneumonie + bronchite + affection_cardiaque + cachexie + syphilis + fievre_typhoide + paludisme + typhus + dysenterie + fistule + courbature_febrile + pachymeningite + nevralgie + troubles_mentaux + pleuresie + congestion_pulmonaire: cells give 52, printed 51 (difference -1)
  - sgt1931 p.108 (f110) deaths Djebel Djougar: total = tuberculose + grippe + pneumonie + bronchite + affection_cardiaque + cachexie + syphilis + fievre_typhoide + paludisme + typhus + dysenterie + fistule + courbature_febrile + pachymeningite + nevralgie + troubles_mentaux + pleuresie + congestion_pulmonaire: cells give 2, printed 1 (difference -1)
  - sgt1931 p.108 (f110) deaths tuberculose: lines vs Totaux: cells give 49, printed 48 (difference -1)
  - sgt1931 p.108 (f110) deaths grippe: lines vs Totaux: cells give 2, printed 1 (difference -1)
  - sgt1933 p.78 (f52) deaths Tunis Infirmerie pénitentiaire: total = tuberculose + grippe + pneumonie + bronchite + affection_cardiaque + cachexie + syphilis + fievre_typhoide + paludisme + typhus + dysenterie + nephrite + pleuresie + dyspepsie + paraplegie + arthrite + acrisplegie + septicemie + causes_diverses: cells give 20, printed 19 (difference -1)
  - sgt1933 p.78 (f52) deaths Tunis Détention et hôpitaux: total = tuberculose + grippe + pneumonie + bronchite + affection_cardiaque + cachexie + syphilis + fievre_typhoide + paludisme + typhus + dysenterie + nephrite + pleuresie + dyspepsie + paraplegie + arthrite + acrisplegie + septicemie + causes_diverses: cells give 16, printed 17 (difference 1)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: total_mismatch: 1.

  - sgt1930 p.102 1930 Tunis : Infirmerie de la prison / affection_cardiaque = 4 (total_mismatch)

## Image versus OCR

- Read cell by cell on the page images (18 printings): sgt1918 f49, sgt1919 f49, sgt1920 f50, sgt1921 f50, sgt1922 f101, sgt1923 f585, sgt1924 f1075, sgt1925 f111, sgt1926 f662, sgt1927 f124, sgt1928 f648, sgt1929 f126, sgt1930 f660, sgt1931 f110, sgt1932 f67, sgt1933 f52, sgt1934 f50, sgt1935 f88.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (5 printings): sgt1913 f67, sgt1914 f73, sgt1915 f46, sgt1916 f47, sgt1917 f48.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
