# Methodology integration validation

Status: QCC_ORIGINAL_METHODODOLOGY_RECOVERED_AND_INTEGRATED

The integration is complete; the manuscript text and public-release licensing remain subject to researcher review. No new search, screening, classification, approval, native publication or protected repair occurred.

| Executed check | Verified outcome |
| --- | --- |
| Targeted historical input seals | PASS: required protocol/query/search-export/selection inputs matched applicable pre-existing seals; no protected mismatch detected. Numerical aggregate report is identified by its observed hash rather than claiming a historical self-seal. |
| Source preservation | PASS: all 45 selected source files matched their task baseline after integration. This is a bounded check, not an archive-wide integrity audit. |
| Scientific and manuscript preservation | PASS: 26 public scientific input/result/taxonomy and other-section files matched the task baseline. The other eight manuscript sections remained unchanged. Existing private scientific archives were not written by any task command. |
| Exact queries | PASS: all eight files byte-identical to original historical query seals; rendered query blocks agree with those files. |
| Search accounting | PASS: 508 primary occurrences, 41 supplementary, 320 primary records, 23 additions, 343 candidates; 206 duplicate occurrences across both search stages. Raw export counts checked during import; licensed raw exports excluded. |
| TA accounting | PASS: original 247 INCLUDE / 60 EXCLUDE / 36 UNCERTAIN; final 255 / 87 / 1, with exact IDs and decision-source reconciliation. |
| FT accounting | PASS: 256 inputs; 243 INCLUDE, 9 EXCLUDE, 1 UNCERTAIN, 3 unassessed retrieval/identity exceptions. Main batches 30/50/70/91 plus 12-record pilot reconcile. |
| FT agreement | PASS: published aggregate matrix reproduces 11/12 original independent agreement and kappa 47/59. This is a pilot statistic, not whole-corpus reliability. |
| Selected-to-public join | PASS: 243 selected IDs minus 242 public IDs = LC0193 only; public minus selected is empty. 240 have RQ items; LC0234/LC0299 do not. |
| make validate | PASS: ten tests, scientific baselines and methodology checks. Validation is read-only. |
| make paper public-export | PASS: deterministic analytical reproduction, SVG/PDF/PNG figure generation, acmart compilation and explicit allowlist export. |
| Standalone exported make validate paper | PASS: ran in dist/public-artifact using the already prepared Python environment, public inputs only, without private scientific archives or source-repository reads. It also reproduced tables and figures. |
| Root/export reconciliation | PASS: all 21 allowlisted scientific input/taxonomy/result/figure files were byte-identical after independent export reproduction. |
| LaTeX | PASS: paper/build/main.pdf compiled, four pages. Final-pass log has the expected shell-escape-disabled epstopdf warning and an underfull box, with no unresolved reference/label rerun warning. Bibliography remains intentionally empty. |
| Release boundary | PASS: exact allowlist excludes raw database exports, full texts/PDF collections, private reviewer materials, private recovery scripts and host-specific paths. Generated manuscript/figure PDFs contain project-authored output; they are not redistributed source articles. |

The seven requested methodology documents, exact adopted RQs, original project protocols/queries, empty extraction templates and sanitized selection records are included. SOURCE_LINEAGE.json records archive-relative provenance and transformations; SHA256_MANIFEST.json seals the exported method materials. Source hashes are references, not runtime dependencies.

Limitations: exact execution timestamps, several database-interface filters, completed formal quality appraisal, completed snowballing, external registration and independent-study consolidation are not documented in the selected records. A future-year metadata anomaly remains flagged without correction. Private evidence and licensed full texts are absent, so record counts are reproducible but individual eligibility decisions cannot all be independently rejudged from this artifact alone. Methodology text has explicit TODO comments for unsupported details. Project licensing, final disclosure, verified references and final manuscript organization require researcher decisions. No release, commit or push was performed.
