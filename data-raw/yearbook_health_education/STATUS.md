# Status

**All four parts are done and in the package** (validated; see each notes
file and the `csv/*validation.json` files):

| Part | Transcriptions | Script | Tables |
|---|---|---|---|
| Health: hospitals and Tunis mortality | `health_pop_*`, 19 editions | `extract_health_population.py` | 20 `health_*` |
| Health: budgets and institutes | `health_finance_*`, 19 editions | `extract_health_finance.py` | 14 `health_*` (all budget cells read on the page images) |
| Instruction: summary tables | `education_sum_*`, 19 editions | `extract_education_summary.py` | 16 `education_*` |
| Instruction: school lists | `education_schools_*`, every edition 1921–1932 (1933–1939 print none; 1933–1934/1937–1938 have `[commerce_school]`) | `extract_education_schools.py` | `education_schools` |
