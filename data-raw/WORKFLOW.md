# How the historical tables are made: technical workflow

This document describes how the colonial-era tables behind
`load_colonial_census()` are produced: from a scanned page on Gallica to a
Parquet file in the package. It is meant for anyone who has to add a table,
add an edition or audit a value.

Contents:

1. Glossary
2. Sources and image access
3. Repository layout and script inventory
4. The pipeline, step by step
5. The transcription format, in full
6. The shared library (`yb_tables.py`)
7. Checks
8. Rules across editions
9. Verification
10. From CSV to package
11. Output schema and the R side
12. The place-name crosswalk
13. Chapter-specific notes
14. Working with parallel agents
15. Checklists
16. Troubleshooting and lessons learned
17. Status and next steps

Related files:

- `data-raw/colonial_census/SPEC.md`: columns, flags and validation rules for every table.
- `data-raw/yearbook_demography/SPEC_ADDENDUM.md`: rules specific to the yearbooks.
- `data-raw/yearbook_demography/EDITIONS.md`: editions and their view ranges.
- `data-raw/yearbook_other_chapters/CHAPTERS.md`: chapter view ranges for each edition, and the work plan.
- `data-raw/SOURCES.md`: every source volume, with link, size and status.
- `data-raw/bnf_gallica_README.md`: the whole-volume downloader.

---

## 1. Glossary

| Term | Meaning |
|---|---|
| **Edition** (`sgt1927` …) | One annual issue of the *Statistique générale de la Tunisie*. Several editions can be bound in one Gallica volume. |
| **Ark** | The Gallica/BnF identifier of a scanned volume, e.g. `bpt6k91056510`. |
| **View** (`f123`) | The position of an image in a Gallica volume, starting at 1. A page is identified by (ark, view). |
| **Page** | The page number printed on the page itself. It is stored too, but cannot be used to fetch an image. |
| **Spread** | A table printed across two facing pages. Typically the even view carries the row labels and the first years, the odd view the remaining years and the averages. |
| **Gutter** | The binding fold between the two pages of a spread. The column printed in it is often cut or blurred. |
| **»** | The printed sign for nil. It is stored as 0. |
| **Néant** | "None", printed instead of a table or box. |
| **TOTAUX / Total / à reporter** | Printed totals and carry-forward lines. They are used for checking, not stored. |
| **Moyenne des années** | Printed averages over five or ten years. They are used for checking, not stored. |
| **Contrôle civil** | The colonial administrative district (about 20 of them, mapped to 23 canonical units). |
| **Caïdat / Cheikhat** | Indigenous administrative units: the caïdat (governed by a caïd) is subdivided into cheikhats (governed by a cheikh). |
| **Rule 4 / Rule 5** | The selection rules across editions (§8). |

---

## 2. Sources and image access

### 2.1 Volumes in use

| Code | Document | Ark |
|---|---|---|
| `eur1906` | 1906 census of the European civilian population | `bd6t53563851` |
| `ind1931` | 1931 census of the indigenous (Muslim and Jewish) population | `bpt6k994559s` |
| `sgt1922`, `sgt1923`, `sgt1924` | *Statistique générale de la Tunisie* | `bpt6k9105649x` (1,471 views) |
| `sgt1925`, `sgt1926` | idem | `bpt6k9105650k` (1,061 views) |
| `sgt1927`, `sgt1928` | idem | `bpt6k91056510` (1,057 views) |
| `sgt1929`, `sgt1930` | idem | `bpt6k9105652d` (1,071 views) |
| `sgt1935` | idem | `bpt6k9105653t` (340 views) |
| `sgt1936` | idem | `bpt6k91056547` (212 views) |
| `sgt1939` | idem | `bpt6k9105739w` (190 views) |

The edition-to-ark map is `EDITIONS` in `yearbook_other_chapters/yb_tables.py`.
Its order (`ORDER`) defines which edition is the "latest".

### 2.2 Page images: `hires.py`

`gallica.bnf.fr` sits behind Cloudflare and refuses scripted access, so
everything goes through the BnF IIIF Image API gateway:

```
https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{ark}/f{view}/info.json                (size of the page)
https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{ark}/f{view}/{x},{y},{w},{h}/{w},/0/default.jpg (one region)
```

A whole-page request (`full/max`) is capped at half the native size. A region
request that names its output width explicitly is served at native size.
`data-raw/yearbook_demography/hires.py` relies on this:

```python
import sys; sys.path.insert(0, "data-raw/yearbook_demography")
import hires
from PIL import Image
p = hires.page("bpt6k91056510", 447)   # -> Path of a cached PNG, about 1850 x 2830 px
im = Image.open(p)
im.crop((0, int(im.height*.5), im.width, int(im.height*.8))).resize((im.width//2, int(im.height*.3)//2)).save("crop.png")
```

