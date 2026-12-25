# Wages in Tunisia: sectoral wage grids and minimum wages

This folder builds the wage tables behind `wage_tables()`, `load_wages()` and
`wage_grid()`. They are stored in `inst/extdata/wages/`.

## What is in it

Wages in the Tunisian private sector are set at three levels:

1. **The statutory minimum wages** set by decree: the SMIG (non-agricultural sectors,
   48-hour and 40-hour weekly regimes, monthly or hourly) and the SMAG (agriculture, daily).
2. **Sectoral collective agreements** (*conventions collectives sectorielles*), about
   fifty of them, negotiated between UTICA and UGTT and approved by an arrêté of the
   Minister of Social Affairs. Each annexes **wage grids**: a minimum base wage for every
   professional category (rows) and seniority echelon (columns), hourly for workers and
   monthly for employees, supervisors and managers. The grids are revised by numbered
   amendments (*avenants*), usually every three years, each printing one grid per year
   for the next three years.
3. **General increases** decreed for sectors covered by an agreement (decree 2026-68:
   +5 % a year on every grid in 2026, 2027 and 2028) and for those that are not
   (decree 2026-69: fixed amounts by staff group).

The public sector is paid on separate scales; the civil-service base-salary grid of
decree 97-1832 is included as the sector `civil_service`.

## Sources

- The sector pages of [paie-tunisie.com](https://paie-tunisie.com/248/fr/conventions-collectives-sectorielles)
  (a payroll-software publisher). Each page summarises one agreement (allowances,
  history of the avenants) and links a PDF: the pages of the *Journal officiel de la
  République tunisienne* (JORT) that publish the sector's latest avenant with its
  grids. `sources.csv` records every page and PDF with its size, page count and SHA-256.
- The wage grids are read from those JORT PDFs, which are the primary legal source.
  The site's own summaries (allowances, avenant history) are a secondary source and are
  kept in separate tables marked `source = "paie-tunisie.com"`.
- The minimum wages and general increases come from the text layer of JORT n° 44 of
  30 April 2026 (French edition), decrees 2026-66 to 2026-69. The 2024-2025 SMIG and
  SMAG values are from the site's SMIG page.

The grids are those of the **latest avenant linked by each sector page**. Their
dates differ by sector, from 2016-2019 for some sectors to 2024-2026 for others; the
`sectors` table gives each sector's first and last effective date. For a date after
a sector's last grid, decree 2026-68 applies +5 % a year from 1 January 2026 (see
`minimum_wages`, `measure == "sectoral_grid_increase_pct"`); the package does not
store projected grids.

## Pipeline

```bash
python3 -I data-raw/wages/fetch.py                   # download pages and PDFs into cache/ (git-ignored); write sources.csv
python3 -I data-raw/wages/extract_wages.py check     # parse and check every transcribed grid
python3 -I data-raw/wages/build.py                   # run the three extractors and write inst/extdata/wages/*.parquet
```

| File | Role |
|---|---|
| `fetch.py` | Downloads the sector pages and their PDFs; writes `sources.csv` |
| `render.py` | Renders, rotates and crops a PDF page for reading |
| `TRANSCRIBING.md` | How a sector's grids are typed, the rules and the report |
| `transcribed/<sector>.txt` | The transcriptions of each sector's latest avenant, with comments on every doubt |
| `transcribed/history/<sector>.txt` | The convention and the earlier avenants (so far: textile, construction, banks) |
| `extract_wages.py` | Parser and checks (C1-C4); writes `csv/wage_grids.csv` (16 MB, git-ignored: rebuilt from the transcriptions), `csv/jort_agreements.csv` and `csv/wage_grids_checks.txt` |
| `extract_minimum_wages.py` | SMIG, SMAG and the 2026 decrees, parsed from the JORT text; `csv/minimum_wages.csv` |
| `extract_site_tables.py` | Avenant history and allowances from the sector pages; `csv/agreement_history.csv`, `csv/allowances.csv` |
| `build.py` | Writes the five Parquet files |

## How the grids are checked

Every cell is typed from the scan (or, for a few digital PDFs, the text layer, compared
with the image). The grids of successive years in one avenant are printed independently
but are derived from one another by a common percentage, so they check each other:

