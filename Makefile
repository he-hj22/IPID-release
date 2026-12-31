PY := .venv/bin/python
TRIAL ?= 0
export OPENBLAS_NUM_THREADS := 1
export OMP_NUM_THREADS := 1
export MPLBACKEND := Agg
.PHONY: setup summarize traffic predictability allocation sample reproduce-core figures reports test
.DEFAULT_GOAL := summarize
setup:
	uv venv --allow-existing --python 3.13 .venv
	uv pip sync --python $(PY) requirements.txt
summarize:
	$(PY) -m experiments.summarize
traffic:
	$(PY) -m experiments.traffic --trial $(TRIAL)
predictability:
	$(PY) -m experiments.predictability --trial $(TRIAL)
allocation:
	$(PY) -m experiments.allocation
sample:
	$(PY) -m experiments.allocation --trial $(TRIAL)
reproduce-core:
	$(MAKE) traffic
	$(MAKE) predictability
	$(MAKE) allocation
figures:
	$(PY) scripts/figures.py
reports:
	$(PY) scripts/reports.py
test:
	$(PY) -m unittest discover -s tests