- `page()` fetches the page as 900 × 900 tiles, stitches them, and caches the
  result as `data-raw/bnf_gallica/hires/<ark>_fNNNN.png`. The cache is
  git-ignored and holds about 15 GB.
- `_get()` retries up to 6 times.
- Crop and zoom the area around the cell, 1.5–12×. For a gutter column, look
  at both facing views.

### 2.3 OCR

Gallica's word-level OCR for each view (served by the same IIIF gateway as annotations; see `colonial_census/ocr.py`) is used to:

- find tables and chapter boundaries, by searching for headings;
- pick out cells to re-read, where the OCR and the transcription differ.

It is never the source of a value. In older transcriptions, a section without
`img: all` was drafted from the OCR and then checked; cells read on the image
where the OCR differs are marked `!` (`ocr_corrected`).

### 2.4 bnsp.insee.fr volumes (not yet used)

Each volume downloads as a single PDF:

```bash
curl -L -o vol.pdf "https://www.bnsp.insee.fr/ark:/12148/<ark>.pdf"
```

This was tested from the cloud session: the 1913 volume, 13 MB, came through as
a valid PDF. Most volumes are 150–600 MB, above GitHub's 100 MB file limit, so
they go into a git-ignored cache folder and are never committed. Pages are then
rasterised for reading, for example with `pdftoppm -r 300`.

---

## 3. Repository layout and script inventory

```
data-raw/
  SOURCES.md  WORKFLOW.md  refresh_counts.py
  bnf_gallica_download.py  bnf_gallica_README.md  bnf_gallica_sources.csv
  bnf_gallica/                      image cache (git-ignored)
  colonial_census/                  the 1906 and 1931 census volumes, plus the shared index and build
    SPEC.md  tables.csv  build.py  codebook.py  CODEBOOK.md
    place_crosswalk.py  place_crosswalk.R  place_crosswalk.csv
    extract_eur1906_*.py  extract_ind1931_*.py  ocr.py  transcribed/  csv/
  yearbook_demography/              Démographie chapter and the census tables reprinted in the yearbooks
    SPEC_ADDENDUM.md  EDITIONS.md  hires.py
    extract_cens1921.py  extract_cens1926_a.py  extract_cens1926_b_1931_1936.py
    extract_vital.py  extract_expulsions_naturalisations.py  transcribed/  csv/
  yearbook_health_education/        health and public instruction
    extract_health_population.py  extract_health_finance.py
    extract_education_summary.py  extract_education_schools.py  STATUS.md  transcribed/  csv/
  yearbook_other_chapters/          every other chapter
    CHAPTERS.md  yb_tables.py  extract_<chapter>.py  transcribed/  csv/
inst/extdata/colonial/              shipped Parquet files (one per table, plus index.parquet)
R/colonial_census.R                 colonial_census_tables(), load_colonial_census()
tests/testthat/test-colonial-census.R
```

### 3.1 Yearbook chapters: scripts and tables

| Prefix | Script(s) in `yearbook_other_chapters/` | Tables | Editions |
|---|---|---|---|
| `communes_` | `extract_communes.py` | 19 | all 12 |
| `justice_` | `extract_justice.py` | 17 | all 12 |
| `prisons_` | `extract_prisons.py` | 9 | all 12 |
| `property_` | `extract_property.py` | 13 | all 12 |
| `posts_` | `extract_posts.py`, `extract_posts_exchange.py` | 7 | all 12 |
| `publicworks_` | `extract_publicworks.py` | 12 | all 12 |
| `finance_` | `extract_finance.py`, `extract_finance_achour.py`, `extract_finance_canoun.py` | 15 | all 12 |
| `agriculture_` | `extract_agriculture.py` | 14 | all 12 |
| `colonisation_` | `extract_colonisation.py` | 16 | all 12 |
| `mutuality_` | `extract_mutuality.py` | 7 | all 12 |
| `labour_` | `extract_labour.py` | 15 | 1922–1939 |
| `research_` | `extract_research.py` | 11 | all 12 |
| `meteo_` | `extract_meteo.py` | 8 | 1922–1930, 1935, 1936 (none printed in 1939) |
| `commerce_` | `extract_commerce.py` | 22 | 1922–1927 so far |

Other groups:

- **Demography** (`vital_`, `naturalisations_`, `recruitment_`, `expulsions_`,
  `foreigners_`, `cens1921_`–`cens1936_`): 52 tables, in `yearbook_demography/`.
- **Health and education** (`health_`, `education_`): 51 tables, in
  `yearbook_health_education/`.
