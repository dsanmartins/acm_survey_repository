ROOT := $(CURDIR)
PYTHON ?= $(if $(wildcard $(ROOT)/.venv/bin/python),$(ROOT)/.venv/bin/python,python3)
export PYTHONPATH := $(ROOT)/src
export PYTHONDONTWRITEBYTECODE := 1
export MPLCONFIGDIR := $(ROOT)/.cache/matplotlib
export XDG_CACHE_HOME := $(ROOT)/.cache
export TMPDIR := $(ROOT)/.cache/tmp
export SOURCE_DATE_EPOCH := 0
.PHONY: validate reproduce tables figures paper public-export effective-screening
validate:
	$(PYTHON) -m qcc.pipeline validate
	$(PYTHON) -m unittest discover -s tests -v
effective-screening:
	$(PYTHON) -m qcc.effective_screening --generate
reproduce: effective-screening
	$(PYTHON) -m qcc.pipeline reproduce
tables: reproduce
	$(PYTHON) -m qcc.results_tables --check
figures: reproduce
	$(PYTHON) -m qcc.pipeline figures
	$(PYTHON) paper/figures/circuit_illustration.py
paper: figures tables
	$(PYTHON) -m qcc.pipeline paper
public-export: validate reproduce figures
	$(PYTHON) -m qcc.pipeline public-export

# Explicitly preliminary: excluded from normal publication/figure targets.
.PHONY: rq2-master-preview
rq2-master-preview:
	$(PYTHON) paper/figures/fig03_rq2_master.py --compile-preview

# Explicit editorial epoch: preserves the legacy validate target and all seals.
.PHONY: validate-editorial validate-historical
validate-editorial:
	$(PYTHON) -m qcc.editorial_integrity --check
	$(PYTHON) -m unittest discover -s tests -p 'test_editorial_integrity.py' -v
validate-historical:
	$(PYTHON) -m qcc.editorial_integrity --historical
