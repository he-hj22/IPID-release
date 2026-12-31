PY := .venv/bin/python
export OPENBLAS_NUM_THREADS := 1
export OMP_NUM_THREADS := 1
export MKL_NUM_THREADS := 1
export MPLBACKEND := Agg
GROUPS := baseline traffic predictability allocation core all
EXP ?= core
ARGS = $(if $(TRIAL),--trial $(TRIAL)) $(if $(TRACE),--trace "$(TRACE)") $(if $(DATA),--data "$(DATA)")
.DEFAULT_GOAL := plan
.PHONY: setup setup-presentation plan reproduce $(addprefix reproduce-,$(GROUPS)) figures tables reports test
setup:
	uv venv --allow-existing --python 3.13 .venv
	uv pip install --python $(PY) -r requirements.txt
setup-presentation: setup
	uv pip install --python $(PY) -r visualization/requirements.txt
plan:
	$(PY) -m experiments.runner $(EXP) $(ARGS) --plan
reproduce:
	$(PY) -m experiments.runner $(EXP) $(ARGS)
$(addprefix reproduce-,$(GROUPS)):
	$(PY) -m experiments.runner $(@:reproduce-%=%) $(ARGS)
figures:
	$(PY) visualization/render_figures.py
tables:
	$(PY) visualization/render_tables.py
reports:
	$(PY) scripts/reports.py
test:
	$(PY) -m unittest discover -s tests
