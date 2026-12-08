# LexiCore — Legal Document Intelligence & Regulatory Compliance

Enterprise multi-agent RAG architecture with legal-domain workflows. The exact reference tree is retained, with legal additions layered on top.

## Local setup
1. Python 3.11+: `python -m venv .venv && source .venv/bin/activate`
2. Install: `pip install -e .[dev]`
3. Copy `.env.example` to `.env` and configure secrets locally.
4. Start infrastructure: `docker compose up -d postgres chroma redis neo4j`.
5. Start API: `uvicorn src.api.main:app --reload`.
6. Run tests: `pytest -q`.

## Important status
The architecture tree and legal domain starter implementations are present. External integrations (cloud vector stores, SharePoint, S3, Azure, Google Drive, MCP/A2A remote services, hosted tracing) require credentials and live integration testing. Review `docs/roadmap.md`. This is not a substitute for legal advice; all legal and compliance findings are preliminary and require qualified human review.
