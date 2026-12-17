# Hôpital civil français de Tunis : naissances à la maternité

*French Civil Hospital of Tunis: births in the maternity ward.*

Source: *Statistique générale de la Tunisie*, chapter III (health), editions sgt1913, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views used: sgt1913 (`bc6p06z339b`): p. 31, f31; sgt1915 (`bc6p06xjjwk`): p. 43, f32; sgt1916 (`bc6p06xk9vb`): p. 43, f33; sgt1917 (`bc6p06xm9zn`): p. 47, f34; sgt1918 (`bc6p06xkhhr`): p. 49, f35; sgt1919 (`bc6p06x1hp2`): p. 49, f35; sgt1920 (`bc6p06xn9c2`): p. 49, f36; sgt1921 (`bc6p06x1hnq`): p. 49, f36; sgt1922 (`bpt6k9105649x`): p. 49, f73; sgt1923 (`bpt6k9105649x`): p. 55, f557; sgt1924 (`bpt6k9105649x`): p. 57, f1047; sgt1925 (`bpt6k9105650k`): p. 57, f81.

Transcriptions: `../transcribed/health_pop_<edition>.txt`, section `@civil_births`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_population.py build`. Per-check output: `health_validation.json`.

Rows: 49. Years: 1913–1925 (12 years: 1913, 1915, 1916, 1917, 1918, 1919, 1920, 1921, 1922, 1923, 1924, 1925).

Printed once per edition, for the edition's own year; all editions are kept (SPEC_ADDENDUM rule 5).

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to
- `category`: `legitimate`, `illegitimate`, `stillborn`
- `category_fr`: as printed
- `sex`: `male`, `female`, or `total` / empty where not split
- `sex_fr`: as printed
- `value`: count (integer), except where the notes say otherwise; printed » = 0
- `flag`: empty, or `ocr_corrected`, `illegible`, `total_mismatch`, `not_applicable`, `reprint_corrected` (see below)

Printed totals (row totals, TOTAUX lines, nationality brackets) and the printed "différence en plus / en moins" columns are not stored; they were used for validation.

Table d) "Naissances" (maternity of the Hôpital civil français), printed sgt1922–sgt1925. Garçons / Filles by Légitimes / Illégitimes; the TOTAL column and TOTAUX row are not stored. sgt1925 adds a "Récapitulation" with Morts-nés 12 (stored as `stillborn` / `total`; recap total 354 = 342 + 12).

## Validation

- Checks against printed totals: 72; passed: 70; failed: 2.

Failed checks (printed values kept; every one was re-read on the page image and the printed figures are as transcribed; see the commentary above for the cells involved):

  - sgt1918 civil_births row Légitimes: cells vs row total: cells give 149, printed 90
  - sgt1918 civil_births row Illégitimes: cells vs row total: cells give 24, printed 83

- Flagged cells: none.
