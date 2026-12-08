# Full-text eligibility protocol — successor QCC-FT-1.1

Protocol ID: QCC-FT-1.1  
Predecessor: QCC-FT-1.0 (2026-10-01), byte-preserved at `fulltext_protocol.md`  
Creation date: 2026-10-04  
Status: POST-PILOT SUCCESSOR PREPARED FOR RESEARCHER ARTIFACT APPROVAL; MAIN SCREENING NOT AUTHORIZED

## 1. Purpose, authority and boundary

This protocol refines QCC-TA-1.0 eligibility using full-text evidence without redefining its conceptual scope. It determines publication eligibility, not evidence strength or suitability for the intended journal framework. The review objective remains identifying literature potentially informative for empirically grounded, model-level validation of quantum software; supporting that framework is not required for inclusion. Research questions and experimental design are unchanged.

Authoritative inputs read for this successor are `literature/methodology/literature_review_protocol.tex`, `literature/screening/title_abstract/protocol/screening_protocol.md`, `literature/screening/title_abstract/reconciliation/ta_screening_reconciled_343.csv`, `literature/screening/title_abstract/reconciliation/ta_reconciliation_final.csv`, and `literature/screening/title_abstract/reconciliation/ta_reconciliation_final_report.md`. The reconciled `final_ta_*` fields, rather than historical assessments, determine the input population. Historical MULTIPLE constituent categories must not be presented as independently reconciled categories.

The predecessor freeze authorized protocol artifacts only. Subsequent independent CODEX-FT-1 and RESEARCHER-FT-1 pilot assessments have now been completed. The researcher approved the reconciliation decisions and four post-pilot clarifications recorded in `qcc_ft_1_1_deviation_log.md`. This successor applies to the new reconciliation layer and prospective screening after explicit researcher approval of these artifacts. No non-pilot screening is authorized by its creation. LC0282 remains TA UNCERTAIN as immutable provenance.

## 2. Eligibility unit and verified input

Select exactly those rows in `literature/screening/title_abstract/reconciliation/ta_screening_reconciled_343.csv` whose `final_ta_decision` is INCLUDE or UNCERTAIN. Programmatic checks on 2026-10-01 confirmed 343 unique paper IDs: 255 INCLUDE, 87 EXCLUDE and one UNCERTAIN, LC0282. The FT input is therefore 256 bibliographic records: 255 from INCLUDE and one from UNCERTAIN. Cross-check the 43 reconciliation cases against their matching final fields; preserve all TA layers and the 87 exclusions unchanged.

The frozen full-text pilot comprises 12 of these 256 bibliographic records. After the pilot reconciliation is approved, those 12 retain their reconciled pilot decisions as a distinct historical screening layer and are not re-screened as new main-screening records. The prospective main-screening workload therefore contains exactly the remaining 244 FT-input publications. Accounting must remain explicit: 12 reconciled pilot records + 244 main-screening records = 256 total FT-input publications.

A record identifies a bibliographic publication, not necessarily an independent scientific study. Preserve stable LC identifiers and every input row; never delete duplicates from the audit trail. Publication families, manifestations and shared evidence must be tracked separately. Neither 256 inputs nor later included-publication counts establish a count of independent studies.

## 3. Full-text inclusion criteria

All three criteria must be confirmed by the full text for scientific eligibility. Identifiable software relevance need not use the phrase “software engineering”.

**FT-I1 — Quantum-software context.** The contribution substantively concerns quantum software, quantum programs, quantum programming, quantum circuits from a software perspective, or hybrid quantum-classical software. Merely using a quantum algorithm as an application or computational engine is insufficient.

**FT-I2 — Relevant evidence.** The publication makes a substantive contribution to at least one existing conceptual category:

| Category | Contribution |
| --- | --- |
| A | Bugs, faults, defects, bug/fix patterns, technical defects, code/software smells, or related software-quality phenomena. |
| B | Testing, mutation testing, debugging, static/program analysis, software validation, verification, or software-quality analysis. |
| C | Software modeling, MDE, metamodels, DSLs, UML, software architecture, software representations, or variability. |
| D | Software/model/program constraints, invariants, well-formedness, consistency, structural validation, or related validation mechanisms. |

**FT-I3 — Software-engineering perspective.** The relevant contribution has an identifiable software-engineering, software-development, software-quality, program-analysis, testing, modeling, or validation perspective.

