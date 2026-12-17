# École supérieure de langue et de littérature arabes : auditeurs des cours

*Higher School of Arabic Language and Literature: course auditors.*

Source: *Statistique générale de la Tunisie*, chapter "Instruction publique et beaux-arts" (VII; VI in sgt1936 and sgt1939), editions sgt1913, sgt1914, sgt1915, sgt1916, sgt1917, sgt1918, sgt1919, sgt1920, sgt1921, sgt1922, sgt1923, sgt1924, sgt1925, sgt1926, sgt1927, sgt1928, sgt1929, sgt1930, sgt1931, sgt1932, sgt1933, sgt1934, sgt1935, sgt1936, sgt1937, sgt1938, sgt1939. Source gallica.bnf.fr / Ministère des Affaires étrangères.

Pages and views used: sgt1913 (`bc6p06z339b`): p. 48, f48; sgt1914 (`bc6p06z32vj`): p. 85, f88; sgt1915 (`bc6p06xjjwk`): p. 84, f53; sgt1916 (`bc6p06xk9vb`): p. 84, f54; sgt1917 (`bc6p06xm9zn`): p. 88, f55; sgt1918 (`bc6p06xkhhr`): p. 93, f57; sgt1919 (`bc6p06x1hp2`): p. 93, f57; sgt1920 (`bc6p06xn9c2`): p. 93, f58; sgt1921 (`bc6p06x1hnq`): p. 93, f57; sgt1922 (`bpt6k9105649x`): p. 93, f117; sgt1923 (`bpt6k9105649x`): p. 99, f601; sgt1924 (`bpt6k9105649x`): p. 101, f1091; sgt1925 (`bpt6k9105650k`): p. 103, f127; sgt1926 (`bpt6k9105650k`): p. 113, f677; sgt1927 (`bpt6k91056510`): p. 111, f139; sgt1928 (`bpt6k91056510`): p. 111, f663; sgt1929 (`bpt6k9105652d`): p. 113, f141; sgt1930 (`bpt6k9105652d`): p. 117, f675; sgt1931 (`bc6p06z32h3`): p. 123, f125; sgt1932 (`bc6p06xpg03`): p. 123, f74; sgt1933 (`bc6p06xpt1j`): p. 93, f59; sgt1934 (`bc6p06xk6pp`): p. 89, f57; sgt1935 (`bpt6k9105653t`): p. 83, f103; sgt1936 (`bpt6k91056547`): p. 61, f72; sgt1937 (`bc6p06xjj40`): p. 61, f33; sgt1938 (`bc6p06xkf8q`): p. 59, f32; sgt1939 (`bpt6k9105739w`): p. 63, f69.

Transcriptions: `../transcribed/education_sum_<edition>.txt`; rebuild with `python3 data-raw/yearbook_health_education/extract_education_summary.py build`. Per-check output: `education_summary_validation.json`.

Rows: 109. Years: 1912–1939.

Printed for overlapping year windows: every cell of a year is taken from the **latest** edition that prints that year (SPEC_ADDENDUM rule 4; `census` = that edition) and every other printing of the same cell is compared below. Duplicate printings are not stored.

Years printed by each edition: sgt1913 1912, 1913; sgt1914 1913, 1914; sgt1915 1914, 1915; sgt1916 1915, 1916; sgt1917 1916, 1917; sgt1918 1917, 1918; sgt1919 1918, 1919; sgt1920 1919, 1920; sgt1921 1920, 1921; sgt1922 1921, 1922; sgt1923 1922, 1923; sgt1924 1923, 1924; sgt1925 1924, 1925; sgt1926 1925, 1926; sgt1927 1926, 1927; sgt1928 1927, 1928; sgt1929 1928, 1929; sgt1930 1929, 1930; sgt1931 1930, 1931; sgt1932 1931, 1932; sgt1933 1932, 1933; sgt1934 1933, 1934; sgt1935 1934, 1935; sgt1936 1935, 1936; sgt1937 1936, 1937; sgt1938 1937, 1938; sgt1939 1938, 1939.

## Columns

- `census`: edition the value is taken from (`sgt1922` … `sgt1939`)
- `table_id`: transcription section the value comes from
- `gallica_ark`: Gallica volume ark (views are numbered within a volume)
- `source_page`: printed page number; pages without a printed number are inferred from the next page. For the two-page spreads (population, primary-education and first-degree totals) the boys' block is given the left-hand page and the girls' block and total columns the right-hand page (the printed fold falls near the boys' TOTAUX, so one or two boys' columns may in fact sit on the right-hand page)
- `gallica_view`: Gallica view (fNNNN)
- `year`: year the value refers to (31 December of that year for pupils; the school year's examinations)
- `course`: English code
- `course_fr`: course as printed
- `value`: count (integer); printed » = 0; empty where the cell is not printed (`not_applicable`)
- `flag`: empty, or `ocr_corrected`, `derived_from_totals`, `total_mismatch`, `not_applicable`, `reprint_corrected` (see below)

Printed totals (TOTAUX, Totaux généraux, subtotals, A reporter) are not stored unless stated; they were used for validation.

École supérieure de langue et de littérature arabes: auditors of the elementary spoken and written Arabic courses (1st and 2nd year) and the higher written course, two years per edition. The printing alternates between one figure bracketed across both years of a course (`elementary_spoken`, `elementary_written`) and one figure per year (`*_y1`, `*_y2`); the codes keep the printed split. Because the split differs between printings of the same year, every cell of a year is taken from the latest edition printing it (rule 4 applied per year). sgt1936, 1935, written course 1st year: first digit broken; 30 entered because 30 + 30 = 60, the bracketed figure printed by sgt1935 (`derived_from_totals`).

## Validation

- Checks against printed totals: 0; passed: 0; failed: 0.

- Overlapping printings: 95 cell comparisons between editions; 0 differences.

- Cells printed by an earlier edition but laid out differently in the edition the year is taken from (not compared cell by cell): 1914 cours_élémentaire_d_arabe_écrit_section_indigène = 0 (sgt1914; year from sgt1915); 1918 elementary_spoken_1 = 60 (sgt1918; year from sgt1919); 1918 elementary_spoken_2 = 20 (sgt1918; year from sgt1919); 1918 elementary_written_1 = 40 (sgt1918; year from sgt1919); 1918 elementary_written_2 = 34 (sgt1918; year from sgt1919); 1928 elementary_written_y1 = 190 (sgt1928; year from sgt1929); 1928 elementary_written_y2 = 0 (sgt1928; year from sgt1929); 1935 elementary_written = 60 (sgt1935; year from sgt1936).

- Flagged cells: derived_from_totals: 1.

  - sgt1936 1935 elementary_written_y1 = 30 (derived_from_totals)
