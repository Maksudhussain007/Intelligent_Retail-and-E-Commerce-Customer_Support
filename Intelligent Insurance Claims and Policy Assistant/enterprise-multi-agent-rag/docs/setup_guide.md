# Setup & Run Guide

## Prerequisites
- Python 3.11+
- Node.js 20+ and npm
- PostgreSQL 16 (or Docker Compose)
- ChromaDB (client/server via Docker Compose, or persistent local mode for development)

## 1. Backend Setup
```bash
cp .env.example .env
pip install -r requirements-dev.txt
alembic upgrade head
python scripts/seed_demo_data.py
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

## 2. Frontend Setup
```bash
cd frontend
cp .env.example .env.local
npm install
npm run dev
```
Open `http://localhost:3000`.

## 3. Demo Credentials (created by `scripts/seed_demo_data.py`)
- **Admin:** `admin@demo-insurer.local` / `DemoPass123!`
- **Claims Adjuster:** `adjuster@demo-insurer.local` / `DemoPass123!`
- **Customer:** `customer@demo-insurer.local` / `DemoPass123!`

## 4. Running Tests & Evaluation
```bash
pytest tests/unit tests/security tests/end_to_end tests/evaluation -v
```