- **The two census volumes** (`eur1906_`, `ind1931_`): 39 tables, in
  `colonial_census/`.

Every script has two modes:

- `python3 -I extract_X.py check`: runs the checks and prints the summary, writes nothing.
- `python3 -I extract_X.py build`: also writes the CSVs, notes and validation JSON.

Run the scripts from their own folder or by full path. Always use `-I`
(isolated mode), so that no stray module in the current folder is imported.

---

## 4. The pipeline, step by step

```
 1 survey       page through the chapter in every edition  -> csv/<chapter>_survey.md, CHAPTERS.md
 2 transcribe   read each cell on zoomed crops               -> transcribed/<chapter>_<ed>.txt
 3 check        extract_<chapter>.py check                   -> failures listed per table
 4 resolve      re-read every failure; fix typing / document misprints (comments above the section)
 5 select       rule 4 / rule 5 across editions; pass-overs, flags
 6 build        extract_<chapter>.py build                   -> csv/<table>.csv, .md, <chapter>_validation.json
 7 verify       independent agent: blind sample + failures (large tables)
 8 register     row in colonial_census/tables.csv
 9 package      refresh_counts.py -> Parquet, codebook, crosswalk, counts; README; roxygen; tests; R CMD check
10 commit       specific paths only; push; pull request
```

**Step 1, survey.** For each edition, find the first and last view of the
chapter. Confirm both on the image: the automatic detection from OCR headings
is noisy, and chapter numbers change between editions. List every table it
contains, with its views, columns, years and units. Note what changes between
editions:

- new or renamed lines;
- a different year in the gutter;
- tables that appear or disappear.

The survey file is the map that later agents follow.

**Step 2, transcribe.** Type one file per chapter and edition (§5), page by
page, appending as you go.

**Steps 3–4, check and resolve.** Every failed check is re-read on the image.
If the transcription was wrong, fix it. If the page itself is inconsistent,
keep the printed value and write a `#` comment above the section saying which
cells were re-read and what the page prints.

**Steps 5–6, select and build.** See §8 and §10.

---

## 5. The transcription format, in full

Defined in `yb_tables.py`; the module docstring is the reference. Real example
(`commerce_sgt1922.txt`):

```
@product_trade view=326 page=302 group=live_animals measure=quantity
img: all
cols: 1913 1914 1915 1916
Espèce chevaline;Tête;import | 359 169 18 45
Espèce chevaline;Tête;export | 382 683 232 283
Espèce mulassière;Tête;import | 2028 943 53 46
```

| Element | Syntax | Notes |
|---|---|---|
| Comment | `# …` | Explanations of failed checks, readings, doubts. Kept in the file permanently. |
| Section header | `@<table> view=N page=P key=value key="a b"` | `<table>` is the section type the script knows. Any extra keys (`group=`, `product=`, `flow=`, `country=`, `years=` …) become section attributes. |
| Image marker | `img: all` | Every cell of the section was read on the image. Otherwise free text says what rests on the OCR. |
| Columns | `cols: c1 c2 …` | Column headings, usually years. `A1913-1917` marks a printed average column. |
| Row identity | `check: tot = a + b - c` | Optional; checked on every line of the section. |
| Data line | `<label> \| v1 v2 …` | Label as printed, or a code. Some tables pack several fields into the label with `;` (product;unit;flow). |
| Text line | `<label> \|\| text ;; text` | For tables of text, such as hearing schedules or agreement lists. |

**Cell tokens:**

| Token | Meaning | Value | Flag |
|---|---|---|---|
| `1234`, `12.50` | Number. A `.` goes only before decimals or centimes; no thousands separator. | Decimal | |
| `0` | Printed `»` (nil). Type `0`: the parser rejects `»`. | 0 | |
| `?` | Illegible | NA | `illegible` |
| `-` | Nothing printed, or not applicable | NA | `not_applicable` |
| `123!` | Read on the image where the OCR differs | 123 | `ocr_corrected` |

**Chapter-specific extensions**, parsed by the chapter's own script:

| Chapter | Extension | Meaning |
|---|---|---|
| Meteorology | `12d` | Value derived from a printed total (`derived_from_totals`) |
| Meteorology | `printed#implied` | Confirmed misprint: the printed value is stored, the implied value is noted |
| Meteorology | `na` | A word printed instead of a figure |
| Meteorology | `#d …` / `#t …` lines | Agricultural-year rainfall means; sgt1922 temperature statistics |
| School lists | `?` in a count | Derived from row totals (`derived_from_totals`) |

**Conventions:**

- Write French labels exactly as printed, accents included.
- Write place names in the period spelling (`Souk-el-Arba`, `Medjez-el-Bab`).
- Correct OCR errors in labels, never the printed spelling.
- Only type what is printed. Leave a gutter cell as `?` even when a total would
  give it. Derivation is decided in the script's configuration, where it is
  flagged and documented.

