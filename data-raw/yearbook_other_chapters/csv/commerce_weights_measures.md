# Poids et mesures

*Weights and measures: first and periodic verification of instruments.*

Source: *Statistique générale de la Tunisie*, chapter *Commerce et navigation*, editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1914 (`bc6p06z32vj`): p. 236, f191, p. 237, f192; sgt1915 (`bc6p06xjjwk`): p. 314, f168; sgt1916 (`bc6p06xk9vb`): p. 321, f172, p. 322, f173; sgt1917 (`bc6p06xm9zn`): p. 333, f177, p. 334, f178; sgt1918 (`bc6p06xkhhr`): p. 317, f169, p. 318, f170; sgt1919 (`bc6p06x1hp2`): p. 359, f190, p. 360, f191; sgt1920 (`bc6p06xn9c2`): p. 387, f205, p. 388, f206; sgt1921 (`bc6p06x1hnq`): p. 401, f211, p. 402, f212; sgt1922 (`bpt6k9105649x`): p. 401, f425, p. 402, f426; sgt1923 (`bpt6k9105649x`): p. 413, f915, p. 414, f916; sgt1924 (`bpt6k9105649x`): p. 429, f1419, p. 430, f1420; sgt1925 (`bpt6k9105650k`): p. 463, f487, p. 464, f488; sgt1926 (`bpt6k9105650k`): p. 433, f997, p. 434, f998; sgt1927 (`bpt6k91056510`): p. 431, f459, p. 432, f460; sgt1928 (`bpt6k91056510`): p. 435, f987, p. 436, f988; sgt1929 (`bpt6k9105652d`): p. 437, f465, p. 438, f466; sgt1930 (`bpt6k9105652d`): p. 443, f1001, p. 444, f1002; sgt1931 (`bc6p06z32h3`): p. 449, f353, p. 450, f354; sgt1932 (`bc6p06xpg03`): p. 439, f233, p. 440, f234; sgt1933 (`bc6p06xpt1j`): p. 266, f146, p. 267, f146; sgt1934 (`bc6p06xk6pp`): p. 262, f144; sgt1935 (`bpt6k9105653t`): p. 262, f282, p. 263, f283; sgt1936 (`bpt6k91056547`): p. 151, f162; sgt1937 (`bc6p06xjj40`): p. 134, f70, p. 135, f70; sgt1938 (`bc6p06xkf8q`): p. 136, f71, p. 137, f71; sgt1939 (`bpt6k9105739w`): p. 134, f140, p. 135, f141.

Transcriptions: `../transcribed/commerce_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_commerce.py build`.

Rows: 2513. Years: 1905, 1906, 1907, 1908, 1909, 1910, 1911, 1912, 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939.

Units: counts as printed (see `unit`); fees and stamp duty in francs with centimes; never converted. value_type: mixed.

Selection: a) and b) print the edition's reference year only (all stored). c) prints the last ten years (SPEC_ADDENDUM rule 4): each year stored once, from the latest edition printing it; every other printing compared cell by cell.

## Columns

- `census`: edition the value is taken from (a), b): the edition's reference year; c): rule 4)
- `table_id`: `weights_a` (a) Vérification première des instruments), `weights_b` (b) Vérification périodique), `weights_c` (c) Résultats généraux, ten years)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the verification
- `circonscription`: verification district code; `all` for the c) country totals
- `circonscription_fr`: as printed (Tunis 1re/2e, and 3e from 1924, bracketed in a))
- `measure`: column code (see measure_fr)
- `measure_fr`: column heading as printed
- `unit`: `makers`, `instruments`, `persons` (assujettis), `establishments`, `reports` (procès-verbaux) or `francs`
- `value`: as printed (» stored as 0; francs with centimes)
- `flag`: empty or `total_mismatch` (misprinted cell, see notes)

Three tables per edition: a) Vérification première des instruments (makers who deposited their mark and who practised in the year, instruments presented: made in Tunisia, renovated, imported; instruments admitted and refused) and b) Vérification périodique (persons subject to verification, amount of fees and stamp duty in francs, public establishments verified free of charge, defective instruments adjusted or taken out of service, reports drawn up), both by circonscription for the edition's reference year; c) Résultats généraux, the country totals of both for the last ten years. In a) the Tunis circonscriptions are bracketed into one line (1re and 2e; 1re, 2e and 3e in sgt1924, which adds a 3e Tunis to b)). The a) heading reads 'exercé leur profession en 1921' in sgt1922 (1923 and 1924 in the next two editions; sgt1925 and sgt1926 still print 1924), stored as printed. Footnote (1) to Importés: weights and measures that passed the first verification in France are exempt in Tunisia. The TOTAUX lines are checks only; c) for the reference year repeats the a) and b) TOTAUX (compared, stored once in each table as printed).