“Substantive” means an identifiable contribution treated in the publication's research objective, method, analysis, proposed approach or reasoned synthesis; incidental keywords, background mentions, naming a tool, or use of software alone do not confirm it. An empirical evaluation is not mandatory. Assess the contribution in context and document the relevant location; ambiguity remains UNCERTAIN. These operational rules elaborate the TA scope, not a new requirement for empirical or model-level evidence.

## 4. Exclusion criteria and primary-reason rule

Preserve predecessor exclusion meanings except the explicitly approved E2/E3 operational clarifications below:

| Code | Criterion |
| --- | --- |
| E1 | Pure physics, quantum information, chemistry or mathematics without a substantive QSE contribution. |
| E2 | **Quantum application/context only:** quantum computing, quantum algorithms, quantum software or quantum execution appear only as an application, example, workload, case study, peripheral discussion or limited context within a broader contribution, without a substantive quantum-software contribution satisfying FT-I1. The publication may nevertheless contain substantive generic software-engineering evidence satisfying FT-I2 and FT-I3. |
| E3 | Hardware/physical error, noise, quantum error correction, error mitigation, decoherence, calibration or device reliability only, without a relevant software-level contribution; includes hardware-oriented simulator/emulator contributions whose software artifacts primarily support hardware design/evaluation/verification without independently substantive FT-I2/FT-I3 contributions (section 13). |
| E4 | Compilation, transpilation, optimization, routing, mapping, scheduling, synthesis or hardware allocation only, unless the full text establishes a substantive software fault, testing, modeling, validation or software-quality contribution relevant to the review. |
| E5 | Terminological/indexing false positive: relevant-looking terms have a non-software or otherwise out-of-scope meaning. |
| E6 | Aggregate/non-study bibliographic item rather than an eligible individual scientific contribution, including front matter, indexes or editorials without substantive relevant contribution. |
| E7 | Duplicate publication whose bibliographic identity is sufficiently established and which is already represented by another record. |

Every EXCLUDE requires exactly one primary E1–E7 code. Select the most directly evidenced reason and explain overlaps. Optional secondary codes are distinct, semicolon-separated, exclude the primary code and never count as additional excluded records. No new code may be introduced without versioning. If no frozen code is defensibly supported, retain UNCERTAIN instead of stretching a code.

Application, hardware and compilation labels alone do not establish E2/E3/E4. A qualifying software-level contribution within substantive quantum-software scope prevents an “only” exclusion. Generic software relevance alone does not prevent E2 when FT-I1 fails under section 13.2. Roadmaps or editorials with a substantive qualifying contribution are not automatically E6.

## 5. Non-exclusion rules and terminology

None of the following alone excludes a publication: lack of model-level observability, metamodel representation, KCL, explicit constraints, mutation operators or real-world defect evidence; code-level rather than model-level analysis; secondary-study status; smells rather than faults; conceptual or methodological rather than empirical contributions. Reviews, mappings, surveys, taxonomies and roadmaps may qualify under FT-I1–FT-I3. Do not apply a quality threshold, citation-count threshold, control-paper preference or intended-framework compatibility filter.

Preserve authors' terminology and distinguish bug, fault, defect, error, code smell, community smell, technical debt, mutation operator, synthetic mutant, constraint violation and physical/noise error. Community smells and technical debt must independently satisfy the frozen software-quality scope; their names alone do not imply faults or exclusion.

Static analysis is not automatically model-level validation. A model constraint does not establish semantic correctness. A mutation operator is not empirical real-world defect evidence. A software tool does not itself establish a software-engineering contribution. A quantum circuit does not automatically establish a quantum-software contribution. Keep syntactic validity, structural well-formedness, model consistency, circuit semantics, algorithmic correctness, physical realizability and hardware compatibility distinct.

## 6. Prospective assessment and decision procedure

