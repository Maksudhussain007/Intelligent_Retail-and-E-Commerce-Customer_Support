"""BM25 / lexical keyword index for hybrid retrieval (Section 2B)."""

import math
import re
from collections import Counter
from typing import Any

from src.vector_stores.base_vector_store import VectorDocument, VectorSearchResult


class KeywordIndex:
    """In-process BM25 keyword index partitioned by collection/tenant."""

    def __init__(self, k1: float = 1.5, b: float = 0.75) -> None:
        self.k1 = k1
        self.b = b
        self._collections: dict[str, dict[str, VectorDocument]] = {}

    @staticmethod
    def _tokenize(text: str) -> list[str]:
        return re.findall(r"[a-z0-9]+", text.lower())

    @staticmethod
    def _matches_filters(meta: dict[str, Any], filters: dict[str, Any] | None) -> bool:
        if not filters:
            return True
        for k, v in filters.items():
            if v is None:
                continue
            val = meta.get(k)
            if isinstance(v, list):
                if val not in v:
                    return False
            elif val != v:
                return False
        return True

    def add_documents(self, collection_name: str, documents: list[VectorDocument]) -> None:
        bucket = self._collections.setdefault(collection_name, {})
        for doc in documents:
            bucket[doc.id] = doc

    def delete_documents(self, collection_name: str, ids: list[str]) -> None:
        bucket = self._collections.get(collection_name, {})
        for doc_id in ids:
            bucket.pop(doc_id, None)

    def search(
        self,
        collection_name: str,
        query: str,
        top_k: int = 10,
        filters: dict[str, Any] | None = None,
    ) -> list[VectorSearchResult]:
        bucket = self._collections.get(collection_name, {})
        docs = [d for d in bucket.values() if self._matches_filters(d.metadata, filters)]
        if not docs:
            return []

        q_tokens = self._tokenize(query)
        if not q_tokens:
            return []

        tokenized_docs = [self._tokenize(d.content) for d in docs]
        avg_dl = sum(len(t) for t in tokenized_docs) / max(1, len(tokenized_docs))
        n_docs = len(docs)

        df: Counter[str] = Counter()
        for t_list in tokenized_docs:
            for term in set(t_list):
                df[term] += 1

        scored: list[VectorSearchResult] = []
        for doc, doc_tokens in zip(docs, tokenized_docs):
            tf = Counter(doc_tokens)
            dl = len(doc_tokens)
            score = 0.0
            for term in q_tokens:
                if term not in tf:
                    continue
                idf = math.log((n_docs - df[term] + 0.5) / (df[term] + 0.5) + 1.0)
                freq = tf[term]
                denom = freq + self.k1 * (1.0 - self.b + self.b * (dl / max(1.0, avg_dl)))
                score += idf * ((freq * (self.k1 + 1.0)) / max(1e-9, denom))
            if score > 0.0:
                scored.append(
                    VectorSearchResult(
                        id=doc.id,
                        content=doc.content,
                        score=score,
                        metadata=doc.metadata,
                    )
                )
        scored.sort(key=lambda r: r.score, reverse=True)
        return scored[:top_k]


keyword_index = KeywordIndex()
