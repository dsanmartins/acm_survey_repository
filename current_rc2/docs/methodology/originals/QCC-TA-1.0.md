# Title/abstract screening protocol

Protocol ID: QCC-TA-1.0  
Freeze date: 2026-10-01  
Status: frozen before record-level eligibility decisions; execution awaits researcher approval.

## 1. Review objective

Identify literature that may provide evidence for empirically grounded, model-level validation of quantum software. The planned later evidence chain is empirical quantum-software evidence → fault/defect/smell/testing evidence → model-level observability → metamodel information → constraints → mutation operators → benchmarks and evaluation. This is a research direction, not a finding or a requirement that a paper already support the proposed solution.

Eligible evidence may concern bugs/faults, patterns/taxonomies, testing/mutation testing, debugging, static/program analysis, software smells, modeling/MDE/metamodeling/DSLs, structural/software validation, constraints/invariants or relevant secondary studies. Papers need not propose constraints or model-level validation themselves. This protocol does not modify research questions or approve subsequent experimental development.

## 2. Scope of title/abstract screening

First-stage screening uses **title, abstract and exported metadata only**. The closed electronic-search input is `literature/metadata/corpus_extended.csv`, containing 343 candidate bibliographic records, not an included-study set. Use exported author/indexed keywords and bibliographic fields when helpful, keeping their origin explicit. Where multiple exported versions exist, retain source attribution and document material conflicts rather than silently choosing one. Do not infer missing content or consult full texts at this stage.

Chronology: primary S1–S3 were executed on 2026-09-30 (508 occurrences → 320 records; 188 duplicate occurrences). Control-paper sensitivity analysis then motivated supplementary S4, executed on 2026-10-01 in Scopus and conceptually replicated in WoS. S4 produced 41 occurrences → 26 unique publications, with 3 primary overlaps and 23 additions. The extended corpus therefore has 343 records. S4 is supplementary, never an original primary search.

The corpus, raw exports and queries remain frozen. Screening decisions will be recorded separately; no corpus record is deleted or rewritten. Full-text eligibility and evidence extraction are later, separate stages. This freeze task creates no screening rows or decisions, included/excluded sets, downloads or full-text assessments.

## 3. Inclusion criteria

All three criteria are required. At this stage, evidence of potential contribution is sufficient; do not require already extracted findings.

**I1 — Quantum-software context.** The study concerns quantum software, quantum programs, quantum circuits, quantum programming, or hybrid quantum-classical software/systems.

**I2 — Relevant software-engineering evidence.** The study potentially contributes evidence in at least one category:

- **A:** Bugs, faults, defects, bug patterns, fault patterns, technical software defects, or software/code smells in quantum software.
- **B:** Software testing, mutation testing, debugging, static analysis, program analysis, software validation, verification techniques with a software-engineering purpose, or software-quality analysis for quantum programs.
- **C:** Software modeling, model-driven engineering, metamodeling, software DSLs, UML/model representations, software architecture/model representations, or software variability relevant to quantum/hybrid software.
- **D:** Constraints, invariants, well-formedness, consistency rules, structural validation, or model/program validation applicable to quantum software, quantum programs, quantum circuits, or hybrid quantum-classical software.

**I3 — Software-engineering relevance.** The contribution has an identifiable software-engineering, software-development, software-quality, program-analysis, testing, modeling, or validation perspective relevant to the research objective.

An identifiable software perspective need not use the exact phrase “software engineering”. Neither primary empirical study status nor compatibility with the current metamodel is required.

## 4. Exclusion criteria

Apply only when exported evidence supports the exclusion confidently. Do not exclude merely because a contribution belongs to a broad application, hardware or compilation area.

