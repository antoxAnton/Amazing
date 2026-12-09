NAME := a_maze_ing.py
PKG_DIR := mazegen

ifdef VIRTUAL_ENV
    VENV := $(VIRTUAL_ENV)
else
    VENV := test
endif

PYTHON := $(VENV)/bin/python
PIP := $(PYTHON) -m pip

.PHONY: install build run debug clean fclean lint lint-strict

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
	$(PIP) install pydantic flake8 mypy build
	$(PIP) install -e ./$(PKG_DIR)

build: install
	$(PYTHON) -m build $(PKG_DIR)
	cp $(PKG_DIR)/dist/*.whl .

run:
	$(PYTHON) $(NAME)

debug:
	$(PYTHON) -m pdb $(NAME)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .mypy_cache .pytest_cache
	rm -rf $(PKG_DIR)/build $(PKG_DIR)/dist $(PKG_DIR)/src/*.egg-info

fclean: clean
	rm -f *.whl
	rm -rf $(VENV)

lint:
	$(PYTHON) -m flake8 --exclude=$(VENV),build,dist,.git .
	$(PYTHON) -m mypy --exclude $(VENV) . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(PYTHON) -m flake8 --exclude=$(VENV),build,dist,.git .
	$(PYTHON) -m mypy --exclude $(VENV) . --strict
