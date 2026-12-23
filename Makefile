MYPY_FLAGS = --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
CONFIG_FILE ?= config.json

run: install
	uv run python pac-man.py $(CONFIG_FILE)

install:
	uv sync

debug: install
	uv run python -m pdb pac-man.py $(CONFIG_FILE)

# Using this will remove unused imports as well, so take care
format: install
	uv run ruff format .
	uv run ruff check --fix .

lint: 
	uv run flake8 .
	uv run mypy . $(MYPY_FLAGS)

lint-strict: 
	uv run flake8 .
	uv run mypy . --strict

clean:
	find . -not -path './.venv/*' -type d \( -name "__pycache__" -o -name ".mypy_cache" -o -name ".pytest_cache" -o -name ".ruff_cache" \) -exec rm -rf {} +
	find . -not -path './.venv/*' -type f \( -name "*.pyo" -o -name "*.pyc" -o -name "*~" \) -delete

.PHONY: run install debug format lint lint-strict clean

