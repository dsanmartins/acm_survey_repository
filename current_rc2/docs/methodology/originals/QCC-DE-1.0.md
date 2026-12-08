# QCC-DE-1.0 — data extraction protocol

**FROZEN — QCC-DE-1.0.** Researcher-authorized methodological freeze after completed final reconciliation of CODEX-DE-PILOT-1. PILOT_SCIENTIFIC_STATUS = CLOSED. The immutable pilot retains its draft protocol attribution. No new extraction is performed or authorized by this freeze task.

METHOD_PROTOCOL_STATUS = FROZEN; CORPUS_EXTRACTION_READY = PARTIAL; READY_NON_PILOT_RECORDS = 222; SOURCE_PROVENANCE_HOLD = LC0193. The unresolved non-pilot PDF provenance anomaly is a publication-specific integrity hold, not a methodological calibration issue. Historical preservation FAIL and forensic outcome E remain unchanged; LC0193 cannot be extracted before resolution.

This is a faithful promotion of the researcher-approved draft rules. Historical development sections below retain their original temporal statements as history: references to draft status, future pilot or pending round-1 review do not describe the present frozen status. No new scientific coding rule is introduced.

## Objective, population and authority

Characterize source-supported quantum-software quality phenomena, V&V methods, software representations and validation conditions, then assess traceable model-level operationalization support. Eligibility is closed under unchanged QCC-FT-1.1. This protocol does not reopen screening or require compatibility with a future KCL framework.

The authoritative input is literature/screening/fulltext/final/data_extraction_worklist.csv: **243 INCLUDED PUBLICATION RECORDS**. The extraction unit remains the publication record, identified by stable paper_id. Publication records are not automatically independent studies. Related publications are not collapsed; no independent-study count is calculated. Exclusions, LC0297 final UNCERTAIN and the three retrieval exceptions remain outside extraction. The global master, closure report/validation and current literature/methodology/literature_review_protocol.tex provide protected context.

## Adopted research questions

### RQ1 — Quality phenomena

What software-level faults, bugs, defects, smells, and other quality-relevant phenomena are reported for quantum software, where do they originate and manifest, and what evidence supports them?

### RQ2 — Verification and validation techniques

What testing, debugging, program-analysis, verification, and validation techniques are proposed or evaluated for quantum software, and what artifacts, lifecycle phases, execution environments, and quality properties do they target?

### RQ3 — Software representations

What modeling abstractions, metamodels, DSLs, architectural representations, and program representations are used to describe quantum software, and which software entities, relationships, and properties do they make explicit?

### RQ4 — Constraints and validation rules

What constraints, invariants, assertions, well-formedness rules, consistency rules, and other validation conditions are defined for quantum software, how are they formalized or enforced, and when can they be checked?

### RQ5 — Model-level operationalization

To what extent can the reported quality phenomena and validation mechanisms be observed or expressed at the model level, and what evidence supports candidate executable constraints, mutation operators, and benchmark scenarios for model-level quantum-software validation?

## Workflow and evidence recording

Future authorized extraction proceeds: identify exact contribution/version and metadata → collect concise source-reported evidence and physical-page/section locators → code study/context and RQ1–RQ4 → separately assess RQ5 synthesis → confidence/human review → validator → researcher review. Never populate candidates first and retrofit evidence. Frozen templates are header-only; the separate completed pilot remains immutable. Future extraction requires separate authorization.

Copy identity/provenance from the worklist and authoritative bibliographic corpus (literature/metadata/corpus_extended.csv); do not invent missing DOI/venue/type. Conflicting identity requires human review. For complete book/proceedings containers use existing retrieval contribution locators, including main_ft_embedded_contribution_locators_current.csv and applicable pilot identity/retrieval locators. Inspect only the target contribution plus minimal bibliographic context. Do not modify, split, crop or rename PDFs. Pilot selection used metadata only; this freeze reads no source PDF for extraction.

Every populated RQ block requires concise paraphrased evidence plus a reproducible locator: physical PDF page, section/subsection, table, figure, algorithm, appendix or chapter heading. Map each claim to its locator; do not rely on titles/abstracts when full text is available. Use no long quotations. For negative presence judgments document reviewed scope and absence basis with a locator; absence is not proof that the phenomenon never occurs. Where a block is entirely NR/NA and no positive claim is made, evidence/locator use the same appropriate missingness. A relevant implementation-only representation may be described in RQ3 with modeling_present=NO and explicit role/level; this is not an FT category reassignment.

Study characterization and context claims outside RQ blocks must also be traceable: place concise field-named source locators in extraction_notes, or refer to a corresponding RQ locator. Metadata-derived identity fields require authoritative metadata provenance, not invented PDF passages. For multiple distinct phenomena, techniques, representations, conditions or candidates, retain one wide publication summary and create separate normalized RQ item rows. Publication summary clauses may reference exact item IDs; narrative F1/T1/R1/C1 labels and semicolon lists do not replace item-level relationships. The five normalized templates below are now the approved draft subsidiary schemas; no scientific extraction rows are created by this refinement.

## Schema and missingness

The codebook contains one row for each field; the template contains the identical ordered header and **zero data rows**. All substantive fields must be populated in completed future extraction rows, using NR (relevant but not reported), NA (not applicable), or UNCLEAR (evidence exists but cannot be reliably classified). Missingness is a sole token and cannot be combined with values. Identity/provenance may retain authoritative metadata blanks; this exception does not license missing evidence or invented metadata. QC extractor/date/protocol/confidence/review flag are actual administrative values; human_review_reason is NA only when review is NO. All codebook examples are schematic, not extracted findings.

Multi-value fields use semicolons, never commas as list separators, with no empty or duplicate values. Controlled values follow the exact declaration order below. Open-term lists use normalized, case-insensitive lexical order (retain source distinctions). Missingness tokens stand alone. Single-value narrative fields may contain normal punctuation; commas in a narrative, citation or title are not list separators.

analysis_mode=NOT_APPLICABLE is the canonical explicit no-analysis-mode code; global NA remains permitted for missingness. constraint_check_time=UNSPECIFIED means a condition exists but its check stage is unstated; NR denotes absent reporting for a relevant variable. model_observability=UNCLEAR must not be mistaken for supported operationalization. synthesis_basis does not acquire a new UNCLEAR code: use NOT_SUPPORTED with LOW/NA as appropriate, and a review reason when evidence is weak or ambiguous.

### Ordered extraction fields

