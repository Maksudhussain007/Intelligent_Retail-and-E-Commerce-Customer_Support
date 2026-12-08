# System Architecture

## Overview
The **Intelligent Insurance Claims and Policy Assistant** is built on a modular Multi-Agent RAG architecture orchestrated by **LangGraph** with **FastAPI**, **PostgreSQL**, **ChromaDB + BM25 Hybrid Search**, and **Next.js 15 (TypeScript)**.

```mermaid
flowchart TD
    UI[Next.js 15 Frontend] -->|REST + SSE| API[FastAPI Backend /api/v1]
    API --> Auth[JWT Auth + RBAC + Tenant Isolation]
    API --> Guard[Input & Output Guardrails]
    API --> LG[LangGraph Orchestrator]
    LG --> A1[01 Supervisor Agent]
    A1 --> A4[04 Query Understanding]
    A4 --> A5[05 Retrieval Agent]
    A5 --> A6[06 Reranking + Endorsement Precedence]
    A6 --> A7[07 Answer Generation + Citations]
    A7 --> A8[08 Validation + Human Escalation]
    A8 -->|Retry if low confidence| A5
    API --> Ing[02 Document Ingestion + 03 Indexing]
    Ing --> VS[(ChromaDB + BM25 KeywordIndex)]
    API --> Domain[Deterministic Insurance Engine]
    Domain --> DB[(PostgreSQL - 22 Tables)]
```