---

## 6. The shared library (`yb_tables.py`)

| Name | What it does |
|---|---|
| `EDITIONS`, `ORDER` | Edition → ark; chronological order of the editions. |
| `COMMON` | `census, table_id, gallica_ark, source_page, gallica_view, year`: the columns every yearbook CSV starts with. |
| `Cell(raw)` | Parses one token into `.value` (Decimal or None) and `.flag`. |
| `parse(path, ed)` | Reads a transcription file into a list of sections: dicts with `table`, `ed`, `ark`, `view`, `page`, the header attributes, `cols`, and `rows` (each row has a `label` and `cells`, a dict from column to `Cell`). |
| `years_of(sec)`, `is_total(label)`, `v(sec, label, col)`, `ssum(vals)`, `where(sec)` | Small helpers: years of a section, total-line test, cell lookup, sum ignoring NA, "edition p.N (fN)" for messages. |
| `Checks` | Collects checks per table: `eq(topic, what, got, printed, tol=0)` counts one check, and records a failure if \|got − printed\| > tol. Missing values skip the check. |
| `check_col_totals(chk, topic, sec, …)` | Every column's lines against the section's total line. |
| `check_row(chk, topic, sec, target, parts, …)` | A row identity such as `tot = a + b`. |
| `select_latest(recs, key_dims)` | Rule 4: one record per key, from the latest edition; returns `(kept, compared, diffs)`. |
| `fmt_val`, `fmt_views` | Number and view-list formatting for the notes. |
| `write_csv(name, cols, rows)` | Writes `csv/<name>.csv` (UTF-8). |
| `write_notes(name, chapter_fr, script, rows, cols, coldoc, title_fr, title_en, paras, checks_n, fails, compared, diffs, coverage, selection, units)` | Writes the `.md` notes file (§10.1). |
| `coverage_lines(secs)` | "Transcribed: edition views …" lines for the notes. |
| `write_validation(path, d)` | Writes the chapter's validation JSON. |

`extract_commerce.py` adds `select_legible(recs, key, table)`, rule 4 with two
refinements:

1. An illegible printing gives way to the latest **legible** one.
2. A printing listed in `PASS_OVER` for that table gives way to the latest other
   printing. It is still compared, and listed among the differences.

---

## 7. Checks

Every script checks everything the page allows. Typical checks:

| Check | Example |
|---|---|
| Column totals | Lines of a column = `Total` / `TOTAUX` / `à reporter`. |
| Row totals | Columns of a line = its total column. |
| Identities | balance = import − export; production + campaign = remaining. |
| Printed averages | `Moyenne des années 1913-1917` = mean of the five years. Tolerance 1, because averages are rounded. |
| Cross-table | A country box TOTAL = the product's quantity line; the by-country table's TOTAUX = the trade-by-country line. |
| Continuity | Closing stock of a year = opening stock of the next (warehouses); "previous year" figures = the earlier edition (school lists). |
| Cross-source | Yearbook census tables against the census volumes; wine stocks against the agriculture chapter's production. |

The `check` summary line, one per table:

```
commerce_product_trade: 3504 rows, 2473 checks, 432 failed, 5183 compared, 14 diffs, 4 flagged
```

| Field | Meaning |
|---|---|
| rows | Rows stored |
| checks | Checks run |
| failed | Checks that failed |
| compared | Printings compared across editions |
| diffs | Compared printings that differ from the stored one |
| flagged | Stored rows with a flag |

**A failure is not an error to remove.** Each one ends in exactly one of three
states:

1. **Mis-typed:** the transcription is corrected.
2. **Printed so:** the cells were re-read and the page prints them so. Documented
   in the comment and the notes.
3. **Located misprint:** two checks point to the same cell. The printed value is
   kept and flagged `total_mismatch`, or the printing is passed over (§8).

The notes list every failed check with its explanation, or with "recurs
unchanged in another edition's independent printing".

---

## 8. Rules across editions

The yearbooks reprint the same figures edition after edition. That gives
several independent printings of most numbers, and the method exploits it.