| Order | Block | Field |
|---:|---|---|
| 1 | A | paper_id |
| 2 | A | title |
| 3 | A | year |
| 4 | A | doi |
| 5 | A | venue |
| 6 | A | publication_type |
| 7 | A | full_text_source |
| 8 | A | final_source_layer |
| 9 | B | study_family_id |
| 10 | B | family_relation_type |
| 11 | B | family_confidence |
| 12 | B | related_publications |
| 13 | B | independent_study_candidate |
| 14 | C | study_design_type |
| 15 | C | contribution_types |
| 16 | C | evaluation_design |
| 17 | C | evidence_basis |
| 18 | C | tool_name |
| 19 | C | dataset_or_benchmark |
| 20 | C | subjects_or_sample |
| 21 | C | evaluation_metrics |
| 22 | C | comparison_baseline |
| 23 | C | artifact_public |
| 24 | C | data_public |
| 25 | C | artifact_identifier |
| 26 | C | source_reported_limitations |
| 27 | D | quantum_paradigm |
| 28 | D | languages_frameworks |
| 29 | D | platforms_backends |
| 30 | D | target_artifacts |
| 31 | D | abstraction_levels |
| 32 | D | lifecycle_phases |
| 33 | E | quality_phenomenon_present |
| 34 | E | source_fault_terms |
| 35 | E | normalized_fault_types |
| 36 | E | fault_origin |
| 37 | E | fault_manifestation |
| 38 | E | affected_artifacts |
| 39 | E | fault_evidence_nature |
| 40 | E | frequency_or_prevalence |
| 41 | E | rq1_evidence |
| 42 | E | rq1_locator |
| 43 | F | vv_present |
| 44 | F | technique_classes |
| 45 | F | technique_names |
| 46 | F | analysis_mode |
| 47 | F | test_level |
| 48 | F | oracle_or_criterion |
| 49 | F | noise_handling |
| 50 | F | execution_environment |
| 51 | F | technique_outputs |
| 52 | F | rq2_evidence |
| 53 | F | rq2_locator |
| 54 | G | modeling_present |
| 55 | G | modeling_approach |
| 56 | G | modeling_languages |
| 57 | G | metamodel_present |
| 58 | G | model_entities |
| 59 | G | model_relationships |
| 60 | G | model_properties |
| 61 | G | transformations |
| 62 | G | architecture_representation |
| 63 | G | rq3_evidence |
| 64 | G | rq3_locator |
| 65 | H | constraint_present |
| 66 | H | source_constraint_terms |
| 67 | H | constraint_types |
| 68 | H | constraint_formalism |
| 69 | H | constraint_scope |
| 70 | H | constraint_check_time |
| 71 | H | enforcement_mechanism |
| 72 | H | violation_outcome |
| 73 | H | rq4_evidence |
| 74 | H | rq4_locator |
| 75 | I | model_observability |
| 76 | I | required_model_elements |
| 77 | I | runtime_dependency |
| 78 | I | source_explicit_model_rule |
| 79 | I | candidate_constraint |
| 80 | I | candidate_mutation_operator |
| 81 | I | candidate_benchmark_scenario |
| 82 | I | synthesis_basis |
| 83 | I | synthesis_confidence |
| 84 | I | rq5_evidence |
| 85 | I | rq5_locator |
| 86 | J | extractor |
| 87 | J | extraction_date |
| 88 | J | extraction_protocol |
| 89 | J | overall_confidence |
| 90 | J | human_review_required |
| 91 | J | human_review_reason |
| 92 | J | extraction_notes |

### Controlled vocabularies

The codebook determines which fields are multi-valued. Global NR/NA/UNCLEAR missingness applies only as documented; it does not add substantive categories. Administrative QC is mandatory. The following values are the exact declared substantive codes, in canonical order:

