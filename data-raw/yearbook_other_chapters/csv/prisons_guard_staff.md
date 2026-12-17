# État comparatif du personnel de garde avec l'effectif journalier maximum de chaque établissement de détention

*Guard staff compared with the maximum daily number of prisoners, by prison.*

Source: *Statistique générale de la Tunisie*, chapter *Établissements pénitentiaires*, editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 69, f69; sgt1914 (`bc6p06z32vj`): p. 68, f71; sgt1915 (`bc6p06xjjwk`): p. 68, f45; sgt1916 (`bc6p06xk9vb`): p. 68, f46; sgt1917 (`bc6p06xm9zn`): p. 72, f47; sgt1918 (`bc6p06xkhhr`): p. 78, f50; sgt1919 (`bc6p06x1hp2`): p. 78, f50; sgt1920 (`bc6p06xn9c2`): p. 78, f51; sgt1921 (`bc6p06x1hnq`): p. 78, f50; sgt1922 (`bpt6k9105649x`): p. 78, f102; sgt1923 (`bpt6k9105649x`): p. 84, f586; sgt1924 (`bpt6k9105649x`): p. 86, f1076; sgt1925 (`bpt6k9105650k`): p. 88, f112; sgt1926 (`bpt6k9105650k`): p. 99, f663; sgt1927 (`bpt6k91056510`): p. 97, f125; sgt1928 (`bpt6k91056510`): p. 97, f649; sgt1929 (`bpt6k9105652d`): p. 99, f127; sgt1930 (`bpt6k9105652d`): p. 103, f661; sgt1931 (`bc6p06z32h3`): p. 109, f111; sgt1932 (`bc6p06xpg03`): p. 109, f67; sgt1933 (`bc6p06xpt1j`): p. 79, f52; sgt1934 (`bc6p06xk6pp`): p. 75, f50; sgt1935 (`bpt6k9105653t`): p. 69, f89.

Transcriptions: `../transcribed/prisons_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_prisons.py build`.

Rows: 2073. Years: 1913, 1914, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935.

Units: prisoners (maximum daily population); staff members.

Printed once per edition for the edition year (SPEC_ADDENDUM rule 5): every edition is kept, with `year`; no year is printed by two editions.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section: `guard` (the table; printed as e) sgt1922-sgt1924, i) sgt1925-sgt1935) or `guard_note` (its footnote (1), sgt1922-sgt1925)
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures (the edition year: each edition prints the table for its own year)
- `establishment`: prison as printed
- `line`: `men`, `women`, `juveniles` (*Pupilles*, Djougar from sgt1928), `mine_detachment` (sgt1930), or empty for a prison printed on a single line without a sex label (sgt1922-sgt1925)
- `line_fr`: the line label as printed (Hommes, Femmes, Pupilles, détachement mines)
- `measure`: `max_daily` (*effectif maximum journalier*, the highest daily number of prisoners), `agents_french`, `agents_indigenous`, `wardresses` (*surveillantes*), `agents_indigenous_temporary` (footnote)
- `measure_fr`: printed column heading
- `value`: prisoners (max_daily) or staff (persons)
- `flag`: empty, `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable` (SPEC.md)

Printed once per edition, sgt1922-sgt1935 (sgt1936 and sgt1939 print no such table).

The prisons holding women are printed on two braced lines, Hommes and Femmes (Djougar from sgt1928: Hommes and Pupilles). The maximum daily population is given per line. The staff columns belong to the prison as a whole: they are printed beside one of the two lines, with » on the other (agents usually on the Hommes line and surveillantes on the Femmes line; sgt1923 prints all the staff of the smaller prisons on the Femmes line, and Tunis's two surveillantes on the Hommes line). Each printed cell is stored on the line it is printed on, so the staff of a prison is the sum over its lines; `line` is not a sex breakdown of the staff.

Footnote (1) to "Agents indigènes" (sgt1922-sgt1925): "N agents indigènes temporaires au Djebel-Djougar" (20, 20, 25, 27); stored as table_id `guard_note`. sgt1923 prints only the call "(1)" in the Djebel-Djougar agents indigènes cell (stored NA, not_applicable).

Not stored: the "Totaux" line; it is the check (every column against it). sgt1926 prints the Totaux line empty (no check possible). sgt1935 prints « under effectif maximum journalier on the Totaux line (no total; the lines sum to 3.874). sgt1922 Salahia: a line with » everywhere.

Every cell was read on the native-resolution page images (crop of the table).

## Validation

- Checks against printed totals and identities: 84; passed: 75; failed: 9.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1913 p.69 (f69) guard max_daily: lines vs TOTAUX: cells give 3298, printed 0 (difference -3298)
  - sgt1914 p.68 (f71) guard max_daily: lines vs TOTAUX: cells give 3014, printed 0 (difference -3014)
  - sgt1915 p.68 (f45) guard max_daily: lines vs TOTAUX: cells give 3780, printed 0 (difference -3780)
  - sgt1916 p.68 (f46) guard max_daily: lines vs TOTAUX: cells give 3677, printed 0 (difference -3677)
  - sgt1917 p.72 (f47) guard max_daily: lines vs TOTAUX: cells give 3654, printed 0 (difference -3654)
  - sgt1931 p.109 (f111) guard agents_indigenous: lines vs Totaux: cells give 47, printed 49 (difference 2)
  - sgt1932 p.109 (f67) guard max_daily: lines vs Totaux: cells give 3273, printed 0 (difference -3273)
  - sgt1933 p.79 (f52) guard max_daily: lines vs TOTAUX: cells give 3388, printed 0 (difference -3388)
  - sgt1934 p.75 (f50) guard max_daily: lines vs TOTAUX: cells give 3850, printed 0 (difference -3850)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: not_applicable: 1.

  - sgt1923 p.84 1923 Djebel-Djougar /  / agents_indigenous = NA (not_applicable)

## Image versus OCR

- Read cell by cell on the page images (26 printings): sgt1918 f50, sgt1919 f50, sgt1920 f51, sgt1921 f50, sgt1922 f102, sgt1923 f586, sgt1924 f1076, sgt1925 f112, sgt1926 f663, sgt1927 f125, sgt1928 f649, sgt1929 f127, sgt1930 f661, sgt1931 f111, sgt1932 f67, sgt1933 f52, sgt1934 f50, sgt1935 f89, sgt1918 f50, sgt1919 f50, sgt1920 f51, sgt1921 f50, sgt1922 f102, sgt1923 f586, sgt1924 f1076, sgt1925 f112.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (10 printings): sgt1913 f69, sgt1914 f71, sgt1915 f45, sgt1916 f46, sgt1917 f47, sgt1913 f69, sgt1914 f71, sgt1915 f45, sgt1916 f46, sgt1917 f47.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