| Situation | Rule | Implementation |
|---|---|---|
| Census table reprinted by several editions | Extract **one** copy (the earliest legible); compare every cell with every reprint. | SPEC_ADDENDUM rule 3; `cens*` scripts |
| Yearly series in overlapping windows (1913–1922, 1914–1923 …) | **Rule 4:** each year stored once, from the **latest** edition printing it legibly; every other printing compared, differences listed. | `select_latest`, `select_legible` |
| Table printed once per edition (lists, budgets of the year, etc.) | **Rule 5:** keep every edition. | separate `census` values |
| Latest printing is a proven misprint | Pass it over; the next legible printing is stored. | `PASS_OVER` (commerce), `OW_SKIP` (oil and wine), with the evidence as the value |
| Latest printing corrects an earlier one | Store it, flag `reprint_corrected`. | `CUS_REPRINT`, `YR_REPRINT`, `CP_REPRINT`, `_prefer` |
| Line printed on the wrong row | Store it on its true row, flag `row_realigned`. | e.g. `OW_REALIGN` (1925–27 wine stocks) |
| Single misprinted cell located by two checks | Keep it as printed, flag `total_mismatch`. | `*_MISPRINTS` sets per table |
| Gutter cell solvable from printed totals | Store the derived value, flag `derived_from_totals`. | `PT_DERIVED`, meteorology `d` |
| The same cell misprinted in every reprint | Flag it in every edition, so the flag survives when a later edition becomes the stored one. | Misprint sets keyed by edition |

**What counts as proof that a printing is a misprint.** At least one of:

- it fails an identity or total that another printing passes;
- it is a lone outlier against several identical independent printings;
- an independent table (for example the country boxes against the quantity line)
  agrees with the other printing.

Where the evidence does not decide, keep rule 4 and say so in the notes.

**The hard rule:** never copy a value from one edition's file into another's.
Each edition is typed from its own scans, so that the comparison stays
independent. Another edition may only point to a cell to re-read.

**Allowed flags**, the only ones `build.py` and the tests accept:

| Flag | Meaning |
|---|---|
| `""` | No flag |
| `ocr_corrected` | Read on the image where the Gallica OCR differs |
| `illegible` | Value cannot be read; stored NA |
| `total_mismatch` | Kept as printed; the totals show it is wrong |
| `derived_from_totals` | Hidden or cut cell, solved from printed totals |
| `not_applicable` | Nothing printed, or the question does not apply; stored NA |
| `reprint_corrected` | Taken from a later edition's correction |
| `row_realigned` | Printed on the wrong line; stored on its true row |

---

## 9. Verification

Self-checking catches most errors, but not a mis-typed cell that no total
covers, nor a confident misreading. Large or high-failure transcriptions are
therefore verified by a second agent who did not type them:

1. **Blind sample:**
   - Draw 80 random stored, non-zero cells from the built CSV, with a fixed
     seed. Write only view, product or line, column and year to a file, with no
     values.
   - The verifier reads each cell from the scan first, then compares it with
     the file.
   - Report the agreement rate and every mismatch.
2. **Failing checks:**
   - Re-read every cell involved in each failure: the years, the printed
     average, the countries, the TOTAL and the matching line.
   - Look for systematic errors: a shifted column, exchanged lines, an average
     typed as a sum, a misread gutter column, or several averages off by the
     same amount, which points to one wrong year cell.
3. **The `?` cells:** retry them on stronger zooms or on the facing view.
4. **Report:**
   - the agreement rate (x/80) and every mismatch;
   - the failures resolved as mis-typed vs printed, with each correction as
     view, line, column, old → new;
   - any systematic pattern found;
   - the counts before and after.

Results so far for the principal-products tables:

| Edition | Blind sample | Cells corrected |
|---|---|---|
| sgt1922 | 60/60 | 3 |
| sgt1923 | 80/80 | 2 |
| sgt1924 | 80/80 | 0 |

In each case every remaining failure was shown to be printed.

---

## 10. From CSV to package

### 10.1 The notes file (`csv/<table>.md`)

Written by `write_notes`. Lines 1 and 3 are fixed, because `tables.csv` takes its
titles from them:

```
# Commerce des principaux produits : importation et exportation par année solaire (quantité ; valeur en francs)

*Trade in the principal products: imports and exports by calendar year (quantity; value in francs).*

Source: … editions sgt1922, sgt1923, sgt1924. Source gallica.bnf.fr / Ministère des Affaires étrangères.
Pages and views of the stored values: …
```

It then contains:

- each column's meaning;
- units and value type;
- the printed footnotes, translated;
- the selection rule;
- explanatory paragraphs on misprints and pass-overs;
- the check counts;
- every failed check;
- every difference between editions;
- the coverage, i.e. which views were transcribed.

### 10.2 Register the table

Append a row to `data-raw/colonial_census/tables.csv`:

```
table,census,table_id,title_fr,title_en,pages,value_type
commerce_product_trade,sgt,principal_products_ab,<line 1 without "# ">,<line 3 without * and final .>,by edition,mixed
```

- **`census`:** `eur1906`, `ind1931` or `sgt`. Rows of an `sgt` table carry the
  edition in their own `census` column.