Checks: column totals (TOTAUX) of a) and b); in a) on every line made + renovated + imported = admitted + refused; c) reference year = TOTAUX of a) (instruments presented) and b). Explanation of the failed checks (re-read on native-resolution crops; printed values kept and flagged `total_mismatch`): sgt1922 a) 1re-2e Tunis admitted printed 13.073 (column admitted sums to 20.918 against TOTAUX 21.021, and the line is short by the same 103); sgt1923 a) 1re-2e Tunis renovated printed 1.423 (column sums to 8.667 against TOTAUX 9.667, the line short by the same 1.000). The TOTAUX and c) agree with the corrected values. sgt1924 b) Rajustés: the seven lines sum to 22.005, TOTAUX (and c) 1924) 22.004; every cell re-read on a zoomed crop, the misprint cannot be located, nothing flagged. sgt1925 b) taxes: the lines sum to 263.613,75 against TOTAUX 263.615,75 (2,00 short; every cell clear on the crop of f487, Sousse printed 52.457 »); sgt1926 b) taxes: 0,11 short of TOTAUX 279.624,30 (Sousse printed 57.847,44 on a zoomed crop of f997). Neither is located, nothing flagged; c) of each edition repeats the printed TOTAUX. sgt1927 and the c) series of sgt1925-1927 (compared with every earlier printing, no difference) pass every check.

Survey of the whole chapter: `commerce_survey.md`.

## Validation

- Checks against printed totals and identities: 820; passed: 791; failed: 29.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1916 p.321 (f172) weights_b stamp: lines vs Totaux: cells give 1056.35, printed 1056.15 (difference -0.20)
  - sgt1916 p.322 (f173) weights_c 1916 civil: c) = TOTAUX of a)/b) (sgt1916): cells give 623, printed 622 (difference -1)
  - sgt1921 p.401 (f211) weights_a sousse: admitted = made_tunisia + renovated + imported + -refused: cells give 3444, printed 3438 (difference -6)
  - sgt1921 p.401 (f211) weights_a Totaux: admitted = made_tunisia + renovated + imported + -refused: cells give 20922, printed 20916 (difference -6)
  - sgt1921 p.402 (f212) weights_c 1921 made_tunisia: c) = TOTAUX of a)/b) (sgt1921): cells give 9846, printed 9840 (difference -6)
  - sgt1922 p.401 (f425) weights_a admitted: lines vs Totaux: cells give 20918, printed 21021 (difference 103)
  - sgt1922 p.401 (f425) weights_a tunis_1_2: admitted = made_tunisia + renovated + imported + -refused: cells give 13176, printed 13073 (difference -103)
  - sgt1923 p.413 (f915) weights_a renovated: lines vs Totaux: cells give 8667, printed 9667 (difference 1000)
  - sgt1923 p.413 (f915) weights_a tunis_1_2: admitted = made_tunisia + renovated + imported + -refused: cells give 15001, printed 16001 (difference 1000)
  - sgt1924 p.429 (f1419) weights_b adjusted: lines vs Totaux: cells give 22005, printed 22004 (difference -1)
  - sgt1925 p.463 (f487) weights_b taxes: lines vs Totaux: cells give 263613.75, printed 263615.75 (difference 2.00)
  - sgt1926 p.433 (f997) weights_b taxes: lines vs Totaux: cells give 279624.19, printed 279624.30 (difference 0.11)
  - sgt1929 p.437 (f465) weights_b taxes: lines vs Totaux: cells give 325314.31, printed 325314.30 (difference -0.01)
  - sgt1930 p.443 (f1001) weights_a renovated: lines vs Totaux: cells give 13622, printed 12713 (difference -909)
  - sgt1930 p.443 (f1001) weights_a sfax: admitted = made_tunisia + renovated + imported + -refused: cells give 3704, printed 2795 (difference -909)
  - sgt1932 p.439 (f233) weights_a makers_active: lines vs Totaux: cells give 20, printed 19 (difference -1)
  - sgt1932 p.440 (f234) weights_c 1932 taxes: c) = TOTAUX of a)/b) (sgt1932): cells give 364876.60, printed 364976.60 (difference 100.00)
  - sgt1933 p.266 (f146) weights_b adjusted: lines vs Totaux: cells give 37378, printed 36378 (difference -1000)
  - sgt1934 p.262 (f144) weights_b decime: lines vs Totaux: cells give 36630.13, printed 37797.02 (difference 1166.89)
  - sgt1935 p.262 (f282) weights_a admitted: lines vs Totaux: cells give 28868, printed 28913 (difference 45)
  - sgt1935 p.262 (f282) weights_a sousse: admitted = made_tunisia + renovated + imported + -refused: cells give 9494, printed 9449 (difference -45)
  - sgt1935 p.262 (f282) weights_b taxes: lines vs Totaux: cells give 373871.20, printed 373871.45 (difference 0.25)
  - sgt1935 p.262 (f282) weights_b adjusted: lines vs Totaux: cells give 32976, printed 33976 (difference 1000)
  - sgt1935 p.262 (f282) weights_b withdrawn: lines vs Totaux: cells give 7817, printed 7187 (difference -630)
  - sgt1935 p.262 (f282) weights_b reports: lines vs Totaux: cells give 502, printed 503 (difference 1)
  - sgt1936 p.151 (f162) weights_b subjects: lines vs Totaux: cells give 57852, printed 67852 (difference 10000)
  - sgt1936 p.151 (f162) weights_b taxes: lines vs Totaux: cells give 377020.20, printed 377022.20 (difference 2.00)
  - sgt1936 p.151 (f162) weights_b withdrawn: lines vs Totaux: cells give 7883, printed 7892 (difference 9)
  - sgt1936 p.152 (f163) weights_c 1936 subjects: c) = TOTAUX of a)/b) (sgt1936): cells give 67852, printed 57852 (difference -10000)

