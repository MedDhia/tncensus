# Travaux de la Chambre de révision

*Work of the review chamber.*

Source: *Statistique générale de la Tunisie*, chapter *Justice*, editions sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1925 (`bpt6k9105650k`): p. 80, f104; sgt1926 (`bpt6k9105650k`): p. 90, f654; sgt1927 (`bpt6k91056510`): p. 92, f116; sgt1928 (`bpt6k91056510`): p. 88, f640; sgt1929 (`bpt6k9105652d`): p. 90, f118; sgt1930 (`bpt6k9105652d`): p. 94, f652; sgt1931 (`bc6p06z32h3`): p. 100, f104; sgt1932 (`bc6p06xpg03`): p. 100, f63; sgt1933 (`bc6p06xpt1j`): p. 70, f48; sgt1934 (`bc6p06xk6pp`): p. 66, f46.

Transcriptions: `../transcribed/justice_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_justice.py build`.

Rows: 120. Years: 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934.

Unit: number of cases.

Printed once per edition for the edition year (SPEC_ADDENDUM rule 5): every edition is kept, `year` = the year of the figures; no year is printed twice, except the two-year columns of the presidents' table (section `presidents`), where the earlier year is taken from the later edition and compared (rule 4).

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section name
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year of the figures
- `value`: count of cases (integer); money in francs with centimes; percentages as printed
- `flag`: empty, `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected`

The page-by-page survey of the chapter in every edition (every table found, with views) is in `justice_survey.md` and in `justice_validation.json` (`_survey`).

## Validation

- Checks against printed totals and identities: 60; passed: 60; failed: 0.

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: ocr_corrected: 1.

  - sgt1926 p.90 1926  = 51 (ocr_corrected)

## Image versus OCR

- Read cell by cell on the page images (27 printings): sgt1925 f104 civil, sgt1925 f104 criminal, sgt1925 f104 correctional, sgt1927 f116 civil, sgt1927 f116 criminal, sgt1927 f116 correctional, sgt1928 f640 civil, sgt1928 f640 criminal, sgt1928 f640 correctional, sgt1929 f118 civil, sgt1929 f118 criminal, sgt1929 f118 correctional, sgt1930 f652 civil, sgt1930 f652 criminal, sgt1930 f652 correctional, sgt1931 f104 civil, sgt1931 f104 criminal, sgt1931 f104 correctional, sgt1932 f63 civil, sgt1932 f63 criminal, sgt1932 f63 correctional, sgt1933 f48 civil, sgt1933 f48 criminal, sgt1933 f48 correctional, sgt1934 f46 civil, sgt1934 f46 criminal, sgt1934 f46 correctional.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (3 printings): sgt1926 f654 civil, sgt1926 f654 criminal, sgt1926 f654 correctional.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 1.