- `study_design_type`: `PRIMARY_EMPIRICAL`, `SECONDARY_STUDY`, `FORMAL_THEORETICAL`, `CONCEPTUAL_PROPOSAL`, `POSITION_ROADMAP`, `EXPERIENCE_REPORT`, `TECHNICAL_BRIEFING`, `OTHER`.
- `contribution_types`: `TOOL`, `TECHNIQUE_METHOD`, `FRAMEWORK`, `MODEL`, `METAMODEL`, `LANGUAGE_DSL`, `ARCHITECTURE`, `TAXONOMY`, `DATASET_BENCHMARK`, `EMPIRICAL_CHARACTERIZATION`, `FORMALISM_THEORY`, `PROCESS_LIFECYCLE`, `GUIDELINE`, `OTHER`.
- `evidence_basis`: `REPOSITORY_MINING`, `CONTROLLED_EXPERIMENT`, `EMPIRICAL_CASE_STUDY`, `BENCHMARK_EVALUATION`, `SYNTHETIC_EXPERIMENT`, `MUTATION_BASED`, `FORMAL_PROOF`, `SIMULATION`, `EXPERT_EVALUATION`, `SECONDARY_SYNTHESIS`, `ILLUSTRATIVE_EXAMPLE`, `OTHER`.
- `quantum_paradigm`: `GATE_BASED`, `ANNEALING`, `HYBRID_QUANTUM_CLASSICAL`, `MEASUREMENT_BASED`, `GENERIC_QUANTUM`, `OTHER`.
- `abstraction_levels`: `REQUIREMENTS`, `ARCHITECTURE`, `MODEL`, `METAMODEL_DSL`, `SOURCE_CODE`, `INTERMEDIATE_REPRESENTATION`, `LOGICAL_CIRCUIT`, `PHYSICAL_CIRCUIT`, `PULSE`, `TEST_ARTIFACT`, `CONFIGURATION`, `RUNTIME`, `OTHER`.
- `lifecycle_phases`: `REQUIREMENTS`, `DESIGN`, `IMPLEMENTATION`, `COMPILATION`, `TESTING`, `DEPLOYMENT`, `RUNTIME`, `MAINTENANCE`, `CROSS_CUTTING`, `OTHER`.
- `fault_evidence_nature`: `REAL_OBSERVED`, `REPOSITORY_REPORTED`, `SYNTHETIC_INJECTED`, `MUTATION_OPERATOR`, `HYPOTHETICAL_EXAMPLE`, `TAXONOMY_ONLY`, `NA`.
- `technique_classes`: `UNIT_TESTING`, `INTEGRATION_TESTING`, `SYSTEM_TESTING`, `MUTATION_TESTING`, `METAMORPHIC_TESTING`, `DIFFERENTIAL_TESTING`, `PROPERTY_BASED_TESTING`, `FUZZING`, `SEARCH_BASED_TESTING`, `COMBINATORIAL_TESTING`, `STATISTICAL_TESTING`, `SYMBOLIC_EXECUTION`, `STATIC_ANALYSIS`, `DYNAMIC_ANALYSIS`, `ASSERTION_BASED`, `FORMAL_VERIFICATION`, `MODEL_BASED_TESTING`, `DEBUGGING`, `FAULT_LOCALIZATION`, `LINTING`, `RUNTIME_MONITORING`, `TEST_CASE_GENERATION`, `COVERAGE_GUIDED_TESTING`, `OTHER`.
- `analysis_mode`: `STATIC`, `DYNAMIC`, `HYBRID`, `FORMAL`, `NOT_APPLICABLE`, `UNCLEAR`.
- `constraint_types`: `WELL_FORMEDNESS`, `STRUCTURAL`, `TYPE_RULE`, `SEMANTIC`, `INVARIANT`, `PRECONDITION`, `POSTCONDITION`, `ASSERTION`, `CONSISTENCY`, `RESOURCE`, `HARDWARE_COMPATIBILITY`, `CONFIGURATION_VARIABILITY`, `PROBABILISTIC_STATISTICAL`, `TEMPORAL`, `OTHER`.
- `constraint_check_time`: `DESIGN_TIME`, `STATIC_ANALYSIS`, `COMPILE_TIME`, `PRE_EXECUTION`, `DEPLOYMENT_TIME`, `RUNTIME`, `POST_EXECUTION`, `CI_CD`, `UNSPECIFIED`, `NA`.
- `model_observability`: `EXPLICIT_AT_MODEL_LEVEL`, `DERIVABLE_STATICALLY`, `REQUIRES_RUNTIME_EVIDENCE`, `NOT_MODEL_OBSERVABLE`, `UNCLEAR`, `NA`.
- `synthesis_basis`: `SOURCE_EXPLICIT`, `REVIEWER_DERIVED`, `NOT_SUPPORTED`, `NA`.
- `synthesis_confidence`: `HIGH`, `MEDIUM`, `LOW`, `NA`.
- `overall_confidence`: `HIGH`, `MEDIUM`, `LOW`.
- `family_confidence`: `CONFIRMED`, `PROBABLE`, `POSSIBLE`, `UNASSESSED`.
- `family_relation_type`: `CONFERENCE_TO_JOURNAL_EXTENSION`, `WORKSHOP_TO_JOURNAL_EXTENSION`, `PREPRINT_TO_PUBLISHED`, `TOOL_FOLLOWUP`, `SAME_EMPIRICAL_STUDY`, `SHARED_DATASET_STUDY`, `OTHER_RELATED`.
- `independent_study_candidate`: `YES`, `NO`.
- `artifact_public`: `YES`, `NO`.
- `data_public`: `YES`, `NO`.
- `quality_phenomenon_present`: `YES`, `NO`.
- `vv_present`: `YES`, `NO`.
- `modeling_present`: `YES`, `NO`.
- `metamodel_present`: `YES`, `NO`.
- `constraint_present`: `YES`, `NO`.
- `human_review_required`: `YES`, `NO`.
- `extraction_protocol`: `QCC-DE-1.0` for new extraction; archived pilot rows retain `QCC-DE-1.0-DRAFT`.

All other fields are open text/authoritative metadata, not implicitly controlled categories. In particular source_fault_terms, normalized_fault_types, fault_origin, fault_manifestation, technique_names, oracle_or_criterion, noise_handling, modeling_approach, modeling_languages, model_entities, model_relationships, model_properties, source_constraint_terms, constraint_formalism, constraint_scope, enforcement_mechanism, violation_outcome, required_model_elements and candidate fields preserve source-specific concepts. Concise normalization does not establish a frozen fault taxonomy.

## RQ coding boundaries and epistemic separation

### RQ1

Only source-supported software-level phenomena are coded. Real observed bug/defect ≠ synthetic injected fault ≠ mutation operator ≠ hypothetical example ≠ taxonomy/secondary synthesis. Mutation operators are not observed defects; synthetic injected faults are not empirical defects. Hardware noise is not automatically a software fault. Noise/decoherence may cause, mask or interact with software testing; record the physical relation in fault_origin/noise_handling without relabeling it as a software bug. Frequencies preserve denominator, unit and source scope; no pilot prevalence estimates.

### RQ2

Code the actual testing/debugging/analysis/verification role. Evaluation accuracy is not automatically software-quality evidence. Identify target artifact, level, static/dynamic/formal mode, oracle, execution environment, probabilistic/noise handling and diagnostic output. Benchmarking a performance method alone does not establish a V&V technique. Proposed evaluations remain separate from executed results.

### RQ3

Internal representations are not automatically modeling evidence. A graph/DAG/AST/IR or circuit data structure alone is not substantive modeling. Record relevant lower-level program representations with level and implementation role; extract source-defined entities/relations/properties when present. Modeling contribution and internal machinery remain distinct. Do not infer a metamodel from a diagram alone.

### RQ4

Generic mathematical constraints are not automatically RQ4 constraints. Only conditions governing software/program/model validity, structure, consistency, behavior, configuration or execution count. Optimization objectives/QPU allocation restrictions alone do not establish a validation rule. Record formal/informal status, scope, actual enforcement, check time and violation outcome. Structural well-formedness, model consistency, quantum semantics, algorithmic correctness, hardware compatibility and physical realizability are distinct claims; do not infer semantic correctness from structural checking or executable enforcement from informal equations.

### RQ5 — source evidence versus reviewer synthesis

source_explicit_model_rule is SOURCE-REPORTED ONLY: paraphrase only rules/properties explicitly represented by the source with a locator. candidate_constraint is a separate candidate synthesis field, not a source proposal or established detection result. candidate_mutation_operator requires source-supported meaningful violation/transformation, not merely an arbitrary mutant. candidate_benchmark_scenario requires enough source information for a reproducible or conceptually reproducible validation scenario; it is not an executed experiment.

Every reviewer-derived candidate MUST use synthesis_basis=REVIEWER_DERIVED and source-located supporting evidence. SOURCE_EXPLICIT is allowed only when the source itself states every populated corresponding candidate rule/mechanism; source_explicit_model_rule may coexist with reviewer-derived candidates, but does not license SOURCE_EXPLICIT for them. The wide summary has one synthesis_basis per publication: if any normalized RQ5 candidate is reviewer-derived, the summary is REVIEWER_DERIVED. Each separate RQ5 item records its own synthesis_basis, source links and supporting evidence; the summary cannot erase those item-level provenance distinctions. Do not erase source-reported provenance for the source_explicit_model_rule field.

