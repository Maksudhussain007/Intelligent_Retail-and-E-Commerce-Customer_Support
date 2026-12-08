# Implementation and verification roadmap

## Implemented locally
- Reference directory structure reconstructed from the supplied 967-line tree.
- Existing legal API, UI, RAG, Chroma abstraction, LLM providers and legal risk/config assets preserved.
- Deterministic legal utilities added for clause splitting/classification, definitions, obligations, deadline arithmetic, amendment date selection, playbook terms, risk aggregation and contract text diff.
- Legal parser, precedence and paired-retrieval components added.
- Synthetic contract and regulatory fixtures are explicitly labelled fictional/synthetic.

## Requires deeper implementation or verification
- Complete LangGraph state graph, checkpoint persistence, interrupts, retry policies and all named workflow paths.
- Production SQLAlchemy models/repositories, tenant RLS, matter ACLs, ethical walls, audit retention and Alembic migrations.
- ChromaDB client/server integration and hybrid lexical+vector retrieval with permission filters.
- MCP/A2A protocol interoperability and live remote service tests.
- Redis/Celery workers, Neo4j graph retrieval, cloud vector stores and cloud document connectors.
- Full legal UI interactions, authentication lifecycle, SSE streaming and end-to-end acceptance.
- CI/CD, Terraform/Kubernetes, metrics exporters and hosted observability.

## Not verified live
Pinecone, Azure AI Search, Qdrant, SharePoint, S3, Azure Blob, Google Drive, Neo4j deployment, Redis/Celery distributed operation, cloud Terraform, EUR-Lex/live regulatory feeds, hosted LLMs and LangSmith/MLflow/OpenTelemetry exporters. Configure credentials and run the integration suites before production.

## Safety
The application provides AI-assisted research support, not legal advice or a binding determination of enforceability/compliance. Regulatory content must be jurisdiction- and version-verified. Privileged material must be access-controlled and escalated.

## Verification boundary
The complete reference path inventory is present, but path presence does not mean every one of the hundreds of enterprise leaf modules is production-complete. The local verified scope is documented in `docs/verification_report.md`; do not deploy as a production legal/compliance system until the remaining integrations and security acceptance criteria are implemented and tested.
