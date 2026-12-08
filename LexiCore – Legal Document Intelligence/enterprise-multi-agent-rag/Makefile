install:
	python -m pip install -e '.[dev]'
test:
	pytest -q
lint:
	ruff check src tests
run:
	uvicorn src.api.main:app --reload
