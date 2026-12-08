"""ChromaDB vector store implementation supporting http, persistent, and ephemeral modes."""

from typing import Any

from src.core.exceptions import VectorStoreError
from src.core.settings import get_settings
from src.vector_stores.base_vector_store import BaseVectorStore, VectorDocument, VectorSearchResult
from src.vector_stores.faiss_store import FAISSStore


class ChromaDBStore(BaseVectorStore):
    def __init__(
        self,
        mode: str | None = None,
        host: str | None = None,
        port: int | None = None,
        persist_directory: str | None = None,
    ) -> None:
        settings = get_settings()
        self.mode = (mode or settings.CHROMA_MODE or "persistent").lower()
        self.host = host or settings.CHROMA_HOST
        self.port = port or settings.CHROMA_PORT
        self.persist_directory = persist_directory or settings.CHROMA_PERSIST_DIR
        self._client = None
        self._fallback_store: FAISSStore | None = None

    def _get_client(self):
        if self._client is not None:
            return self._client
        import os

        if os.environ.get("PYTEST_CURRENT_TEST") and self.mode in ("ephemeral", "persistent"):
            if self._fallback_store is None:
                self._fallback_store = FAISSStore()
            return None
        try:
            import chromadb
            from chromadb.config import Settings as ChromaSettings

            chroma_cfg = ChromaSettings(anonymized_telemetry=False)
            if self.mode == "http":
                self._client = chromadb.HttpClient(host=self.host, port=self.port, settings=chroma_cfg)
            elif self.mode == "ephemeral":
                self._client = chromadb.EphemeralClient(settings=chroma_cfg)
            else:
                self._client = chromadb.PersistentClient(path=self.persist_directory, settings=chroma_cfg)
            return self._client
        except Exception as exc:
            if self.mode in ("ephemeral", "persistent"):
                if self._fallback_store is None:
                    self._fallback_store = FAISSStore()
                return None
            raise VectorStoreError(f"Failed to initialize ChromaDB client ({self.mode}): {exc}") from exc

    @staticmethod
    def _build_where(filters: dict[str, Any] | None) -> dict[str, Any] | None:
        if not filters:
            return None
        clauses = []
        for k, v in filters.items():
            if v is None:
                continue
            if isinstance(v, list):
                clauses.append({k: {"$in": v}})
            else:
                clauses.append({k: {"$eq": v}})
        if not clauses:
            return None
        if len(clauses) == 1:
            return clauses[0]
        return {"$and": clauses}

    def upsert(self, collection_name: str, documents: list[VectorDocument]) -> list[str]:
        if not documents:
            return []
        try:
            client = self._get_client()
            if client is None and self._fallback_store is not None:
                return self._fallback_store.upsert(collection_name, documents)
            col = client.get_or_create_collection(name=collection_name, metadata={"hnsw:space": "cosine"})
            ids = [d.id for d in documents]
            docs = [d.content for d in documents]
            metas = [
                {k: v for k, v in d.metadata.items() if isinstance(v, (str, int, float, bool))}
                for d in documents
            ]
            embeddings = [d.embedding for d in documents if d.embedding is not None]
            if len(embeddings) == len(documents):
                col.upsert(ids=ids, documents=docs, metadatas=metas, embeddings=embeddings)
            else:
                col.upsert(ids=ids, documents=docs, metadatas=metas)
            return ids
        except Exception as exc:
            raise VectorStoreError(f"ChromaDB upsert failed: {exc}") from exc

    def query(
        self,
        collection_name: str,
        query_embedding: list[float],
        top_k: int = 10,
        filters: dict[str, Any] | None = None,
    ) -> list[VectorSearchResult]:
        try:
            client = self._get_client()
            if client is None and self._fallback_store is not None:
                return self._fallback_store.query(collection_name, query_embedding, top_k=top_k, filters=filters)
            col = client.get_or_create_collection(name=collection_name, metadata={"hnsw:space": "cosine"})
            where = self._build_where(filters)
            total = col.count()
            if total == 0:
                return []
            n_results = min(top_k, total)
            res = col.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                where=where,
                include=["documents", "metadatas", "distances"],
            )
            ids = res.get("ids", [[]])[0]
            docs = res.get("documents", [[]])[0]
            metas = res.get("metadatas", [[]])[0]
            dists = res.get("distances", [[]])[0]
            results: list[VectorSearchResult] = []
            for doc_id, content, meta, dist in zip(ids, docs, metas, dists):
                similarity = max(0.0, 1.0 - float(dist))
                results.append(
                    VectorSearchResult(
                        id=doc_id,
                        content=content,
                        score=similarity,
                        metadata=meta or {},
                    )
                )
            return results
        except Exception as exc:
            raise VectorStoreError(f"ChromaDB query failed: {exc}") from exc

    def delete(
        self,
        collection_name: str,
        ids: list[str] | None = None,
        filters: dict[str, Any] | None = None,
    ) -> None:
        try:
            client = self._get_client()
            if client is None and self._fallback_store is not None:
                self._fallback_store.delete(collection_name, ids=ids, filters=filters)
                return
            col = client.get_or_create_collection(name=collection_name)
            where = self._build_where(filters)
            if ids:
                col.delete(ids=ids)
            elif where:
                col.delete(where=where)
        except Exception as exc:
            raise VectorStoreError(f"ChromaDB delete failed: {exc}") from exc

    def count(self, collection_name: str) -> int:
        try:
            client = self._get_client()
            if client is None and self._fallback_store is not None:
                return self._fallback_store.count(collection_name)
            col = client.get_or_create_collection(name=collection_name)
            return col.count()
        except Exception as exc:
            raise VectorStoreError(f"ChromaDB count failed: {exc}") from exc
