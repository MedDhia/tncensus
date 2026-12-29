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
  (a payroll-software publisher). Each page links a PDF: the pages of the *Journal officiel de la
  République tunisienne* (JORT) that publish the sector's latest avenant with its
  grids. `sources.csv` records every page and PDF with its size, page count and SHA-256.
- The wage grids are read from those JORT PDFs, which are the primary legal source.
  The site's own summaries are a secondary source with errors: **no value in the package comes from
  them**. Its avenant lists (`csv/agreement_history.csv`, not shipped) only show which JORT issues to read.
- The minimum wages and general increases come from the text layer of the JORT (French edition): n° 85 of
  9 July 2024, decrees 2024-419 and 2024-420, and n° 44 of 30 April 2026, decrees 2026-66 to 2026-69.

The grids are those of the **latest avenant linked by each sector page**, and those of the earlier agreements
of 50 sectors (see *Historical grids*). The last dates differ by sector, from 2016-2019 for some to 2024-2026 for others; the
`sectors` table gives each sector's first and last effective date. For a date after
a sector's last grid, decree 2026-68 applies +5 % a year from 1 January 2026 (see
`minimum_wages`, `measure == "sectoral_grid_increase_pct"`); the package does not
store projected grids.

## Pipeline

**No PDF is needed, to use the data or to rebuild them.** Every value is stored in this folder as text or CSV, and `build.py` opens nothing else.
To use the data, take `load_wages()` in R, or the CSV files in [`tables/`](tables).

```bash
python3 -I data-raw/wages/extract_wages.py check     # parse and check every transcribed grid
python3 -I data-raw/wages/build.py                   # write inst/extdata/wages/*.parquet and tables/*.csv
```

The scripts that download, show or read the gazette's PDFs (`fetch*.py`, `render.py`, `read_text_layer.py`, `ocr/`, `from_pdf/`) document how the
values were obtained; `pdf_file` and `pdf_page` in the tables say where each one is printed, for anyone who wants to check it.

| File | Role |
|---|---|
| `fetch.py` | Downloads the sector pages and their PDFs; writes `sources.csv` |
| `fetch_jort.py` | Downloads whole JORT issues; logs them in `jort_issues.csv` |
| `fetch_jort_text.py` | Downloads one text of a JORT issue, found by the words of its title, for issues too large to download whole |
| `render.py` | Renders, rotates and crops a PDF page for reading |
| `TRANSCRIBING.md` | How a sector's grids are typed, the rules and the report |
| `transcribed/<sector>.txt` | The transcriptions of each sector's latest avenant, with comments on every doubt |
| `transcribed/history/<sector>.txt` | The convention and the earlier avenants: textile, construction and banks typed from 1974-75 on, 49 other sectors mostly machine-read, 33 of them from their convention of 1974-1977 on (typed) |
| `index_jort_texts.py`, `jort_titles.py`, `csv/jort_text_index.csv` | Index of the agreement texts in the gazette's own search page, 1973-2026, and their download |
| `jort_texts.csv` | The single texts downloaded, with size and SHA-256; `used` says which supply grids |
| `ocr/` | The machine reading of these texts, with every decision taken by eye; see `ocr/README.md` |
| `extract_wages.py` | Parser and checks (C1-C4); writes `csv/wage_grids.csv` (67 MB, git-ignored: rebuilt from the transcriptions), `csv/jort_agreements.csv` and `csv/wage_grids_checks.txt` |
| `transcribed/allowances/*.txt` | The allowances printed in the agreements' text: `early.txt` for the agreements of 1974-1987, `middle.txt` for those from 1988 to the one before the latest, `latest.txt` for the latest avenant of every sector; textile, construction and banks have their own files |
| `jort_page_offsets.csv` | For 191 single texts, the JORT page minus the PDF page, read from the page footers (`pages_agreeing`: footers that give the same offset) |
| `extract_allowances.py` | Parser and checks (A1-A5); writes `csv/allowances.csv` and `csv/allowance_sources.csv` |
| `recent_minimum_wages.csv` | SMIG, SMAG and the raises of the 2024 and 2026 decrees |
| `extract_site_tables.py` | List of past avenants from the sector pages, to find JORT issues (not shipped); `csv/agreement_history.csv` |
| `build_panel.py` | Yearly panel of jobs, from the grids, `panel_links.csv`, `smig_history.csv` and `cpi.csv`; `csv/wage_panel.csv` (not committed), `csv/yearly_reference.csv` |
| `early_wages.py` | Wages set by the state before the agreements, 1955-1973: typed amounts and checks; writes `early_wages.csv` |
| `productivity/national_accounts.csv` | Value added and pay from nine INS volumes of national accounts (listed in `productivity/accounts_sources.csv`) |
| `productivity/build_productivity.py` | Pay against output per worker; writes `csv/pay_productivity.csv` and `csv/sector_productivity.csv` |
| `figures/*.py` | Figures on wage inequality, its breaks, and pay against productivity, with their PNG files |
| `build.py` | Writes the ten Parquet files, then the CSV files |
| `export_tables.py`, `tables/` | The same ten tables as plain CSV, with `tables/codebook.csv`, which describes every column |
| `allowance_text_check.csv` | For the amounts of digital PDFs: is the amount in the text of its page? |
| `agreement_parties.csv` | Who signed each agreement since 1989 (UGTT, UTICA, and their rivals CONECT, UTT, CGTT), and the central UGTT-UTICA accord it cites. 635 of 682 could be read; 20 of the agreements after 2011, drawn at random, all match the page image |
| `ugtt_federations.csv` | The UGTT federation that signs for each of the 38 sectors followed from 2003 to 2018, read in the signature blocks of 2009-2013. Federations that changed their name keep one label |
| `from_pdf/` | How these inputs were read from their PDFs, once. Not part of the build |