- **C1** every row has one value per printed echelon;
- **C2** within a row, the wage does not fall from one echelon to the next;
- **C3** each cell of a year's grid equals the matching cell of the previous year's grid
  times one common factor (or plus a common amount for the row), to the millime. A single
  misread digit in either grid shows up as a failure in both comparisons;
- **C4** (warning only) a category is not paid less than the one printed above it.

Failures were re-read on the scans and corrected. A printed value that still fails is
kept as printed, marked `*` in the transcription and flagged `misprint_confirmed`, with
the evidence in a comment. `csv/wage_grids_checks.txt` lists what remains.

## Verification

Every cell flagged `misprint_confirmed` or `illegible` was re-read **blind** by a second
reader, who was given only its location (PDF, page, table, row, echelon), not the value.
The outcomes:

- Where both readings agree on a printed misprint, the flag stands.
- Where the second reading differed from the first, the scan was examined again. Two
  "misprints" turned out to be misreadings and were corrected.
- Where neither reader could settle a digit (a half-erased or blurred glyph) and only one
  of the candidate digits is consistent with the same cell in the other years' grids, the
  cell holds that value, is marked `~` in the transcription and is flagged
  `resolved_by_check`. These cells are excluded from check C3, since they cannot confirm
  it, and can be dropped by anyone who wants only values read unaided.
- Where a reading was not legible and no other year can confirm it, the cell stays `NA`
  (`illegible`), with the second reader's best guess in a comment.

## Historical grids

All were read from JORT issues fetched by `fetch_jort.py`.

| File | Grids | Period |
|---|---|---|
| `transcribed/history/textile.txt` | 32 hourly, 5 monthly | convention of 1974 to avenant 10 (2008-2010), avenants 11, 12, 14, 17 (2011, 2012, 2015, 2021-2022); monthly from 2011 |
| `transcribed/history/construction.txt` | 32 hourly (casual workers), 32 monthly (staff) | convention of 1975 (in force June 1974) to avenant 15 (2018-2019) |
| `transcribed/history/banks.txt` | 24 monthly | conventions of 1975 and 1983 to avenant 7 (2005-2007); revised convention of 2013 (from May 2012) to its avenant 4 (2018-2019) |

### Textile

- **The supplement breaks the series in May 1994.** Avenant 4 (1993) printed the May 1994
  and May 1995 grids without the 1981-82 supplement; avenant 5 (1994) replaced them with
  grids that include it. Their difference is the supplement: 156 millimes an hour in most
  cells, 168 in the highest and 146 in the lowest, the same in both years. Both
  versions are kept; `wage_grid()` returns the later one. What the supplement was worth
  before 1994 has not been checked against its decrees.
- **Checks.** Between most dates each category rises by a fixed amount, so C3 applies, and
  avenants 4 and 5 check each other. The 1974 grid follows its own formula (article 45:
  +60 % over 16 echelons) in all cells but one. The 1983, June 1988 and 2010 grids have no
  link to a neighbour (`link=none`) and were re-read blind.
- **Dates and issues.** Textile avenant 3 is in JORT 54 of 21-24 August 1990 (the sector
  page says 55), and avenant 8 was signed on 14 November 2002 (the page says 2005).

### Construction and banks

- **The supplement** is excluded from the construction grids of 1983-1992 and included from
  May 1993. In banks it is excluded from the 1983 grid and included from May 1993. The French
  edition of the 1983 grid says nothing about it; the Arabic edition of the same issue
  (JORT 71 of 1983, p. 3038) prints the footnote.
- **Banks, May 1996.** From avenant 4 the banks grids also contain the allowance that avenant 2
  created in 1991 (57 to 150 dinars a month by grade), so the rise from May 1995 is larger
  than the raise: the lowest grade goes from 161.606 to 236.106 = 17.500 + 57.000.
- **Avenants without a grid.** Banks avenants 1 (1989) and 2 (1991) only add allowances. The
  sector page leaves out avenant 4 (1996, JORT 60) and numbers the later ones one lower.
- **First grids.** The construction convention is approved in JORT 18 of 1975 but printed in JORT 20.
  Its monthly grid rises 5 % of the starting wage per echelon in all but 5 of 209 cells, which are
  kept as printed. The banks grid of 1975 is
  typed blind from the Arabic edition (JORT 6 of 1976, p. 282), because the French page has lost scan
  lines and misprints two wages by 20 and 100 dinars. 13 of its 544 cells are `resolved_by_check`.
