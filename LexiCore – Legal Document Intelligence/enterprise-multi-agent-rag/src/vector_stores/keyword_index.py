"""Tenant-scoped exact-term index used to complement semantic retrieval."""
from collections import defaultdict
import re

class KeywordIndex:
    def __init__(self):
        self._documents = {}
        self._terms = defaultdict(set)

    @staticmethod
    def _tokens(text: str) -> set[str]:
        return set(re.findall(r"[a-z0-9.()_-]+", (text or "").lower()))

    def upsert(self, tenant_id: str, matter_id: str, document_id: str, text: str, metadata: dict | None = None):
        if not tenant_id or not matter_id or not document_id:
            raise ValueError("tenant_id, matter_id and document_id are required")
        key = (tenant_id, matter_id, document_id)
        old = self._documents.pop(key, None)
        if old:
            for term in old["terms"]: self._terms[term].discard(key)
        terms = self._tokens(text)
        self._documents[key] = {"text": text, "terms": terms, "metadata": dict(metadata or {})}
        for term in terms: self._terms[term].add(key)

    def search(self, tenant_id: str, matter_id: str, query: str, limit: int = 10) -> list[dict]:
        terms = self._tokens(query)
        keys = set.intersection(*(self._terms.get(t, set()) for t in terms)) if terms else set()
        rows=[]
        for key in keys:
            if key[0] != tenant_id or key[1] != matter_id: continue
            item=self._documents[key]
            rows.append({"document_id":key[2],"text":item["text"],"metadata":item["metadata"],"score":len(terms & item["terms"])/max(1,len(terms))})
        return sorted(rows,key=lambda r:r["score"],reverse=True)[:limit]
