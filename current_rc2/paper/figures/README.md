# Editable, reproducible scientific figures

All manuscript and supplemental scientific figures are rendered by Python and Matplotlib. The authoritative figure sources are the scripts below and their explicit inputs, never an edited PDF, SVG, PNG, or AI-generated image. Styling does not authorize a scientific classification change.

## Independent regeneration

Run these commands from the repository root using the pinned environment (`requirements.txt`). Each script also works from another working directory when invoked by its absolute path; no `PYTHONPATH` is needed.

```bash
.venv/bin/python paper/figures/fig01_study_selection.py
.venv/bin/python paper/figures/fig02_taxonomy_tree.py
.venv/bin/python paper/figures/fig03_rq2_bubble.py
make figures
```

`make figures` reproduces the existing validated aggregates, validates scientific inputs, and invokes the same three scripts. It does not maintain a separate rendering implementation. No command accesses Insync, private PDFs, or the Internet. Existing PDF filenames used by LaTeX are preserved.

| Figure | Editable source | Explicit inputs | Output stems |
| --- | --- | --- | --- |
| F1: recorded study selection | `fig01_study_selection.py` | `docs/methodology/records/search_runs.csv`, `title_abstract.csv`, `fulltext.csv`, `selection_inventory_bridge.csv`, `historical_accounting.json`; `data/publications.csv`, `data/items.csv`; method seal manifest | `study_selection` |
| F2: conceptual bands and complete vocabulary panels | `fig02_taxonomy_tree.py` | `taxonomies/categories.csv`, `data/scopes.csv`, `results/provenance.json` | `integrated_taxonomy`, `taxonomy_complete`, `taxonomy_rq1`–`taxonomy_rq5` plus `_pageN` continuations |
| F3: RQ2 evidence map | `fig03_rq2_bubble.py` | `results/rq2_bubble.csv`, reconciled against item, scope, membership, category, publication, authority, reference-cell, and reference-total records | `rq2_bubble` |

Every stem produces **PDF, SVG, PNG, and a `.provenance.json` sidecar**. The sidecar lists exact input paths and hashes, generator/helper code hashes, effective visualization parameters, canvas dimensions, scientific summary values, output hashes, and Matplotlib version. Historical F1 and F2/F3 input lists are in `src/qcc/figure_data.py`; the active F1 list in `src/qcc/effective_screening.py` adds the authorized addendum, event, and effective-layer inputs. The F1 method seal manifest supplies transitive provenance for the archived protocol records. `results/manuscript_figure_manifest.json` collects all default outputs and their provenance after `make figures`, including F2 continuation panels listed in `paper/figures/taxonomy_views.json`.

## F1: PRISMA-inspired recorded selection flow

`fig01_study_selection.py` uses a PRISMA-inspired visual organization, without claiming full PRISMA 2020 reporting compliance. It preserves the executed QCC process, not a newly conducted selection exercise. Five gray phase strips identify Identification, Screening, Full-text eligibility, Included, and Subsequent analytical coverage. The last phase is a QCC-specific post-selection extension, separated by a rule and dashed connector. It is not a new eligibility exclusion stage.

```bash
.venv/bin/python paper/figures/fig01_study_selection.py
.venv/bin/python paper/figures/fig01_study_selection.py --output-dir /tmp/qcc-selection-preview
PYTHONPATH=src:tests .venv/bin/python -m unittest test_study_selection test_bibliography -v
```

Use an equivalent prepared interpreter when `.venv` is absent. The entry point works independently from any working directory, requires no network, and preserves `make figures`. It exports `study_selection.pdf` and `.svg` as vectors, a 300-DPI `.png`, and a `.provenance.json` sidecar. Effective statistics are checked for byte identity before repository output is generated, rather than rewritten.

