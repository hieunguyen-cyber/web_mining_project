PYTHON ?= python3
RUFF ?= ruff
SNAP = data/demo.snapshot.json
TASKS = data/demo.tasks.json
GOLD = data/demo.gold.json

.PHONY: test demo evaluate tune acceptance check

test:
	$(PYTHON) -m pytest -q

demo:
	$(PYTHON) -m ampwm run --snapshot $(SNAP) --task $(TASKS) --id transit --config configs/default.json --out runs/demo

evaluate:
	$(PYTHON) -m ampwm evaluate --snapshot $(SNAP) --tasks $(TASKS) --gold $(GOLD) --config configs/default.json --out runs/experiment

tune:
	$(PYTHON) -m ampwm tune --snapshot $(SNAP) --tasks data/dev.tasks.json --gold $(GOLD) --grid configs/tuning-grid.json --out runs/tuning

acceptance:
	$(PYTHON) scripts/run_acceptance_demo.py

check:
	$(PYTHON) -m pip check
	$(PYTHON) -m compileall -q ampwm scripts
	$(PYTHON) -m pytest -q
	$(RUFF) check ampwm scripts tests
	$(RUFF) format --check ampwm scripts tests
	$(PYTHON) scripts/run_acceptance_demo.py
