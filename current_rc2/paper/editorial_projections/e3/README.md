# Main-article language projection e3

Scientific B+D remains v1.1.2. The supplement remains exactly editorial e2. This directory holds independently reviewable main-article prose; original paper/main.tex and paper/sections remain the preserved e2 baseline.

Compile from paper using `pdflatex -no-shell-escape -jobname=main main_e3.tex`, then BibTeX main and subsequent LaTeX passes. The review package BUILD_REVIEW.py performs this full deterministic build plus the unchanged supplement. The entry point routes only main-article sections to this directory. Shared bibliography, tables, figure files, captions and scientific data are unchanged. No content or figure is regenerated.

The supplied patch was checked against the exact e2 sources and applied only to an isolated trial. It contains 39 paragraph replacements, removing 45 semicolons (155 to 110), despite the diagnostic's phrase “45 substitutions.” Each is reviewed in LANGUAGE_EDITORIAL_REPORT.md; six receive scope-preserving wording adjustments. Additional whole-article edits shorten clause chains while retaining useful technical enumeration punctuation. Section 8 preserves all original text and adds the explicit unevaluated-schema statement. Section 3.5 is byte-identical. No new experiments, checker implementation, comparison ranking, causal linkage or empirical schema benefit is asserted.

`python3 -B validate.py` checks the preserved baseline, exact protected section, unchanged RQs, figure/table blocks, math, numbers, citation/reference/label sequence, full original section 8 and scientific/supplement e2 validators. The separate e3 manifest seals only this authorized new language projection, not historical data. Global validation remains BLOCKED by inherited controls. No commit or release is authorized.
