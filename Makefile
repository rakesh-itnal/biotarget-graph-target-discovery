.PHONY: test lint typecheck frontend-build init-db
test:
	pytest backend/tests -q
lint:
	ruff check --config backend/pyproject.toml backend/src backend/tests
typecheck:
	mypy --config-file backend/pyproject.toml backend/src
frontend-build:
	cd frontend && npm run build
init-db:
	python -m biotarget.cli init-db