1. Establish the record identity and separately log retrieval status, text source/version and completeness. Never infer text contents from a title, TA decision or familiarity.
2. If text cannot be obtained, is incomplete, or identity/family uncertainty materially prevents assessment, assign UNCERTAIN with the concrete reason. Retrieval failure is not scientific EXCLUDE. An independently established bibliographic duplicate may instead be dispositioned E7 with identity evidence; no unassessed scientific criteria are inferred from that disposition.
3. For assessable text, first record concise source-located evidence independently for FT-I1, FT-I2 and FT-I3, then assign YES, NO or UNCLEAR. FT-I2 requires all substantively supported categories, with category-specific source-located evidence. TA categories do not substitute for full-text confirmation. Use the evidence-first operational procedure in section 14.
4. A confidently failed criterion with a supported E1–E6 reason yields EXCLUDE. Check E6/E7 record-level dispositions separately. A confirmed duplicate receives E7 even if scientifically relevant; note that this is duplicate disposition rather than irrelevance. Where reasons overlap, apply the primary-reason rule.
5. If all three criteria are YES, no supported exclusion applies, and no material identity/family ambiguity remains, assign INCLUDE. Otherwise retain UNCERTAIN. Lack of evidence is not evidence of absence when text or interpretation is inadequate.
6. Record reviewer, round, protocol version, date, reasons and evidence. A stopped assessment may leave downstream criteria blank with an explicit “not assessed after decision gate” note. Never infer eligibility from missing fields.

Allowed decisions are INCLUDE, EXCLUDE and UNCERTAIN. Blank means not assessed and is not a decision. UNCERTAIN covers unavailable/incomplete text, unresolved publication identity, family status materially affecting eligibility, and genuinely ambiguous evidence. A merely suspected family relationship need not block an otherwise assessable distinct publication. Later resolution must retain the earlier row and reason; never force a binary decision to reduce the corpus.

Evidence summaries must state what supports or contradicts the relevant criterion, with page/section/table or another stable locator and the consulted text version. Use concise faithful paraphrases, not large copied passages. Report missing evidence explicitly (EVIDENCE REQUIRED); bibliographic claims needing verification remain REFERENCE REQUIRES VERIFICATION. No extraction of detailed findings is undertaken here.

## 7. Retrieval schema, separate from eligibility

`fulltext_retrieval_template_qcc_ft_1_1.csv` is a header-only schema. Future retrieval events are separate rows keyed by paper_id and retrieval_attempt_id; preserve earlier attempts and specify which attempt supplies an assessment. Blank status means retrieval has not been attempted, not NOT_FOUND.

| Field | Specification |
| --- | --- |
| paper_id | Stable input LC identifier. |
| full_text_status | AVAILABLE, NOT_FOUND, INCOMPLETE, ACCESS_BLOCKED or BIBLIOGRAPHIC_ISSUE; blank until assessed. AVAILABLE means sufficiently complete text matching the record, not inclusion. |
| full_text_source | Source location/URL or repository identifier; record the actual source, not an assumed publisher. |
| full_text_filename | Local relative filename if acquired; otherwise blank. |
| retrieval_date | Actual event date, YYYY-MM-DD; blank before an event. |
| retrieval_notes | Attempts, access/completeness problems, identity conflicts and unresolved issues. |
| retrieval_attempt_id | Stable unique attempt identifier within a paper. |
| retrieved_text_version | Publication/manifestation actually obtained; alternative versions require an explicit identity/content caveat. |
| full_text_sha256 | Checksum of acquired local text, if present; never invented. |
| retrieval_reviewer | Person/agent recording the event. |

Unavailable texts remain in the 256-record accounting and ordinarily receive UNCERTAIN at later assessment. A preprint, report or other alternative is not automatically equivalent to the indexed publication. Document its version; retain uncertainty if missing content or identity materially prevents assessment.

## 8. Publication families and duplicate tracking

| Field | Allowed values or specification |
| --- | --- |
| publication_family_id | Stable assigned family ID when established; blank while unknown. |
| publication_family_status | UNASSESSED, NO_RELATION_IDENTIFIED, POSSIBLE_FAMILY, CONFIRMED_FAMILY or UNRESOLVED; blank in the unused template. NO_RELATION_IDENTIFIED does not prove independence. |
| related_record_ids | Semicolon-separated related LC IDs; describe relations in notes. Relations outside the input may reference existing corpus IDs without adding them to FT screening. |
| duplicate_status | UNASSESSED, NOT_ESTABLISHED, POSSIBLE_DUPLICATE, CONFIRMED_DUPLICATE or UNRESOLVED; blank before assessment. NOT_ESTABLISHED is not proof of unique study evidence. |
| duplicate_basis | Specific corroborated identity evidence and source/locator; required for E7. Topic/author/tool overlap alone is insufficient; conflicting identifiers require resolution. |
| canonical_record_id | Stable counterpart LC ID representing the same publication; required for E7, must differ from paper_id and must resolve to a retained corpus record. |