| Code | Criterion |
| --- | --- |
| E1 | **Non-software quantum research:** pure quantum physics, quantum information theory, quantum chemistry or mathematical quantum computing without an identifiable quantum-software-engineering contribution. |
| E2 | **Quantum application only:** quantum machine learning, optimization, chemistry, finance, medicine, engineering or other application papers merely using quantum algorithms/software without addressing software engineering, software faults, testing, program analysis, modeling, validation or software quality. |
| E3 | **Hardware/physical error focus only:** hardware calibration, physical noise, quantum error correction, error mitigation, decoherence, device characterization or hardware reliability without a relevant software-level contribution. |
| E4 | **Compilation/optimization only:** compilation, transpilation, circuit optimization, routing, mapping, scheduling, synthesis or hardware allocation without a relevant software-engineering, fault, testing, modeling, validation or software-quality issue. |
| E5 | **Terminological false positive:** model, constraint, fault, feature, validation, error, testing or comparable terms refer only to an application domain, mathematical formulation, ML model, optimization problem, hardware, physical system or another non-software meaning. |
| E6 | **Aggregate/non-study record:** proceedings volumes, front matter, indexes, calls for papers, editorials without substantive relevant contribution or other aggregate records that do not themselves constitute an identifiable relevant scientific study. |
| E7 | **Duplicate publication:** a previously undetected bibliographic duplicate already represented by another record. |

Transpilation/compilation papers explicitly investigating software defects, code smells, correctness, validation, testing or software-quality consequences must not be automatically excluded under E4. Similarly, application and hardware papers with identifiable relevant software-level contributions are not excluded solely on those labels. An editorial or roadmap with a substantive qualifying contribution is not automatically E6.

Every EXCLUDE decision must have **one primary code E1–E7**. Record additional applicable codes separately, without repeating the primary code. Select the code most directly supported by the recorded evidence; explain the choice if several overlap. Secondary codes are not counted as additional excluded records. Do not invent an exclusion code or stretch a definition to fit a record. If the evidence does not support a code confidently, retain UNCERTAIN and document the unresolved reason.

## 5. Decision categories

| Decision | Meaning at this stage |
| --- | --- |
| INCLUDE | I1–I3 are satisfied or supported as potentially satisfied, with no clear exclusion. Retain for later full-text eligibility; this is not final scientific inclusion. |
| EXCLUDE | Available evidence supports a clear failure of eligibility with an applicable E1–E7 reason. |
| UNCERTAIN | Metadata are insufficient, ambiguous or conflicting, or eligibility requires full-text information. Retain for later resolution; do not silently treat as excluded. |

No default decision is assigned to an unassessed record. INCLUDE does not establish real-world fault evidence, model-level observability, scientific quality or support for the proposed solution.

## 6. Decision algorithm

During the later approved screening phase:

1. Determine whether I1 is satisfied or plausibly satisfied. NO → EXCLUDE with an appropriate supported exclusion code; UNCLEAR → UNCERTAIN.
2. Determine whether at least one I2 category is potentially satisfied. NO → EXCLUDE with an appropriate supported code; UNCLEAR → UNCERTAIN.
3. Determine whether I3 is satisfied or plausibly satisfied. NO → EXCLUDE with an appropriate supported code; UNCLEAR → UNCERTAIN.
4. Check whether a clear E1–E7 criterion applies. YES → EXCLUDE; UNCLEAR → UNCERTAIN.
5. Otherwise → INCLUDE.

Apply the uncertain-case safeguards in section 7 throughout. A missing abstract triggers UNCERTAIN, rather than inferring its contents from title or keywords. “Plausibly satisfied” requires identifiable exported evidence for a potential contribution; mere speculation is UNCLEAR. A confirmed bibliographic duplicate may be logged separately for audit without inferring scientific eligibility from its identity.

Record the actual title/abstract evidence, criterion values and reasoning. Do not inherit earlier supplementary gap annotations as eligibility decisions. Do not use citation counts, search stage, database, control status, PDF availability or apparent support for the planned framework to determine eligibility.

## 7. Uncertain-case policy

Use UNCERTAIN rather than EXCLUDE when:

- The abstract is missing or too vague.
- Software relevance is plausible but unclear.
- “Model”, “fault”, “constraint”, “testing” or other terms have ambiguous meanings.
- A hybrid quantum-classical contribution may contain relevant software-engineering evidence.
- Eligibility depends on full-text information.