Weak support uses synthesis_basis=NOT_SUPPORTED, model_observability=UNCLEAR where appropriate, and no substantive candidate entries (NA/NR/UNCLEAR as applicable); ambiguous weak support triggers human review. NOT_SUPPORTED/NA cannot accompany an asserted candidate. Candidate fields remain NR/NA/UNCLEAR when no supported derivation exists. Do not force every included publication to contribute a constraint. HIGH requires precise, located, explicit/reproducible support; MEDIUM a defensible source-grounded derivation; LOW weak or ambiguous operationalization; NA no candidate synthesis. LOW/UNCLEAR requires review. No KCL implementation, metamodel change, mutation execution, benchmark execution or claim of fault-detection effectiveness is authorized by extraction.

## Publication/study-family policy

study_family_id is an extraction/synthesis aid, not a duplicate decision. Retain each conference paper, journal extension, workshop contribution or preprint as its own publication row. Existing publication_family_id and related_record_ids may seed investigation but do not automatically prove a shared independent study. Record evidence-supported relationships using the declared family_relation_type values and family_confidence. Unassessed relation uses UNASSESSED; no established relation uses appropriate NR/NA, not an invented NO_RELATION code. Report supporting bibliographic/study identity evidence and counterpart IDs in notes. independent_study_candidate is not automatically YES and is not counted in this task; shared tools/datasets/text alone do not establish identical study units. Uncertain family relations require human review. Existing E7 decisions remain untouched.

## Human-review policy

Set human_review_required=YES and give a concrete field-specific reason for UNCLEAR substantive values, LOW confidence, family/source ambiguity, insufficient evidence/locators, competing classifications, unsupported candidate synthesis or a proposed controlled category. If a new controlled category seems needed, use OTHER only where allowed, explain the proposed category in extraction_notes, and request review; otherwise use UNCLEAR rather than inventing a code. Never edit codebook/vocabularies during extraction. NR alone is not automatically a defect; material missing evidence warrants review. Machine validation checks schema/provenance/consistency; it cannot certify source faithfulness, infer missing scientific evidence or decide families.

## Authoritative frozen artifact set

The active codebook is `data_extraction_codebook_qcc_de_1_0.csv`, and the 92-column publication template is `data_extraction_template_qcc_de_1_0.csv`, both in this frozen directory. Active normalized templates are `rq1_quality_phenomena_template_qcc_de_1_0.csv`, `rq2_vv_techniques_template_qcc_de_1_0.csv`, `rq3_representations_template_qcc_de_1_0.csv`, `rq4_constraints_template_qcc_de_1_0.csv` and `rq5_operationalization_candidates_template_qcc_de_1_0.csv`. Their column names and order exactly preserve the approved draft. Historical `_draft` references below identify the development artifacts, not alternative current authority.

## Completed pilot and change control

The frozen 20-publication pilot was deliberately selected for methodological coverage, not corpus prevalence. Its membership, ordering and metadata proxies are preserved in the pilot manifest and selection report. All 45 scientific review entries and five proposals are CLOSED. Final wide/RQ1/RQ2/RQ3/RQ4/RQ5 counts are 20/77/50/37/53/25. RQ5 retains 21 REVIEWER_DERIVED and 4 SOURCE_EXPLICIT candidates without automatic confidence upgrades. Retained source inconsistencies remain data; completed researcher adjudication does not turn them into unambiguous source claims. No publication merging or independent-study count was performed.

Controlled-category/rule changes must be proposed with date, affected field, previous rule, proposed rule, reason, affected records and researcher approval. Frozen QCC-DE-1.0 must not be edited during extraction; later approved methodological changes require a separate version and explicit migration/recoding record. Historical draft, CODEX and reconciliation artifacts remain immutable. Screening eligibility is not reopened.

## Validation and source-readiness scope

Run `python literature/extraction/protocol/frozen/validate_qcc_de_1_0.py` for freeze/population/preservation checks and read-only validation of the archived reconciled pilot. Optional `--assessments`, `--rq1`, `--rq2`, `--rq3`, `--rq4`, `--rq5` jointly check explicitly authorized future extraction against frozen schemas and source-readiness status; validation does not authorize extraction. New rows use QCC-DE-1.0. The archived pilot retains its QCC-DE-1.0-DRAFT provenance and is checked in a separate archive mode without rewriting records. Machine checks do not establish scientific source faithfulness.

The 243-record population/status manifest retains 20 reconciled pilot records, 222 ready non-pilot records and LC0193 on SOURCE_PROVENANCE_HOLD. Readiness is an administrative status based on the supplied authoritative population and exception ledger, not a new independent verification of every source's scientific content. No full-corpus integrity-completeness claim is made. The exception ledger retains all relevant historical hashes via the linked forensic timeline and audit; no old baseline is reset or anomaly hidden.

## Historical draft development record

The following development sections preserve the approved schema/rules and their historical rationale. Their temporal draft/pilot-status statements are superseded administratively by this freeze and completed reconciliation, not by any new scientific rule.

## Pre-pilot schema refinement — 2026-10-09

This researcher-requested refinement changes the unfrozen schema before any scientific extraction. The version remains **QCC-DE-1.0-DRAFT — NOT FROZEN**. No screening, retrieval or pilot-membership change is made.

Previously, study_type combined study-design codes (EMPIRICAL_PRIMARY, FORMAL_THEORETICAL, SECONDARY_STUDY, POSITION_ROADMAP, TECHNICAL_BRIEFING, EXPERIENCE_REPORT, OTHER) with contribution codes (TOOL_OR_TECHNIQUE, MODELING_METHOD). It is replaced by single-valued study_design_type, the principal methodological design of the publication, not its scientific contribution type. PRIMARY_EMPIRICAL must not be inferred merely from an illustrative example. contribution_types changes from open text to a controlled multi-value field using the exact vocabulary above. A publication may legitimately be PRIMARY_EMPIRICAL and contribute TOOL;MODEL, for example; this is a schematic coding illustration, not an extracted observation. Old codes are not mechanically mapped to new designs: there are no extraction rows to migrate. Historical meaning is documented here rather than silently deleted.

The previous draft proposed narrative labels inside one wide row. Those are retained only as optional summary aids and superseded for detailed repeated evidence by normalized item tables. The publication-level schema remains 92 fields, retains all RQ blocks, and has **one row per publication record**. Normalized RQ tables each have zero data rows in this task. They support one-to-many evidence and exact relationships without merging publication records or asserting independent-study counts.

### Normalization, keys and numbering

