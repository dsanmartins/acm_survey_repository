# Recorded search strategy

Primary S1–S3 were executed on 2026-09-30 in Scopus and Web of Science. S1 targets quantum-software bugs/faults/testing/static analysis; S2 targets modeling/MDE/metamodels/UML/DSLs; S3 targets constraints/invariants/model and structural validation. Search fields are Scopus TITLE-ABS-KEY and WoS TS. Database-specific adaptations are preserved, not declared identical.

| Query | Scopus | WoS | Total |
| --- | ---: | ---: | ---: |
| S1 | 206 | 83 | 289 |
| S2 | 91 | 57 | 148 |
| S3 | 50 | 21 | 71 |
| Primary | 347 | 161 | 508 |
| Supplementary S4 | 25 | 16 | 41 |

S4 followed a 33-publication control sensitivity analysis: 14 controls recovered in the primary corpus, 18 after supplementation. These finite coverage checks do not estimate field recall. S4 was executed on 2026-10-01 according to researcher chronology. The Scopus S4 export additionally records 01 October 2026; the WoS export has no explicit export-date header. Exact database execution timestamps were not independently established. S4 is supplementary, not an original primary query. No new search was performed during integration.

No publication-year restriction was applied. Language, document-type, database-index subscription scope and other interface filters are NOT DOCUMENTED in the selected search records; do not infer every possible filter was absent. Snowballing is not documented as completed. Search updates require a separately recorded procedure.

The eight exact queries are in `search_strings/`; `records/search_runs.csv` records occurrence counts and original-export hashes. Licensed raw BibTeX exports are excluded. Counts were checked against entry starts in those exports, excluding comments/string/preamble directives. This reproduces recorded accounting, not contemporary live database retrieval.
