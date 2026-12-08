"""Sparse TF/BM25-style lexical vector embedding."""

import re
from collections import Counter


class SparseEmbedding:
    def encode(self, text: str) -> dict[str, float]:
        tokens = re.findall(r"[a-z0-9]+", text.lower())
        if not tokens:
            return {}
        counts = Counter(tokens)
        total = float(len(tokens))
        return {tok: cnt / total for tok, cnt in counts.items()}