All item rows must reference a paper_id in the authoritative 243-record extraction worklist. Every item ID is globally unique and has the format **<paper_id>-RQn-001**, e.g. LC0000-RQ1-001; subsequent items are -002, -003. Within each publication and RQ block, numbering is deterministic and contiguous starting at 001. During future authorized first-pass extraction, assign IDs by first substantive appearance in the target contribution (physical page, section/table/figure/algorithm and within-source order), never by desirability for synthesis. Finalized IDs are stable: corrections are explicitly versioned and references updated transactionally; do not silently renumber retained history. The three-digit convention supports 001–999; exceeding it requires approved change control. Keep rows ordered by paper_id and then numeric item index.

**Every positive detailed item requires evidence + locator** (RQ5 uses supporting_evidence + locator). Evidence is concise, paraphrased and source-located. NO/NR/NA absence-only rows are prohibited: absence/presence belongs in the wide summary. Substantively ambiguous items may be recorded as UNCLEAR only with actual evidence, a locator, human_review_required=YES and concrete notes. Other unreported/not-applicable item attributes use standalone NR/NA/UNCLEAR; no substantive blanks. Item extractor is actual attribution, confidence is HIGH/MEDIUM/LOW, review flag YES/NO. OTHER, LOW, UNCLEAR or materially ambiguous explicitness requires YES and explanatory/proposed-category notes.

Within a long item row, controlled technique_class, fault_evidence_nature, abstraction_level and normalized_constraint_type are single-valued. Distinguish separate mechanisms/evidence units instead of conflating them. check_time may contain canonical semicolon-ordered stages for one condition. RQ3 entities/relationships/properties and RQ5 required_model_elements may use unique lexically ordered semicolon lists. Other open narrative fields are concise single-item descriptions, not bundles of unrelated units. representation_type is open normalized text for the actual representation kind/role, not a new controlled modeling category. source_explicit and executable_or_checkable use YES/NO/UNCLEAR with NR/NA for legitimately unreported or inapplicable attributes, except RQ4 source_explicit must be YES/NO/UNCLEAR (the source-grounding decision itself cannot be NR/NA).

### Wide/long consistency and source-rule boundary

The wide RQ fields summarize evidence units; the long tables preserve the distinct units and their specific properties/provenance. For future completed extraction, every positive wide RQ1/RQ2/RQ4 presence (YES) must have at least one corresponding substantive item, and NO prohibits positive items for that block. UNCLEAR items require corresponding review/summary ambiguity, not forced YES. RQ3 relevant implementation structures may have item rows while modeling_present=NO, but their actual implementation role/abstraction must be explicit; their presence does not automatically imply modeling_present=YES. Positive modeling_present=YES still requires substantive RQ3 items. Each actual wide candidate needs a corresponding RQ5 item. Summaries must cite the item IDs they aggregate in rq*_evidence or extraction_notes. Every subsidiary row belongs to a publication in the wide layer during joint validation. Distinct items should not be double-counted as independent empirical observations solely because they have separate IDs.

RQ4 contains only source-supported validation conditions. source_explicit=YES means the condition/rule itself is stated by the publication. NO is reserved for a condition demonstrably embodied in a described source mechanism but not explicitly stated as a rule; document the direct source support and require human review. If formulating the condition requires a new reviewer rule, it belongs ONLY to RQ5, never RQ4. UNCLEAR explicitness requires review. RQ4 normalized statements may paraphrase a source rule without creating a new rule; item notes must state SOURCE_EXPLICIT or SOURCE_SUPPORTED_IMPLICIT as appropriate. This marker documents provenance, not a new screening code.

RQ5 stores one distinct operationalization/synthesis candidate per row, with separate candidate_constraint, candidate_mutation_operator and candidate_benchmark_scenario only when these form the same coherent candidate chain. Never combine unrelated constraints in one cell to preserve one-row-per-publication structure. Every reviewer-derived candidate uses synthesis_basis=REVIEWER_DERIVED. Source-explicit candidate mechanisms use SOURCE_EXPLICIT only when directly stated. An ambiguous unsupported candidate may use NOT_SUPPORTED only with UNCLEAR candidate content, located evidence and human review; it is not an absence-only row. source_explicit_model_rule remains source-reported even in a reviewer-derived candidate row and has independent source attribution.

source_rq1_item_id, source_rq2_item_id, source_rq3_item_id and source_rq4_item_id link the exact same-publication source items from which a candidate derives. Use NA when not derived from that RQ block; do not use NR/UNCLEAR or invent an ID to hide a missing link. If multiple source items jointly support one candidate, link unique semicolon-separated IDs sorted by item index, not unrelated candidates combined into one row. Referenced IDs must exist in the supplied corresponding tables, have the expected RQ type and match paper_id. Record direct supporting source evidence even if all four links are NA when no specific extracted item is the candidate origin. A candidate derived from an RQ2 technique must use source_rq2_item_id; supporting_evidence/notes cannot replace this foreign key. No unsupported candidate is inferred simply to fill these links.

These links support later source phenomenon → model-observable element → candidate validation constraint → candidate mutation operator → benchmark scenario traceability. The chain is a reviewer design/synthesis unless the source explicitly supports it; it is not an established causal chain, tested fault-detection result or newly executed experiment. A later synthesis may link related-publication records explicitly in notes, but same-publication item foreign keys cannot silently join different papers.

### Exact normalized schemas and field interpretation

#### RQ1 quality phenomena

Template: `rq1_quality_phenomena_template_qcc_de_1_0_draft.csv`. One distinguishable quality phenomenon/evidence unit; preserve observed/repository/synthetic/mutation/hypothetical/taxonomy provenance separately.

| Order | Column | Meaning/rule |
|---:|---|---|
| 1 | paper_id | Authoritative publication identifier; foreign key to the 243-record worklist and wide publication row. |
| 2 | rq1_item_id | Globally unique <paper_id>-RQ1-001 item key; deterministic contiguous numbering per publication. |
| 3 | source_fault_term | Source terminology for this single phenomenon/evidence unit. |
| 4 | normalized_fault_type | Concise reviewer-normalized label mapped to the source term, not a new controlled taxonomy. |
| 5 | fault_origin | Reported causes/context/layer of origin; noise interactions remain physical unless software fault independently supported. |
| 6 | fault_manifestation | Reported symptoms and manifestation stage; separate symptom from cause. |
| 7 | affected_artifact | Specific artifact affected by this item; distinguish code/model/test and physical context. |
| 8 | fault_evidence_nature | Single code from wide fault_evidence_nature; never treat synthetic/mutation as observed defects. |
| 9 | frequency_or_prevalence | Reported counts/denominator/unit/scope tied to this evidence unit; NR if absent. |
| 10 | evidence | Concise paraphrased source support for this item, distinct from unsupported reviewer claims. |
| 11 | locator | Reproducible physical PDF page and/or section/table/figure/algorithm/appendix/chapter for this item. |
| 12 | extractor | Actual item extractor; no presumed completed attribution. |
| 13 | confidence | HIGH/MEDIUM/LOW; LOW requires review. |
| 14 | human_review_required | YES/NO; ambiguity, UNCLEAR, OTHER or LOW requires YES plus concrete notes. |
| 15 | notes | Item-specific caveats, proposed category, uncertainty and provenance; NR if none. |
#### RQ2 V&V techniques

