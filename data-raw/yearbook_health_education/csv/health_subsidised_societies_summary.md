# Situation des sociétés et œuvres subventionnées (récapitulation, sgt1935)

*Subsidised societies and charities: total receipts, expenditure, balance and people assisted (sgt1935 layout).*

Source: *Statistique générale de la Tunisie*, chapter III (health and assistance), editions sgt1933, sgt1934, sgt1935. Source gallica.bnf.fr / BnF.

Pages and views of the stored values: sgt1933 (`bc6p06xpt1j`): p. 45, f35; sgt1934 (`bc6p06xk6pp`): p. 41, f33; sgt1935 (`bpt6k9105653t`): p. 40, f60, p. 41, f61.

Transcriptions: `../transcribed/health_finance_<edition>.txt`, sections `[societies_summary]`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_finance.py build`. Per-check output: `health_finance_validation.json`.

Rows: 1019. Years: 1933–1935. Unit of `value`: francs (statistics: counts); amounts are as printed, centimes kept as decimals (printed » = 0).

Printed once per edition; all editions are kept (SPEC_ADDENDUM rule 5).

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number (for a table over two pages, the page of the column group)
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to (budget year, account year or calendar year; see below)
- `society_fr`: society / charity name exactly as printed
- `society_en`: English code built from the name
- `group`: column group: `receipts`, `expenditure`, `balance`, `statistics` (`accounts` in the sgt1935 summary)
- `measure`: what the value is (see below)
- `measure_fr`: column heading (French)
- `value`: francs (statistics: counts); empty where the flag says so
- `flag`: empty, or `derived_from_totals`, `total_mismatch`, `not_applicable`, `illegible`, `reprint_corrected` (see below)

sgt1935 layout of the societies table: total receipts, total expenditure, "reste en caisse au 1er janvier 1935" and the four statistics, by society (no TOTAUX line). The year printed in the heading is 1935 for the balance; the accounts are stored with `year` = 1935. Where the balance is printed "déficit" it is stored empty with `not_applicable`. The "Nombre de secours" of the Caisse israélite de Bizerte is printed "7.210 95" (a money amount, apparently misplaced) and stored as 7210.95. Failed checks: three balances that are not receipts − expenditure (Nabeul 3.815,16 vs 3.815,46; Bizerte musulmane 9.347,66 vs 8.347,66; Œuvre de la Crèche 46.286,30 vs 46.291,30). Not printed in sgt1936 and sgt1939. The Société française de Kairouan, printed » in every column, is not stored.

## Remarks recorded in the transcriptions

- sgt1935: Layout from this edition: total receipts | total expenditure | reste en caisse au 1er janvier 1935 (printed "déficit" where expenditure exceeds receipts: stored as the word) | statistics (personnes secourues, secours en espèces ou en nature, personnes ayant bénéficié de l'assistance, rapatriements). "—" = dash printed. No total line. Caisse israélite de Bizerte: "Nombre de secours" printed "7.210 95" (a money amount, apparently misplaced), stored 7210.95.

## Validation

- Checks against printed totals: 116; passed: 83; failed: 33.

Failed checks (printed values kept, unless a flag below says otherwise; `L<n>` = line of the transcription file). See the commentary above for which ones were re-read on the page images and which are repeated identically in several printings:

  - sgt1933 L131 Société Française de Bienfaisance, Sfax: receipts - expenditure vs balance: cells give 2872.7, printed 4872.0
  - sgt1933 L133 Société Française de Bienfaisance, Kairouan: receipts - expenditure vs balance: cells give 659.84, printed 660.54
  - sgt1933 L135 Société Musulmane de Bienfaisance, Tunis: receipts - expenditure vs balance: cells give 89096.8, printed 4720.0
  - sgt1933 L140 Société Musulmane de Bienfaisance de Béja: receipts - expenditure vs balance: cells give 1046.4, printed 523.4
  - sgt1933 L143 Société Musulmane de Bienfaisance de Ferryvil: receipts - expenditure vs balance: cells give 1669.0, printed 1658.5
  - sgt1933 L145 Société Musulmane de Bienfaisance de Monastir: receipts - expenditure vs balance: cells give 5757.2, printed 5757.1
  - sgt1933 L148 Cuisines populaires israélites, Tunis: receipts - expenditure vs balance: cells give 7914.23, printed 0
  - sgt1933 L157 Garderie Israélite, Tunis: receipts - expenditure vs balance: cells give 263259.52, printed 263252.52
  - sgt1933 L158 Union des Femmes de France: receipts - expenditure vs balance: cells give 175414.33, printed 175214.33
  - sgt1933 L164 Vestiaire Central de Tunis: receipts - expenditure vs balance: cells give 510331.19, printed 13490.1
  - sgt1933 L167 Goutte de Lait de La Goulette: receipts - expenditure vs balance: cells give 19924.4, printed 7814.11
  - sgt1933 L168 Goutte de Lait de Zaghouan: receipts - expenditure vs balance: cells give 10257.71, printed 6327.63
  - sgt1933 L173 Goutte de Lait, Sousse: receipts - expenditure vs balance: cells give 65496.35, printed 69996.35
  - sgt1933 L175 Goutte de Lait, Kairouan: receipts - expenditure vs balance: cells give 30165.17, printed 2261.34
  - sgt1933 L176 Goutte de Lait, Sfax: receipts - expenditure vs balance: cells give 13113.25, printed 11380.3
  - sgt1933 L178 Goutte de Lait, Tozeur: receipts - expenditure vs balance: cells give 4058.8, printed 7858.8
  - sgt1933 L179 Goutte de Lait, Gabès: receipts - expenditure vs balance: cells give 2659.55, printed 589.75
  - sgt1933 L181 Œuvre française de protection du 1er âge, Tun: receipts - expenditure vs balance: cells give 24887.14, printed 6424.95
  - sgt1933 L183 Dispensaire du Fourneau des Pauvres, Tunis: receipts - expenditure vs balance: cells give 2773.0, printed 2773.95
  - sgt1934 L102 Société Française de Bienfaisance, Kairouan: receipts - expenditure vs balance: cells give 936.48, printed 935.48
  - sgt1934 L106 Société Musulmane de Bienfaisance de Sousse: receipts - expenditure vs balance: cells give 5431.17, printed 5434.77
  - sgt1934 L109 Société Musulmane de Bienfaisance de Béja: receipts - expenditure vs balance: cells give 1046.4, printed 523.4
  - sgt1934 L110 Société Musulmane de Bienfaisance de Tozeur: receipts - expenditure vs balance: cells give 4904.45, printed 4904.35
  - sgt1934 L114 Société Musulmane de Bienfaisance de Monastir: receipts - expenditure vs balance: cells give 6189.01, printed 6188.6
  - sgt1934 L115 Société de Secours aux Blessés militaires, Tu: receipts - expenditure vs balance: cells give 343830.0, printed 76158.15
  - sgt1934 L126 Croix Verte de Tunis: receipts - expenditure vs balance: cells give 263.64, printed 254.55
  - sgt1934 L129 Union des Femmes de France: receipts - expenditure vs balance: cells give 141962.88, printed 195053.63
  - sgt1934 L130 Fourneau des Pauvres de Tunis: receipts - expenditure vs balance: cells give 3028.6, printed 3058.6
  - sgt1934 L132 Dispensaire Alapetite, Tunis: receipts - expenditure vs balance: cells give 48871.37, printed 48871.35
  - sgt1934 L136 Vestiaire Central de Tunis: receipts - expenditure vs balance: cells give 60325.66, printed 54325.66
  - sgt1935 L95 Société Musulmane de Bienfaisance de Nabeul: receipts - expenditure vs balance: cells give 3815.46, printed 3815.16
  - sgt1935 L98 Société Musulmane de Bienfaisance de Bizerte: receipts - expenditure vs balance: cells give 8347.66, printed 9347.66
  - sgt1935 L120 Œuvre de la Crèche de Tunis: receipts - expenditure vs balance: cells give 46291.3, printed 46286.3

- Flagged cells: not_applicable: 9.

  - sgt1935 1935 Sœurs Mission. N.D. d'Afrique, Carthage / accounts / cash_remaining_1_january_next / Reste en caisse au 1er janvier 1935 = None (not_applicable)
  - sgt1935 1935 Sœurs de N.D. Espérance, Tunis / accounts / cash_remaining_1_january_next / Reste en caisse au 1er janvier 1935 = None (not_applicable)
  - sgt1935 1935 Asile de nuit et Maternité israélites, Tunis / accounts / cash_remaining_1_january_next / Reste en caisse au 1er janvier 1935 = None (not_applicable)
  - sgt1935 1935 Société Italienne de Bienfaisance de Sfax / accounts / cash_remaining_1_january_next / Reste en caisse au 1er janvier 1935 = None (not_applicable)
  - sgt1935 1935 Communauté israélite de Tunis / accounts / cash_remaining_1_january_next / Reste en caisse au 1er janvier 1935 = None (not_applicable)
  - sgt1935 1935 Garderie Israélite, Tunis / accounts / cash_remaining_1_january_next / Reste en caisse au 1er janvier 1935 = None (not_applicable)
  - sgt1935 1935 Comité Central de protection et d'assistance de l'enfance / accounts / cash_remaining_1_january_next / Reste en caisse au 1er janvier 1935 = None (not_applicable)
  - sgt1935 1935 Dispensaire du Fourneau des Pauvres, Tunis / accounts / cash_remaining_1_january_next / Reste en caisse au 1er janvier 1935 = None (not_applicable)
  - sgt1935 1935 Œuvre israélite des couvertures, Tunis / accounts / cash_remaining_1_january_next / Reste en caisse au 1er janvier 1935 = None (not_applicable)
