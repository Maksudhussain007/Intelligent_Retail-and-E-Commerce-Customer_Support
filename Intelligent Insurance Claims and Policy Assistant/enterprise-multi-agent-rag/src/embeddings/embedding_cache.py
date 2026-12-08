"""Embedding cache wrapper delegating storage to src/cache/embedding_cache.py."""

from src.embeddings.base_embedding import BaseEmbedding
from src.utils.hashing_utils import sha256_text


class EmbeddingCacheWrapper:
    """Caches embeddings keyed by tenant_id + model + text hash."""

    def __init__(self, embedder: BaseEmbedding, cache_backend=None) -> None:
        self.embedder = embedder
        self._local: dict[str, list[float]] = {}
        self._cache_backend = cache_backend

    def _key(self, tenant_id: str, text: str) -> str:
        return f"emb:{tenant_id}:{getattr(self.embedder, 'model_name', 'default')}:{sha256_text(text)}"

    def embed_query(self, text: str, tenant_id: str = "global") -> list[float]:
        key = self._key(tenant_id, text)
        if self._cache_backend is not None:
            cached = self._cache_backend.get(key)
            if cached is not None:
                return cached
        elif key in self._local:
            return self._local[key]

        vec = self.embedder.embed_query(text)
        if self._cache_backend is not None:
            self._cache_backend.set(key, vec)
        else:
            self._local[key] = vec
        return vec