- Overlapping printings: 1986 cell comparisons with other editions printing the same cell; 7 differences.

| cell | edition | printed | stored from | printed |
|---|---|---|---|---|
| weights_c / 1907 / all / civil | sgt1914 | 434 | sgt1916 | 431 |
| weights_c / 1908 / all / subjects | sgt1914 | 31116 | sgt1917 | 31416 |
| weights_c / 1908 / all / subjects | sgt1915 | 31116 | sgt1917 | 31416 |
| weights_c / 1908 / all / subjects | sgt1916 | 31116 | sgt1917 | 31416 |
| weights_c / 1912 / all / renovated | sgt1918 | 4492 | sgt1921 | 4192 |
| weights_c / 1921 / all / imported | sgt1921 | 189 | sgt1930 | 176 |
| weights_c / 1921 / all / stamp | sgt1921 | 2344.85 | sgt1930 | 3344.85 |

- Flagged cells: not_applicable: 9, total_mismatch: 3.

  - sgt1922 p.401 1922 tunis_1_2 / admitted / instruments = 13073 (total_mismatch)
  - sgt1923 p.413 1923 tunis_1_2 / renovated / instruments = 1423 (total_mismatch)
  - sgt1935 p.262 1935 sousse / admitted / instruments = 9449 (total_mismatch)
  - sgt1932 p.440 1923 all / decime / francs = NA (not_applicable)
  - sgt1932 p.440 1924 all / decime / francs = NA (not_applicable)
  - sgt1932 p.440 1925 all / decime / francs = NA (not_applicable)
  - sgt1932 p.440 1926 all / decime / francs = NA (not_applicable)
  - sgt1932 p.440 1927 all / decime / francs = NA (not_applicable)
  - sgt1932 p.440 1928 all / decime / francs = NA (not_applicable)
  - sgt1932 p.440 1929 all / decime / francs = NA (not_applicable)
  - sgt1932 p.440 1930 all / decime / francs = NA (not_applicable)
  - sgt1933 p.267 1931 all / decime / francs = NA (not_applicable)

## Image versus OCR

- Read cell by cell on the page images (78 printings): sgt1914 f191, sgt1914 f191, sgt1914 f192, sgt1915 f168, sgt1915 f168, sgt1915 f168, sgt1916 f172, sgt1916 f172, sgt1916 f173, sgt1917 f177, sgt1917 f177, sgt1917 f178, sgt1918 f169, sgt1918 f169, sgt1918 f170, sgt1919 f190, sgt1919 f190, sgt1919 f191, sgt1920 f205, sgt1920 f205, sgt1920 f206, sgt1921 f211, sgt1921 f211, sgt1921 f212, sgt1922 f425, sgt1922 f425, sgt1922 f426, sgt1923 f915, sgt1923 f915, sgt1923 f916, sgt1924 f1419, sgt1924 f1419, sgt1924 f1420, sgt1925 f487, sgt1925 f487, sgt1925 f488, sgt1926 f997, sgt1926 f997, sgt1926 f998, sgt1927 f459, sgt1927 f459, sgt1927 f460, sgt1928 f987, sgt1928 f987, sgt1928 f988, sgt1929 f465, sgt1929 f465, sgt1929 f466, sgt1930 f1001, sgt1930 f1001, sgt1930 f1002, sgt1931 f353, sgt1931 f353, sgt1931 f354, sgt1932 f233, sgt1932 f233, sgt1932 f234, sgt1933 f146, sgt1933 f146, sgt1933 f146, sgt1934 f144, sgt1934 f144, sgt1934 f144, sgt1935 f282, sgt1935 f282, sgt1935 f283, sgt1936 f162, sgt1936 f162, sgt1936 f163, sgt1937 f70, sgt1937 f70, sgt1937 f70, sgt1938 f71, sgt1938 f71, sgt1938 f71, sgt1939 f140, sgt1939 f140, sgt1939 f141.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (0 printings): none.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
