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
	$(PYTHON) scripts/tasks.py evaluate

tune:
	$(PYTHON) scripts/tasks.py tune

acceptance:
	$(PYTHON) scripts/run_acceptance_demo.py

check:
	$(PYTHON) scripts/tasks.py check