Template: `rq2_vv_techniques_template_qcc_de_1_0_draft.csv`. One substantively distinguishable V&V technique or mechanism, not generic performance evaluation.

| Order | Column | Meaning/rule |
|---:|---|---|
| 1 | paper_id | Authoritative publication identifier; foreign key to the 243-record worklist and wide publication row. |
| 2 | rq2_item_id | Globally unique <paper_id>-RQ2-001 item key; deterministic contiguous numbering per publication. |
| 3 | technique_class | Single exact code from wide technique_classes; one distinguishable method/mechanism. |
| 4 | technique_name | Actual source method/tool name for this mechanism. |
| 5 | analysis_mode | Dominant analysis mode; HYBRID static+dynamic, FORMAL proof/logic; NOT_APPLICABLE explicit no mode; UNCLEAR ambiguous. |
| 6 | test_level | Source-described unit, integration, system, component or other level; open terminology, no inferred level. |
| 7 | target_artifact | Specific software/model/circuit/test artifact targeted by this technique. |
| 8 | lifecycle_phase | Same technique’s source-supported lifecycle phase(s); existing lifecycle_phases vocabulary, canonical semicolon order only for explicit multi-phase coverage. OTHER requires human review; never infer from title/venue. |
| 9 | quality_property | Concise normalized source-grounded OPEN_TEXT quality property; preserve source terminology; NR if unreported. No controlled taxonomy and no quality inference from evaluation alone. |
| 10 | oracle_or_criterion | Actual expected-output relation, specification, assertion, coverage or acceptance criterion. |
| 11 | noise_handling | Reported handling of stochastic outputs/physical noise and its role in test/analysis assessment. |
| 12 | execution_environment | Actual simulator, hardware, mixed or nonexecuting/formal environment; distinguish planned from executed. |
| 13 | technique_output | Diagnostic, tests, proof, counterexample or other actually reported output of this mechanism. |
| 14 | evidence | Concise paraphrased source support for this item, distinct from unsupported reviewer claims. |
| 15 | locator | Reproducible physical PDF page and/or section/table/figure/algorithm/appendix/chapter for this item. |
| 16 | extractor | Actual item extractor; no presumed completed attribution. |
| 17 | confidence | HIGH/MEDIUM/LOW; LOW requires review. |
| 18 | human_review_required | YES/NO; ambiguity, UNCLEAR, OTHER or LOW requires YES plus concrete notes. |
| 19 | notes | Item-specific caveats, proposed category, uncertainty and provenance; NR if none. |

#### RQ3 representations

Template: `rq3_representations_template_qcc_de_1_0_draft.csv`. One substantively relevant software/program/model representation; implementation-only structures retain their actual role.

| Order | Column | Meaning/rule |
|---:|---|---|
| 1 | paper_id | Authoritative publication identifier; foreign key to the 243-record worklist and wide publication row. |
| 2 | rq3_item_id | Globally unique <paper_id>-RQ3-001 item key; deterministic contiguous numbering per publication. |
| 3 | representation_name | Source or concise normalized name of this individual representation. |
| 4 | representation_type | Open text identifying actual kind and role (e.g. metamodel versus internal IR); no automatic modeling inference. |
| 5 | abstraction_level | Single exact wide abstraction_levels code for this representation. |
| 6 | modeling_approach | Reported modeling/representation approach and whether substantive or implementation-only. |
| 7 | language_or_notation | Source language/notation defining this representation, not every language mentioned. |
| 8 | entities | Defined entities/elements of this representation; unique lexical semicolon list if needed. |
| 9 | relationships | Defined associations/dependencies/multiplicities of this representation. |
| 10 | properties | Defined attributes and meanings of this representation. |
| 11 | transformation | Specific reported input/output representation transformation or NA. |
| 12 | architecture_role | Actual architectural or internal implementation role; do not infer modeling contribution. |
| 13 | source_explicit | YES rule/representation explicitly stated; NO source-supported implicit role/condition; UNCLEAR requires review. No reviewer-derived RQ4 rule. |
| 14 | evidence | Concise paraphrased source support for this item, distinct from unsupported reviewer claims. |
| 15 | locator | Reproducible physical PDF page and/or section/table/figure/algorithm/appendix/chapter for this item. |
| 16 | extractor | Actual item extractor; no presumed completed attribution. |
| 17 | confidence | HIGH/MEDIUM/LOW; LOW requires review. |
| 18 | human_review_required | YES/NO; ambiguity, UNCLEAR, OTHER or LOW requires YES plus concrete notes. |
| 19 | notes | Item-specific caveats, proposed category, uncertainty and provenance; NR if none. |
#### RQ4 source constraints

Template: `rq4_constraints_template_qcc_de_1_0_draft.csv`. One distinguishable source-supported validation condition; no reviewer-derived constraint.

| Order | Column | Meaning/rule |
|---:|---|---|
| 1 | paper_id | Authoritative publication identifier; foreign key to the 243-record worklist and wide publication row. |
| 2 | rq4_item_id | Globally unique <paper_id>-RQ4-001 item key; deterministic contiguous numbering per publication. |
| 3 | source_constraint_term | Source term naming this single condition. |
| 4 | normalized_constraint_type | Single exact wide constraint_types code, governing software/program/model validity or execution. |
| 5 | constraint_statement | Paraphrase only a source-supported condition; source_explicit records explicitness. Derived rules belong to RQ5. |
| 6 | constraint_formalism | Source formalism/language/logic or explicitly informal statement; do not invent executable enforcement. |
| 7 | constraint_scope | Software entities, properties, configurations, paths or behaviors governed by the condition. |
| 8 | check_time | Exact wide constraint_check_time codes, canonical semicolon order for multiple stages of one condition. |
| 9 | enforcement_mechanism | Actual enforcement/checker/proof/static or runtime mechanism; NR if none reported. |
| 10 | violation_outcome | Reported diagnostic, rejection, exception, failed assertion, counterexample or other consequence. |
| 11 | executable_or_checkable | YES when source establishes actual executable checker or checkable/provable mechanism; NO explicitly informal/noncheckable; NR unreported; UNCLEAR ambiguous. Never infer implementation. |
| 12 | source_explicit | YES rule/representation explicitly stated; NO source-supported implicit role/condition; UNCLEAR requires review. No reviewer-derived RQ4 rule. |
| 13 | evidence | Concise paraphrased source support for this item, distinct from unsupported reviewer claims. |
| 14 | locator | Reproducible physical PDF page and/or section/table/figure/algorithm/appendix/chapter for this item. |
| 15 | extractor | Actual item extractor; no presumed completed attribution. |
| 16 | confidence | HIGH/MEDIUM/LOW; LOW requires review. |
| 17 | human_review_required | YES/NO; ambiguity, UNCLEAR, OTHER or LOW requires YES plus concrete notes. |
| 18 | notes | Item-specific caveats, proposed category, uncertainty and provenance; NR if none. |
#### RQ5 operationalization candidates