## How the grids are checked

Every cell of the latest avenants and of textile, construction and banks is typed from the scan (or, for a few digital PDFs, the text layer, compared
with the image); the earlier agreements of the other sectors are machine-read (next section but one). The grids of successive years in one avenant are printed independently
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

### Machine-read: 49 sectors, 1983-2025

598 agreements of 1988-2025 were read by machine, and 39 of 1983-1987 (below). 414 (1,746 grids, 288,022 cells, 1999-2025) come from the gazette's own PDFs of each text; 38,110 of their cells
were copied from the text layer of the digital issues of 2011-2015. Another 62 (378 grids, 1996-2001) were read in whole issues of the gazette, Arabic edition: JORT 60, 86
and 93 of 1996, 14, 15 and 41 of 1997, and 48, 59 and 60 of 1999 (`pdf_file` is then `ar_<year>_<issue>.pdf`). The textile monthly grids of 1996-2001 come from the same issues.
Another 38 (218 grids, 30,847 cells, 1993-1995) were read in the French edition: JORT 58 to 64, 69 to 71, 74, 90 and 93 of 1993, and 7 and 78 of 1994 (`fr_<year>_<issue>.pdf`).
Three more come from whole issues of the Arabic edition: salt works avenant 8 (JORT 7 of 2006), soft drinks avenant 9 (16 of 2009) and flour mills avenant 12 (14 of 2015).
Another 81 (392 grids, 51,838 cells, 42 sectors, June 1988 to July 1992) come from the French edition too: JORT 19 to 23, 58 and 60 of 1989, 2, 12, 54 to 59, 66 to 68 and 74 of 1990, and 7, 20 and 55 of 1991.

- **Two readers and the neighbouring grids.** Each scanned cell was read by two OCR engines. Where they differ, the same cell in the grids
  before and after decides, then the eye. All grids pass C1 and C2; C3 holds between all successive dates except those where the raise is neither a common factor nor a
  common amount per row (`link=none`: mostly hotels, explosives, travel agencies, salt works, knitwear).
- **Accuracy.** 296 cells drawn at random were compared with the scan: one was wrong, by 0.002 dinar; its cause was removed. Ten texts
  that had also been typed by hand differ in 29 of 13,486 cells, all in one faint scan. In faint cells a misprint of a digit or two may have been read as the regular value.
- **Agreements of 1996-1999 read in whole issues.** A check that compares each cell with the regular raise of its row, before and after, found about 60 cells off by
  0.001 to 0.003 dinar (a faint 0 or 3 read as 1); all were looked at on the scan and corrected, and 11 cells of the later agreements too. A random sample of 296 cells drawn before that
  showed no difference; two were too faint to judge. Several pages of the July 1999 issues are so faded that 1,750 cells (3%, mostly salt works and paint) could not be read: they hold the raise of the row, read on its
  legible cells, added to the grid before or after, and are flagged `resolved_by_check`.
- **Agreements of 1993-1994.** Same checks: a random sample of 296 cells showed no difference; 48 cells off the regular raise by 1 to 3 millimes were looked at (34 are printed so, 14 were corrected);
  62 damaged cells are flagged `resolved_by_check`, most of them in the faint paint grids of May 1995. Labels are those of the later Arabic grids, not the French ones printed.
  Knitwear avenant 4 (1993) leaves the 1981 supplement out (`supplement_1981 = "excluded"`); avenant 5 (1994) prints the May 1994 and May 1995 grids again with it, and both are kept.
  The bakery grids "modernes et traditionnelles ayant deux fours" are staff group `two_ovens`; from 1996 they are split by size of crew.
  The vehicle-rental grid of May 1995 was printed with 150.433 in nearly every cell, in both language editions: left out.
- **Agreements of 1989-1991.** The hardest scans: the two readers disagreed on a quarter of the cells. The grids at other dates settled most of these; about 2,700 cells were read by eye.
  Then every row was checked for uneven steps, every cell against the next and previous date, and all wages that fall or jump were looked at on the scan. A random sample of 296 cells
  drawn at the end showed no clear difference; the last digit of one was too blurred to judge. 407 cells whose print is damaged or blurred (6 or 8, 5 or 6) hold the value the other dates give, flagged `resolved_by_check`;
  238 are printed out of line and kept (`misprint_confirmed`), e.g. 147.301 for 117.301 in canning. C3 cannot be applied to 108 grids whose raise differs from echelon to echelon (`link=none`).
  - All these grids leave the 1981-82 supplement out (`supplement_1981 = "excluded"`).
  - Row labels come from later grids of the same table, or were typed from the scan (25 tables: private education, salt works, dairy, petroleum and others).
    The 1990 kindergarten grids number the rows 1 to 8 only: names taken from the grid of 1989.
  - Bakeries print some hourly wages to half a millime (0,6575).
  - Dates follow the article where a heading contradicts it (wholesale trade: grids 3 and 4 from January 1989; pasta: hourly grids of May 1991 and May 1992).
  - Insurance has two grids from June 1990: one for firms that had applied avenant 1, one for those that had paid the public-sector raises.
  - The petroleum grid applies to agents recruited from 1 October 1990.
  - Left out: bakeries avenant 2 (JORT 12 of 1990), which prints raises only (5 to 14 dinars a month from January 1989) and no grid; and the single wage of category 1 in toiletries, printed outside the grids.