The active `qcc.effective_screening.selection_payload()` loads the researcher-authorized LC0297/E8 effective layer. The historical `qcc.figure_data.selection_payload()` and its validator remain unchanged, preserving original 243/9/1 accounting. The addendum and event supply the effective 243/10/0 accounting; no new assessment is performed. Explicit scientific sources are `docs/methodology/records/search_runs.csv`, `title_abstract.csv`, `fulltext.csv`, `selection_inventory_bridge.csv`, `historical_accounting.json`, `data/publications.csv`, `data/items.csv`, and `docs/methodology/SHA256_MANIFEST.json`. The method seal preserves transitive archived-source provenance. Additional active inputs include the subsequent addendum, event, evidence snapshot, authority/preservation manifests, effective CSV, effective statistics, and new generator; their paths and hashes are recorded in F1 provenance. Every sidecar records those exact input paths/hashes and generator/helper hashes; removing the old canvas source footer does not discard provenance. No private source or Internet access is needed.

`STYLE` controls canvas dimensions, named fonts, the checked DejaVu Sans family, `boxes` and phase rectangles, `routes`, palette, border styles, corner radius, padding, line spacing, actual-font wrapping width fraction, arrow line/head settings, and the analytical separator. Positions are editable diagram coordinates; `limits` define their mapping to the canvas. Automatic wrapping uses the selected font and available physical width. A label that cannot fit or a box too short for its text stops rendering; fonts are not silently reduced.

All route segments are horizontal or vertical, with explicit right-angle vertices. The primary and S4 branch join has equal horizontal offsets and vertical drops. Geometry validation rejects diagonal segments, ports at box corners, lines through boxes, overlapping route segments, and crossings without a shared endpoint. Rendered text extents are checked against their panels, and text-pair overlap is rejected. Arrowheads terminate at box-side ports. Blue identifies searches and retained records; gray identifies phases and structure; ochre identifies distinct excluded, unresolved, and retrieval/identity states. Exclusions use solid borders, the reserved unresolved style uses dashed borders, and retrieval/identity exceptions use dotted borders, in addition to explicit labels. The effective ten exclusions include nine historical exclusions and the subsequent LC0297/E8 resolution. The historical unresolved decision remains in its sealed source record; it is not displayed as a current unresolved flow branch.

The separate read-only accounting guard checks all eight requested identities plus pilot/main and analytical-coverage reconciliation (13 checks total). Mandatory populations remain: primary 508 occurrences minus 188 duplicates gives 320 retained records; S4 41 minus 15 gives 26 unique publications, minus three primary overlaps gives 23 additions; combined 549 minus 206 gives 343 candidates. Screening retains 255 included and one uncertain record for 256 full-text records. Three retrieval/identity cases have no scientific eligibility decision. The effective 253 dispositions comprise 243 included and ten excluded, with zero unresolved. The prior 243/9/1 distribution is retained as history. E8 was introduced only through the subsequent researcher-authorized addendum, not treated as an original rule. The 242 analytical publications and 240 item-bearing publications retain the LC0193 hold and LC0234/LC0299 item-absence distinctions. Selected publication records are not primary-study or independent-study counts.

F1 tests independently render twice and compare all four outputs byte for byte; check all recorded populations, decision-state labels/borders, symmetric joins, invalid-route rejection, and canvas/format customization without scientific changes. Other figure generators are not invoked by these focused tests.

## F2: conceptual dimensions and complete-category panels

F2 replaces the branching tree with five horizontal bands. The main figure gives one existing registered example per axis. Axis panels identify taxonomic predicates (P, blue), evidence/assessment descriptors (D, ochre), and provenance qualifiers (Q, purple), so color is never the only distinction. These are presentation roles already used by `qcc.figure_data.KINDS`, not new scientific categories or a formal study-quality assessment.

| Presentation dimension | Research question | Axes retained |
| --- | --- | --- |
| Quality Phenomena | RQ1 | Affected artifact, Manifestation, Phenomenon family, Origin, Evidence nature |
| Verification and Validation | RQ2 | Analysis mode, Technique family, Test level |
| Software Representations | RQ3 | Representation family, Representation role |
| Validation Conditions | RQ4 | Condition content, Formal role, Reported checkability |
| Model-Level Operationalization | RQ5 | Required information, Candidate provenance, Pairing provenance |

