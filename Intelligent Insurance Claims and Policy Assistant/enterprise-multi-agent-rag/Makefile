.PHONY: help install install-dev migrate seed run-backend run-frontend run-worker test test-unit eval lint docker-up docker-down

PYTHON ?= python
PIP ?= pip

help:
	@echo "Enterprise Multi-Agent RAG - Insurance Claims & Policy Assistant"
	@echo "  make install       Install runtime dependencies"
	@echo "  make install-dev   Install dev dependencies"
	@echo "  make migrate       Run Alembic database migrations"
	@echo "  make seed          Seed demo tenant, users, policies, and claims"
	@echo "  make run-backend   Start FastAPI backend on :8000"
	@echo "  make run-frontend  Start Next.js frontend on :3000"
	@echo "  make run-worker    Start Celery worker"
	@echo "  make test          Run full pytest suite"
	@echo "  make test-unit     Run unit tests"
	@echo "  make eval          Run RAG evaluation suite"
	@echo "  make lint          Run ruff & mypy"
	@echo "  make docker-up     Start full Docker Compose stack"
	@echo "  make docker-down   Stop Docker Compose stack"

install:
	$(PIP) install -r requirements.txt

install-dev:
	$(PIP) install -r requirements-dev.txt

migrate:
	alembic upgrade head

seed:
	$(PYTHON) scripts/seed_demo_data.py

run-backend:
	uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload

run-frontend:
	cd frontend && npm run dev

run-worker:
	celery -A src.workers.celery_app worker --loglevel=info

test:
	pytest tests/ -v

test-unit:
	pytest tests/unit/ -v

eval:
	$(PYTHON) scripts/run_evaluation.py

lint:
	ruff check src/ tests/
	mypy src/

docker-up:
	docker compose up -d --build

docker-down:
	docker compose down