Template: `rq5_operationalization_candidates_template_qcc_de_1_0_draft.csv`. One distinct operationalization/synthesis candidate with exact source-item traceability.

| Order | Column | Meaning/rule |
|---:|---|---|
| 1 | paper_id | Authoritative publication identifier; foreign key to the 243-record worklist and wide publication row. |
| 2 | rq5_item_id | Globally unique <paper_id>-RQ5-001 item key; deterministic contiguous numbering per publication. |
| 3 | source_rq1_item_id | Exact RQ1 item foreign key(s) or NA; same publication, deterministic unique order. |
| 4 | source_rq2_item_id | Exact RQ2 technique item foreign key(s) or NA; existing same-publication typed IDs, unique and sorted by item number. Notes are not a substitute. |
| 5 | source_rq3_item_id | Exact RQ3 item foreign key(s) or NA; same publication, deterministic unique order. |
| 6 | source_rq4_item_id | Exact RQ4 item foreign key(s) or NA; same publication, deterministic unique order. |
| 7 | model_observability | Supported extent to which phenomenon/property is explicitly model-represented, statically derivable or requires runtime evidence. |
| 8 | required_model_elements | Elements/properties/relations required to express/check the source-supported phenomenon; mark reviewer interpretation in rq5_evidence. |
| 9 | runtime_dependency | Concise source-supported runtime/noise/hardware dependency or explicit independence; NR if unreported. |
| 10 | source_explicit_model_rule | Only a rule/property explicitly represented in the source, paraphrased with its locator; never a reviewer-proposed rule. |
| 11 | candidate_constraint | Clearly marked candidate model-level validation rule supported by a source phenomenon; not a demonstrated implementation or detection result. |
| 12 | candidate_mutation_operator | Candidate meaningful transformation/violation pattern with source support; mutation operators are not observed defects. |
| 13 | candidate_benchmark_scenario | Candidate reproducible or conceptually reproducible model-validation scenario with supported inputs and expected property; not a newly executed benchmark. |
| 14 | synthesis_basis | Publication-level summary of item-level synthesis provenance: REVIEWER_DERIVED if any RQ5 candidate is reviewer-derived; SOURCE_EXPLICIT only if all populated candidates are source-explicit. Each distinct RQ5 item has its own basis and source links. |
| 15 | synthesis_confidence | Strength of traceability/model-operationalization support, not screening eligibility: HIGH explicit and precise, MEDIUM plausible supported derivation, LOW weak/ambiguous, NA no supported synthesis. |
| 16 | supporting_evidence | Concise located support and per-entry SOURCE_EXPLICIT/REVIEWER_DERIVED provenance for this candidate; source rule provenance remains separate. |
| 17 | locator | Reproducible physical PDF page and/or section/table/figure/algorithm/appendix/chapter for this item. |
| 18 | extractor | Actual item extractor; no presumed completed attribution. |
| 19 | human_review_required | YES/NO; ambiguity, UNCLEAR, OTHER or LOW requires YES plus concrete notes. |
| 20 | notes | Item-specific caveats, proposed category, uncertainty and provenance; NR if none. |

### Refinement provenance

Researcher approval is the explicit schema-refinement instruction in this session; no pilot execution/freeze approval is inferred. Authorized modified draft files and their pre-refinement SHA-256 hashes:

- `literature/extraction/protocol/data_extraction_codebook_qcc_de_1_0_draft.csv`: `1736f81cb88db99643cd2e7a0c2302e9b85767b810af6de41d00a3d0e8f5b65b`
- `literature/extraction/protocol/data_extraction_protocol_qcc_de_1_0_draft.md`: `fb316989967ddaaec93757b2ea0162412dbdeef408653f2f8fa7ee0263967973`
- `literature/extraction/protocol/data_extraction_template_qcc_de_1_0_draft.csv`: `84cf1333a0cabe66fddae0c45bcec1630455cfe58415603a2aa7a873b65b7d74`
- `literature/extraction/protocol/qcc_de_1_0_draft_validation.md`: `23bc67ab5cbcfb19af8cf776e9b714f6bc54909f617198e2c9a3d16f0da96837`
- `literature/extraction/protocol/validate_qcc_de_1_0_draft.py`: `79e62220d91353b592b914694229b6e8d3f60ae30ede80ff75331d784ac7684a`

## Final minimal pre-pilot traceability correction — 2026-10-09

QCC-DE-1.0-DRAFT remains **NOT FROZEN**. No extraction has begun and no pilot paper is read for extraction. The wide publication schema stays 92 fields with no data rows; the same 20-record pilot membership/order/metadata and selection report remain byte-identical. RQ1/RQ3/RQ4 templates are unchanged.

The normalized RQ2 table now has 19 columns: lifecycle_phase and quality_property are inserted immediately after target_artifact. lifecycle_phase uses the existing exact order REQUIREMENTS;DESIGN;IMPLEMENTATION;COMPILATION;TESTING;DEPLOYMENT;RUNTIME;MAINTENANCE;CROSS_CUTTING;OTHER. Multiple phases are allowed only for the SAME technique explicitly spanning those phases; no duplicate or out-of-order values, no inference from title/venue, OTHER requires human review and concrete notes. Global NR/NA/UNCLEAR missingness applies as a sole token; UNCLEAR requires review.

quality_property is concise normalized source-grounded open text, not a controlled quality taxonomy. Correctness, reliability, testability, robustness, fidelity, maintainability, security and performance are illustrative source terminology only. Preserve meaningful source terms; use NR if no property is reported. Do not infer quality merely because a technique is evaluated. Evidence and locator must support the technique-specific phase/property claims.

