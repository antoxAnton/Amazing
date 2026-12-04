NAME := a_maze_ing.py

ifdef VIRTUAL_ENV
    VENV := $(VIRTUAL_ENV)
else
    VENV := test
endif

PYTHON := $(VENV)/bin/python
PIP := $(PYTHON) -m pip

.PHONY: install run debug clean lint lint-strict

install:
ifndef VIRTUAL_ENV
	@if [ ! -d "$(VENV)" ]; then \
		echo "Creating virtual environment: $(VENV)"; \
		python3 -m venv $(VENV); \
	fi
else
	@echo "Using active virtual environment: $(VENV)"
endif
	$(PYTHON) -m ensurepip --upgrade
	$(PIP) install --upgrade pip
	$(PIP) install pydantic flake8 mypy

run:
	$(PYTHON) $(NAME)

debug:
	$(PYTHON) -m pdb $(NAME)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .mypy_cache .pytest_cache

lint:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --strict
