# Methodology traceability

`SOURCE_LINEAGE.json` maps imports to archive-relative filenames, SHA256 and transformations. `SHA256_MANIFEST.json` seals exported methodology files. Source paths identify provenance, not runtime dependencies. Public commands need no host-specific path.

| Claim or rule | Available authority |
| --- | --- |
| Primary date, database totals, year rule | originals/search_protocol.md; records/search_runs.csv |
| Exact eight adapted queries | search_strings/*.txt; historical hashes in SOURCE_LINEAGE.json |
| Primary/S4 identity accounting | records/search_inventory.csv, primary_duplicates.csv, s4_occurrences.csv |
| TA criteria and final outcomes | originals/QCC-TA-1.0.md; records/title_abstract.csv |
| Original FT criteria | originals/QCC-FT-1.0.md |
| Four approved post-pilot interpretations | originals/QCC-FT-1.1.md; originals/QCC-FT-1.1_amendments.md |
| FT eligibility, exceptions, batches | records/fulltext.csv |
| Selected 243 versus analytical 242 | records/selection_inventory_bridge.csv joined to data/publications.csv by paper_id |
| Exact five adopted questions | originals/QCC-DE-1.0.md; research_questions_verbatim.md |
| Extraction rules and schemas | originals/QCC-DE-1.0.md, codebook and templates |
| Current scientific completion | data/scopes.csv, data/authorities.csv, results/coverage.csv |

Historical seals come from the numerical verification input inventory and extraction-freeze provenance recorded 2026-10-10. Only required inputs were checked; no full audit or protected repair. Old TA paths in numerical verification are historical aliases: current title_abstract paths retain the identical sealed hashes. The 2026-10-09 historical LaTeX methodology and freeze report are additional source references.

Public projections omit database abstracts, evidence prose, local PDF names, reviewer identities and free-text review notes. Byte-exact originals are project-authored protocols and empty templates, not source articles. Project licensing and disclosure approval remain pending.