- **Gaps of 1999-2025 filled.** A later round went back to the texts of 1999-2025 for the tables the first one had left out: 229 grids (53,563 cells), of which 80 in agreements
  already there and 149 in 28 new ones (private clinics 2002-2019, medicine wholesalers 2002-2010, press, salt works, toiletries, soft drinks, explosives, flour mills and others). The tables were cut again,
  some with hand-set borders, and settled the same way.
  - 60 cells drawn at random were compared with the scan: 59 agree, one is too faint to read. The raises to the grids before and after fit to the millime, except explosives 1999-2000 (`link=none`).
  - 665 cells read by eye or completed from the other dates are flagged `resolved_by_check`, most of them in faded pages of 1999-2004 (paint, private security, toiletries, building-materials trade, vehicle rental).
  - Fuel stations avenant 2 (2006): the three grids first printed in JORT 6 had columns 9 to 12 out of order. They are replaced by the official correction in JORT 8 (27 January 2006, pp. 691-693).
  - Private clinics have two scales from 2005 (`staff_group` `clinics_excl_dialysis` and `dialysis_clinics`). Their wages include half a day's attendance allowance, as the tables' footnote says.
  - `seniority_printed` is empty in these grids: the row was not read.
- **Conventions of 1974-1977 and agreements of 1983-1987.** 72 agreements of 41 sectors (139 grids) and the textile monthly grid of 1983, all from the French whole issues listed in `jort_issues.csv`.
  - The 33 conventions of 1974-1977 (63 grids, 8,264 cells) were typed by eye (`read_from = "image"`). Nearly every row starts from a base wage and rises by an even step; the cells printed otherwise are kept
    (85 `misprint_confirmed`) and listed with the value the step would give in a comment above each grid. Where the machine could read the page, the two readings were compared cell by cell.
  - The 39 agreements of 1983-1987 (77 grids with textile, 10,168 cells) were machine-read, except vehicle dealers (heavy print) and part of private education, read by eye. Every cell on which the readers differed and every
    uneven row was looked at on the scan; 895 cells are flagged `resolved_by_check`, 89 `misprint_confirmed`, three are illegible.
  - Within a table the later wage is a smooth function of the earlier one: each 1983 grid was compared this way with the grids of 1974-1977 and 1988. The cells off the curve were looked at; all are misprints kept as printed or uneven raises.
  - 100 cells drawn at random were compared with the scan without seeing the typed value: 98 agree, one was too smudged and one crop showed the neighbouring cell.
  - Grids before 1981 have an empty `supplement_1981`; those of 1983-1987 leave the supplement out (`excluded`), so the 1974-77 and 1983 levels are not on the same footing: between them the state gave supplements outside the grids.
  - Leather, flour mills, paint, plastics and fuel stations print fractions of a millime: these cells have four or five decimals.
  - Row labels are those of the later grids where the rows are the same, not the French ones printed; paint office staff, printing category IV and private-education office staff keep their own.
  - Dates come from the articles: 1 May 1974 for metal construction, 1 June 1974 for most of the first conventions, 1 January 1983 for most first avenants. Building-materials industry, foundry and insurance are given as corrected in JORT 80 of 1976.
  - No grid is printed by the wood convention of 1977, press avenant 1 (1983: 10 dinars a month on every wage), bakeries avenant 1 (1983: a flat 26.199 dinars a month) and hotels avenant 2 (1985). The index-point tables of
    insurance (1976) and fuel stations (1975) are not wages and are left out, like the single wage of category 1 in toiletries (27 dinars in 1976, 58.091 in 1983).
- **Tables no later grid resembles.** 25 tables of 1996-1997 (bakeries by kind of bakery, nursery and primary-school staff, private clinics, medicine wholesalers, press, textile monthly and others)
  were given labels typed from the scan.
- **Labels are carried over.** Row labels, echelons, staff group and seniority are those of the typed grid with the same structure, not re-read. `seniority_printed`
  is filled only where the row was recognised; `table_title` is empty, `table_no` is the print order, and `jort_page` is missing where the page number was not read.
- **Some grids replace others.** Vehicle rental avenant 11 (2018) goes back to August 2016 with higher wages than avenant 10 (2017) set for December 2016. Both
  are kept; compare `approved`.
- **Printed as is.** The 1998 hourly grid of printing prints 0.917-0.986 for the lowest grade from echelon 2 on, below the 1997 grid: kept as printed. Same for wages out of line that a grid
  repeats at every date (plastics, beverages).
- **May not be complete.** A few printed tables may still be missing (e.g. press monthly 1999-2001, salt-works guards 2012), so an agreement can have fewer grids than it prints. The hourly
  tables of electrical and electronics are index numbers, not wages, and are left out. A comparison over time must hold the table fixed:
  the lowest wage of a sector can change because a table is missing.

### Typed by hand: textile, construction, banks

