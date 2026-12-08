PYTHON ?= python3
export PYTHONDONTWRITEBYTECODE := 1
.PHONY: verify verify-kappa reproduce composition figures-conceptual figures-public help
help:
	@printf '%s\n' 'make verify          Verify hashes, scientific identities and numerical references' 'make verify-kappa    Reproduce the historical researcher–automated pilot' 'make reproduce       Reproduce four consolidated analysis CSVs' 'make composition     Describe bibliographic records and evidence-group denominators' 'make figures-public  Regenerate Figures 3, 5 and 6 (Matplotlib required)'
verify:
	$(PYTHON) -B scripts/reproduce_analysis.py --check
	$(PYTHON) -B scripts/analyze_corpus_composition.py --check
	$(PYTHON) -B scripts/verify_kappa.py
	$(PYTHON) -B scripts/verify_repository.py
verify-kappa:
	$(PYTHON) -B scripts/verify_kappa.py
reproduce:
	$(PYTHON) -B scripts/reproduce_analysis.py
composition:
	$(PYTHON) -B scripts/analyze_corpus_composition.py
figures-conceptual:
	$(PYTHON) -B scripts/regenerate_public_figures.py --conceptual-only
figures-public:
	$(PYTHON) -B scripts/regenerate_public_figures.py

# RC2 additive targets; original public reproduction targets above are preserved.
OUTPUT_DIR ?= ../qcc-rc2-results
.PHONY: verify-rc2 figures-rc2 historical-rc2
verify-rc2:
	$(PYTHON) -B scripts/reproduce_current.py science --output-dir $(OUTPUT_DIR)
figures-rc2:
	$(PYTHON) -B scripts/reproduce_current.py figures --output-dir $(OUTPUT_DIR)
historical-rc2:
	$(PYTHON) -B scripts/reproduce_current.py historical --output-dir $(OUTPUT_DIR)

# Optional editorial Figure 1 candidate; immutable RC2 assets are not overwritten.
.PHONY: figure1-editorial-revision-01
figure1-editorial-revision-01:
	$(PYTHON) -B current_rc2/paper/figure_sources/study_selection_clean_editorial_revision_01.py
