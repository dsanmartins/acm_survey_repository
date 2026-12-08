# Figure 1: local editorial review 01

This is a layout-only candidate for author review, not a new scientific release.
The original RC2 asset `current_rc2/paper/figures/study_selection_clean.pdf`, its
native source, reference hashes and scientific selection decisions are unchanged.
The new candidate is separately named `study_selection_clean_editorial_revision_01`.

## Reproduction

Install the already listed dependencies in `requirements-figures.txt`, then run
from this repository root:

```sh
make figure1-editorial-revision-01 PYTHON=python3
```

The editable generator is
`current_rc2/paper/figure_sources/study_selection_clean_editorial_revision_01.py`.
Its `STYLE` dictionary, box coordinates and arrow coordinates control presentation.
It reads the five public selection CSVs enumerated in `INPUTS`, checks the approved
counts and flow arithmetic, and exports PDF/SVG/PNG plus a JSON sidecar to
`current_rc2/paper/figures/`. The sidecar records input, generator and output hashes,
style parameters and Matplotlib version. It contains no private-source dependency.
For an isolated comparison, run the same script with `--output-dir <local-directory>`.
The layout was tested with Matplotlib 3.10.8; fixed PDF dates and SVG IDs support
byte-identical generation in the same environment. No upstream historical scientific
validator was bypassed; this generator reads the separately verified public projection.

## Preserved selection accounting

Primary searches: 508 entries minus 188 duplicates = 320 unique records.
Supplementary search: 41 entries minus 15 duplicates = 26 unique publications;
three overlap the primary set, giving 23 additions. Combined: 549 occurrences minus
206 duplicates/overlaps = 343 candidates. Title-and-abstract screening excludes 87,
leaving 256 considered for full text. Two not-found texts and one bibliographic
identity issue have no scientific eligibility decision. The 253 assessable full
texts yield ten scientific exclusions and 243 selected publications.

The figure retains all these numbers and the original stage distinctions. It does
not add the seven complementary publications to the S1–S4 flow or change their status.
The smaller vertical footprint comes from wider use of the page and tighter gaps,
without reducing the principal figure labels' 11-point source size.

## Historical table and current editorial narrative

The original eligibility table, including identifiers I1–I3 and E1–E7, remains
unchanged in
`current_rc2/paper/editorial_projections/rc2/sections/03_methodology.tex`, under
`tab:eligibility-criteria`. Only the local review manuscript replaces that table
with the author-approved narrative. This public repository preserves the frozen RC2
manuscript source; its separate Figure 1 candidate does not silently replace RC2.

Only the active distribution inventory `MANIFEST_SHA256.csv` is refreshed to include
these derived presentation files, this note and the Makefile/README additions.
Historical/scientific manifests and data are not resealed. Existing publication and
licensing gates remain unchanged.
