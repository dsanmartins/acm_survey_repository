# From Evidence to Supported Claims: A Survey of Quantum Software Quality Assessment

**Reproducibility repository update for approved RC2**, scientific complementary layer **B+D v1.1.2**, supplement editorial **e2**. Authors: Daniel San Martín, Paul Leger, and Valter Vieira de Camargo. Main article: **35 pages including references**; approved supplement: **53 pages**. This is a local update prepared for manual author publication, not a newly published release or Zenodo deposit.

**Next release: final version/tag pending author authorization.** `RC2-preparation` is a provisional local identifier for a successor after the already published `v2.0.0`; it is not a tag to reuse or publish unchanged. `CITATION.cff` and `.zenodo.json` deliberately agree on that placeholder. Follow [GITHUB_ZENODO_PUBLICATION_CHECKLIST.md](GITHUB_ZENODO_PUBLICATION_CHECKLIST.md) to complete the new version, exact source commit, actual Zenodo-assigned DOI and publication date manually. The four CSV contractual reservations remain explicitly unresolved; numerical reproduction does not grant redistribution permission.

A read-only GitHub check on 2026-12-06 found the effective default branch **main** at [6b6c5c26713991d965ff81fc72a07ef29a1b8a88](https://github.com/dsanmartins/acm_survey_repository/commit/6b6c5c26713991d965ff81fc72a07ef29a1b8a88). This is an observation, not a guarantee of future HEAD. Recheck before preparing the manual update.

## Existing scientific structure and current additions

The existing public repository is retained. `data/`, `scripts/`, `results/reference/`, `docs/`, `figure_sources/`, `licenses/` and `search_strings/` retain their scientific identities and relationships. The historical selected cohort remains **243 bibliographic records**. The documented MorphQ++ manifestation consolidation retains both selected publications and uses one evidence group: the public analytical view has **1,554 items, 5,492 scopes, 3,700 memberships and 86 categories**. It is distinct from the preserved preconsolidation native view (1,558 items/5,506 scopes/3,707 memberships), not a replacement denominator.

`current_rc2/` is an additive, named source/input namespace holding the approved manuscript sources, editable current figure generators and templates, native inputs, and `results/consolidated/v1/`. Its consolidated items/scopes/memberships match the existing public `data/` byte for byte. Its native inputs and source hashes remain unchanged; they support the original generators without mixing two data grains at the root. No historical data, research-question interpretation, category, classifier or reference seal was edited.

The complementary layer contains seven additional **publications**, disaggregated from the 243 historical selections. The combined bibliographic count 250 is not 250 independent experiments. Four P04 canonical memberships remain approved, CASE-06 pending, the nine RQ2–RQ4 codes keep their reservations, and all 58 RQ5 pairing proposals remain undecided. No new checker or F4 activation is introduced. Public versioned technical tables and locators remain available in `current_rc2/paper/supplement/`.

## Reproduce

With Python and GNU Make, from this directory:

```sh
make verify
make verify-kappa
make reproduce
make composition
make verify-rc2 OUTPUT_DIR=../qcc-rc2-science
make figures-rc2 OUTPUT_DIR=../qcc-rc2-figures
make historical-rc2 OUTPUT_DIR=../qcc-rc2-historical
```

The first targets preserve the existing standard-library public workflow. `verify-rc2` independently reconstructs the 14 consolidated files and records the distinction between historical generated table labels and approved reader-facing labels. `figures-rc2` uses the unmodified current generators in an isolated copy and compares their output against approved figure assets. It needs `requirements-scientific.txt`; the Figure 1 PDF-label transformation also needs PyMuPDF 2.1 (`requirements-figure1.txt`). For a separate PDF environment set `QCC_PDF_PYTHON` to its interpreter. Output destinations must be new. A blocked native screening guard does not authorize bypassing it; the approved project-owned vector source remains available for the final reader-facing derivative.

The separate LaTeX component of the outer delivery is the clean compilation entry. This repository also retains the original RC2 source tree for traceability; no command depends on the outer delivery for scientific data reproduction. Do not use old default Make targets to overwrite candidate manuscript assets. All reference outputs remain available. `docs/RC2_REPRODUCTION_SCOPE.md` and the delivered validation reports distinguish bounded successes from historical/global certification.

## Citation and publication history

The current `CITATION.cff` names this unpublished RC2 repository preparation and the approved title/authors. It does **not** assign the historical DOI to a new version. Existing GitHub repository: https://github.com/dsanmartins/acm_survey_repository . The locally preserved public **v2.0.0** witness corresponds to DOI **10.5281/zenodo.24349998**, with concept DOI **10.5281/zenodo.24168010**; **10.5281/zenodo.24168011** is the earlier historical deposit. No new DOI, release date, tag or release has been invented. Historical citation/release metadata, including old proposal wording, are preserved under `history/published_v2.0.0/` as records, not rewritten retroactively.

## Licensing, exclusions and scientific boundaries

`LICENSE` and component legal notices remain unchanged. The current `LICENSE_MATRIX.csv` removes only the two non-distributed XLSX entries; its 100 retained rows, including the four CSV reservations, are unchanged. The prior matrix remains in `history/documentary_closure_before/`. `LICENSE_ADDITIONS.md` describes new components and the existing metadata-rights reservation without expanding the original grant to cited works. Third-party acmart source/LPPL notice and font notices accompany the actual components. No copyrighted full-text source article, licensed raw database export, private reviewer worksheet, credential, environment, cache or Git history is included. Redundant historical XLSX files are omitted while their full CSV scientific counterparts remain. A private project-conversation approval receipt is omitted; its original SHA-256 remains in the scientific provenance and immutable version manifest. The receipt-dependent verifier remains unavailable publicly, rather than being silently adapted.

The original methodology string/heading/label checks, context-bibliography epoch conflict, unavailable exact Python 3.14.8 certification, old archive observation, and undiagnosed earlier native runtime crash remain separately documented. Current RC2 approval is the authority for the accepted manuscript/metadata. Earlier format-gate records are historical and do not reopen that approval. No independent empirical evaluation or new author ratification is inferred from a successful build.

Only the **contents of this directory** represent the intended GitHub/Zenodo repository update. The outer LaTeX delivery, approved article/supplement PDFs, validation dossier, private development workspace and Git history are separate review materials; do not upload the entire outer ZIP as the repository by accident. No publication operation has been performed.
