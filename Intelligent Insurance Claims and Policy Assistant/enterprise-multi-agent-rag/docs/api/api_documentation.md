# REST API Documentation (`/api/v1`)

All endpoints (except `/auth/*` and `/health`) require `Authorization: Bearer <access_token>`.

## Authentication
- `POST /api/v1/auth/register` — Register user and tenant, returns JWT access + refresh tokens.
- `POST /api/v1/auth/login` — Authenticate user, returns JWT tokens.
- `POST /api/v1/auth/refresh` — Exchange refresh token for new access token.

## Policies & Documents
- `POST /api/v1/policies` — Create insurance policy (`underwriter`/`admin`).
- `GET /api/v1/policies` — List tenant-scoped policies (customers see own policies only).
- `POST /api/v1/documents/upload` — Upload policy/claim document (multipart).
- `POST /api/v1/ingestion/{document_id}/start` — Run classification, parsing, PII redaction, clause chunking, and indexing.
- `GET /api/v1/documents/{document_id}/chunks` — Inspect indexed chunks and metadata.

## Policy Chat (Multi-Agent RAG)
- `POST /api/v1/chat` — Run 8-agent LangGraph RAG pipeline (`stream=true` for SSE token streaming).
- `GET /api/v1/chat/conversations` — List user conversations.

## Claims & Adjuster Review
- `POST /api/v1/claims` — Submit claim.
- `POST /api/v1/claims/{id}/documents` — Attach uploaded document to claim.
- `POST /api/v1/claims/{id}/analyze` — Run checklist, deterministic eligibility, payout arithmetic, and cited coverage analysis.
- `POST /api/v1/claims/{id}/decision` — Record adjuster decision (`approve`, `modify`, `reject`, `request_info`) and audit log.
- `GET /api/v1/adjuster/queue` — List claims escalated for human review.

## Evaluation, Analytics & Admin
- `POST /api/v1/evaluation/run` — Run golden + adversarial evaluation suite.
- `GET /api/v1/evaluation/reports` — List evaluation reports.
- `GET /api/v1/analytics/summary` — Tenant KPIs (queries, claims, escalations, confidence, latency).
- `GET /api/v1/admin/audit-logs` — View security & claim audit logs (`admin`).
