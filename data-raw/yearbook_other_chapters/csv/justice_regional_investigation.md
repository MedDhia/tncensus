# Travaux des chambres d'instruction des tribunaux régionaux

*Work of the investigating chambers of the regional courts.*

Source: *Statistique générale de la Tunisie*, chapter *Justice*, editions sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views of the stored values: sgt1925 (`bpt6k9105650k`): p. 76, f100; sgt1926 (`bpt6k9105650k`): p. 86, f650; sgt1927 (`bpt6k91056510`): p. 88, f112; sgt1928 (`bpt6k91056510`): p. 84, f636; sgt1929 (`bpt6k9105652d`): p. 86, f114; sgt1930 (`bpt6k9105652d`): p. 90, f648; sgt1931 (`bc6p06z32h3`): p. 96, f100; sgt1932 (`bc6p06xpg03`): p. 96, f61; sgt1933 (`bc6p06xpt1j`): p. 66, f46; sgt1934 (`bc6p06xk6pp`): p. 62, f44.

Transcriptions: `../transcribed/justice_<edition>.txt`; rebuild with `python3 data-raw/yearbook_other_chapters/extract_justice.py build`.

Rows: 869. Years: 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934.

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

- Checks against printed totals and identities: 496; passed: 453; failed: 43.

Failed checks (printed values kept; every failure was re-read on a native-resolution crop, or recurs unchanged in another edition's printing of the same cells):

  - sgt1932 p.96 (f61) tn_instruction Driba: entered_total = entered_criminal + entered_correctional: cells give 909, printed 879 (difference -30)
  - sgt1932 p.96 (f61) tn_instruction Driba: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 904, printed 467 (difference -437)
  - sgt1932 p.96 (f61) tn_instruction Sousse: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 132, printed 73 (difference -59)
  - sgt1932 p.96 (f61) tn_instruction Kairouan: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 187, printed 74 (difference -113)
  - sgt1932 p.96 (f61) tn_instruction Le Kef: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 329, printed 166 (difference -163)
  - sgt1932 p.96 (f61) tn_instruction Sfax: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 175, printed 104 (difference -71)
  - sgt1932 p.96 (f61) tn_instruction Gafsa: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 98, printed 48 (difference -50)
  - sgt1932 p.96 (f61) tn_instruction Gabès: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 93, printed 59 (difference -34)
  - sgt1932 p.96 (f61) tn_instruction Béja: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 112, printed 71 (difference -41)
  - sgt1932 p.96 (f61) tn_instruction TOTAUX: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 2021, printed 1062 (difference -959)
  - sgt1932 p.96 (f61) tn_instruction Driba: pending_end = entered_total + -out_total: cells give 412, printed 315 (difference -97)
  - sgt1932 p.96 (f61) tn_instruction Sousse: pending_end = entered_total + -out_total: cells give 59, printed 45 (difference -14)
  - sgt1932 p.96 (f61) tn_instruction Kairouan: pending_end = entered_total + -out_total: cells give 98, printed 30 (difference -68)
  - sgt1932 p.96 (f61) tn_instruction Le Kef: pending_end = entered_total + -out_total: cells give 90, printed 104 (difference 14)
  - sgt1932 p.96 (f61) tn_instruction Sfax: pending_end = entered_total + -out_total: cells give 73, printed 29 (difference -44)
  - sgt1932 p.96 (f61) tn_instruction Gafsa: pending_end = entered_total + -out_total: cells give 39, printed 26 (difference -13)
  - sgt1932 p.96 (f61) tn_instruction Gabès: pending_end = entered_total + -out_total: cells give 37, printed 43 (difference 6)
  - sgt1932 p.96 (f61) tn_instruction Béja: pending_end = entered_total + -out_total: cells give 45, printed 42 (difference -3)
  - sgt1932 p.96 (f61) tn_instruction TOTAUX: pending_end = entered_total + -out_total: cells give 853, printed 628 (difference -225)
  - sgt1932 p.96 (f61) tn_instruction entered_correctional: lines vs TOTAUX: cells give 1376, printed 1346 (difference -30)
  - sgt1932 p.96 (f61) tn_instruction criminal_correctionalised: lines vs TOTAUX: cells give 681, printed 672 (difference -9)
  - sgt1932 p.96 (f61) tn_instruction pending_end: lines vs TOTAUX: cells give 634, printed 628 (difference -6)
  - sgt1933 p.66 (f46) tn_instruction Gabès: entered_total = entered_criminal + entered_correctional: cells give 64, printed 124 (difference 60)
  - sgt1933 p.66 (f46) tn_instruction Driba: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 836, printed 516 (difference -320)
  - sgt1933 p.66 (f46) tn_instruction Sousse: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 109, printed 70 (difference -39)
  - sgt1933 p.66 (f46) tn_instruction Kairouan: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 225, printed 125 (difference -100)
  - sgt1933 p.66 (f46) tn_instruction Le Kef: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 275, printed 142 (difference -133)
  - sgt1933 p.66 (f46) tn_instruction Sfax: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 115, printed 72 (difference -43)
  - sgt1933 p.66 (f46) tn_instruction Gafsa: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 75, printed 46 (difference -29)
  - sgt1933 p.66 (f46) tn_instruction Gabès: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 106, printed 52 (difference -54)
  - sgt1933 p.66 (f46) tn_instruction Béja: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 138, printed 70 (difference -68)
  - sgt1933 p.66 (f46) tn_instruction TOTAUX: out_total = nl_total + to_indictment_chamber + criminal_correctionalised + to_correctional + to_police_court + to_other_tunisian_judges + to_french_courts: cells give 1878, printed 1093 (difference -785)
  - sgt1933 p.66 (f46) tn_instruction entered_correctional: lines vs TOTAUX: cells give 1482, printed 1542 (difference 60)
  - sgt1933 p.66 (f46) tn_instruction to_french_courts: lines vs TOTAUX: cells give 42, printed 41 (difference -1)
  - sgt1934 p.62 (f44) tn_instruction Driba: pending_end = entered_total + -out_total: cells give -96, printed 238 (difference 334)
  - sgt1934 p.62 (f44) tn_instruction Sousse: pending_end = entered_total + -out_total: cells give 2, printed 59 (difference 57)
  - sgt1934 p.62 (f44) tn_instruction Kairouan: pending_end = entered_total + -out_total: cells give -5, printed 23 (difference 28)
  - sgt1934 p.62 (f44) tn_instruction Le Kef: pending_end = entered_total + -out_total: cells give -15, printed 63 (difference 78)
  - sgt1934 p.62 (f44) tn_instruction Sfax: pending_end = entered_total + -out_total: cells give 6, printed 47 (difference 41)
  - sgt1934 p.62 (f44) tn_instruction Gafsa: pending_end = entered_total + -out_total: cells give -5, printed 24 (difference 29)
  - sgt1934 p.62 (f44) tn_instruction Gabès: pending_end = entered_total + -out_total: cells give -1, printed 17 (difference 18)
  - sgt1934 p.62 (f44) tn_instruction Béja: pending_end = entered_total + -out_total: cells give -2, printed 37 (difference 39)
  - sgt1934 p.62 (f44) tn_instruction TOTAUX: pending_end = entered_total + -out_total: cells give -116, printed 508 (difference 624)

- Overlapping printings: 0 cell comparisons with other editions printing the same cell; 0 differences.

- Flagged cells: ocr_corrected: 11.

  - sgt1927 p.88 1927  = 29 (ocr_corrected)
  - sgt1927 p.88 1927  = 338 (ocr_corrected)
  - sgt1927 p.88 1927  = 75 (ocr_corrected)
  - sgt1927 p.88 1927  = 134 (ocr_corrected)
  - sgt1927 p.88 1927  = 25 (ocr_corrected)
  - sgt1927 p.88 1927  = 38 (ocr_corrected)
  - sgt1927 p.88 1927  = 171 (ocr_corrected)
  - sgt1927 p.88 1927  = 1 (ocr_corrected)
  - sgt1927 p.88 1927  = 12 (ocr_corrected)
  - sgt1927 p.88 1927  = 2 (ocr_corrected)
  - sgt1927 p.88 1927  = 1 (ocr_corrected)

## Image versus OCR

- Read cell by cell on the page images (7 printings): sgt1925 f100, sgt1926 f650, sgt1930 f648, sgt1931 f100, sgt1932 f61, sgt1933 f46, sgt1934 f44.
- Drafted from the Gallica OCR and accepted on the checks above, with every failing check and every unclear OCR token re-read on a native-resolution crop (3 printings): sgt1927 f112, sgt1928 f636 (Driba, Sousse, Kairouan lines; the rest OCR), sgt1929 f114.
- Cells whose image reading differs from the OCR (flag `ocr_corrected`): 14.
