"""Retrieval evaluation metrics: precision@k, recall@k, hit rate, MRR, nDCG, context precision/recall."""

import math


def precision_at_k(retrieved_ids: list[str], relevant_ids: set[str], k: int = 5) -> float:
    if k <= 0:
        return 0.0
    top = retrieved_ids[:k]
    if not top:
        return 0.0
    return round(sum(1 for r in top if r in relevant_ids) / len(top), 4)


def recall_at_k(retrieved_ids: list[str], relevant_ids: set[str], k: int = 5) -> float:
    if not relevant_ids:
        return 1.0
    top = set(retrieved_ids[:k])
    return round(len(top & relevant_ids) / len(relevant_ids), 4)


def hit_rate(retrieved_ids: list[str], relevant_ids: set[str], k: int = 5) -> float:
    return 1.0 if any(r in relevant_ids for r in retrieved_ids[:k]) else 0.0


def mrr(retrieved_ids: list[str], relevant_ids: set[str]) -> float:
    for idx, r in enumerate(retrieved_ids, start=1):
        if r in relevant_ids:
            return round(1.0 / idx, 4)
    return 0.0


def ndcg(retrieved_ids: list[str], relevant_ids: set[str], k: int = 5) -> float:
    dcg = 0.0
    for i, r in enumerate(retrieved_ids[:k], start=1):
        if r in relevant_ids:
            dcg += 1.0 / math.log2(i + 1)
    ideal_hits = min(len(relevant_ids), k)
    idcg = sum(1.0 / math.log2(i + 1) for i in range(1, ideal_hits + 1))
    return round(dcg / idcg, 4) if idcg > 0 else 0.0