Origin remains a **P/blue taxonomic predicate** for deliberately constructed faults or mutations. Its placement beside an evidence descriptor does not turn it into a descriptor or a comprehensive causal taxonomy. Analysis mode, formal role, and required information also retain their existing predicate display roles. Evidence nature, test level, and reported checkability retain descriptor roles; candidate and pairing provenance retain qualifier roles. Reported checkability is source-supported reporting, not independent empirical verification. Reviewer-derived candidates are not source-established implementations, and pairing provenance does not approve any pending link.

```bash
# Main Figure 2 only
.venv/bin/python paper/figures/fig02_taxonomy_tree.py --view compact
# Full 86-record vector overview, also exported as SVG and PNG
.venv/bin/python paper/figures/fig02_taxonomy_tree.py --view complete
# All main, overview, and paginated complete domain panels
.venv/bin/python paper/figures/fig02_taxonomy_tree.py
# One complete domain, including any continuation panels
.venv/bin/python paper/figures/fig02_taxonomy_tree.py --view rq2
```

Use an equivalent interpreter with `requirements.txt` installed if `.venv` is absent. Independent absolute-path execution needs no `PYTHONPATH`. All formats and sidecars are written by the same Python source; no manual image edits are used.

`--view all` creates the main view, a continuous complete overview, and readable domain panels. Current pagination yields two RQ1 panels and one panel each for RQ2, RQ3, RQ4, and RQ5. Complete axes stay together on each page; the supplemental axis column is widened and axis words are never split. Four short labels share a row on Analysis mode, Formal role, and Reported checkability; their scientific meanings and P/D/Q roles are unchanged. The first panel keeps its original `taxonomy_rqN` stem; additional panels use `_page2`, `_page3`, etc. All pages of a domain must be read together. The canonical 86 labels appear exactly once across the six domain panels, and exactly once in the separate complete overview. Full labels are never abbreviated there. The overview is a long native-size vector page; the supplement uses the domain panels rather than shrinking it to a single sheet. Category text is 10.5 points before LaTeX scaling, and the supplemental pages retain approximately 9.8–10.5-point category text. Continuation pages, rather than smaller type, accommodate lengthy labels.

Default repository generation also writes `paper/supplements/taxonomy_views.tex`, which the supplement includes, and `paper/figures/taxonomy_views.json`, the output index. Preview output directories receive the index but do not overwrite the manuscript include. The original data-derived node and axis CSVs under `results/` are checked for byte identity and not rewritten. The existing `make figures` workflow uses the same generator and discovers continuation panels from the index.

Scientific loading remains in `src/qcc/figure_data.py`: `tree_records()` reads `taxonomies/categories.csv`; `taxonomy_context()` reads `data/scopes.csv` and `results/provenance.json`. No definitions are copied into the renderer. Original IDs, versions, definitions, and membership provenance remain authoritative. Each image sidecar records its exact canonical labels, IDs, versions, definitions, display kinds, effective presentation aliases, domain-to-RQ mapping, source hashes, and layout checks. The unchanged node CSVs retain the full scientific projection.

### Presentation aliases and version keys

Complete panels use canonical category names. The compact view uses only these readability aliases; all other names are unchanged:

| Category ID | Canonical name | Compact presentation |
| --- | --- | --- |
| SYN-RQ1-C0003 | REAL_OBSERVED | Real observed |
| SYN-RQ2-C0011 | DYNAMIC | Dynamic |
| SYN-RQ2-C0021 | UNIT_TESTING | Unit testing |
| SYN-RQ4-C0001 | ASSERTION | Assertion |
| SYN-RQ5-C0001 | REVIEWER_DERIVED | Reviewer-derived |

These aliases change token typography only and preserve the registered definitions. `COMPACT_ALIASES` is keyed by stable ID; each effective mapping is emitted in `display_records` in the provenance sidecars. Complete labels and definitions remain available in the complete figures and canonical CSV. Version key `v1` means `SA01-staging-definition-1`; `v2` means `SA01-staging-definition-2`. The full mapping is printed on complete panels and preserved in metadata. Unknown versions stop rendering until an explicit presentation key is supplied.