Conference papers, journal extensions, tool papers, dataset papers, technical reports, preprints and follow-up studies are not automatically collapsed. Sharing a research family may coexist with distinct scientific evidence. E7 requires established identity as the same bibliographic publication, not merely similar or overlapping scientific content. Retain both records and provenance. Select a canonical representative of established identical records using the more complete, identity-supported metadata, then lowest numeric LC ID as a tie-break; document the choice. Flag inconsistent canonical TA/FT status for reconciliation rather than silently changing TA or assigning an unsupported INCLUDE. The predecessor freeze performed no family grouping or duplicate resolution. Prospective determinations require identity evidence and separate historical layers.

## 9. Eligibility CSV schema and consistency checks

`fulltext_screening_template_qcc_ft_1_1.csv` contains only its header, with no record-level values. Future rows are keyed by paper_id, screening_round and reviewer; amendments/reconciliation use new rows/rounds, preserving history. The CSV schema does not itself establish reviewer coverage or agreement. Completed independent pilot coverage and agreement are documented separately in section 11 and the reconciliation report; future reviewer coverage must be documented honestly.

| Field(s) | Specification |
| --- | --- |
| paper_id, title, year | Stable ID and verbatim reconciled input metadata; missing year remains blank. |
| ta_input_decision | Immutable copied final_ta_decision for provenance, not an FT decision. |
| full_text_status, full_text_source, full_text_filename | Snapshot of the linked retrieval event, using section 7 definitions. |
| retrieval_date, retrieval_notes, retrieval_attempt_id, retrieved_text_version | Linked event provenance; no fabricated acquisition dates. |
| ft_decision | INCLUDE, EXCLUDE, UNCERTAIN; blank until assessed. |
| ft_primary_exclusion_code | Exactly one E1–E7 for EXCLUDE; blank otherwise. |
| ft_secondary_exclusion_codes | Optional distinct additional E1–E7 for EXCLUDE; blank otherwise. |
| ft_i1, ft_i2, ft_i3 | YES, NO, UNCLEAR; blank only if unassessed and explained. |
| ft_i2_category | A, B, C, D, MULTIPLE, NONE, UNCLEAR; blank if unassessed. YES requires a category or MULTIPLE; NO uses NONE; UNCLEAR uses UNCLEAR. |
| ft_i2_categories_detail | Semicolon-separated confirmed A–D subset; MULTIPLE requires at least two distinct categories. Exactly one supported category requires detail equal to that category; two or more require MULTIPLE and the complete distinct A–D subset. Each recorded category requires source-located substantive evidence. |
| evidence_ft_i1, evidence_ft_i2, evidence_ft_i3 | Concise criterion-specific summaries with text version and source locators; required for assessed criteria. |
| publication_family_id, publication_family_status, related_record_ids, duplicate_status, duplicate_basis, canonical_record_id | Section 8; family information is not a substitute for criterion evidence. |
| uncertainty_reason | Required nonempty concrete explanation for UNCERTAIN. |
| ft_screening_notes | Decision reasoning, incomplete assessment, code overlaps, identity/family rationale and source conflicts. |
| screening_round, reviewer | Nonempty stable round and reviewer identifiers for completed assessments; pilot distinct from main and reconciliation rounds. |
| protocol_version | QCC-FT-1.1 for this reconciliation and authorized successor screening; historical QCC-FT-1.0 rows remain unchanged. |
| screening_date | Actual assessment date, YYYY-MM-DD; blank before assessment. |

Prospective validation must check input membership, unique row keys, allowed values, one primary code per EXCLUDE, distinct secondary codes, uncertainty explanations, YES/YES/YES for INCLUDE, criterion evidence and MULTIPLE detail consistency. E7 requires duplicate_status=CONFIRMED_DUPLICATE, duplicate_basis and a valid distinct canonical_record_id; criteria may remain unassessed with a note. Missing/incomplete/blocked text must not automatically yield scientific EXCLUDE. Cross-table retrieval snapshots must match their linked event. Preserve all prior decision layers and report publication counts separately from independent-study counts.

## 10. Eligibility versus later extraction