Document the missing or ambiguous evidence in `uncertainty_reason`. Do not infer what an absent abstract or unconsulted full text would say. Missing DOI, authors or year alone do not establish scientific exclusion; record the metadata issue and assess whether the available title/abstract evidence is sufficient. Conflicting metadata that materially affect eligibility warrant UNCERTAIN.

UNCERTAIN is a conservative safeguard against false exclusions. Its resolution belongs to a later approved stage, with the original decision retained in the audit trail. No full-text reading is authorized by this protocol-freeze task.

## 8. Secondary-study policy

Systematic reviews, mapping studies, surveys, taxonomies, roadmaps and other secondary studies are not excluded merely because they are not primary empirical studies. Retain them at title/abstract screening if they satisfy I1–I3. They may supply terminology, taxonomies, datasets, fault/testing classifications, related primary studies or future backward/forward snowballing seeds. Evidence type and evidentiary strength will be classified later; snowballing is not performed in this task.

## 9. Terminology distinctions

Preserve the paper’s own terms. Do not interchange bug, fault, defect, error, code smell, technical debt, mutation operator and constraint violation.

- A code smell is not automatically evidence of a software fault.
- A mutation operator is not automatically evidence that its corresponding defect occurs in real quantum software.
- A testing technique is not automatically empirical evidence of real-world defects.
- A model constraint is not automatically evidence of semantic correctness.
- Static analysis is not automatically model-level validation.

Keep syntactic validity, structural well-formedness, model consistency, quantum-circuit semantics, algorithmic correctness, physical realizability and hardware compatibility distinct. Domain/physical constraints do not automatically mean software-model constraints. These distinctions guide interpretation without narrowing eligibility to papers that already validate models.

## 10. Model-level observability policy

**Model-level observability is not an inclusion criterion.** A paper may be relevant even if its reported issue cannot be represented in the current metamodel. Whether evidence is model-level observable, source-code-only, runtime-only, hardware-dependent, semantic or outside the current metamodel is determined later during evidence extraction. Do not derive fault categories, metamodel changes, constraints or mutation operators during screening. This prevents selection bias toward the existing constraint framework.

## 11. Duplicate and study-family policy

Bibliographic deduplication has already been performed. Use E7 only for a previously undetected duplicate that becomes obvious from available bibliographic evidence. Record the counterpart `paper_id` and identity evidence in screening notes; retain both candidate records and their provenance in the frozen corpus. Uncertain duplicate identity is flagged for review, not forced into E7.

Conference paper, journal extension, tool paper, dataset paper and follow-up empirical study may remain distinct publications within one research family. Do not collapse them or label them E7 merely because they share a project, tool, authors, study or topic. An extended journal article and an earlier conference paper are not duplicates unless they are the same bibliographic publication. Potential family relationships may be noted for later review; no family grouping is constructed during this freeze task. Historical primary identity flags remain bibliographic issues rather than automatic eligibility decisions.

## 12. Control-paper policy

Controls present in the candidate corpus undergo exactly the same eligibility criteria as all other records. Control status gives no automatic INCLUDE, EXCLUDE or UNCERTAIN decision. The control inventory and its prior full-text coverage annotations are not substituted for first-stage exported metadata evidence. Control coverage describes search sensitivity, not eligibility or recall. Neither additional control recovery nor primary/supplementary provenance determines a decision.

## 13. Screening data schema

The future table is separate from `corpus_extended.csv`. No populated table or included/excluded set is created now. `paper_id` maps to the stable `extended_corpus_id`/`corpus_id` (LC identifiers); do not renumber publications. Store one decision per paper per screening round and reviewer, preserving subsequent reassessments as new rows or a versioned audit.