All were read from JORT issues fetched by `fetch_jort.py`, or from single texts fetched by `fetch_jort_text.py`.

| File | Grids | Period |
|---|---|---|
| `transcribed/history/textile.txt` | 37 hourly, 17 monthly | convention of 1974 to avenant 17 (2021-2022); monthly 1983 and 1996-2001 (machine-read) and from 2011 |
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
- **Single texts.** Textile avenants 13, 15 and 16 (JORT 90 of 2014, 66 of 2017, 11 of 2019) are in issues of 31 to 44 MB, too large
  to download. They were read in the PDFs the gazette's search page gives for each text (`fetch_jort_text.py`), which keep the
  gazette's pages. The French editions only announce them ("published in Arabic only").
- **Banks misprints carried forward.** Three cells of the May 2014 grid are wrong as printed (`misprint_confirmed`)
  and are raised by the same amounts in every later grid up to 2021: `عون خدمات;رئيسي` and `عون تتبع;3` at echelon 6
  (93 dinars too low) and `كاتب رئيسي;1` at echelon 12 (21 dinars too high).

### Missing

The textile monthly grids of 1974, 1988-1995 and 2002-2010. The alcoholic-beverages convention (signed 29 April 1975): later texts place it in JORT 58 of 2 September or 2 December 1975, but it is neither in that issue, in French or in Arabic, nor in the French issues 45, 46, 48 to 50, 52 to 54, 57, 60, 61, 63, 64, 80 and 87 of 1975. The dock workers' convention (JORT 57 of August 1975) and its avenant (JORT 34 of 1983) are a sector not covered here. Eight sectors found in 1996 have no agreement of 1993-1994 in the issues read (explosives, insurance, fuel stations, private education, road freight, travel agencies, wood and furniture, private clinics). The agreements of dock workers (ports) of 1996 and 1999 print no grid. No banks grid was published for
May 2008 to April 2012 (see below).

### Banks, May 2008 to April 2012

