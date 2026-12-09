# How the historical tables are made: technical workflow

This document explains how the colonial-era tables behind `load_colonial_census()`
are produced: from a scanned page on Gallica to a Parquet file in the package. It
covers the sources, the transcription format, the validation rules, the build
scripts, the multi-agent working method and the release steps. It complements
three other files:

- `data-raw/colonial_census/SPEC.md`: columns, flags and validation rules for every table.
- `data-raw/yearbook_demography/SPEC_ADDENDUM.md`: extra rules for the yearbooks (editions, reprints, overlapping years).
- `data-raw/SOURCES.md`: every source volume, with its link, size and status (used / not used).

---

## 1. Sources

### 1.1 Volumes in use

| Code | Document | Gallica ark |
|---|---|---|
| `eur1906` | 1906 census of the European civilian population | `bd6t53563851` |
| `ind1931` | 1931 census of the indigenous (Muslim and Jewish) population | `bpt6k994559s` |
| `sgt1922`–`sgt1924` | *Statistique générale de la Tunisie*, 1922–1924 (one volume) | `bpt6k9105649x` |
| `sgt1925`–`sgt1926` | idem, 1925–1926 | `bpt6k9105650k` |
| `sgt1927`–`sgt1928` | idem, 1927–1928 | `bpt6k91056510` |
| `sgt1929`–`sgt1930` | idem, 1929–1930 | `bpt6k9105652d` |
| `sgt1935` | idem, 1935 | `bpt6k9105653t` |
| `sgt1936` | idem, 1936 | `bpt6k91056547` |
| `sgt1939` | idem, 1939 | `bpt6k9105739w` |

Several yearbook editions are bound in one Gallica volume, so a page is
identified by the pair (ark, view), never by the view alone.
`data-raw/yearbook_demography/EDITIONS.md` gives the view range of each edition.
`data-raw/yearbook_other_chapters/CHAPTERS.md` gives the view range of each
chapter in each edition.

### 1.2 Getting page images

`gallica.bnf.fr` refuses scripted access, so everything goes through the BnF IIIF
gateway `openapi.bnf.fr`.

- **Full-resolution page images.** A whole-page request (`full/max`) is capped
  at half the native size. A region request with an explicit width is served at
  native size. `data-raw/yearbook_demography/hires.py` uses this: `page(ark, view)`
  fetches 900 × 900-pixel tiles, stitches them into one PNG, and caches it in
  `data-raw/bnf_gallica/hires/`. That folder is git-ignored and holds about 15 GB.
- **Whole volumes as PDF.** `data-raw/bnf_gallica_download.py` builds one PDF
  per volume. Native resolution is the default; `--resolution half` gives a
  faster, half-size version. See `data-raw/bnf_gallica_README.md`.
- **OCR.** Gallica's own OCR text is downloaded per view. It is used only to
  locate tables and as a cross-check, never as the source of a value.
- **bnsp.insee.fr volumes** (the sources still to use, listed in `SOURCES.md`)
  download as a single PDF from `https://www.bnsp.insee.fr/ark:/12148/<ark>.pdf`.
  They are 150–600 MB each, over GitHub's 100 MB file limit, so they go into a
  git-ignored cache and are never committed.

**Reading a cell:** crop the stitched page with PIL around the cell and zoom it
1.5–12×. Gutter (binding) columns often need the facing view or a strong zoom.
The image is the ground truth.

---

## 2. Repository layout

```
data-raw/
  SOURCES.md                      every source volume and its status
  WORKFLOW.md                     this file
  refresh_counts.py               rebuild all Parquet files and rewrite the counts in the docs
  bnf_gallica_download.py         whole-volume downloader (IIIF)
  bnf_gallica/                    image cache (git-ignored)
  colonial_census/
    SPEC.md                       column, flag and validation rules
    tables.csv                    INDEX of every package table
    build.py                      CSV -> inst/extdata/colonial/*.parquet + index.parquet
    codebook.py                   generates CODEBOOK.md
    place_crosswalk.py / .R       place-name crosswalk -> data/colonial_place_crosswalk.rda
    extract_eur1906_*.py, extract_ind1931_*.py, transcribed/, csv/
  yearbook_demography/            Démographie chapter and reprinted census tables
    SPEC_ADDENDUM.md, EDITIONS.md, hires.py, extract_*.py, transcribed/, csv/
  yearbook_health_education/      health and public-instruction chapters
  yearbook_other_chapters/        all other chapters (communes ... commerce, meteorology)
    CHAPTERS.md                   chapter view ranges by edition, and the work plan
    yb_tables.py                  shared parser, checks and writers
    extract_<chapter>.py          one builder per chapter (build | check)
    transcribed/<chapter>_<edition>.txt
    csv/<prefix>_<table>.csv, .md, <chapter>_validation.json, <chapter>_survey.md
inst/extdata/colonial/            shipped Parquet files (one per table, plus index.parquet)
R/colonial_census.R               load_colonial_census(), colonial_census_tables()
tests/testthat/test-colonial-census.R
```