This protocol does not classify detailed model-level observability, lifecycle phase, abstraction level, defect origin, empirical versus synthetic defect evidence, metamodel coverage, candidate constraints, experimental mutation operators, benchmark suitability, constraint traceability or novelty relative to the proposed framework. These are prospective extraction dimensions only. They must not influence FT eligibility. Category-level evidence summaries establish relevance and are not detailed evidence extraction.

## 11. Pilot, freeze and deviations

The historical frozen pilot is specified in unchanged `fulltext_pilot_plan.md` and its unchanged 12-record manifest. Its independent assessments remain separate from the new reconciled layer. Its purpose was consistent interpretation, not an exclusion-rate target. Original agreement is 11/12 (91.6667%), kappa 47/59 (0.796610); reconciled counts are 9 INCLUDE, 3 EXCLUDE, 0 UNCERTAIN. Consensus is not independent agreement.

QCC-FT-1.0 is frozen before any full-text record-level decisions. Every post-pilot protocol modification requires a separately preserved new version, such as QCC-FT-1.1, and a documented deviation before application. Also version any earlier change affecting criteria, interpretation, algorithm or operational eligibility policy. Record date, original version/rule, revised rule, rationale, potentially affected records, researcher review of substantive scope changes, and reassessment status/round/reviewer; preserve original text, checksum and decisions. Do not silently edit the freeze to fit cases.

## 12. Historical predecessor freeze-task validation (not a current execution claim)

The verified input population is 256 records (255 final TA INCLUDE; one final TA UNCERTAIN, LC0282). Both CSV templates are header-only and contain zero assessments, criterion values, retrieval events or extraction results. Only these four protocol artifacts are created. Existing methodology already separates prospective FT eligibility, so it remains unchanged; this protocol provides the separate frozen reference. Historical files, including original/, TA decisions and methodological documentation, must retain their pre-task SHA-256 hashes. Compute the four output SHA-256 hashes after creation and report them externally to avoid self-referential checksums. No FT outcomes are asserted. Stop after artifact validation.


## 13. Researcher-approved post-pilot operational clarifications

These four refinements were approved after the independent pilot. They did not govern the historical QCC-FT-1.0 assessments. They do not add a primary-study-only restriction, empirical-quality threshold or framework-compatibility filter.

### 13.1 FT-I1 — substantive quantum context

FT-I1 is YES only when quantum software, quantum programming, quantum programs, quantum circuits from a software perspective or hybrid quantum-classical software form part of a substantive contribution. A generic software-engineering, testing, AI, modeling, verification, validation or program-analysis publication does not satisfy FT-I1 merely because quantum computing appears as one application, example, workload, cited study, table entry, short case, peripheral subsection or background context. The quantum-software contribution itself must be substantive. FT-I2 and FT-I3 may therefore be YES while FT-I1 is NO (LC0036).

### 13.2 E2 — quantum application/context only

E2 covers quantum computing, a quantum algorithm, quantum software or a quantum execution context appearing only as an application, example, workload, case study, peripheral discussion or limited context within a broader contribution, without substantive quantum-software contribution satisfying FT-I1. E2 does not imply absence of generic software-engineering relevance. Establish the peripheral quantum scope with source-located evidence; do not use E5 unless terms actually have an out-of-scope meaning. LC0036 motivates this clarification. LC0029 illustrates an eligible testing method whose swap-test component is substantive to quantum-program testing.

### 13.3 E3 — hardware-oriented simulators and emulators

A software model, simulator, emulator, reference implementation or software artifact does not by itself establish FT-I2 or FT-I3. If the primary scientific contribution concerns FPGA architecture, quantum/device hardware architecture, hardware emulation, performance, implementation, verification or hardware-oriented design/optimization, and software primarily supports hardware design, benchmarking, emulation, optimization or verification, assign E3 unless the text independently establishes a substantive software-level FT-I2 and FT-I3 contribution. Software model, simulator, validation and verification terminology alone is insufficient. Acknowledge evidence of standalone software capabilities and software evaluation before judging their role; such evidence does not automatically establish software engineering or automatically justify exclusion. LC0030 motivates this clarification. FT-I1 may be YES while FT-I2 and FT-I3 are NO.

### 13.4 FT-I2 — complete substantive category set