- **Damaged page.** JORT 60 of 1999, p. 1461 (banks, May 1999) is faint: 21 cells are `illegible`
  and 82 are `resolved_by_check`, i.e. not independent readings. There is no second edition to
  read: the French issue says these texts were published in Arabic only.
- **Second language.** The French and Arabic editions are typeset separately, so each can check the
  other. For 1983 (banks) the Arabic edition repeats six of the seven irregular values, which are
  therefore errors of the published text, and corrects the seventh. For 1989 (construction, monthly)
  it settles two of four damaged cells (4;11, 14;3) and misprints the other two (4;10, 9;8).
- **Checks.** C3 applies between most dates (constant amount per row). It cannot test the
  one-column hourly construction tables; these, the unlinked grids (construction 1983, 1989,
  May 1993; banks 1983) and part of banks May 1993 were re-read blind: 1,589 cells, 2
  differences, both in damaged cells of the 1989 construction table (`resolved_by_check`). The irregular cells
  marked `*` in the other banks grids were re-read once at high zoom, not blind.

### 2011-2022

- **Reading.** The issues of 2011-2015 are digital: digits were taken from the PDF text layer with
  `read_text_layer.py` (labels typed from the page) and compared with the page image in part only. From 2016 the
  tables are clear scans, typed by eye. C3 covers every one of these grids except the hourly
  construction ones; there, all ten categories rise by the same percentage at each date after 2011.
- **Incomplete downloads.** The site cuts connections after about 7 minutes, too soon for files over about 20 MB. The grids of
  construction avenants 12 and 15, banks avenant 2 and textile avenant 17 were read in incomplete copies of their issues, rebuilt
  with `recover_partial.py`; every table used is complete. These four issues are therefore not in `jort_issues.csv`.
- **Textile, September 2021.** The raises of 2016-2019 are missing in between, so C3 is off for these two grids. All their
  cells equal 1.065 x (cell of September 2015 + one amount per row) to rounding, and the grids of May 2022 and January 2024 are
  1.07 and 1.065 times the previous one.
- **Banks misprints carried forward.** Three cells of the May 2014 grid are wrong as printed (`misprint_confirmed`)
  and are raised by the same amounts in every later grid up to 2021: `عون خدمات;رئيسي` and `عون تتبع;3` at echelon 6
  (93 dinars too low) and `كاتب رئيسي;1` at echelon 12 (21 dinars too high).

### Missing

The textile monthly grids before 2011 and every other sector. No banks grid was published for
May 2008 to April 2012 (see below). Three textile avenants are known but not read, because the
download is cut before their pages (`fetch_jort.py` keeps the longest piece):

| Textile avenant | JORT issue (date) | Size | Printed from page |
|---|---|---|---|
| 13 | 90 (7 Nov 2014) | 34 MB | before 3117 |
| 15 | 66 (18 Aug 2017) | 31 MB | 2678 |
| 16 | 11 (5 Feb 2019) | 44 MB | 384 |

### Banks, May 2008 to April 2012

Raises were agreed in these years, but no grid was printed in the JORT:

- The gazette's own index (www.iort.gov.tn, advanced search, words `لأعوان البنوك`, titles and full text) lists no approval
  order between avenant 7 (17 January 2006) and the revised convention (17 February 2014). That order cites minutes of
  31 July 2008 on revising the convention, and no avenant. JORT 40 of 2012, whose French edition announces unnamed
  avenants, holds travel agencies and tourist hotels only.
- The bank association's annual report for 2011 (APTBEF, p. 32) says the 2011 negotiations gave "une augmentation salariale globale de
  6,2%". The union's statement of November 2012 (tixup.com) puts the May 2012 raise at 6.25% of "la grille des salaires de
  2011", 82 to 145 dinars. Neither prints a table.
- Ali and Tran (2025, section 2.2.2) use a scale between those of May 2007 and May 2012: they give the raise from it to the table of the
  revised convention by staff group. Our two grids differ by one flat amount in each of the same five groups, which gives the scale by
  subtraction:

| Staff group | May 2007 to May 2012 (our grids) | Of which last raise (Ali and Tran) | So before it | Lowest wage of the group, 2007 / inferred / 2012 |
|---|---|---|---|---|
| Service (`عون خدمات`, `عون تتبع`) | 254 | 192 | 62 | 485.106 / 547.106 / 739.106 |
| Operations 1 (`عون مكتب`, `كاتب`, `كاتب رئيسي`) | 303 | 228 | 75 | 624.446 / 699.446 / 927.446 |
| Operations 2 (`رئيس قسم`, `محرر`) | 381 | 287 | 94 | 830.096 / 924.096 / 1211.096 |
| Supervisory (`محرر رئيسي` to `رئيس مصلحة رئيسي`) | 446 | 336 | 110 | 952.776 / 1062.776 / 1398.776 |
| Management (`مفوض سلطة` to `مدير`) | 504 | 379 | 125 | 1136.626 / 1261.626 / 1640.626 |

This scale is an inference and is **not in the data**: its source and its date are unknown (their Figure 1 puts it in 2012, and it is
lower than the 2011 scale implied by the union's figures, 739.106 - 82 = 657.106 for the lowest wage). Between May 2008 and April 2012 the
grid of May 2007 is the last one published, not the wage actually agreed.

## Output tables

`load_wages("wage_grids")` has one row per printed cell:

| Column | Meaning |
|---|---|
| `sector`, `page_id` | Sector code and paie-tunisie page id (join to `sectors`) |
| `instrument`, `avenant`, `signed`, `approved`, `jort_no`, `jort_date`, `lang` | The legal instrument the grid belongs to |
| `table_no`, `table_title` | Printed table number (with an `h`/`m` suffix where one printed table mixing hourly and monthly rows was split in two) and heading |
| `effective_date` | Date the grid applies from (NA for the cafés-restaurants grids, which print no year) |
| `pay_basis`, `unit` | `hourly` (TND/hour), `monthly` (TND/month) or `daily` (TND/day) |
| `regime_hours` | 48 or 40 where the table states the weekly regime |
| `staff_group` | Where a table is printed for one group: `execution`, `maitrise`, `cadres`, or a sector-specific code (staff body, product line, enterprise size) |
| `category`, `subcategory`, `row_order` | Row as printed (e.g. `III`, `2`) and its position |
| `echelon`, `seniority_printed`, `seniority_years` | Column: echelon as printed, and the cumulative seniority (الأقدمية) printed under it (a number or a range) |
| `years_in_echelon_printed` | Years to spend in the echelon (مدة البقاء بالدرجة), where the table prints it |
| `value` | Base wage in Tunisian dinars (3 decimals) |
| `flag` | `not_printed`, `illegible`, `misprint_confirmed` or `resolved_by_check` (see Verification) |
| `read_from` | `image` or `text_layer` |
| `pdf_file`, `pdf_page`, `jort_page` | Where the cell is printed |
| `supplement_1981` | `included` / `excluded`: whether the wages contain the 1981-82 supplement, from the table's footnote |

Wages in the recent grids generally include the *indemnité complémentaire provisoire*
(decrees 81-437 and 82-501), as the tables' footnotes say, and grids before 1993-1994 do not (see above); allowances (transport,
attendance, bonuses) are paid on top and are not included.

## Caveats

- One avenant per sector, except textile, construction and banks: the grids give the latest negotiated minima, not a history.
  The site's avenant lists (`agreements`, source `paie-tunisie.com`) go back to the
  1970s but mostly stop in 2009-2011, and the older JORT files it links are gone.
- Grid minima are floors by category and seniority, not actual earnings.
- Category labels are typed as printed (Roman or Arabic numerals, Arabic job titles), so
  they are comparable within a sector, not across sectors.
- Where a table does not say whether it is hourly or monthly, the basis was inferred
  from the amounts; the sector file's header comment says so.
- Some PDFs are not the expected document: the private-clinics and dialysis-clinics pages
  link health-insurance (CNAM) conventions and the agriculture page links the 2015
  framework agreement, none with a grid; the cafés-restaurants page links an undated
  French compilation; the lawyers' clerks grid is the 2014 convention itself.
- The pages for the *Convention collective cadre*, the *grandes surfaces*,
  *distributeurs de médicaments* and the bank-wage increase link no PDF with a grid.
- The allowance amounts are parsed from the site's free text, which has typos; use
  the `text` column to check any amount you rely on.
