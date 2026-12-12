NAME := a_maze_ing.py
PKG_DIR := mazegen_pkg

PYTHON := python3
PIP := $(PYTHON) -m pip

.PHONY: install build run debug clean fclean lint lint-strict

install:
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

lint:
	$(PYTHON) -m flake8 --exclude=build,dist,.git,.venv .
	$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs --exclude '(build|dist|\.git|\.venv)/'

lint-strict:
	$(PYTHON) -m flake8 --exclude=build,dist,.git .
	$(PYTHON) -m mypy . --strict
