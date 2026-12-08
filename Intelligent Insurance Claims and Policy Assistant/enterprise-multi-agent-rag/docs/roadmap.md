# Implementation Roadmap & External Service Verification Status

## Implemented & Locally Verified
- FastAPI backend (`src/api/`), JWT Auth, RBAC (`customer`, `claims_adjuster`, `underwriter`, `admin`), tenant isolation, and audit logging.
- SQLAlchemy 2.0 models (22 tables) + Alembic migrations (`alembic.ini`, `migrations/`).
- Eight cooperating LangGraph agents (`src/agents/` + `src/orchestration/langgraph/`).
- Insurance domain logic (`src/domain/insurance/`): deterministic eligibility, deductible/co-pay/coinsurance/limit arithmetic, claim checklist, endorsement precedence, exclusion detection, coverage analysis.
- ChromaDB vector store + BM25 `KeywordIndex` hybrid retrieval with RRF.
- Next.js 15 App Router frontend (`frontend/`) with Policy Chat, Claims, Policies, Adjuster Review, Documents, Agents, Evaluation, Analytics, Feedback, Admin, and Settings.

## Implemented Behind Interfaces (Not Verified Against Live Cloud Credentials)
The following adapters implement the full base interfaces and require live credentials/infrastructure in staging or production:
- **Vector Stores:** `PineconeStore` (`PINECONE_API_KEY`), `QdrantStore` (`QDRANT_URL`), `PgVectorStore`, `AzureAISearchStore` (`AZURE_SEARCH_ENDPOINT`, `AZURE_SEARCH_KEY`).
- **Cloud Connectors:** `S3Connector` (AWS IAM), `AzureBlobConnector` (`AZURE_STORAGE_CONNECTION_STRING`), `GoogleDriveConnector` (service account JSON), `SharePointConnector` (Microsoft Graph OAuth).
- **LLM Providers:** `OpenAIClient`, `AnthropicClient`, `GeminiClient`, `AzureOpenAIClient`, `OllamaClient` (require provider API keys or local Ollama daemon).
- **Observability:** LangSmith (`LANGSMITH_API_KEY`), MLflow (`MLFLOW_TRACKING_URI`), OpenTelemetry (`OTEL_EXPORTER_OTLP_ENDPOINT`).
- **Graph DB:** `Neo4jClient` (uses in-memory fallback locally; requires Neo4j Bolt URI in deployment).