- **`table_id`:** the distinct `table_id` values of the CSV, separated by `;`.
- **`value_type`:** one of `count`, `percent`, `rate`, `francs`, `hectares`,
  `millimetres`, `celsius` or `mixed`. Use `mixed` when a `measure` column
  distinguishes units.

### 10.3 Rebuild: `python3 data-raw/refresh_counts.py`

It runs, in order:

1. **`colonial_census/build.py`.** For every row of `tables.csv` it finds exactly
   one `<table>.csv` in the four `csv/` folders, then:
   - checks the required columns (`census, table_id, source_page, gallica_view, value, flag`);
   - checks that every flag is in the allowed set;
   - for `sgt` tables, checks that every row's `census` starts with `sgt` and
     that `gallica_ark` exists;
   - converts the integer columns (`year`, `census_year`, …);
   - turns empty strings into NA;
   - stores `value` as Int64 when every value is whole;
   - writes `inst/extdata/colonial/<table>.parquet` (Zstandard, plain string
     columns) and `index.parquet` (the index plus `gallica_ark` and `n_rows`);
   - deletes any stale Parquet file that no longer has an index row.
2. **`colonial_census/codebook.py`**, which writes `CODEBOOK.md`.
3. **`place_crosswalk.py`, then `place_crosswalk.R`**, which write
   `data/colonial_place_crosswalk.rda` (§12).
4. **Counts:** it rewrites the counts quoted in the docs with exact regular
   expressions, failing loudly if a pattern is not found:
   - in `README.md`: tables, cells, crosswalk size, links;
   - in `R/data.R`;
   - in `DESCRIPTION`;
   - in `man/tncensus-package.Rd`.

It prints `tables values crosswalk linked coords`, for example
`327 434324 2501 1559 1536`.

### 10.4 README, documentation, tests, check

```bash
# 1. update the group's row in README.md (number of tables, values, description)
# 2. regenerate help pages without letting roxygen rewrite three files:
cp DESCRIPTION NAMESPACE man/tncensus-package.Rd /tmp/bak/
Rscript -e 'roxygen2::roxygenise()'
cp /tmp/bak/DESCRIPTION /tmp/bak/NAMESPACE . && cp /tmp/bak/tncensus-package.Rd man/
# 3. install and run the colonial tests
R CMD INSTALL .
Rscript -e 'library(testthat); library(tncensus); test_file("tests/testthat/test-colonial-census.R")'
# 4. full check from a copy without data-raw (the 15 GB cache would stall R CMD build)
S=$(mktemp -d); mkdir $S/tncensus
tar --exclude=./data-raw --exclude=./.git -cf - . | (cd $S/tncensus && tar xf -)
cd $S && R CMD build tncensus && _R_CHECK_FORCE_SUGGESTS_=false R CMD check --no-manual tncensus_*.tar.gz
```

The expected result is 0 errors, 0 warnings and 3 NOTEs, the same as on `main`:

- `sf` unavailable;
- installed size;
- non-ASCII data.

### 10.5 Commit

Commit only specific paths:

- transcriptions, scripts, CSVs and notes;
- `tables.csv`, `CODEBOOK.md` and the crosswalk;
- the Parquet files;
- `README.md`, `DESCRIPTION` and `man/`.

Never commit the image cache, downloaded PDFs or a script that another agent is
still editing. Commit unfinished transcriptions separately, as "WIP" commits.
The build ignores them until their edition is enabled. Push, then open or
update the pull request.

---

## 11. Output schema and the R side

One row per printed cell. Example (`commerce_product_trade`):

| Column | Example | Meaning |
|---|---|---|
| `census` | `sgt1922` | Edition the value is taken from |
| `table_id` | `principal_products_ab` | Printed table or part |
| `gallica_ark` | `bpt6k9105649x` | Volume |
| `source_page` | `302` | Printed page |
| `gallica_view` | `326` | View, so the cell can be checked on the scan |
| `year` | `1913` | Year of the figure |
| dimensions | `product_group = live_animals`, `product = espece_chevaline`, `flow = import`, `measure = quantity`, `unit = Tête` | English codes |
| `*_fr` | `Espèce chevaline`, `Importation` | Label as printed |
| `value` | `359` | Number, or NA |
| `flag` | empty | §8 |

Geography columns, when present, run from coarse to fine: `controle_civil`,
`annexe`, `caidat`, `cheikhat`, `locality`, `commune`, spelled as printed.

In R:

```r
library(tncensus)
idx <- colonial_census_tables()          # table, census, table_id, title_fr, title_en, value_type, gallica_ark, n_rows
pt  <- load_colonial_census("commerce_product_trade")
subset(pt, product == "huile_d_olive" & flow == "export" & measure == "value")
```