| Field | Allowed values or specification |
| --- | --- |
| paper_id | Existing stable LC identifier from the extended corpus. |
| title | Exported corpus title; retain provenance if an alternate exported version supplies evidence. |
| year | Exported year; blank if missing, without inference. |
| decision | INCLUDE, EXCLUDE, UNCERTAIN. |
| primary_exclusion_code | Exactly one of E1–E7 for EXCLUDE; blank for INCLUDE/UNCERTAIN. |
| secondary_exclusion_codes | Semicolon-separated additional E1–E7 codes for EXCLUDE, or blank. |
| i1_quantum_software | YES, NO, UNCLEAR. |
| i2_relevant_evidence | YES, NO, UNCLEAR. |
| i2_category | A, B, C, D, MULTIPLE, NONE, UNCLEAR. |
| i3_software_engineering | YES, NO, UNCLEAR. |
| evidence_from_title | Exact short excerpt or faithful evidence note, with source attribution where necessary. |
| evidence_from_abstract | Exact short excerpt or faithful evidence note; explicitly record absence when missing. |
| uncertainty_reason | Required explanation for UNCERTAIN; otherwise blank unless residual uncertainty is documented. |
| screening_notes | Reasoning, metadata conflicts, secondary reasons, keyword evidence or duplicate counterpart/evidence. |
| screening_round | Nonempty round identifier, such as TA-1; distinguish later reassessment rounds. |
| reviewer | Nonempty stable reviewer identifier. |
| i2_categories_detail | A semicolon-separated subset of A–D when MULTIPLE; may repeat a single category for clarity. |
| evidence_from_metadata | Optional keyword/bibliographic evidence with exported database/source-field attribution. |
| protocol_version | QCC-TA-1.0, or a documented subsequent version. |

For I2=YES, use A/B/C/D or MULTIPLE; MULTIPLE requires the exact categories in `i2_categories_detail`. For I2=NO use NONE; for I2=UNCLEAR use UNCLEAR unless a known partial category is explained in notes. A YES indicates evidence of the potential qualifying contribution, not validation of its claims.

Do not assign criterion values without assessing the relevant metadata. If the algorithm stops early, unassessed downstream criteria may remain blank with “not assessed after decision gate” in notes; blank is an unassessed state, not an additional substantive criterion value. Completed decisions must have the applicable decision evidence, a reviewer and round. Record-level table validation will check IDs, allowed values, primary-code requirements and uncertainty explanations when screening is later authorized. No reviewer-count, agreement statistic or completed screening round is claimed here.

## 14. Protocol freeze statement

**Freeze date: 2026-10-01.**

“This screening protocol was defined before record-level title/abstract eligibility decisions were performed on the extended 343-record candidate corpus.”

The existing S4 terminology-gap analysis was lightweight search-coverage annotation, not scientific eligibility screening. Previous control-paper coverage work served search sensitivity and did not constitute corpus eligibility decisions. This protocol therefore precedes record-level eligibility decisions for the extended corpus.

Protocol version QCC-TA-1.0 is frozen. Criteria must not be silently modified or retrospectively adjusted to fit records or favor the planned solution. Researcher approval is required before beginning the next screening phase. This document authorizes no screening in the present task.

Frozen input: `literature/metadata/corpus_extended.csv` (343 records). Input SHA-256: `fa0383b6a93954556036292873bd221ec52889d6ec2b1878fe8e51c9540cffde`.

## 15. Protocol deviations policy

Any later change to a criterion, its interpretation, the decision algorithm or an operational policy that may affect eligibility must be documented as a protocol deviation before applying it. Retain the original frozen version and its checksum; publish a separately versioned amendment rather than silently overwriting the rules.

Each deviation must record:

- Date.
- Original rule, with protocol version and section.
- Revised rule.
- Rationale.
- Records potentially affected (explicit IDs or a reproducible set definition).
- Whether previously screened records were reassessed; if so, which records, by whom, in which round and with what recorded changes; if not, why not.

Maintain a traceable deviation log and obtain researcher review for substantive eligibility changes. Preserve prior decisions rather than replacing their history. When a clarification could change a decision, treat it as a deviation, not an undocumented editorial correction. Report deviations and reassessment status in later screening summaries. No deviation or screening decision has been made in this protocol-freeze task.