Record ALL substantively supported A–D categories, not merely the dominant category. Exactly one requires category A/B/C/D and matching detail. Two or more require MULTIPLE and the complete distinct subset in canonical A;B;C;D order. Every recorded category requires source-located evidence; incidental terminology, equations, predicates, implementation details, background and future work do not qualify. LC0020 supports B;D, LC0024 supports A;B;D, LC0058 supports B;D, and LC0051 supports C;D.

For reproducible automation, label category-specific evidence clauses in the existing evidence_ft_i2 field with [A], [B], [C] or [D]. This is an evidence-format convention, not a new CSV field or scope criterion. Recorded labels must match the category detail set. An omitted substantive category cannot be established by syntax alone: a documented full-text semantic review remains required.

## 14. Evidence-first CODEX/automated decision procedure

A. IDENTITY/RETRIEVAL: establish bibliographic identity, official retrieval status, consulted version and supported provenance. AVAILABLE means complete matching item, not eligibility; a complete short publication is not automatically INCOMPLETE. Do not infer acquisition dates from file, PDF or Git timestamps.

B. EVIDENCE FIRST: independently record concise source-located evidence for FT-I1, FT-I2 and FT-I3 before assigning criteria or a final decision. Direction: EVIDENCE -> CRITERIA -> supported EXCLUSION CODE if needed -> FINAL DECISION. Do not decide first and search for confirmation afterward.

C. FT-I1: YES/NO/UNCLEAR, using substantive quantum-context rule.

D. FT-I2: YES/NO/UNCLEAR. YES requires all supported categories; NO requires NONE and blank detail; UNCLEAR requires UNCLEAR and blank confirmed-category detail.

E. FT-I3: YES/NO/UNCLEAR from the software-level scientific perspective.

F. DECISION: all YES establish scientific eligibility. Final INCLUDE also requires no supported E6/E7 record disposition and no material identity/family ambiguity, preserving section 6. Otherwise positively establish one defensible primary E1–E7 for EXCLUDE; if none is defensible use UNCERTAIN with a concrete reason. UNCERTAIN is never automatically converted to EXCLUDE.

G. EXCLUSION: exactly one primary E1–E7, criterion-specific evidence for every assessed criterion, concise rationale and distinct optional secondary codes. A confirmed duplicate may have scientifically YES criteria yet require E7; unassessed criteria are explicitly marked rather than inferred. E6 concerns a non-study item's contribution, never length, keynote label or review/survey status alone. LC0282 is complete AVAILABLE but EXCLUDE/E6 on its abstract/biography content; unreported talk material is not inferred.

H. HUMAN REVIEW: flag UNCERTAIN, any UNCLEAR criterion, competing codes without a clear primary, unresolved identity/family issues, possible E7, ambiguous hardware/software or quantum-context boundaries, insufficient evidence or locator failure. Do not force EXCLUDE. The validator reports gates separately from structural failures; semantic claims require documented review.

Logical qualification: the requested automation shorthand “INCLUDE iff all criteria YES” applies to scientific eligibility, not overriding preserved duplicate/record-identity rules. Enforcing the literal converse for all final dispositions would conflict with QCC-FT-1.0 section 6 E7. The validator enforces INCLUDE -> all YES and all YES -> INCLUDE unless a documented E6/E7/material identity gate applies. This qualification preserves the predecessor; it is not a fifth scope amendment.

## 15. Reproducibility, automation and authorization gate

Use the unchanged screening-column schema and successor header-only templates. `validate_qcc_ft_1_1.py` validates completed rows; `qcc_ft_1_1_codex_main_screening_instructions.md` describes an authorized future run. No main rows have been prepared or assessed. The authorized future main-screening workload must contain exactly the 244 FT-input records outside the frozen 12-record pilot. The 12 pilot publications retain their reconciled pilot decisions and must not be duplicated as new main-screening assessments unless a separately documented reassessment round is explicitly required by a later protocol amendment. Preserve all originals, independent reviews, TA decisions, retrieval events and Phase 1/2 artifacts. Use new rounds/rows for amendments. Main screening requires explicit researcher approval of QCC-FT-1.1 and reconciliation artifacts plus instruction to begin; this task stops before it.

Automated checks establish schema, values, category/evidence-label correspondence, locators, decision logic and provenance consistency. They cannot prove substantive contribution, source faithfulness, exhaustive categories or absence of a hidden framework filter from prose alone. A separate documented semantic audit is required; unresolved semantic checks enter the human-review gate. Do not report mechanical checks as independent scientific review.
