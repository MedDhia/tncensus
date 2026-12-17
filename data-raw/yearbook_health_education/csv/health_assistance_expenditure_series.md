# Assistance publique : dépenses (séries décennales)

*Public assistance budget: expenditure by budget line, ten-year series (sgt1922–sgt1923).*

Source: *Statistique générale de la Tunisie*, chapter III (health and assistance), editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923. Source gallica.bnf.fr / BnF.

Pages and views of the stored values: sgt1913 (`bc6p06z339b`): p. 29, f29; sgt1914 (`bc6p06z32vj`): p. 39, f43; sgt1915 (`bc6p06xjjwk`): p. 39, f30; sgt1916 (`bc6p06xk9vb`): p. 39, f31; sgt1917 (`bc6p06xm9zn`): p. 43, f32; sgt1918 (`bc6p06xkhhr`): p. 44, f33; sgt1919 (`bc6p06x1hp2`): p. 44, f33; sgt1920 (`bc6p06xn9c2`): p. 44, f34; sgt1921 (`bc6p06x1hnq`): p. 44, f33; sgt1922 (`bpt6k9105649x`): p. 44, f68; sgt1923 (`bpt6k9105649x`): p. 48, f550.

Transcriptions: `../transcribed/health_finance_<edition>.txt`, sections `[expenditure_series]`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_finance.py build`. Per-check output: `health_finance_validation.json`.

Rows: 1505. Years: 1909–1923. Unit of `value`: francs; amounts are as printed, centimes kept as decimals (printed » = 0).

Printed for overlapping year windows: each year is taken from the **latest** edition that prints it (SPEC_ADDENDUM rule 4; `census` = that edition) and every other printing of the same cell is compared below. Duplicate printings are not stored.

Years printed by each edition: sgt1913 1909–1913; sgt1914 1909–1914; sgt1915 1910–1915; sgt1916 1911–1916; sgt1917 1912–1917; sgt1918 1911–1918; sgt1919 1911–1919; sgt1920 1911–1920; sgt1921 1912–1921; sgt1922 1913–1922; sgt1923 1914–1923.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number (for a table over two pages, the page of the column group)
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to (budget year, account year or calendar year; see below)
- `part_fr`: part / section of the budget as printed
- `line_fr`: budget line / article label as printed (ditto marks expanded)
- `line_en`: English code built from the French label (key words translated, place names kept)
- `value`: francs; empty where the flag says so
- `flag`: empty, or `derived_from_totals`, `total_mismatch`, `not_applicable`, `illegible`, `reprint_corrected` (see below)

Table "Dépenses" of the public-assistance budget, printed in sgt1922 (1913–1922) and sgt1923 (1914–1923): credits by line (subsidies to the hospitals of the interior, upkeep of French children and of the insane in France, subsidies to each society, reserve fund, unforeseen expenses). `part_fr` = the part/section heading as printed ("Première Partie, Section A/B", "Section C"; sgt1923 also "Deuxième Partie", "Annexe"). The "A reporter" line of sgt1923 and TOTAUX are not stored.

Failed checks, sgt1922 TOTAUX: 1913 (lines 168.500, printed 168.000), 1919 (lines 238.937,50, printed 252.937,50) and 1920 (lines 350.700, printed 349.700). For 1919 and 1920 sgt1923 prints totals equal to the sum of the lines (238.937,50 and 350.700), and the sgt1922 figures are those of the receipts series: the sgt1922 totals line was set from the receipts. The 1913 difference is not resolved: only sgt1922 prints 1913, and every 1913 cell was re-read on the native-resolution image (all as transcribed, lines summing to 168.500 against the printed 168.000), so it is a misprint of the total or of one line. sgt1923 prints all years up to 1922 with the same lines and amounts as sgt1922 (585 comparisons, no difference except these two totals).

## Remarks recorded in the transcriptions

- sgt1915: Note: Deuxieme Partie at bottom of p. 39 (Prelevements sur le fonds de reserve): 1° Societe Francaise de Bienfaisance - Reconstitution du fonds de reserve = 4000; 2° Remboursement a la Societe Francaise de Bienfaisance de secours urgents donnes aux familles de mobilises = 6000; 3° Entretien d'alienes francais dans les asiles de la Metropole - Complement = 8000
- sgt1916: Note: Deuxieme Partie at bottom of p. 39 (Prelevements sur le fonds de reserve): 1° Societe Francaise de Bienfaisance - Reconstitution du fonds de reserve = 5000; 2° Remboursement a la Societe Francaise de Bienfaisance de secours urgents donnes aux familles de mobilises = 6000; 3° Entretien d'alienes francais dans les asiles de la Metropole - Complement = 2500; 4° Majoration du § 52 - Depenses imprevues = 5000
- sgt1917: Note: Deuxieme Partie at bottom of p. 43 (Prelevements sur le fonds de reserve): 1° Remboursement a la Societe Francaise de Bienfaisance de Tunis des secours urgents donnes aux familles de mobilises = 6000; 2° Entretien des services de la Societe francaise de Bienfaisance de Tunis (enfants abandonnes et orphelins) amenagement et fonctionnement du service = 23000; 3° Reconstitution du fonds de reserve de la Societe francaise de Bienfaisance de Tunis = 11000
- sgt1918: Note: Deuxieme Partie at bottom of p. 44-45 (1916 column): Reconstitution du fonds de reserve de la Societe francaise de bienfaisance de Tunis = 10000; Allocation a la Societe francaise de Tunis pour secours exceptionnels = 20000 Section A Section B Section C

## Validation

- Checks against printed totals: 96; passed: 70; failed: 26.

Failed checks (printed values kept, unless a flag below says otherwise; `L<n>` = line of the transcription file). See the commentary above for which ones were re-read on the page images and which are repeated identically in several printings:

  - sgt1914 expenditure_series TOTAUX (line 72) group 0 col 1914: rows above vs printed: cells give 171800, printed 172300
  - sgt1915 expenditure_series TOTAUX (line 70) group 0 col 1910: rows above vs printed: cells give 134900, printed 134400
  - sgt1915 expenditure_series TOTAUX (line 70) group 0 col 1911: rows above vs printed: cells give 141000, printed 140500
  - sgt1915 expenditure_series TOTAUX (line 70) group 0 col 1913: rows above vs printed: cells give 168500, printed 168000
  - sgt1916 expenditure_series TOTAUX (line 70) group 0 col 1911: rows above vs printed: cells give 141000, printed 140500
  - sgt1916 expenditure_series TOTAUX (line 70) group 0 col 1913: rows above vs printed: cells give 168500, printed 168000
  - sgt1917 expenditure_series TOTAUX (line 70) group 0 col 1913: rows above vs printed: cells give 168500, printed 168000
  - sgt1918 expenditure_series TOTAUX (line 76) group 0 col 1911: rows above vs printed: cells give 141000, printed 140500
  - sgt1918 expenditure_series TOTAUX (line 76) group 0 col 1912: rows above vs printed: cells give 147700, printed 148700
  - sgt1918 expenditure_series TOTAUX (line 76) group 0 col 1913: rows above vs printed: cells give 168500, printed 168000
  - sgt1919 expenditure_series TOTAUX (line 77) group 0 col 1911: rows above vs printed: cells give 141000, printed 140500
  - sgt1919 expenditure_series TOTAUX (line 77) group 0 col 1912: rows above vs printed: cells give 147700, printed 148700
  - sgt1919 expenditure_series TOTAUX (line 77) group 0 col 1913: rows above vs printed: cells give 168500, printed 168000
  - sgt1919 expenditure_series TOTAUX (line 77) group 0 col 1919: rows above vs printed: cells give 253937.5, printed 252937.5
  - sgt1920 expenditure_series TOTAUX (line 81) group 0 col 1911: rows above vs printed: cells give 141000, printed 140500
  - sgt1920 expenditure_series TOTAUX (line 81) group 0 col 1912: rows above vs printed: cells give 147700, printed 148700
  - sgt1920 expenditure_series TOTAUX (line 81) group 0 col 1913: rows above vs printed: cells give 168500, printed 168000
  - sgt1920 expenditure_series TOTAUX (line 81) group 0 col 1919: rows above vs printed: cells give 238937.5, printed 252937.5
  - sgt1920 expenditure_series TOTAUX (line 81) group 0 col 1920: rows above vs printed: cells give 350700.0, printed 349700
  - sgt1921 expenditure_series TOTAUX (line 90) group 0 col 1912: rows above vs printed: cells give 127700, printed 148700
  - sgt1921 expenditure_series TOTAUX (line 90) group 0 col 1913: rows above vs printed: cells give 168500, printed 168000
  - sgt1921 expenditure_series TOTAUX (line 90) group 0 col 1919: rows above vs printed: cells give 238937.5, printed 252937.5
  - sgt1921 expenditure_series TOTAUX (line 90) group 0 col 1920: rows above vs printed: cells give 350700.0, printed 349700
  - sgt1922 expenditure_series TOTAUX (line 92) group 0 col 1913: rows above vs printed: cells give 168500, printed 168000
  - sgt1922 expenditure_series TOTAUX (line 92) group 0 col 1919: rows above vs printed: cells give 238937.5, printed 252937.5
  - sgt1922 expenditure_series TOTAUX (line 92) group 0 col 1920: rows above vs printed: cells give 350700.0, printed 349700

- Overlapping printings: 3719 cell comparisons between editions; 27 differences.

| year | cell | edition | printed | latest edition | printed | stored (edition, flag) |
|---|---|---|---|---|---|---|
| 1910 | secours aux familles de militaires | sgt1913 | 300 | sgt1915 | 800 | 800 (sgt1915) |
| 1910 | secours aux familles de militaires | sgt1914 | 300 | sgt1915 | 800 | 800 (sgt1915) |
| 1911 | secours aux familles de militaires | sgt1913 | 300 | sgt1920 | 800 | 800 (sgt1920) |
| 1911 | secours aux familles de militaires | sgt1914 | 300 | sgt1920 | 800 | 800 (sgt1920) |
| 1912 | entretien d'alienes francais dans les asiles de la metropole | sgt1913 | 11000 | sgt1921 | 10000 | 10000 (sgt1921) |
| 1912 | entretien d'alienes francais dans les asiles de la metropole | sgt1914 | 11000 | sgt1921 | 10000 | 10000 (sgt1921) |
| 1912 | entretien d'alienes francais dans les asiles de la metropole | sgt1915 | 11000 | sgt1921 | 10000 | 10000 (sgt1921) |
| 1912 | entretien d'alienes francais dans les asiles de la metropole | sgt1916 | 11000 | sgt1921 | 10000 | 10000 (sgt1921) |
| 1912 | entretien d'alienes francais dans les asiles de la metropole | sgt1917 | 11000 | sgt1921 | 10000 | 10000 (sgt1921) |
| 1912 | societe francaise de bienfaisance de tunis | sgt1918 | 58000 | sgt1921 | 38000 | 38000 (sgt1921) |
| 1912 | societe francaise de bienfaisance de tunis | sgt1919 | 58000 | sgt1921 | 38000 | 38000 (sgt1921) |
| 1912 | societe francaise de bienfaisance de tunis | sgt1920 | 58000 | sgt1921 | 38000 | 38000 (sgt1921) |
| 1913 | secours aux familles de militaires | sgt1913 | 300 | sgt1922 | 800 | 800 (sgt1922) |
| 1913 | secours aux familles de militaires | sgt1914 | 300 | sgt1922 | 800 | 800 (sgt1922) |
| 1914 | secours aux familles de militaires | sgt1914 | 300 | sgt1923 | 800 | 800 (sgt1923) |
| 1919 | cantines scolaires | sgt1919 | 2000 | sgt1923 | 4000 | 4000 (sgt1923) |
| 1919 | TOTAUX | sgt1919 | 252937.50 | sgt1923 | 238937.50 | not stored (printed total) |
| 1919 | TOTAUX | sgt1920 | 252937.50 | sgt1923 | 238937.50 | not stored (printed total) |
| 1919 | TOTAUX | sgt1921 | 252937.50 | sgt1923 | 238937.50 | not stored (printed total) |
| 1919 | TOTAUX | sgt1922 | 252937.50 | sgt1923 | 238937.50 | not stored (printed total) |
| 1919 | societe francaise de bienfaisance de tunis | sgt1919 | 100000 | sgt1923 | 80000 | 80000 (sgt1923) |
| 1919 | societe des cuisines populaires israelites | sgt1919 | 4000 | sgt1923 | 5000 | 5000 (sgt1923) |
| 1919 | le fourneau des pauvres | sgt1919 | 4000 | sgt1923 | 5000 | 5000 (sgt1923) |
| 1919 | cuisines populaires musulmanes | sgt1919 | 4000 | sgt1923 | 5000 | 5000 (sgt1923) |
| 1920 | TOTAUX | sgt1920 | 349700 | sgt1923 | 350700 | not stored (printed total) |
| 1920 | TOTAUX | sgt1921 | 349700 | sgt1923 | 350700 | not stored (printed total) |
| 1920 | TOTAUX | sgt1922 | 349700 | sgt1923 | 350700 | not stored (printed total) |

- Flagged cells: none.

## Cross-check of budget totals

The total of each budget year printed in the receipt series, the expenditure series, the receipts table and the credits table of every edition that prints it, and the printed difference with the previous budget (totals line) against the two totals: 215 comparisons, 190 equal.
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs receipts series TOTAUX (sgt1915) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs receipts series TOTAUX (sgt1916) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs receipts series TOTAUX (sgt1917) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs receipts series TOTAUX (sgt1918) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs receipts series TOTAUX (sgt1919) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs receipts series TOTAUX (sgt1920) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs receipts series TOTAUX (sgt1921) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs receipts series TOTAUX (sgt1922) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs receipts series TOTAUX (sgt1923) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs expenditure series TOTAUX (sgt1914) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs expenditure series TOTAUX (sgt1915) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs expenditure series TOTAUX (sgt1916) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs expenditure series TOTAUX (sgt1917) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs expenditure series TOTAUX (sgt1918) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs expenditure series TOTAUX (sgt1919) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs expenditure series TOTAUX (sgt1920) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs expenditure series TOTAUX (sgt1921) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs expenditure series TOTAUX (sgt1922) 172300
  - 1914: receipts series TOTAUX (sgt1914) 170300 vs expenditure series TOTAUX (sgt1923) 172300
  - 1919: receipts series TOTAUX (sgt1919) 252937.5 vs expenditure series TOTAUX (sgt1923) 238937.5
  - 1920: receipts series TOTAUX (sgt1920) 349700 vs expenditure series TOTAUX (sgt1923) 350700
  - 1926: receipts series TOTAUX (sgt1926) 924100 vs budget receipts TOTAUX (sgt1926) 1019100
  - 1926: receipts series TOTAUX (sgt1926) 924100 vs budget receipts TOTAUX (sgt1927) 1019100
  - 1926: receipts series TOTAUX (sgt1926) 924100 vs budget credits TOTAUX (sgt1926) 1019100
  - 1932: budget receipts TOTAUX (sgt1932) 2647389.5 vs budget receipts TOTAUX (sgt1933) 3309889

