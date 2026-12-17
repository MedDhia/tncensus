# Exécution des jugements français

*Execution of French judgments.*

Source: *Statistique générale de la Tunisie*, chapter *Justice*, editions sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1918 (`bc6p06xkhhr`): p. 70, f46; sgt1919 (`bc6p06x1hp2`): p. 70, f46; sgt1920 (`bc6p06xn9c2`): p. 70, f47; sgt1921 (`bc6p06x1hnq`): p. 70, f46; sgt1922 (`bpt6k9105649x`): p. 70, f94; sgt1923 (`bpt6k9105649x`): p. 79, f577; sgt1924 (`bpt6k9105649x`): p. 77, f1067; sgt1925 (`bpt6k9105650k`): p. 80, f104; sgt1926 (`bpt6k9105650k`): p. 90, f654; sgt1927 (`bpt6k91056510`): p. 92, f116; sgt1928 (`bpt6k91056510`): p. 88, f640; sgt1929 (`bpt6k9105652d`): p. 90, f118; sgt1930 (`bpt6k9105652d`): p. 94, f652; sgt1931 (`bc6p06z32h3`): p. 100, f104; sgt1932 (`bc6p06xpg03`): p. 100, f63; sgt1933 (`bc6p06xpt1j`): p. 70, f48; sgt1934 (`bc6p06xk6pp`): p. 66, f46; sgt1935 (`bpt6k9105653t`): p. 58, f78.

Transcriptions: `../transcribed/justice_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_justice.py build`.

Rows: 45. Years: 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935.

Unit: number of judgments.

Printed once per edition for the edition year (SPEC_ADDENDUM rule 5): every edition is kept, `year` = the year of the figures; no year is printed twice, except the two-year columns of the presidents' table (section `presidents`), where the earlier year is taken from the later edition and compared (rule 4).

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section name
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures
- `measure`: English code of the printed column (see measure_fr)
- `measure_fr`: printed French heading
- `value`: count of cases (integer); money in francs with centimes; percentages as printed
- `flag`: empty, `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected`

"Exécution des jugements français" (Tunisian authorities executing French judgments): judgments deposited during the year and judgments executed in full; the printed *Reste* (deposited − executed) is a check only.

The page-by-page survey of the chapter in every edition (every table found, with views) is in `justice_survey.md` and in `justice_validation.json` (`_survey`).

## Validation

- Checks against printed totals and identities: 23; passed: 22; failed: 1.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1932 p.100 (f63) fr_judgments_execution: remaining = deposited - executed_in_full: cells give 98, printed 59 (difference -39)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: none.

## Image versus OCR

- Read cell by cell on the page images (16 printings): sgt1918 f46, sgt1919 f46, sgt1920 f47, sgt1921 f46, sgt1923 f577, sgt1924 f1067, sgt1925 f104, sgt1927 f116, sgt1928 f640, sgt1929 f118, sgt1930 f652, sgt1931 f104, sgt1932 f63, sgt1933 f48, sgt1934 f46, sgt1935 f78.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (2 printings): sgt1922 f94, sgt1926 f654.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 0.