The normalized RQ5 table now has 20 columns, with source_rq2_item_id immediately after source_rq1_item_id. It uses the same foreign-key policy as RQ1/RQ3/RQ4: NA when not derived from an RQ2 technique; otherwise exact <paper_id>-RQ2-001 etc. IDs must exist in the supplied RQ2 item table, match paper_id and RQ type, be unique and sorted by item number when semicolon-separated. NR/UNCLEAR are not substitutes for the key. Notes cannot replace the structured foreign key. The previous notes-only workaround is removed.

Structured links support **REVIEWER SYNTHESIS** chains such as RQ1 quality phenomenon → RQ3 representation → RQ4 source constraint → RQ5 candidate constraint; RQ2 validation technique → RQ5 model-level operationalization candidate; and RQ1 phenomenon + RQ2 validation mechanism + RQ3 model representation → RQ5 candidate executable validation rule. These are reviewer synthesis unless the publication explicitly states the corresponding chain. No causal validity, implemented executable checker or fault-detection result is inferred.

This is a researcher-authorized pre-pilot schema correction under the same draft version. Pre-correction hashes of the six authorized modified artifacts are recorded for methodological traceability:

- `literature/extraction/protocol/data_extraction_codebook_qcc_de_1_0_draft.csv`: `a1cad291b5433af631b6795c7fed6122a27a81d516d5d38a4ce0864a53c55982`
- `literature/extraction/protocol/data_extraction_protocol_qcc_de_1_0_draft.md`: `51ca9db7eb894d7b98189fa5064adf857621adb72d29391886d186394632bbad`
- `literature/extraction/protocol/qcc_de_1_0_draft_validation.md`: `09774289fae12f7a8302dd4db2259e3274ce64faf2b36df2307ae7b94caa15b3`
- `literature/extraction/protocol/rq2_vv_techniques_template_qcc_de_1_0_draft.csv`: `a01207a9fbb4dcf0e0ad3b8e3d70b671abfa7dac393a8bc28464bb3c1cdc50b4`
- `literature/extraction/protocol/rq5_operationalization_candidates_template_qcc_de_1_0_draft.csv`: `b2b5c73d5c0d4d2614527d9f4b03c3d5202fb790d6e784af2b873608bcdbea11`
- `literature/extraction/protocol/validate_qcc_de_1_0_draft.py`: `2af91d34743fe72f17a715205f9f935be7b9a0b0e13b85d67baf4c502bb968eb`


## POST-PILOT RESEARCHER-APPROVED DRAFT REFINEMENT ROUND 1

Date: 2026-10-09. Version remains QCC-DE-1.0-DRAFT; NOT FROZEN. These are approved extraction-methodology changes, not screening changes. Pre-change protocol and codebook are preserved byte-for-byte in literature/extraction/pilot/reconciliation/history/ with pre-change SHA-256 hashes in the round-1 provenance artifact. Historical scientific extraction, review queues, proposals and validation remain immutable.

TEST_CASE_GENERATION: A testing technique whose substantive mechanism is the generation of test cases, test inputs, test prefixes, or equivalent executable test stimuli, when no more specific existing technique class adequately characterizes the mechanism. Automation alone is insufficient; if SEARCH_BASED_TESTING, FUZZING, COMBINATORIAL_TESTING, PROPERTY_BASED_TESTING, COVERAGE_GUIDED_TESTING, etc. more precisely describes the technique, use the more specific class. Do not use TEST_CASE_GENERATION merely because a tool automatically runs tests.

COVERAGE_GUIDED_TESTING: A testing technique in which coverage feedback or satisfaction of coverage objectives actively guides test-input/test-case generation, selection, exploration, or prioritization. A publication that merely DEFINES, MEASURES, or REPORTS a coverage criterion is not automatically COVERAGE_GUIDED_TESTING. Coverage criteria alone belong primarily in oracle_or_criterion or other appropriate descriptive fields.

Repository mining, defect-report classification, issue-label prediction, text classification of bug reports, or taxonomy construction alone does NOT satisfy RQ2 V&V technique presence unless the publication demonstrates a direct substantive role in a testing, debugging, program-analysis, verification or validation workflow. Such evidence may still contribute to RQ1 quality phenomena, study characterization, evidence_basis = REPOSITORY_MINING, and contribution_types = EMPIRICAL_CHARACTERIZATION and/or TAXONOMY. This extraction boundary does not reopen historical FT eligibility.

Canonical technique-class order preserves every existing code in order and inserts TEST_CASE_GENERATION then COVERAGE_GUIDED_TESTING immediately before OTHER. The normalized singular technique_class uses the same vocabulary as the wide technique_classes. No field/schema changes. AUTOMATED_TEST_GENERATION, QUANTUM_INPUT_GENERATION and ISSUE_REPORT_CLASSIFICATION are not approved codes.

Researcher decisions: P001 ACCEPT (authorized validator scope; no scientific change); P002 MODIFY (use TEST_CASE_GENERATION only if substantive generation is supported); P003 ACCEPT_WITH_BOUNDARY; P004 MODIFY (use TEST_CASE_GENERATION, not a quantum-specific input-generation code); P005 REJECT. Targeted applications to LC0058 and LC0075 remain recommendations until source adjudication; LC0026 Section II.B.2 does not specify a substantive generation mechanism, so its existing OTHER code is retained pending the later derived reconciliation. Original CODEX rows are untouched.

The 21 REVIEWER_DERIVED RQ5 units are approved in principle as candidates only where existing grounding/locators/links remain valid. Retain REVIEWER_DERIVED and MEDIUM confidence where recorded, stated limits and source/reviewer separation. No empirical detection effectiveness is established; mutation operators remain distinct from observed bugs. A specifically affected candidate remains open if a targeted source conflict undermines its own grounding.

LC0075/LC0089 and LC0238/LC0248/LC0249 remain POSSIBLE / OTHER_RELATED; no publication merging, SAME_EMPIRICAL_STUDY inference or independent-study count. LC0051 predecessor relation remains CONFIRMED / OTHER_RELATED. Routine calibrations resolve interpretation flags without rewriting original scientific rows. Final derived scientific layers wait for the six targeted researcher decisions.

The original validator and historical post-fix PASS describe the prior draft. This round changes only protocol/codebook and creates reconciliation artifacts; its hard-coded vocabulary/path whitelist must be separately synchronized before validating future reconciled scientific outputs. Round-1 validation checks these authorized changes independently and does not rewrite historical validation evidence.