---

## 3. The pipeline for one table

```
Gallica scan --(hires.py)--> page PNG --(read on zoomed crops)--> transcribed/<chapter>_<ed>.txt
     --(extract_<chapter>.py build)--> csv/<table>.csv + .md + validation.json
     --(tables.csv row)--> build.py --> inst/extdata/colonial/<table>.parquet
     --> load_colonial_census("<table>")
```

### 3.1 Survey

Before typing anything, page through the chapter in every edition. Record in
`csv/<chapter>_survey.md` which tables appear, on which views, with which
columns and years, and how they change between editions: renamed lines, new
lines, the column that falls in the gutter. Confirm the first and last view of
the chapter on the image itself.

### 3.2 Transcription format

The format is defined in `yb_tables.py`, and its header comment is the
reference. One text file per chapter and edition, made of sections:

```
# free comment (explanations of every failed check go here, above the section)
@<table> view=<gallica view> page=<printed page> key=value key2="value with spaces"
img: all                          every cell of the section was read on the image
cols: 1921 1922 1923 Total        column headings
check: tot = a + b - c            optional identity checked on each line
<label> | v1 v2 v3 v4             one printed line, label as printed (or a code)
<label> || text ;; text           text table: cells separated by ';;'
```

**Cell tokens**

| Token | Meaning | Stored as |
|---|---|---|
| `1234`, `12.50` | value; `.` before decimals or centimes, no thousands separator | value |
| `0` | printed `»` (nil) | 0 |
| `?` | illegible | NA, flag `illegible` |
| `-` | nothing printed / not applicable | NA, flag `not_applicable` |
| `123!` | read on the image where the Gallica OCR differs | value, flag `ocr_corrected` |

Some chapters add their own markers, documented in each script:

- **Meteorology:**
  - `d` suffix: a value derived from a printed total;
  - `printed#implied`: a confirmed misprint;
  - `na`: a word printed instead of a figure;
  - `#d` / `#t` lines: agricultural-year rainfall means and the sgt1922 temperature statistics.
- **School lists:** `?` for a cell derived from row totals.

Write `»` as `0`; the parser rejects `»`.

### 3.3 Extraction script

Each `extract_<chapter>.py` follows the same pattern, using the helpers in
`yb_tables.py`:

1. `parse(path, ed)` reads the transcription into sections of `Cell`s.
2. **Checks** (`Checks`, `check_col_totals`, `check_row`):
   - every printed row total, column total, carry-forward ("à reporter") and grand total;
   - every printed average, against the mean of the years it covers;
   - cross-table identities, for example a country box TOTAL against the
     quantity line, or a balance = import − export.

   Each failure is recorded with its edition, page, view, cell and both values.
3. **Records:** one row per printed cell, with the common columns `census`
   (edition), `table_id`, `gallica_ark`, `source_page`, `gallica_view`, `year`,
   then dimension codes with `_fr` labels as printed, then `value` and `flag`.
4. **Selection across editions** (§4).
5. **Writers:**
   - `write_csv`;
   - `write_notes`, the `.md` notes file: French and English titles, pages
     and views, column meanings, units, translated footnotes, the selection
     rule, the number of checks, every failed check with its explanation, and
     every difference between editions;
   - `write_validation`, the JSON summary.

`python3 -I extract_X.py check` runs the checks and prints a summary line per
table:

```
commerce_product_trade: 3504 rows, 2473 checks, 432 failed, 5183 compared, 14 diffs, 4 flagged
```