The layout expresses vocabulary organization, not empirical, semantic, or causal relationships, a validated causal chain, or an evaluated assurance metamodel. No new parent categories or V&V superfamilies are introduced. Completeness is limited to the frozen 86-record public projection, not inactive or conceivable categories. Coverage stays in the Results table and provenance: 422 incomplete RQ1 scopes; 114 incomplete RQ3 scopes; 47 O1 and 42 P1 contextual proposals; three evidence-blocked RQ5 scopes; and 58 undecided pairings. None becomes a displayed category.

## Customize appearance without changing data

Edit the top-level `STYLE` dictionary in the relevant script; F2 also has `PROFILES`, `COMPLETE_LAYOUT`, and `COMPACT_LAYOUT` for compact and complete layouts. Shared export code is in `src/qcc/figure_utils.py`. Scientific loading, validation, joins, and summary derivation are separate in `src/qcc/figure_data.py`, which does not import Matplotlib. F1 reuses the existing read-only `selection_data()` derivation; F3 reconciles all supplied cells with the existing approved-key aggregation before plotting. Do not edit scientific CSV files to adjust appearance.

| Setting | Where to edit |
| --- | --- |
| Canvas size | `width`, `height` in inches; F2's default height is computed from wrapped labels, line spacing, and gaps and may be overridden |
| Font family and every font size | `font_family`, named values in `font_sizes` |
| Colors, strokes, transparency | `colors`, line-width and line-style settings, `alpha`; F2's `layout.border_width` and `layout.separator_width` |
| F1 nodes and arrows | `boxes`, orthogonal `routes`, `phases`, `limits`, panel padding, title/detail gap, `kind_borders`, and `separator` |
| F2 hierarchy layout | `layout`: domain width, complete-category columns, margins, padding, band/facet/category gaps, and line height; positions use inches |
| F2 individual positions and labels | `DOMAINS`, `AXES`, `AXIS_ORDER`, and `COMPACT_ALIASES` (presentation only); widths are measured using the selected font, with automatic wrapping and no truncation |
| F3 axis/tick labels and order | `axis_label`, `mode_order`, matching `mode_labels`, `family_order`, `family_label_overrides`, wrap width, and tick padding; checks reject omitted or duplicated observed families/modes |
| Bubble areas and count labels | `area_per_publication` in points squared per publication, `label_minimum`, and font settings; plot and legend always share the same area scale |
| Legend size and placement | F3 `legend_axes` in figure-fraction coordinates, legend counts, limits, and offsets; F2 `layout.legend_x`, `footer_height`, and named font sizes |
| Margins, padding, and annotations | `margins`, `padding`, and named annotation coordinates; F2 `layout.header_height`, `footer_height`, and `labels` |

Every script accepts `--help`, `--width`, `--height`, `--font-family`, `--font-scale`, `--dpi`, `--fixed-canvas`, and `--output-dir`. For example:

```bash
.venv/bin/python paper/figures/fig03_rq2_bubble.py \
  --width 9 --height 10 --font-scale 1.1 --dpi 300 \
  --fixed-canvas --output-dir paper/figures/preview
```

Keep research outputs within this manuscript repository. A preview directory does not replace manuscript figures or update the default combined manifest. Without `--fixed-canvas`, tight cropping and padding can change exported physical bounds relative to the canvas. With it, PDF/SVG page bounds and PNG dimensions follow the specified canvas size and DPI. Inspect a customized figure for clipping, overlap, and legibility before using it. Default F2 height is automatic; a forced smaller height may crowd text.

Changing hierarchy layout means changing positions and spacing, not redefining parent/category relationships. Category selection, definitions, membership support, and approval states must not be altered as a styling operation. Label overrides must preserve scientific meaning and American academic English. LaTeX captions remain in the manuscript section files; a script cannot silently change caption wording.

## Scientific and deterministic export requirements

