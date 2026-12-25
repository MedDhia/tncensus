# Transcribing a sector's wage grids

How the wage grids of the sectoral collective agreements (conventions collectives
sectorielles) are typed from the official gazette (JORT) scans into
`transcribed/<sector>.txt`. The format reference is the docstring of
`extract_wages.py`; the worked example is `transcribed/textile.txt`.

## Sources

`sources.csv` lists, for every sector page of paie-tunisie.com, the PDF it links as
"Cliquez ici pour charger le document": normally the JORT pages of the latest
ministerial arrêté approving an avenant (amendment) to the sector's convention,
with the wage tables (جداول الأجور) printed as scanned images at the end. The PDFs are
in `cache/pdf/` (git-ignored; `python3 -I fetch.py` downloads anything missing).

Some PDFs are not that: a whole convention, a French version, a different document
(the salt-works page links a file named "marine-marchande"), or a document with no
wage grid at all. Say so in the file's header comment and in your report; transcribe
only wage grids (base wage by category and echelon / seniority). Allowances
(primes, indemnités) in the avenant's text go into `transcribed/allowances/`, in the format given
in the docstring of `extract_allowances.py`.

## Reading the pages

```bash
cd data-raw/wages
pdftotext -layout cache/pdf/<file>.pdf - | less           # arrêté text: dates, avenant number, which table applies when
python3 -I render.py <file>.pdf <page> --width 900          # whole page, to see the layout and rotation
python3 -I render.py <file>.pdf <page> --rot 90 --box 0.06 0.40 0.50 0.75 --width 1800   # zoomed crop
```

- Landscape tables are printed sideways and the rotation alternates between pages:
  try `--rot 90`, and `--rot 270` if the result is upside down.
- `--box x0 y0 x1 y1` crops the *rotated* page in fractions. Crop so that a box holds
  about 8-12 columns; zoom further (smaller box, `--width 2000`) on any cell you are
  unsure of. Overlap neighbouring crops by one column so nothing is skipped.
- Arabic tables run right to left: echelon 0 is the rightmost column. Type values in
  the order of `cols:` (ascending echelon), i.e. right-to-left on the page.
- Numbers are printed `2,850` or `1 019,410`: type `2.850`, `1019.410` (always three
  decimals as printed; no thousands separator).
- If the PDF has a genuine text layer for the table (check `pdftotext -layout`), you
  may copy from it and mark the grid `text: all`, but compare every row with the image.
  Otherwise read the image and mark `img: all`.

## What to write

One `@agreement` line per legal instrument (normally one per file), then one `@grid`
per printed table:

- `table=` the table number as printed (جدول عدد n); if unnumbered, number them in page order.
- `basis=` hourly (بالساعة), monthly (بالشهر), daily (باليوم).
- `effective=` the date the table applies from (يقع العمل به بداية من ...), YYYY-MM-DD.
- `regime=48` or `regime=40` only if the table says which weekly regime it is for.
- `group=` only if the table is for one staff group: `execution` (أعوان التنفيذ /
  agents d'exécution), `maitrise` (أعوان التسيير / agents de maîtrise), `cadres` (الإطارات).
- `title:` the table heading as printed; `note:` each printed footnote.
- `cols:` echelon numbers as printed (درجة); if the columns are something else
  (seniority years, a single amount per category), write their headings as tokens.
- `seniority:` the seniority printed under each echelon (الأقدمية), `|`-separated,
  `-` where blank.
- Row label: the category as printed, `;` then the sub-category if any
  (`III;2`). Roman numerals in ASCII (`IV`), Arabic-Indic digits as ASCII digits,
  Arabic text labels as printed. A category that spans several sub-category rows is
  repeated on each row.
- Cells: number, `-` if the cell is empty / not applicable, `?` if illegible after zooming.
  `~` after a number is set only by the coordinator after blind verification (see README.md).

## Rules

1. **Never copy or compute a value.** Every cell is typed from its own scan. Grids of
   successive years are linked by a common factor and check C3 will tell you what a cell
   "should" be: use that only to know where to look again. When a check fails, re-read
   both cells on the scans at higher zoom and correct whichever you misread. If the print
   itself is inconsistent, keep the printed value, add `*` to it, and explain in a `#` comment.
2. Run `python3 -I extract_wages.py check <sector>` after each table. Finish with 0 failures
   (or only `*`-confirmed misprints), and look at every C4 warning.
3. Append each finished table to the file as you go, so an interruption loses nothing.
4. Touch only your own `transcribed/<sector>.txt` files. Do not edit `extract_wages.py`,
   other sectors' files, `sources.csv` or anything outside `data-raw/wages/`; do not run git.
   If the format cannot express something, describe it in your report instead.
5. Put the agreement facts in the `@agreement` line from the arrêté's text: avenant number,
   signature date (الممضى بتاريخ), approval date (arrêté date), JORT issue number and date.
   Leave a key out rather than guess.

## Report (per sector)

PDF identity (what the document is, dates, JORT issue); tables found and transcribed,
with effective dates, basis and size; total cells; check results (C3 comparisons,
failures, warnings and what you concluded); every `?` and `*` cell; anything the format
could not express; pages with no grid.