`build` does the same and writes the files. Editions not yet finished are kept
out with a per-script list (`EDITIONS_DONE`, `IN_PROGRESS`, `PT_DONE`, `CP_DONE`
…), so a half-typed transcription never reaches the CSVs.

### 3.4 Notes file conventions

- **Line 1:** `# <French title>`. **Line 3:** `*<English title>.*`. `tables.csv`
  takes its titles from these two lines.
- Say what each column means, the unit, and the `value_type`: one of `count`,
  `percent`, `rate`, `francs`, `hectares`, `millimetres`, `celsius` or `mixed`.
- Each failed check is either explained (re-read on the scan, printed so; or a
  misprint located by two checks) or shown to recur unchanged in another
  edition's independent printing.

---

## 4. Rules for multiple editions

The yearbooks reprint the same figures edition after edition, so every value can
be checked against several independent printings.

| Situation | Rule |
|---|---|
| Census table reprinted in several editions | Extract **one** copy (the earliest legible) and compare every cell with every reprint (SPEC_ADDENDUM rule 3). |
| Yearly series printed in overlapping windows (e.g. 1913–1922, 1914–1923 …) | **Rule 4:** store each year once, from the **latest** edition that prints it legibly (the most revised); compare every other printing and list the differences in the notes. Implemented by `select_latest` / `select_legible`. |
| Table printed once per edition (e.g. naturalisations, school lists) | **Rule 5:** keep every edition, distinguished by `census`. |
| Latest printing shown to be a misprint | Pass it over (`PASS_OVER` in `extract_commerce.py`, `OW_SKIP` for oil and wine), with the evidence written next to the entry and in the notes. The next legible printing is stored, and the passed-over printing is still compared and listed. |
| Latest printing corrects an earlier one | Store it and flag it `reprint_corrected`. |
| Line printed on the wrong row (e.g. the 1925–27 wine stocks) | Store it on its true row, flag `row_realigned`, and list each case. |
| Single misprinted cell, confirmed by two checks | Keep the printed value and flag it `total_mismatch` (the `*_MISPRINTS` sets). |
| Cell hidden in the binding but solvable from printed totals | Store the derived value, flag `derived_from_totals`, and explain how. |

**The hard rule:** never copy a value from one edition's file into another's.
Each edition is typed from its own scans, so the comparison stays independent.
Another edition may only point to a cell to re-read.

**Allowed flags:** `''`, `ocr_corrected`, `illegible`, `total_mismatch`,
`derived_from_totals`, `not_applicable`, `reprint_corrected`, `row_realigned`.
`build.py` rejects any other value.

---

## 5. Validation and verification

1. **Mechanical checks** (§3.3) on every table. Printed subtotals and totals are
   used for checking, not stored, unless they carry information that summing
   cannot recover.
2. **Re-reading every failure:** each failing check is re-read on zoomed crops,
   then either corrected (a typing error) or documented as printed.
3. **Independent verification** for large or high-failure transcriptions: a
   second agent, who did not type the table,
   - reads a **blind sample**: 80 random stored cells, listed without their
     values (written to the scratchpad), are read from the scan first and only
     then compared with the file;
   - re-reads every failing check, looking for systematic errors (a shifted
     column, swapped lines, an average typed as a sum, a misread gutter);
   - reports the agreement rate and each correction.

   Examples: principal products 1922 60/60, 1923 80/80 and 1924 80/80.
4. **Cross-source checks.** For example:
   - the 1926 and 1931 yearbook census tables against the 1931 census volume;
   - the wine stocks against the agriculture chapter's wine production;
   - the commerce country boxes against the trade-by-country table.

---

## 6. From CSV to package

1. **Register the table:** append a row to `data-raw/colonial_census/tables.csv`:

   ```
   table,census,table_id,title_fr,title_en,pages,value_type
   commerce_product_trade,sgt,principal_products_ab,<line 1 of .md without "# ">,<line 3 without * and final .>,by edition,mixed
   ```

   Rows with `census = sgt` carry the edition in each data row.