F1 derives all displayed counts from documented records, preserving 549 retrieved occurrences, 343 candidates, 243 selections, and the distinct 242/240 analytical populations. F2 bands organize the frozen vocabulary only, not empirical, semantic, or causal links; O1/P1 contextual proposals and unresolved classifications stay outside approved branches. F3 preserves 383 same-item classifications, 28 observed combinations, and 68 bounded non-fit exclusions from 451 items. Bubble area is a within-cell union of publication IDs; overlapping memberships are not a percentage partition or independent-study count.

Exports use the noninteractive Agg backend, a fixed SVG hash salt, embedded PDF fonts, editable SVG text, stable ordering, and no creation/modification dates. Deterministic bytes are checked by independently invoking each script twice from a temporary working directory. Reproducibility is scoped to the pinned Python/Matplotlib/font environment; changing fonts, dependencies, or styling intentionally changes outputs. Generated images must not be hand-edited. Use versioned Python edits and regenerate all three formats.

Figure 4 is the reviewer-constructed circuit illustration described below. Any future conceptual diagram is a separate proposal requiring researcher approval; all 58 pairing proposals remain undecided.


## Section 6.2 reviewer circuit illustration

`circuit_illustration.py` builds the three specified Qiskit circuits, verifies ideal
states and computational-basis probabilities using `Statevector`, and checks all
pairwise state nonequivalences up to global phase. Qiskit uses basis index
`q0 + 2*q1`, with ket strings `|q1 q0>`; diagram wires place q0 above q1.
No simulator backend, shots, noise model, or primary-study data are used.

```bash
.venv/bin/python paper/figures/circuit_illustration.py
.venv/bin/python paper/figures/circuit_illustration.py --output-dir /tmp/qcc-circuit-preview
make figures
```

Edit the source `STYLE` dictionary for canvas dimensions, fonts, colors, wire and
gate sizes, spacing, labels, margins, ordering annotation, DPI, and output formats.
The renderer reads gate operands directly from the Qiskit instruction objects.
State and probability labels are derived from the verified amplitudes and
probabilities; annotation positions, font sizes, and the shared comparison are
editable in `STYLE`. Figure 4 highlights A and C's equal computational-basis
probabilities and orthogonal states.
PDF/SVG/PNG outputs and the JSON verification/provenance sidecar are generated
without manual editing. The sidecar records amplitudes, probabilities, fidelities,
tolerance, styling, package versions, generator hash, and output hashes. Tests
check gate directions, global-phase handling, and repeatable export bytes.
Dependencies, including Qiskit and its transitive requirements, are pinned in
`requirements.txt`; install with `python -m pip install -r requirements.txt` in a
Python environment matching `.python-version`. Reproduction needs no network
after installation. The circuit source and scientific aggregations are unchanged by the F2 redesign.

This figure illustrates reviewer reasoning; it adds no scientific extraction,
frequency, selected publication, or approved pairing. Any future conceptual diagram
remains a separate, unapproved proposal.

F1–F3 also expose `formats` in each `STYLE` dictionary and accept
`--formats pdf svg png` (or a subset). Default exports retain all three formats.

## F2 layout and validation parameters

`STYLE` exposes `width`, automatic or explicit `height`, `dpi`, `formats`, `font_family`, named `font_sizes`, neutral/type `colors`, and `layout` settings. `PROFILES` selects complete-panel width; `COMPACT_LAYOUT` overrides only main-view spacing; `COMPLETE_LAYOUT` controls the supplemental axis width, padding, leading, band gaps, page capacity, and short-label column counts. `layout.complete_body_height` sets pagination capacity; increasing it changes page allocation, not labels or classifications. `layout.complete_columns` controls the default category grid, with explicit presentation-only overrides in `COMPLETE_LAYOUT.complete_axis_columns`. `measure_factory` verifies the selected font with `fallback_to_default=False`; the installed DejaVu Sans font is embedded in PDF and SVG retains editable text. No network font lookup is used.