The tests (`tests/testthat/test-colonial-census.R`) require that:

- the index lists exactly the shipped files;
- every table loads with its index row count and the common columns;
- `sgt` rows carry an `sgtYYYY` code and `gallica_ark`;
- flags are in the allowed set;
- unknown table names are rejected;
- the crosswalk covers every printed place name, with at most 23 canonical
  contrôles.

---

## 12. The place-name crosswalk

`place_crosswalk.py` collects every place name printed in every table (about
2,500). It gives each name:

- a canonical spelling;
- its contrôle civil and caïdat;
- where possible, a link to `historical_geonames`.

1. **Contrôle spellings.** These go through the `CONTROLE` dictionary: 57
   printed spellings map to 23 units, and the military territories are unified.
   A new spelling raises a `KeyError` until it is added. A spelling that would
   create a 24th unit breaks a test. Decide which existing unit it belongs to,
   and add a `CONTROLE_NOTE` if needed. For example, Gabès-Zarzis maps to Gabès.
2. **Matching.** Names are normalised (case, accents, transliteration variants
   such as ou/u, dj/j, kh/k, ch/sh), then matched exactly, optionally after
   stripping a qualifier such as "(Ville)". The match is narrowed by caïdat or
   contrôle. There is no fuzzy matching.
3. **Outcomes:**
   - `exact` or `qualifier_stripped`: linked;
   - `ambiguous`: several candidates remain;
   - `conflict`: the only candidate lies in another contrôle; not linked;
   - `none`: no match.

---

## 13. Chapter-specific notes

- **Census tables reprinted in the yearbooks** (`cens1921`–`cens1936`): one copy
  each, compared cell by cell with every reprint, and checked against the census
  volumes. For example, the 1931 contrôle table agrees with the 1931 volume in
  260 of 260 cells.
- **School lists** (`education_schools`, 1922–1930): every school in every
  edition. Each edition's "previous year" column was checked against the
  earlier edition's own figures, all the way from 1923 to 1930.
- **Finance:** budget cells were partly checked against the OCR only, and the
  notes say where.
- **Meteorology:**
  - What × means changes between editions. `X_RAIN_NOT_MEASURED` lists the
    editions where it means "rain not measured" (1922, 1923 and 1925–1928).
  - The agricultural-means pages of sgt1923 and sgt1925 sit at an offset
    (`AGMEANS_VIEW_OFFSET`).
  - `IN_PROGRESS` keeps unfinished editions out of the build.
- **Commerce:**
  - `EDITIONS_DONE`, `CHAPTER_VIEWS`, `CP_DONE` and `PT_DONE` enable
    editions and sections.
  - The principal-products section of sgt1923 and sgt1924 lies at sgt1922's
    views +490 and +994 (`PT_OFFSET`).
  - New line codes per edition go into `EXPORT_ROWS`, `SHIP_FLAG`,
    `WH_PRODUCT` and similar dictionaries.
  - Misprint sets: `CAT_MISPRINTS`, `ORG_MISPRINTS`, `CTY_MISPRINTS`,
    `NAV_MISPRINTS`, `FLAG_MISPRINTS`, `CUS_MISPRINTS`, `PT_MISPRINTS`, …
  - Pass-overs: `PASS_OVER`. Reprint corrections: `*_REPRINT`.
  - Wine stocks of 1925–1927 are realigned (`OW_REALIGN`).
- **Text tables** (justice hearing schedules, 1939 collective agreements): the
  text is kept in columns. `value` is a count supported by the text: the number
  of hearings, or 1 per listed agreement.

---

## 14. Working with parallel agents

Large chapters are split between agents that work at the same time, with strict
file ownership.

| Role | Owns | Never touches |
|---|---|---|
| Transcription agent | one `transcribed/<chapter>_<edition>.txt` (append only) | script, CSVs, other editions' files, git |
| Script owner (one at a time) | `extract_<chapter>.py`, `csv/<chapter>_*`, notes paragraphs | the sections being transcribed |
| Verification agent | the sections it verifies | everything else |
| Coordinator (main session) | wiring editions into the script, `tables.csv`, package files, git | an agent's files while it works |

**How agents work:**

- Each agent tests on a scratch copy of the repository (without
  `data-raw/bnf_gallica`), with its own edition enabled there.
- It appends each finished page as it goes, so that an interruption (a usage
  limit, a container restart) loses nothing.
- On resuming, it re-reads its file first, so that no page is duplicated or
  skipped.

**What every brief states:**

- volume, ark, views and the reference format file;
- the no-copying rule;
- allowed flags and tokens (`»` → `0`);
- which files it may and may not touch, and who else is working;
- how to test (the scratch copy and its switches);
- what it must report:
  - coverage and section count;
  - check counts and failures, with conclusions;
  - every `?` cell;
  - layout differences;
  - configuration the script owner must add.