2. **Rebuild everything:** `python3 data-raw/refresh_counts.py`. It runs, in
   order:
   - `build.py`: every CSV in the four `csv/` folders goes to
     `inst/extdata/colonial/<table>.parquet` (Zstandard) and `index.parquet`.
     It checks the required columns and allowed flags.
   - `codebook.py`, which writes `CODEBOOK.md`.
   - `place_crosswalk.py` and `place_crosswalk.R`: every printed place name
     gets a canonical spelling, contrôle civil and caïdat, plus an
     unambiguous `historical_geonames` link. New contrôle spellings must be
     added to `CONTROLE` (at most 23 canonical contrôles, a test enforces
     this). The result is `data/colonial_place_crosswalk.rda`.
   - It then rewrites the table, cell and link counts quoted in `README.md`,
     `R/data.R`, `DESCRIPTION` and `man/tncensus-package.Rd`.

   It prints `tables values crosswalk linked coords`.
3. **README:** update the row of the table's group (number of tables, values,
   description).
4. **Documentation:** back up `DESCRIPTION`, `NAMESPACE` and
   `man/tncensus-package.Rd`, run `roxygen2::roxygenise()`, then restore the
   three backups (roxygen would otherwise rewrite them).
5. **Install and test:**

   ```bash
   R CMD INSTALL .
   Rscript -e 'library(testthat); library(tncensus); test_file("tests/testthat/test-colonial-census.R")'
   ```

6. **Full check.** Build from a copy without `data-raw`, because the 15 GB image
   cache would otherwise stall `R CMD build`:

   ```bash
   S=$(mktemp -d); mkdir $S/tncensus
   tar --exclude=./data-raw --exclude=./.git -cf - . | (cd $S/tncensus && tar xf -)
   cd $S && R CMD build tncensus && _R_CHECK_FORCE_SUGGESTS_=false R CMD check --no-manual tncensus_*.tar.gz
   ```

   Expected: 0 errors, 0 warnings, 3 NOTEs (`sf` unavailable, installed size,
   non-ASCII data), the same as on `main`.
7. **Commit only specific paths:** the transcriptions, scripts, CSVs and notes,
   `tables.csv`, the Parquet files and the docs. Never commit the image cache
   or downloaded PDFs. Push, then open or update the pull request.

---

## 7. Working method with parallel agents

Large chapters are split between agents that work at the same time, with strict
file ownership:

- **Transcription agents:**
  - own one file: `transcribed/<chapter>_<edition>.txt`, appended to only;
  - test on a scratch copy of the repository, with their edition enabled there;
  - never edit the extraction script, a CSV or git;
  - work page by page, appending each finished page, so that an interruption
    (a usage limit, a restart) loses nothing;
  - on resuming, check the file first, so that no page is duplicated or skipped.
- **Script owner** (one at a time): owns `extract_<chapter>.py` and the CSVs,
  writes the configuration (codes, labels, misprint sets, pass-overs), and
  writes the notes paragraphs.
- **Verification agents:** see §5.3. They edit only the sections they verify.
- **Coordinator** (the main session):
  - wires finished editions into the script;
  - compares the overlapping printings;
  - integrates into the package (§6);
  - commits finished or reviewed work, and work-in-progress transcriptions
    separately;
  - never commits a script or CSV that an agent is still editing.

Every agent brief states:

- the arks, views and format;
- the rule against copying between editions;
- the allowed flags;
- the files it may touch;
- the report it must return: coverage, checks, failures with conclusions, `?`
  cells, and configuration for the script owner.

---

## 8. Status (December 2026)

- **Package:** 327 tables, 434,324 values. All chapters of the 12 editions are
  done, except commerce for 1928, 1929, 1930, 1935, 1936 and 1939.
- **Still to use:** the other *Statistique générale* years, the 1940–1956
  *Annuaires*, the *Documents statistiques sur le commerce* (1907–1955) and the
  INS yearbooks (2001–2021). All are listed with links in `SOURCES.md`.
- **Suggested next steps:**
  1. *Statistique générale* 1931–1934, 1937 and 1938, which fill gaps inside
     the existing series;
  2. 1913–1921;
  3. the 1940–1956 *Annuaires*.

  Download each bnsp volume to a git-ignored cache (for example
  `data-raw/bnsp/`), add it to `EDITIONS.md` and `CHAPTERS.md`, extend
  `EDITIONS` in `yb_tables.py`, then follow §3–§6.
