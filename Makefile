PYTHON ?= python3

.PHONY: run test clean

run:
	$(PYTHON) -m src.main

test:
	$(PYTHON) -m pytest tests/ -v

clean:
	$(PYTHON) -c "import shutil; shutil.rmtree('__pycache__', ignore_errors=True)"
