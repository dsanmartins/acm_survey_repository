# Figure 8: source-scoped assessment evidence

The active main manuscript uses `figures/assessment_evidence_profiles.pdf`.

Run from the repository root with the prepared Python 3.14.8 environment:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python build/QCC_Manuscript/paper/figure_sources/assessment_evidence_profiles.py
```

To reproduce without touching the active figure:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python build/QCC_Manuscript/paper/figure_sources/assessment_evidence_profiles.py --output-dir build/QCC_Manuscript/reports/FASE8D_FIGURE8_REFORMULATION/reproduce
```

The script also runs by absolute path from another working directory. It requires the pinned Matplotlib environment, no network, original PDFs or private archive access. The JSON input supplies source identities, previously verified PDF hashes, source locators and display text. It is editorial content, not an additional empirical extraction or a registry of approved RQ associations.

- Edit `assessment_evidence_profiles.json` for source-scoped labels and locators; retain the distinction between reported evidence and survey interpretation. Content revisions require scientific review.
- Edit `STYLE` in the Python generator for native width, font family/sizes, leading, padding, column widths, colors, line width, panel spacing and export DPI. Height is computed from explicit line counts and spacing, without silently shrinking text.
- Exports: deterministic PDF/SVG/PNG and `.provenance.json`. SVG keeps editable text; PDF embeds fonts. Fixed metadata and SVG hash salt support byte-repeatable exports.
- The generator rejects text outside its allocated cell or overlapping other text. This complements, but does not replace, visual inspection at the manuscript's actual publication width.
- Provenance records content/code hashes, parameters, verified source identities/locators, font hash, Matplotlib version, output hashes and layout checks. Source PDFs are not redistributed or required for normal rendering.
- The figure performs no experiment, scientific aggregation, model execution, statistical test, proof audit or RQ join. No pending pairing is approved by drawing it.

The previous `conceptual_maps.py` generator and `rq3_rq4_rq5_bridge.pdf/.png` remain unchanged at their original locations. Copies of the old figure and generator, the new figure, the prior candidate and validation evidence are retained in the Phase 8D report directory. Do not run the old multi-figure generator merely to reproduce the new Figure 8; it renders other figures outside this task's scope.
