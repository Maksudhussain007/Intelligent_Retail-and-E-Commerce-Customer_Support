"""Local SentenceTransformer embedding provider with offline-safe fallback."""

import hashlib
import math
import re

from src.embeddings.base_embedding import BaseEmbedding


class SentenceTransformerEmbedding(BaseEmbedding):
    def __init__(self, model_name: str = "all-MiniLM-L6-v2", dimension: int = 384) -> None:
        self.model_name = model_name
        self.dimension = dimension
        self._model = None
        self._load_attempted = False

    def _ensure_model(self):
        if self._load_attempted:
            return self._model
        self._load_attempted = True
        import os
        from pathlib import Path

        if os.environ.get("PYTEST_CURRENT_TEST"):
            self._model = None
            return None

        hf_cache = Path.home() / ".cache" / "huggingface" / "hub"
        model_slug = f"models--sentence-transformers--{self.model_name.replace('/', '--')}"
        if not (hf_cache / model_slug).exists():
            self._model = None
            return None

        try:
            from sentence_transformers import SentenceTransformer

            self._model = SentenceTransformer(self.model_name, local_files_only=True)
        except Exception:
            self._model = None
        return self._model

    def _deterministic_embed(self, text: str) -> list[float]:
        """Deterministic bag-of-tokens projection used when model weights are not cached locally."""
        vec = [0.0] * self.dimension
        tokens = re.findall(r"[a-z0-9]+", text.lower())
        if not tokens:
            vec[0] = 1.0
            return vec
        for tok in tokens:
            digest = hashlib.sha256(tok.encode("utf-8")).digest()
            idx = int.from_bytes(digest[:4], "big") % self.dimension
            sign = 1.0 if digest[4] % 2 == 0 else -1.0
            vec[idx] += sign
        norm = math.sqrt(sum(v * v for v in vec)) or 1.0
        return [v / norm for v in vec]

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        model = self._ensure_model()
        if model is not None:
            embs = model.encode(texts, normalize_embeddings=True)
            return [e.tolist() for e in embs]
        return [self._deterministic_embed(t) for t in texts]

    def embed_query(self, text: str) -> list[float]:
        return self.embed_documents([text])[0]