Data loading, canonical presentation metadata, actual-font wrapping, layout calculation (`compact_band`, `complete_rows`, `paginate`), rendering (`render_scene`), and deterministic export (`qcc.figure_utils.export`) are separate functions. Rendering checks text extents against allocated panels and checks every text pair for overlap. Font sizes below the configured 10-point category minimum and explicitly undersized canvases are rejected. Default exports use 300-DPI PNG and vector PDF/SVG. Customize widths, fonts, and spacing together, then inspect the result. No global six-point fallback is used.

Run the bounded F2 tests without regenerating F1, F3, or the circuit figure:

```bash
PYTHONPATH=src:tests .venv/bin/python -m unittest test_taxonomy_bands -v
```

The tests compare all 86 identities, canonical labels, definitions, versions, and type semantics; exact-once supplemental coverage; aliases; unchanged coverage counts; minimum font size; overlap/overflow checks; independent execution; and byte-repeatable PDF/SVG/PNG and provenance. Existing scientific frequency tables S1–S5 are unchanged.


## RQ2 master association audit (preliminary; integration blocked)

Run `make rq2-master-preview PYTHON=/path/to/python` with the existing figure
requirements installed. This single command verifies the immutable scientific
inputs and LC0297/E8 effective screening, rebuilds both matrices and their
support/marginal/missingness tables, generates PDF/SVG/PNG plus provenance, and
compiles an isolated preview using the active acmart class. It does not replace
`rq2_bubble` or run screening, figure regeneration, or scientific materialization
for other RQs. The separate command `python -m qcc.rq2_master_data` checks the
derived tables without writing. Focused tests:
`python -m unittest discover -s tests -p test_rq2_master.py -v`.

Sources are the registered `data/{items,scopes,memberships}.csv` and
`taxonomies/categories.csv`, cross-checked against the sealed approved mapping,
exact-definition, final-scope and codebook files in
`RQ2/aprobados/2026-10-29_rq2_scientific_preservation_v1/`.
`results/rq2_master/source_projection_manifest.json` enumerates exact source
paths and hashes. Sanitized projections are regenerated in memory and compared
byte for byte, not treated as new classification authorities. Historical
staging-definition metadata is retained separately from later classification
closure and category activation qualifications. The logical official aggregate
path recorded by AUTH-RQ2-SYNTHESIS is absent in this copy; the installed sealed
projection and preserved approved mappings are the inspected sources.

`src/qcc/rq2_master_data.py` performs scientific aggregation;
`paper/figures/fig03_rq2_master.py` handles presentation. Edit `STYLE` for canvas
size, fonts, wrapping, margins, column allocation, line spacing, colors, line
widths, area scaling, legend sizes, resolution and export formats. Canonical
family labels are wrapped without truncation or aliases. Static/Dynamic/Hybrid/
Formal and Unit/Integration/System map explicitly to the canonical code labels
in `MODE` and `LEVEL`; IDs and versions are included in the registry/support
files. Bubble area is exactly proportional to count, including counts 1--4;
there is no minimum-radius adjustment. The supplied petroleum-blue palette,
row bands, subtle grid and numeric labels also support monochrome reading.

Matrices have 15 family rows and four/three facet columns, with metadata columns
alongside them. Counts use distinct bibliographic publication IDs after a join
on the identical item ID; no publication-level Cartesian joins are permitted.
Union marginals differ from sums of cells. The full RQ2 population is 182
publications (451 items); the family/mode cohort is 161 publications. No
percentages or selected-corpus denominator are imposed. Test-level endpoint
marginals (16 Unit, 8 Integration, 6 System; union 21) are separate from the
unavailable joint marginals. All 45 level-matrix values are null/NOT_MAPPED;
zero verified support is recorded separately in `rq2_association_gaps.csv`.
Raw NR/NA/UNCLEAR meanings, approved scoped nonpositive outcomes, and absence of
joint links are separate states; raw NR does not override approved memberships.