**Coordinator's review before integrating:**

- read the report;
- run `check` on the real repository;
- confirm that the rows of other tables are unchanged;
- look at each difference between editions;
- order a verification agent for large or high-failure tables.

---

## 15. Checklists

### 15.1 Add a table to an existing chapter
- [ ] Survey: views in every edition, columns, years, units, footnotes.
- [ ] Transcribe every edition (`img: all`), with comments for doubts.
- [ ] Add the section type, records, checks and notes paragraphs to the script.
- [ ] `check`: every failure re-read and resolved; misprints flagged or passed over, with evidence.
- [ ] `build`; rows of the other tables unchanged.
- [ ] Verification agent if the table is large or many checks fail.
- [ ] Row in `tables.csv`; `refresh_counts.py`; README row.
- [ ] roxygen (with the three backups), install, tests, `R CMD check`.
- [ ] Commit specific paths; push; pull request.

### 15.2 Add an edition to a chapter already built
- [ ] Confirm the chapter's views (`CHAPTERS.md`).
- [ ] Transcribe from that edition's scans only.
- [ ] Add new line codes and labels to the script's dictionaries; harmonise codes (the same printed label gets the same code).
- [ ] Enable the edition (`EDITIONS_DONE` / `*_DONE`).
- [ ] Review every new failure and every new difference; extend misprint flags to reprints; pass over proven misprints.
- [ ] Update the notes: edition lists, "N editions", stale sentences.

### 15.3 Add a new source volume (e.g. a bnsp edition)
- [ ] Download to a git-ignored cache; record it in `SOURCES.md` (status: used).
- [ ] Add it to `EDITIONS.md` and `CHAPTERS.md`, and to `EDITIONS`/`ORDER` in `yb_tables.py` (its place in `ORDER` decides rule 4).
- [ ] Image access: rasterise the PDF pages, or add a loader next to `hires.page()`.
- [ ] Then follow 15.2 for each chapter.

---

## 16. Troubleshooting and lessons learned

| Problem | Cause | Fix |
|---|---|---|
| `R CMD build` hangs | It copies the 15 GB image cache | Build from a tar copy without `data-raw` (§10.4). |
| `KeyError` in `place_crosswalk.py` | New contrôle spelling | Add it to `CONTROLE`. Map it to an existing unit, so the count stays at 23 or fewer. |
| Parser error on `»` | `Cell` accepts only numbers, `?` and `-` | Type `0`. |
| `KeyError` on a line code during `build` | A new edition prints a line the dictionaries lack, or uses a code another edition spells differently | Add the code, or harmonise it with the existing one (codes only, never values). |
| A build picks up a half-typed transcription | Edition enabled too early | Keep it out of `EDITIONS_DONE` / `IN_PROGRESS`; `git checkout HEAD --` the CSVs before integrating other tables. |
| Flags disappear after adding an edition | Misprint sets keyed only by the old editions; a later edition now supplies the year | Extend the sets to every edition that reprints the misprint. |
| Rule 4 stores a wrong value | The latest edition misprints it | Prove it (§8), then add a `PASS_OVER` entry with the evidence. |
| An agent copied values from another edition | Breaks the independence of the comparison | Have a fresh agent retype the affected pages from the scans. |
| Flags set automatically by a script | Unconfirmed `ocr_corrected` flags | Re-check each one and keep only the confirmed ones. |
| A table has no numeric value column | Text-only table | Ship a count the text supports (1 per entry, the number of hearings), or keep it in `data-raw`. |
| Counts in the docs disagree | Hand-edited numbers | Always run `refresh_counts.py`, and quote the counts it prints. |
| A pull request merges before the last pushes | The merge happened while work continued on the branch | Check `git diff origin/main HEAD` after a merge, and open a new pull request for what remains. |

---

## 17. Status and next steps

**Package:** 327 tables, 434,324 values. Every chapter of the 12 editions is
done, except commerce for 1928, 1929, 1930, 1935, 1936 and 1939.

**Sources still to use** (all listed in `SOURCES.md`):

- the other *Statistique générale* years: 1913–1921, 1931–1934, 1937 and 1938;
- the 1940–1956 *Annuaires*;
- the *Documents statistiques sur le commerce* (1907–1955);
- the INS yearbooks (2001–2021).

**Suggested order:**

1. commerce for 1928–1939, which completes the 12 editions;
2. *Statistique générale* 1931–1934, 1937 and 1938, which fill gaps inside the
   existing series;
3. 1913–1921;
4. the 1940–1956 *Annuaires*, which bridge the 1946 and 1956 censuses.
