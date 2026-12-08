# Intelligent Insurance Claims and Policy Assistant (Multi-Agent RAG)

An enterprise-grade, multi-agent Retrieval-Augmented Generation (RAG) SaaS platform for insurance policy Q&A, coverage analysis, exclusion detection, claims documentation verification, eligibility checking, and human-in-the-loop claims adjuster review.

> **Disclaimer:** This system provides AI-assisted analysis for insurance workflows. It does **not** make binding coverage or claim decisions, and it does not constitute legal or financial advice. Final claim decisions are routed to a licensed human claims adjuster.

---

## Architecture Overview

```
Next.js 15 Frontend (App Router, TypeScript, Tailwind, Zustand)
        │  REST + SSE Streaming (/api/v1)
        ▼
FastAPI Backend (JWT Auth, RBAC, Tenant Isolation, Guardrails, Audit Log)
        │
        ├── LangGraph Multi-Agent Orchestration (8 Cooperating Agents)
        │     01 Supervisor ──► 04 Query Understanding ──► 05 Retrieval
        │     ──► 06 Reranking (Endorsement Precedence) ──► 07 Answer Generation
        │     ──► 08 Validation (Faithfulness, Citations, Escalation)
        │     (+ 02 Document Ingestion & 03 Indexing Agents)
        │
        ├── Insurance Domain Engine (Deterministic Rules & Arithmetic)
        │     CoverageAnalyzer, ExclusionDetector, EndorsementResolver,
        │     EligibilityEngine, ClaimChecklistValidator, PayoutCalculator
        │
        ├── PostgreSQL (22 SQLAlchemy Tables + Alembic Migrations)
        └── ChromaDB + BM25 KeywordIndex (Tenant-Scoped Hybrid RAG)
```

---

## Quick Start (Local Development)

### 1. Backend
```bash
cd enterprise-multi-agent-rag
cp .env.example .env
pip install -r requirements-dev.txt
alembic upgrade head
python scripts/seed_demo_data.py
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

### 2. Frontend
```bash
cd frontend
cp .env.example .env.local
npm install
npm run dev
```
Open `http://localhost:3000`.

### 3. Demo Accounts (from `scripts/seed_demo_data.py`)
- **Admin:** `admin@demo-insurer.local` / `DemoPass123!`
- **Claims Adjuster:** `adjuster@demo-insurer.local` / `DemoPass123!`
- **Customer:** `customer@demo-insurer.local` / `DemoPass123!`

### 4. Testing & Evaluation
```bash
pytest tests/unit tests/security tests/end_to_end tests/evaluation -v
```

### 5. Docker Compose (Full Stack)
```bash
docker compose up -d --build
```

See [docs/setup_guide.md](docs/setup_guide.md), [docs/roadmap.md](docs/roadmap.md), and [docs/compliance_notes.md](docs/compliance_notes.md) for additional details.
