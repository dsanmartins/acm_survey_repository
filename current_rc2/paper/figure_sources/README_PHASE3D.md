# Editable Phase 3D integration alternatives

Research-review proposals only; no production integration or scientific approval is implied. Existing figures and generators are preserved.

Run either entry point independently from any working directory with the prepared environment specified by `.python-version` and `requirements.txt`:

```sh
python -B paper/figure_sources/rq_integration_a.py
python -B paper/figure_sources/rq_integration_b.py
```

Use an absolute script path outside the project root. Optional `--output-dir DIRECTORY` permits a separate deterministic reproduction trial. No PYTHONPATH, network, historical-archive access, or regeneration of existing figures is needed. `rq_integration_common.py` is the shared editable renderer. `data/manuscript/phase3d_integration_design.json` is a new derived editorial design register, not a scientific classification or linking authority.

Each entry point exports PDF, SVG with editable text, 300-DPI PNG, and provenance JSON to `paper/figures/phase3d/`. Provenance records source and code hashes, parameters, software and font identities, output hashes and layout checks. The renderer verifies the annotated counts against existing consolidated CSV files without rewriting them. Labels and scientific qualifications are editable in the register; positions, sizes, typography, palette, line styles and export settings are editable in Python `STYLE` and layout functions. There are no arrowheads or frequency-encoded areas.

Changing an annotation or source that affects scientific meaning requires researcher review. Solid source-explicit RQ5 information and dashed author-derived proposals must remain distinct. Analytical RQ group labels are not empirical category correspondences or approved item-level links. The case in B does not establish defect-to-assessment detection.

The renderer rejects text overlap, text outside canvas or inside-panel bounds, and inconsistent annotated counts. The delivered alternatives were reproduced byte-identically in a second working directory. The main-paper trial inserts A only at full text width, with at least 9-point effective figure text. It preserves the existing figures; no normal Make target was changed to activate this proposal.
