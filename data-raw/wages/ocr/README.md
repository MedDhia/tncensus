# Machine reading of the earlier agreements (1974-2025)

These scripts read the wage tables of the single texts that the gazette's search page serves as PDFs
(`index_jort_texts.py`, listed with size and SHA-256 in `../jort_texts.csv`) and write
`../transcribed/history/<sector>.txt` with the marker `ocr: all` (`text: all` for the digital issues of
2011-2015, copied from the PDF's text layer). They are kept as a record of what was done: they were run in the order
below from a working folder outside the repository, which holds the page images and intermediate files, and
use the PDFs in `../cache/`.

| Step | Scripts | What it does |
|---|---|---|
| 1 | `harvest.py`, `train.py` | Train a small digit reader on cells of the grids typed by hand, whose values are known |
| 2 | `pages.py`, `grid.py`, `ocr.py`, `tl.py`, `heads.py`, `meta.py` | Find the table on each page, cut its cells, read each cell twice: PP-OCR and the reader of step 1; read the headings |
| 3 | `match.py`, `asm2.py`, `relat.py` | Recognise each table: it must be a common factor, or a common amount per row, away from a grid of the same sector already known. That gives its row labels, pay basis and staff group |
| 4 | `dates.py`, `final.py` | Effective dates from the headings, put in order of the wage level; doubtful ones confirmed on the page |
| 5 | `cellfix.py`, `doubt.py`, `apply.py`, `odd.py`, `odd2.py`, `tight.py` | Settle the cells: see below |
| 6 | `docmeta.py`, `chain.py`, `jort2.py`, `meta3.py` | Signature and approval dates; issue number and date from the footer of the pages |
| 7 | `sen.py`, `gen.py`, `c3x.py` | Write the transcription files; mark printed misprints and uneven raises |

`decisions/` holds everything settled by eye or by rule: `eye.json` (values read on the scan, key
`page:first row|row|column`), `auto.json` (readings completed from the neighbouring grids), `resolved.json` (cells
the scan cannot settle), `fix*.json` (dates and tables), `jd.json` (issue dates).

## How a cell is settled

Every cell is compared with the same cell in up to five grids before and after it.

1. Both readers agree: the reading is kept. If no neighbour supports it, it is looked at on the scan when it stands out from its row.
2. They differ: the reading that the neighbours support wins; without support, the cell was read by eye.
3. A few long numbers were cut by the cell border or merged with the next cell: the value expected from the neighbours is kept only if
   the digits read are part of it, and the cell is flagged `resolved_by_check`.

So a misprint in a clean scan is kept as printed (both readers see it), but in a faint cell a misprint of one or two
digits may have been replaced by the regular value.

## How good it is

- **Against the typed grids.** Ten of the texts had already been typed by hand: 13,486 cells, 29 differences, all in one faint scan
  (salt works, avenant 16). Of the ten, only the typed version is in the data. The typed grids were also among the neighbours used in rule 2, so
  the test is fully independent only for the cells of rule 1.
- **By eye.** 296 cells drawn at random from the scanned tables were compared with the scan: one was wrong, by 0.002 dinar. Its cause (a
  tolerance of 0.002 in rule 2) was removed and the 48 cells it could have affected were looked at: 12 were corrected.
- **Not re-typed.** Row labels, echelon numbers, staff group and seniority come from the typed grid with the same structure. Seniority is filled
  only where the printed row was recognised in a grid of the same table of that date or earlier.

## Agreements read in whole issues (1989-1999)

`whole_issues/` holds the scripts as they were run for the agreements that exist only inside a whole issue of the gazette (`../jort_issues.csv`), and what was decided by eye.
Same steps, with these additions:

- `vdocs.py`, `segs.py`: one virtual document per agreement of an issue (`decisions/vdocs.json`; `signed.json`, `pageoff.json`: signature dates and page numbers, checked by `vmeta.py`).
- `extras.py` (`extra.json`), `force.json`: tables with a structure no later grid has; labels typed from the scan.
- `fixpage.py`: pages whose rows or columns were cut again by hand.
- `faded.py`, `faded2.py` (`faded.json`): for faded tables, the raise of each row is voted by its legible cells, and the unreadable cells take it (`resolved.json`, flagged `resolved_by_check`).
- `ones.py`, `exp.py`, `unseen.py`: cells that miss the regular raise of their row by 1 to 3 millimes in both directions, looked at one by one.
- `french/`: the round of 1993-1994, French edition; its versions of the scripts that changed, and its own `decisions/`. `acut.py` cuts a table again inside a band of the page (levels the lines, fits evenly spaced
  columns between given ends; `cuts.txt`), `pred.py` foretells a cell from the same row at the other dates, `zoom.py` shows cells enlarged.
- `french/r1989_1991/`: the round of 1989-1991; the scripts that are new or changed, and its own `decisions/`. `dcut.py` (`dcuts.txt`) cuts the tables, `two.py`, `mk.py`, `pairs.py` and `ft.py` build
  training cells from pages already settled and train the digit reader further, `reread.py` reads all pages again, `dts.py` dates tables by rank of wage level, `settle.py` weighs all readings of the
  same wage at the other dates (only where the readers differ), `steps.py` lists cells that break an even row, `eyewrite.py` and `eyerows.py` record what was read by eye, `flagmove.py` puts a misprint mark on
  the cell that is out of line rather than on the lower one after it. Order: `run.sh`, `settle.py`, `run2.sh`, then `gen2.py` and `c3x.py`.
- `gen2.py`: adds the agreements to `../transcribed/history/`.

## Conventions of 1974-1977 and agreements of 1983-1987

`conventions_1974_1987/` holds the round on the French whole issues of 1974-1987 (`pages.txt`: the pages and tables; same working folder, helpers of `french/r1989_1991/`).
`tok2.py` reads the cells with both readers, `res.py` settles a row from its even step, `strip.py`, `strip2.py`, `seen.py`, `tight.py` and `zoom.py` show the doubtful rows, `ov.py` holds the values read by eye and
`fix2.py` puts them together. `typed.py` holds the conventions of 1974-1977 typed by eye and `cmp.py` compares them with the machine reading. `gen74.py` writes `../transcribed/history/` (it starts from the files as they were
before this round, so it cannot be run again on the present ones); `nolink.txt` lists the grids of 1988-1989 whose raise since 1983 is uneven. `smooth.py` compares each table with its other dates, `blind.py` draws the sample
for the blind check, `fam.py` lists the tables that share labels.

## Gaps of 1999-2025

`gaps_1999_2025/` holds the round that added the tables left out of the first one (run from the same working folder). `gcut2.py` cuts a table from its ruled lines, `man.py` from borders given by hand
(`man_cuts.txt`: page, rotation, column ends, row positions), `shift.py` reads rows again with moved column borders. `plan.py` gives each table its date, pay basis and the known grid its labels come from; `settle.py` settles the cells
from the grids at other dates; `odd.py` lists falls and uneven raises, looked at with `zoomc.py`; `eyerow.py` and `acc.py` write `eye.json` (values read by eye or accepted from the other dates).
`gengap.py` inserts the tables in print order into `../transcribed/history/`; `flour.py` copies flour mills avenant 12 from the text layer of JORT 14 of 2015.