Outputs and the scientific BLOCKED status are in `results/rq2_master/`.
`paper/rq2_master_preview.tex` contains the isolated preview and a proposed
caption. `RQ2_MASTER_REPORT.md` records counts, qualifications, integrity and
validation. Integration into the active manuscript requires evidence-backed
family--level relations and researcher authorization for any new scientific
linkage work; this generator cannot infer them or activate categories.

## Authorized ACM V2 editorial integration (2026-11-06)

Figure 3 now uses its native ACM manuscript width, 430.00462 TeX pt
(5.94997 in), with 9 pt family/count labels and an 8 pt area key. Its
383 same-item family/mode items, 161-publication union, and 28 positive
cells come from the unchanged scientific projection. All positive cells
are labeled. The Matplotlib size parameter is 9 square drawing points per
supporting publication (circle radius = sqrt(9n)/2 points, without a stroke);
the rendered circle areas are strictly proportional to n. Publication counts
must never be summed across cells.

The independent test-level figure accompanies Supplementary Table S2. It
shows 16 Unit, 8 Integration, and 6 System items, with a 30-item positive
union and a 21-publication union, against 451 items and 182 publications.
It does not join test levels to families.

Run from the repository root with the pinned environment:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src .venv/bin/python -B -m qcc.acm_editorial_tables
.venv/bin/python -B paper/figures/fig03_rq2_bubble.py
.venv/bin/python -B paper/figures/rq2_test_levels.py
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src .venv/bin/python -B -m qcc.pipeline paper
```

Each figure script accepts `--output-dir`, `--width`, `--height`,
`--font-family`, `--font-scale`, `--dpi`, and `--formats`; edit `STYLE` for
layout, labels, colors, margins, and area parameters. Defaults preserve the
publication-size canvas without cropping or LaTeX scaling. Scientific input
processing remains separate from styling. The local font helper derives
deterministic drawing fonts from installed Libertine sources, retaining
source/conversion hashes, widths, and license metadata in the workspace
cache. PDF, SVG, PNG, and provenance sidecars are deterministic.

Main Tables 1--5 and S1--S5 legends are generated by
`qcc.acm_editorial_tables`, using the authorized editorial wording in
`paper/editorial/acm_v2_content.json` and unchanged scientific registers.
The complete source and exact-item correspondence is generated into the
supplement and `results/acm_v2_editorial_traceability.json`. Editorial
wording is not a classification authority.

The pre-integration historical manifests are preserved. They do not certify
the changed editorial generators or figures; their original checks must
report mismatches rather than silently reseal these outputs. Full historical
certification also remains BLOCKED by the two absent effective-screening
execution logs. The command sequence above is bounded editorial
reproduction, not a global validation or release command. Figure 1, the
integrated Figure 2, the circuit illustration, taxonomy panels, and their
scientific sources are unchanged by this integration.

## Compact main-article circuit illustration

The main article now also shows the A--B--C example. Its compact view reuses
`circuits()`, `verify()`, `annotation_labels()`, and the drawing routine in
`circuit_illustration.py`; `circuit_illustration_main.py` changes only visual
parameters and the output stem. It omits detailed state/probability annotations
and displays `P_A = P_C` and `F(A,C) = 0`. The supplementary Figure S2 and its
existing PDF/SVG/PNG and provenance remain unchanged.

From the repository root:

```bash
MPLCONFIGDIR=/tmp/qcc-circuit-mpl .venv/bin/python -B \
  paper/figures/circuit_illustration_main.py --output-dir paper/figures
```

Dependencies are Python, Qiskit, NumPy, and Matplotlib in the prepared project
environment. The generator uses the noninteractive Agg backend. No database,
shot sampler, hardware backend, licensed export, or external service is needed.
`COMPACT_STYLE` exposes dimensions, margins, text sizes, and summary positions;
the inherited style also exposes wire, gate, color, and label parameters. The
output comprises PDF, SVG, PNG, and a JSON sidecar recording circuit amplitudes,
probabilities, fidelities, basis order, tolerance, package versions, both code
hashes, visual parameters, and output hashes. The example is a pedagogical ideal
state calculation, not a corpus experiment or an additional scientific item.
