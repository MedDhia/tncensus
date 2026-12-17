# Institut Pasteur : travaux de l'Institut (vaccins et sérums distribués)

*Institut Pasteur: vaccines, serums and other products distributed, by product (sgt1922–sgt1930).*

Source: *Statistique générale de la Tunisie*, chapter III (health and assistance), editions sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934. Source gallica.bnf.fr / BnF.

Pages and views of the stored values: sgt1914 (`bc6p06z32vj`): p. 52, f55; sgt1915 (`bc6p06xjjwk`): p. 49, f36; sgt1916 (`bc6p06xk9vb`): p. 49, f37; sgt1917 (`bc6p06xm9zn`): p. 54, f38; sgt1918 (`bc6p06xkhhr`): p. 56, f39; sgt1919 (`bc6p06x1hp2`): p. 56, f39; sgt1920 (`bc6p06xn9c2`): p. 55, f39; sgt1921 (`bc6p06x1hnq`): p. 55, f38; sgt1922 (`bpt6k9105649x`): p. 55, f79; sgt1923 (`bpt6k9105649x`): p. 61, f563; sgt1924 (`bpt6k9105649x`): p. 64, f1054; sgt1925 (`bpt6k9105650k`): p. 64, f88; sgt1926 (`bpt6k9105650k`): p. 73, f637; sgt1927 (`bpt6k91056510`): p. 71, f99; sgt1928 (`bpt6k91056510`): p. 71, f623; sgt1929 (`bpt6k9105652d`): p. 73, f101; sgt1930 (`bpt6k9105652d`): p. 77, f635; sgt1931 (`bc6p06z32h3`): p. 83, f87; sgt1932 (`bc6p06xpg03`): p. 83, f54; sgt1933 (`bc6p06xpt1j`): p. 52, f39; sgt1934 (`bc6p06xk6pp`): p. 48, f37.

Transcriptions: `../transcribed/health_finance_<edition>.txt`, sections `[pasteur_products]`; rebuild with `python3 data-raw/yearbook_health_education/extract_health_finance.py build`. Per-check output: `health_finance_validation.json`.

Rows: 665. Years: 1914–1934. Unit of `value`: doses or containers, as printed in unit_fr; amounts are as printed, centimes kept as decimals (printed » = 0).

Printed once per edition; all editions are kept (SPEC_ADDENDUM rule 5).

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number (for a table over two pages, the page of the column group)
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to (budget year, account year or calendar year; see below)
- `service_fr`: service heading of the Institut Pasteur report as printed
- `product_fr`: product as printed
- `product_en`: English code
- `unit_fr`: unit printed against the product (empty where none is printed)
- `value`: doses or containers, as printed in unit_fr; empty where the flag says so
- `flag`: empty, or `derived_from_totals`, `total_mismatch`, `not_applicable`, `illegible`, `reprint_corrected` (see below)

b) "Travaux de l'Institut" of the Institut Pasteur: only the lines counting vaccines, serums and other products distributed are stored (the laboratory analyses, rabies treatments and fermentation lines of the same table are not). `service_fr` = the service heading (Centre vaccinogène; Service des vaccins microbiens, nombre de doses distribuées; Service des sérums de convalescents; Sérums thérapeutiques préparés à l'Institut; Produits divers non préparés à l'Institut). `unit_fr` = the unit printed against the line (doses, flacons, flacons de 10 c.c., ampoules, échantillons); a unit printed once applies to the lines below it, which are stored with `unit_fr` empty. No totals are printed, so there is no arithmetic check; every value was read on the native-resolution images (all nine editions; the Gallica OCR only as a cross-check, where every difference was an OCR gap). No misreading was found.

## Remarks recorded in the transcriptions

- sgt1914: Service antirabique Service des Analyses Centre vaccinogène Sérums - Vaccins microbien Service des Fermentations Service de la Peste
- sgt1915: Service antirabique Service des analyses Centre vaccinogène Service des fermentations Vaccinothérapie Sérums thérapeutiques préparés à l'Institut Pasteur Produits divers non préparés à l'Institut Pasteur Service de la peste Service de surveillance des chèvres laitières (fièvre méditerranéenne) Campagne biologique contre les sauterelles
- sgt1916: Service antirabique Service des analyses Centre vaccinogène Service des vaccinations préventives Service de vaccinothérapie Sérums thérapeutiques préparés à l'Institut Produits divers non préparés à l'Institut Service des fermentations Service de la peste Service de surveillance des chèvres laitières (fièvre méditerranéenne)
- sgt1917: Service antirabique Service des analyses Centre vaccinogène Service des vaccinations préventives Service de vaccinothérapie Sérums thérapeutiques préparés à l'Institut Sérums divers non préparés à l'Institut Service des fermentations Service de la peste Service de surveillance des chèvres laitières (fièvre méditerranéenne)
- sgt1918: Service antirabique Service des analyses Centre vaccinogène Service des vaccins microbiens Sérums thérapeutiques préparés à l'Institut Produits divers non préparés à l'Institut Service des fermentations Service de la peste
- sgt1922: item | unit as printed ("-" none printed) | value ; only the vaccine and serum lines of "b) Travaux de l'Institut"
- sgt1925: antivariolique printed "1.207-994"
- sgt1927: Group prefixes: X: = Centre vaccinogène; V: = Service des vaccins microbiens, nombre de doses distribuées; C: = Service des sérums de convalescents; S: = Sérums thérapeutiques préparés à l'Institut; P: = Produits divers non préparés à l'Institut
- sgt1928: In this edition the two convalescent-serum lines are printed inside the "vaccins microbiens" list (no separate heading).
- sgt1930: "Vaccin antidiphtérique ( ampoules)": the number of ampoules is left blank in the print.

## Validation

- Checks against printed totals: 0; passed: 0; failed: 0.

- Flagged cells: none.