No grid was printed in the JORT for these years, so the data have none; grids are taken from the JORT only. The gazette's own index
(www.iort.gov.tn, advanced search, words `لأعوان البنوك`, titles and full text) lists no approval order between avenant 7
(17 January 2006) and the revised convention (17 February 2014). That order cites minutes of 31 July 2008 on revising the
convention, and no avenant. JORT 40 of 2012, whose French edition announces unnamed avenants, holds travel agencies and tourist
hotels only. The grid of May 2007 is thus the last one published before that of May 2012. Raises were agreed in between without being
published (the bank association's annual report for 2011, p. 32, mentions one), so it can understate the wages actually agreed.

## Allowances

`load_wages("allowances")` holds the allowances and bonuses (*primes*, *indemnités*) whose amount is printed in the text of
the agreements that supply the grids, plus five instruments without a grid (banks avenants 1 of 1989 and 2 of 1991, the wood
convention of 1977, press avenant 1 of 1983 and hotels avenant 2 of 1985): 5,256 amounts from 661 instruments in 53 sectors.
The other 116 instruments were read and print none; `csv/allowance_sources.csv` gives the reason for each.

| Agreements | Sectors read | Amounts |
|---|---|---|
| 1974-1987 | all 44 that had an agreement | 761 |
| 1988 to the one before the latest | all | 3,986 |
| the latest of each sector | all | 509 |

The amounts of 1974-1987 were typed from the page images, then each was searched for in the machine-read text of its page; the
59 not found there were read a second time on the scan. Two figures blurred in the French edition were settled with the Arabic one.

The amounts between 1988 and the latest agreement (3,840 in `middle.txt`, 598 agreements, 100 of which print none) were typed from the
text layer or the page images. Those on pages with a text layer were searched for in it; the ones it does not hold (printed
in words, or digits damaged) were confirmed on the page. The 1,999 amounts on scanned pages were compared with two OCR
readings: 1,887 are found there, and the other 112 were looked at again on the scan and all match. The OCR comparison shows that an
amount is printed on the page, not that it was given to the right group or date. Article headings that name an allowance were
searched for as well, to find articles left out. These checks led to two corrections (hotels, transport 2003; agricultural equipment
dealers, cash handling 1990).

A random sample of 300 of these 3,840 amounts (249 allowances) was then read blind on the page images by visual agents given only
the page, sector, article number and allowance name. They wrote down every group, date and amount of each allowance. All 300
amounts agree in value, staff group and printed date (no error in 300: the error rate is likely below about 1 %), and no missing
amount was found in the 249 allowances. Differences in layout were settled on the page or in `note` (totals printed beside their parts, full mark
scales, ceilings). Where the article prints no date, the readers could not always see the entry into force; for the
sampled amounts concerned, `effective_date` is also a date of the same agreement's wage grids. The sample does not test whether whole
articles were left out.

A second check used seven different readers, each on its own random sample of all 5,256 amounts:

| Reader | Amounts | Read as typed | Settled on the page | Wrong amounts |
|---|---|---|---|---|
| Vision model A | 120 | 117 | 3 | 0 |
| Vision model B | 120 | 115 | 5 | 0 |
| Vision model C | 120 | 114 | 6 | 0 |
| OCR engine (digits and Latin letters only) | 300 | 254 | 46 | 0 |
| Tesseract, `tessdata_best` models (Arabic and French) | 300 | 261 | 39 | 0 |
| PaddleOCR v5 (Arabic and Latin models) | 150 | 89 | 61 | 0 |
| EasyOCR (Arabic and Latin models) | 100 | 88 | 12 | 0 |

The amounts settled on the page were mostly on the next page, printed in words, or misread by the reader. The three vision models come from one
developer, so they may share weaknesses. The four OCR engines show only that a figure is on the page, not that it belongs to the right group or date. That is a weaker test: for the
last three, an amount taken from another record was also found on the page in about 3 cases of 10. PaddleOCR's Arabic
model drops most digits, so its Latin model read the Arabic lines too; many of its amounts still had to be settled on the page.

Each vision model also listed every allowance in 15 whole agreements of the 1988 to second-latest batch, to test for skipped articles:
none was missing in the 45. The 1974-1987 and latest agreements were not tested in this way.

The check found one kind of error, in the staff group and not in the amounts. Seven allowances of 1974-1983 were typed as `all` though the
article limits them to certain posts: dirt and risk in soap and oil refining (1975 and 1983), heat and cold in dairies (1983), and hardship in
foundries (1983). They are corrected. After the first case, the other risk, dirt, heat, cold and similar allowances typed as `all` were
read again. For cash handling, `all` means everyone who holds a cash box.

- **Not included:** severance pay, percentages for overtime, night work and holidays, raises of base wages (petroleum,
  insurance, private security), insurance cover, and allowances that an agreement names without an amount or leaves to the firm or a decree.
- **Absence is not zero.** An avenant restates only the articles it changes, so an allowance that it does not mention usually stays
  at the amount of an earlier one: carry the last amount forward. `n_allowance_amounts` in `agreements` is 0 where an agreement prints none.
- **Yearly bonuses set by a mark.** Many agreements of 1974-1987 pay a bonus that depends on a mark out of 20. Its lower and upper
  limits are typed (`year_end_bonus_minimum`, `year_end_bonus_maximum`) and the scale is in `note`. A bonus of a fixed size has a
  maximum only, and the note says so. "One month and one week" (paint) is typed in working days: 26 for a month, 6 for a week.
  "One month and 12 days" (travel agencies) is typed on a month of 30 days, because that sector's 1997 agreement equates a month and a half with 45 days.
- **Piece rates.** The salt works' bagging, harvest and ship-loading rates are not typed. Their interest per tonne is typed from 1988 on
  (`incentive`, `TND/tonne`), not for 1974-1987.
- **Decree amounts.** Some transport allowances include the amounts of decree 82-503 and others are paid on top of them.
  `note` says which where the article does. In textile they are on top until 2015 and inside from August 2016, so
  part of the jump from 39.000 to 46.640 for workers is not a raise: 46.640 is 1.06 x (39 + 5).
- **Units and types.** Most amounts are per month; check `unit`. `TND` alone is an amount paid once, `TND/child/year` a school
  allowance per child, `percent_of_wage` a share of the wage of the period, `percent_of_monthly_wage` a share of one month's wage. Types ending in `_increase` are additions, not levels;
  the instalments of banks avenant 2 add up. Banks bonuses printed as a percentage of the monthly wage are in months of wage, and `_maximum` types are ceilings.
- **Labels and dates.** Where an article prints no date, `effective_date` is the instrument's entry into force.

- **Misprints.** 17 amounts that fall over time or miss the common raise of their avenant are printed so; they are kept with
  `flag = "misprint_confirmed"`. `note` gives the likely amount where it is clear (private education 2005, 39.500 for 29.500).
- **One group, several names.** `staff_group` follows the article's wording, which changes between avenants; match groups before
  building a series.

Checks, all periods: 2,071 amounts are confirmed by the PDF's own text layer (`in_text_layer` is `yes`); 57 are not in it and were confirmed on the page
(`no`). 588 pairs of successive amounts from 2011 on follow one common factor or amount per avenant; the raises flagged in `flag`
and those of explosives (2025) and hotels (2018) do not, and are printed so.

In the latest agreements, textile, construction and banks, the 145 amounts covered by neither check were
re-read blind on the page images: all 145 amounts agree. The second reader gave four of them (banks, 1975) to other
grades, following the Arabic labels; the French edition of the same issue supports the grades kept here. The second reader found no
date printed on the page for 72 of the 145. The other scanned amounts of these files were read once and rest on the common-factor check.

## Wages before the collective agreements

From the decree of 4 September 1943 until the agreements of 1974-1977, the state set wages, trade by trade, in *règlements de salaires*
made binding by order and published in the JORT. `load_wages("early_wages")` holds what these texts, and the decrees and
orders on minimum, farm and fishing wages, print from 1956 to 1973: 1,285 amounts, typed by hand in `early_wages.py`.

| `series` | Amounts | What it is |
|---|---|---|
| `minimum_wage` | 13 | Lowest legal pay, outside farming (decrees 61-145, 65-561, 68-97) and in farming (1956-1971), by zone |
| `general_raise` | 7 | Raises decreed for every wage (1961, 1965, 1971) |
| `farm_premium`, `farm_relative_minimum` | 13, 3 | Percentages of the farm minimum, by skill, sex and age |
| `farm_occupation` | 424 | Minimum and average farm wages by job and region, orders of 1956, 1957, 1959 and 1960 (used to compute accident benefits) |
| `fishing_occupation` | 20 | The same for fishing, order of 17 January 1959 |
| `wage_regulation` | 382 | Minimum wages by job, in one trade and region: 29 texts of 1956-1961, and the market porters' texts of 1967 and 1970 (the latter in percent of the value sold) |
| `regulation_allowance` | 75 | Allowances printed in the same texts |
| `wage_scale` | 117 | Road transport, 1956: 13 scales by 9 seniority steps, an index and not an amount |
| `public_sector_scale` | 231 | Contract staff of the state radio and television (order of 23 December 1958 and decree 67-67, dinars a year), and manual workers of the state and public bodies (decree 73-385, 10 categories by 12 steps, dinars a month); practical-work instructors of the University of Tunis (decrees 62-160 and 67-21) and substitute primary teachers (decree 71-247) |

**Mind `rate_base`.** Regulations of 1956-57 (and a few additions of 1958) print rates on a "1944 base", to which the raises decreed from
14 March 1946 to 15 September 1955 must be added. They are not the wages paid. Regulations printed "à leur taux actuel" (porters in
1956, and the full regulations from 1958 on) give the wage in force. The two cannot be put in one series. Where a text says neither, the column reads `not stated`.

- 1 dinar = 1,000 francs (1958): amounts printed in francs are divided by 1,000.
- An addition (*additif*) prints only the jobs it adds or changes; the rest of the trade's scale is in older issues (1944-1955), not read here.
- In the shoe regulation of 1959 the text does not explain the employee columns "C" and "D"; they are kept as printed.
- Zones I and II: lower rates applied outside the main towns until 1968.
- Digits were checked on the page image for most tables; cement tiles, pharmacies, oil companies, distillers and the Sousse salt works were read
  in the machine-read text only, where it was clear. Misprints corrected by a later issue carry a note.
- The site files the issues of January-July 1957 (nos 1 to 46) under 101 and up: `pdf_file` has the site's number, `jort_no` the printed one.

- State manual workers, 1973: the daily and hourly tables are the monthly one divided by 26 and by 208, and are not typed. The gazette announces a list of jobs by category (annex 1) but does not print it.

Not typed: the piece rates of the 1961 handling regulation (JORT 2 of 1961, pp. 104-107); category 18 of the gas and electricity scale
(index points, JORT 40 of 17 May 1957, p. 584); the pay of career civil servants (index scales and
their allowances, such as decree 71-365, and the tobacco and match board, decree 71-464); the staff statutes of public offices (tourism, fisheries, Enfida, Souassi, electricity and gas), and those of national companies, which decrees of 1972 and 1973 approve without printing them; and
these texts, which only extend a regulation to another region or add a minor item:

| JORT | Text |
|---|---|
| 10, 31, 58, 69, 76, 90 of 1956 | Electrical fitting to Sfax, cinemas to Gabès; building in Gabès (travel, seniority); shoes to Gabès and cement tiles to Sfax; medical professions to Sfax, Gabès, Gafsa, Tozeur and Médenine; cinemas to Sfax; pharmacies to Sousse, Kairouan and Sbeïtla |
| 56, 78 of 1956 | Tailors to Sfax; bakeries, meal allowance of 20 francs, extended to the south; pharmacies to Sfax |
| 94, 100 of 1956; 3 of January 1957 | Cement and lime works, dust premium; building in Bizerte |
| 5, 7 of January 1957 | Cinemas to Bizerte, Béja and Souk-el-Arba; hotels, restaurants, cafés and bars of Sfax to Gabès and Médenine, 20 % lower outside the town of Gabès |
| 31, 33, 44 of August-December 1957 | Pastry makers, meal allowance of 20 francs; cinemas to Le Kef; soap works in Sfax, dirty-work premium and a ration of 1 kg of soap a month |
| 13, 56 of 1959 | Salt works and stevedoring to Sfax |
| 19 of 1970 | Decree 70-124: meal and dust premiums of brickworks, tile works and quarries, and the 1950 regulation of harbour works, from Tunis to Sousse; no amount printed |

Coverage: the contents pages of the 1956-1965 issues were searched for wage texts, those of 1966 and 1972-1973 too. For 1967-1971 the cover page, where the contents start, was read as well
(2026-12-27). The contents are machine-read, so an entry that was badly read can be missed. The site returns
no file for 30 numbers of 1957-1959: they are the second number of double issues (or, for no. 30 of 1959, a number no publication date is missing
for), filed under one number, so no issue is missing. Between 1962 and 1965 the only wage texts found are those above.

## Yearly panel

`build_panel.py` (run by `build.py`) turns the grids into `wage_panel`: one row per job and calendar year. A job is a row of a
sector's wage scale. 1,163 jobs, 53 sectors, 44,467 job-years, 42,227 with a wage. The civil service is left out.

**Following a job.** Rows are matched on their printed labels within a sector. Where a scale was reworded, split or merged, the row is
followed by hand in `panel_links.csv` (314 links with their reason; the size of the raise is the evidence). Hourly tables that
repeat a monthly one are used once. A grid replaced by a later agreement for the same date is dropped.

**Wage of a year.** Average by days of the wages in force, in dinars a month. Hourly wages are multiplied by 208 (48 hours a week) or
173.33 (40 hours), or by the hours the table states (metal construction goes from 48 to 42 hours between 2002 and 2004). Where the
agreement does not state the week, it is inferred from the size of the 1981-82 supplement in the 1993 grids (`hours_source`).

**The 1981-82 supplement.** Decree 81-437 gave 10 to 20 dinars a month from April 1981 according to the wage of March 1981, and
decree 82-501 added 20 dinars from February 1982. Grids up to 1992-1994 leave it out; the panel adds it (`supplement_added`). The
bracket comes from the January 1983 wage taken back to March 1981. Textile and knitwear print the 1994-1995 wages with and without
the supplement: the method gives the printed amount in 882 of 910 cells, and is one bracket off (about 2.5 dinars) in the others.
Where a job has no grid of 1983-1985 the bracket comes from a later wage and is less sure.

**1975-1982.** No grid was printed between 1977 and 1983, but the minimum-wage decrees of 1977 to 1980 raised every wage by the
same amount, and that of 1975 raised hourly wages. These raises are added to the last grid (`status = "decreed"`), with the minimum
wage as a floor. Test: these wages plus the raise of January 1983 (10 dinars, or 48 millimes an hour) should give the 1983 grid. For
sectors whose last grid dates from July to October 1976 entry wages do so exactly; over all 8,152 steps the median difference is
2.7 % and 92 % are within 10 %. Agreements of 1974-1975 miss some raises given before 1977, so the panel is a little low in
1976-1982 for them, and the jump of 1983 a little high. Steps further than 10 % off are left blank (`status = "gap"`).

**Gaps.** Between two grids more than three years apart, the years are a `gap` if an agreement in between is missing. A year in which
the last grid still applies is `carried`. The panel stops at each sector's last grid: 38 sectors have wages in 2024, 4 in 2025. The
5 % raises of 2026-2028 (decree 2026-68) are not applied beyond the printed grids.

**Minimum wage.** `smig_history.csv` holds every decree of 1974-2022, read in the gazette (`smig_texts.csv`, `jort_issues.csv`);
the monthly and hourly amounts agree with each other in every decree. The INS yearbooks were not used: their series counts the special allowance of
1989-1991 (24 millimes an hour) a second time from 1992 to 2008, and gives publication dates for some decrees that apply earlier.
`below_smig` marks the 518 job-years whose printed December wage is under the minimum wage, mostly 1986-1990, before a sector's next
raise; the minimum wage is then what is due.

**Prices.** `cpi.csv`: INS index from the yearbooks and www.ins.tn for 1996-2026 (2026 is the mean of February to October), World
Bank for 1983-1995 and its archived edition of April 1992 for 1970-1982. The series are joined where they overlap. The archived
edition matches the INS table of linked bases for 1970-1977 (+44.9 % in both) and is 1 % lower for 1977-1983.

**Checks.** No December wage falls from one year to the next. 3,000 December entry wages drawn at random, among those that
need no supplement, all equal a printed cell of the grid in force. The lowest textile grade equals the minimum wage in every year from 1974 to 1985.

## Pay and productivity

`productivity/build_productivity.py` (run by `build.py`) sets pay against output per worker: `pay_productivity` for the country, by year
(1991-2025), and `sector_productivity` for 13 sectors (2015-2025).

| Input | Source |
|---|---|
| `national_accounts.csv` | INS, *Les comptes de la nation*, nine volumes: value added, compensation of employees and GDP by institutional sector (2001-2025) and by sector (2015-2025). Each value has its PDF and page. Of the volumes that print a year, the latest downloaded one is used; 2015-2017 are kept in both bases |
| `wdi_tunisia.csv` | World Bank, World Development Indicators, update of 16 December 2026: GDP, and the ILO estimates of the labour force, unemployment and the share of employees |
| `ilo_employment.csv` | ILOSTAT (Tunisia's labour force surveys of 2019, 2022 and 2023): employed people, and employees in 2019, by two-digit ISIC division |
| `ilo_labour_share_tunisia.csv`, `labour_share_countries_2022.csv` | ILOSTAT labour income share (SDG 10.4.1) and World Bank output per worker, 176 countries in 2022, to place Tunisia; `obs_status` I: imputed by the ILO, M: another method than the country's own data |

**Labour share.** Compensation of employees (employers' social contributions included) ÷ value added. The adjusted share divides it by the
share of employees in employment, that is, it counts the self-employed at an employee's pay. In agriculture, trade and transport 41 to 60 %
of workers are self-employed and the adjusted share there says little.

**What to be careful with**

- Three accounting bases: 1983 (2001-2005, value added at factor cost), 1997 (2006-2014) and 2015. In 2015-2017 the 1997 base gives a labour
  share within 2 % of the 2015 one, but in 2006 it gives one 10 % lower than the 1983 base.
- By sector, only base 2015 is used: before it, the pay of most sectors rises by one same percentage each year, so INS seems to have shared
  out a total by formula.
- In the 2018 column of the pay table five manufacturing values are printed on the wrong line; they are put back (`note`).
- Pay jumps in 2023 in hotels (+48 %) and trade (+27 %), and falls in transport (-7 %), which looks like a change of source or method.
- The survey of 2021 on the ILO site is of another kind (5.4 million employed instead of 3.4) and is not used.
- `agreed_entry_wage_index` follows jobs present in both 2019 and the year. Food, for example, has no agreed wage in tobacco; finance is insurance alone.
- A labour share says how income is split, not whether workers are paid their marginal product: that needs data on firms.

**Figures** (`figures/`): `sector_1` to `sector_4` and `pay_vs_productivity` (`pay_productivity.py`), `wages_vs_inflation`, `wage_inequality`,
`structural_shifts`, and `bargaining/` (six black-and-white plots on bargaining and inequality, by `bargaining.py`)
`grids/` (eight on the wage grids themselves: categories, seniority steps, kind of raise, by `grids.py`), and `patterns/` (eight on the shape of inequality, by `patterns.py`; `household_gini.csv` is the INS index of total household spending;
the World Bank series is not used: its 2005 value (37.7) is the INS index of consumption, its 2010 value (38.5) that of total
spending, and its 2015 value (32.8) neither INS figure for total spending (36.5), so its fall of 5.7 points in 2010-2015 is 2.0 on one INS definition), and `revolution/` (seven on the years around 2011, by `revolution.py`: trend projection, placebo years, event study, and a synthetic control
of the labour share against 65 countries from `labour_share_by_country.csv`), and `revolution_grids/` (eight on the same question inside the wage grids, by
`revolution_grids.py`: rows and steps of one grid, last round before against first round after, placebo rounds, exposure to low pay) and
`event_study/` (nine event-study plots of the same cells, with and without the earlier trend, by `event_study.py`), and `bargaining_table/` (two on
who signs and on the central accords, by `bargaining_table.py`, and two on the raise of 2011 as a copy of that of 2008, by `copy_of_2008.py`). `cells_2008_2011.py` writes the raises of each followed cell, with its federation, for the regressions of the paper. They use the shipped Parquet tables. `structural_breaks.py` prints the dates of the breaks, with their tests.

## Output tables

`load_wages("wage_grids")` has one row per printed cell:

| Column | Meaning |
|---|---|
| `sector`, `page_id` | Sector code and paie-tunisie page id (join to `sectors`) |
| `instrument`, `avenant`, `signed`, `approved`, `jort_no`, `jort_date`, `lang` | The legal instrument the grid belongs to |
| `table_no`, `table_title` | Printed table number (with an `h`/`m` suffix where one printed table mixing hourly and monthly rows was split in two) and heading |
| `effective_date` | Date the grid applies from |
| `pay_basis`, `unit` | `hourly` (TND/hour), `monthly` (TND/month) or `daily` (TND/day) |
| `regime_hours` | 48 or 40 where the table states the weekly regime |
| `staff_group` | Where a table is printed for one group: `execution`, `maitrise`, `cadres`, or a sector-specific code (staff body, product line, enterprise size) |
| `category`, `subcategory`, `row_order` | Row as printed (e.g. `III`, `2`) and its position |
| `echelon`, `seniority_printed`, `seniority_years` | Column: echelon as printed, and the cumulative seniority (الأقدمية) printed under it (a number or a range) |
| `years_in_echelon_printed` | Years to spend in the echelon (مدة البقاء بالدرجة), where the table prints it |
| `value` | Base wage in Tunisian dinars (3 decimals; 4 for a few bakery wages printed to half a millime) |
| `flag` | `not_printed`, `illegible`, `misprint_confirmed` or `resolved_by_check` (see Verification) |
| `read_from` | `image` (typed from the scan), `text_layer` (copied from a digital PDF) or `ocr` (machine-read from the scan) |
| `pdf_file`, `pdf_page`, `jort_page` | Where the cell is printed |
| `supplement_1981` | `included` / `excluded`: whether the wages contain the 1981-82 supplement, from the table's footnote |

Wages in the recent grids generally include the *indemnité complémentaire provisoire*
(decrees 81-437 and 82-501), as the tables' footnotes say, and grids before 1993-1994 do not (see above and knitwear 1993); allowances (transport,
attendance, bonuses) are paid on top; those with a printed amount are in the `allowances` table.

## Caveats

- The history starts in 1974-1977 for 36 sectors, in 1983-1987 for 8 (alcoholic beverages, wood, vehicle dealers, vehicle rental, glass, medicine wholesalers, private education, agricultural equipment), in 1989 for private security, in 1996 for road freight and travel agencies, in 1999 for electrical, in 2002 for kindergartens and in 2013-14 for two others; two (civil service, lawyers' clerks) have one agreement only, private clinics start in 1996 and stop in 2019, and medicine wholesalers stop in 2010. Allowances are typed for every agreement read.
- Grid minima are floors by category and seniority, not actual earnings.
- Category labels are typed as printed (Roman or Arabic numerals, Arabic job titles), so
  they are comparable within a sector, not across sectors.
- Where a table does not say whether it is hourly or monthly, the basis was inferred
  from the amounts; the sector file's header comment says so.
- Some PDFs are not the expected document: the private-clinics and dialysis-clinics pages
  link health-insurance (CNAM) conventions and the agriculture page links the 2015
  framework agreement, none with a grid; the cafés-restaurants page links an undated
  French reprint, replaced here by the JORT original (n° 93 of 20 November 2009, avenant 9); the lawyers' clerks grid is the 2014 convention itself.
- The pages for the *Convention collective cadre*, the *grandes surfaces*,
  *distributeurs de médicaments* and the bank-wage increase link no PDF with a grid.
- Cells flagged `resolved_by_check` (4,020) are damaged in the JORT and were settled from the other grids or the other language edition;
  drop them to keep only digits read directly.
