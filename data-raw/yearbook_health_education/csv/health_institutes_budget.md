# Institut Pasteur et Institut Arloing : budget

*Institut Pasteur and Institut Arloing: budget receipts and expenditure (sgt1922–sgt1930).*

Source: *Statistique générale de la Tunisie*, chapter III (health and assistance), editions sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934. Source gallica.bnf.fr / BnF.

Pages and views of the stored values: sgt1915 (`bc6p06xjjwk`): p. 49, f36, p. 51, f37; sgt1916 (`bc6p06xk9vb`): p. 49, f37, p. 52, f38; sgt1917 (`bc6p06xm9zn`): p. 54, f38, p. 55, f38; sgt1918 (`bc6p06xkhhr`): p. 56, f39, p. 57, f39; sgt1919 (`bc6p06x1hp2`): p. 56, f39, p. 57, f39; sgt1920 (`bc6p06xn9c2`): p. 55, f39, p. 56, f40; sgt1921 (`bc6p06x1hnq`): p. 55, f38, p. 56, f39; sgt1922 (`bpt6k9105649x`): p. 55, f79, p. 56, f80; sgt1923 (`bpt6k9105649x`): p. 61, f563, p. 62, f564; sgt1924 (`bpt6k9105649x`): p. 64, f1054, p. 65, f1055; sgt1925 (`bpt6k9105650k`): p. 64, f88, p. 65, f89; sgt1926 (`bpt6k9105650k`): p. 73, f637, p. 74, f638; sgt1927 (`bpt6k91056510`): p. 71, f99, p. 72, f100; sgt1928 (`bpt6k91056510`): p. 71, f623, p. 72, f624; sgt1929 (`bpt6k9105652d`): p. 73, f101, p. 74, f102; sgt1930 (`bpt6k9105652d`): p. 77, f635, p. 78, f636; sgt1931 (`bc6p06z32h3`): p. 83, f87, p. 84, f88; sgt1932 (`bc6p06xpg03`): p. 83, f54, p. 85, f55; sgt1933 (`bc6p06xpt1j`): p. 52, f39, p. 54, f40; sgt1934 (`bc6p06xk6pp`): p. 48, f37, p. 50, f38.

Transcriptions: `../transcribed/health_finance_<edition>.txt`, sections `[institute_budget]`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_finance.py build`. Per-check output: `health_finance_validation.json`.

Rows: 230. Years: 1915–1934. Unit of `value`: francs; amounts are as printed, centimes kept as decimals (printed » = 0).

Printed once per edition; all editions are kept (SPEC_ADDENDUM rule 5).

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number (for a table over two pages, the page of the column group)
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to (budget year, account year or calendar year; see below)
- `institute`: `pasteur` or `arloing`
- `institute_fr`: as printed
- `side`: `receipts` or `expenditure`
- `line_fr`: budget line / article label as printed (ditto marks expanded)
- `line_en`: English code built from the French label (key words translated, place names kept)
- `value`: francs; empty where the flag says so
- `flag`: empty, or `derived_from_totals`, `total_mismatch`, `not_applicable`, `illegible`, `reprint_corrected` (see below)

a) Budget of the Institut Pasteur de Tunis and of the Institut Arloing (sgt1922–sgt1930; not printed in sgt1935–sgt1939): receipts and expenditure lines as printed; the Arloing budget has a second part (new receipts, receipts carried forward and their use) and a third part (amounts outstanding / expenditure of closed years) in sgt1922–sgt1924. TOTAL lines not stored. Failed checks (printed figures as transcribed; every line and total of these four budgets was re-read on the native-resolution images, no misreading): sgt1923 Arloing receipts 0,60 off; sgt1925 Pasteur receipts 3.000 off; sgt1928 Arloing expenditure 10.005,95 off; sgt1930 Arloing receipts 40 off. The budget year is the edition's year.

## Validation

- Checks against printed totals: 64; passed: 56; failed: 8.

Failed checks (printed values kept, unless a flag below says otherwise; `L<n>` = line of the transcription file). See the commentary above for which ones were re-read on the page images and which are repeated identically in several printings:

  - sgt1923 arloing receipts: lines vs total: cells give 359965.27, printed 359965.87
  - sgt1925 pasteur receipts: lines vs total: cells give 539107.21, printed 542107.21
  - sgt1928 arloing expenditure: lines vs total: cells give 559616.26, printed 569622.21
  - sgt1930 arloing receipts: lines vs total: cells give 852854.91, printed 852814.91
  - sgt1932 arloing receipts: lines vs total: cells give 492717.53, printed 492777.53
  - sgt1933 arloing receipts: lines vs total: cells give 492956.86, printed 592956.86
  - sgt1934 arloing receipts: lines vs total: cells give 492956.86, printed 592956.86
  - sgt1934 arloing expenditure: lines vs total: cells give 577909.65, printed 577909.61

- Flagged cells: none.
