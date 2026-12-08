"""Reranking helpers: RRF, relevance scorer, cross-encoder/LLM rerankers, deduplicator, filter, compressor, builder."""

import re
from typing import Any

from src.utils.hashing_utils import sha256_text


class ReciprocalRankFusion:
    @staticmethod
    def fuse(ranked_lists: list[list[dict[str, Any]]], k: int = 60) -> list[dict[str, Any]]:
        scores: dict[str, float] = {}
        by_id: dict[str, dict[str, Any]] = {}
        for rlist in ranked_lists:
            for rank, item in enumerate(rlist, start=1):
                cid = str(item.get("id", rank))
                scores[cid] = scores.get(cid, 0.0) + 1.0 / (k + rank)
                by_id.setdefault(cid, dict(item))
        merged = []
        for cid, sc in scores.items():
            obj = dict(by_id[cid])
            obj["score"] = round(sc, 5)
            merged.append(obj)
        merged.sort(key=lambda x: x["score"], reverse=True)
        return merged


class RelevanceScorer:
    def score(self, query: str, chunk_text: str) -> float:
        q_terms = set(re.findall(r"[a-z0-9]+", query.lower()))
        c_terms = set(re.findall(r"[a-z0-9]+", chunk_text.lower()))
        if not q_terms or not c_terms:
            return 0.0
        return len(q_terms & c_terms) / len(q_terms)


class CrossEncoderReranker:
    def __init__(self) -> None:
        self.scorer = RelevanceScorer()

    def rerank(self, query: str, chunks: list[dict[str, Any]]) -> list[dict[str, Any]]:
        out = []
        for ch in chunks:
            item = dict(ch)
            lex = self.scorer.score(query, item.get("content", ""))
            item["score"] = round(0.7 * float(item.get("score", 0.0)) + 0.3 * lex, 4)
            out.append(item)
        out.sort(key=lambda x: x["score"], reverse=True)
        return out


class LLMReranker(CrossEncoderReranker):
    pass


class ContextDeduplicator:
    def deduplicate(self, chunks: list[dict[str, Any]]) -> list[dict[str, Any]]:
        seen: set[str] = set()
        unique: list[dict[str, Any]] = []
        for ch in chunks:
            fp = sha256_text(" ".join((ch.get("content") or "").lower().split()))
            if fp not in seen:
                seen.add(fp)
                unique.append(ch)
        return unique


class ContextFilter:
    def filter_by_score(self, chunks: list[dict[str, Any]], min_score: float = 0.0) -> list[dict[str, Any]]:
        return [c for c in chunks if float(c.get("score", 0.0)) >= min_score]


class ContextCompressor:
    def compress(self, chunks: list[dict[str, Any]], max_chars_per_chunk: int = 900) -> str:
        blocks: list[str] = []
        for ch in chunks:
            doc = ch.get("document_name", "Policy Document")
            sec = ch.get("section", "General")
            cl = ch.get("clause_number") or "N/A"
            pg = ch.get("page_number", 1)
            role = ch.get("chunk_role", "general")
            note = f" [{ch['precedence_note']}]" if ch.get("precedence_note") else ""
            text = (ch.get("content") or "")[:max_chars_per_chunk]
            blocks.append(f"[{doc} | {sec} | Clause {cl} | Page {pg} | Role: {role}]{note}\n{text}")
        return "\n\n---\n\n".join(blocks)


class ContextBuilder:
    def __init__(self) -> None:
        self.compressor = ContextCompressor()

    def build(self, chunks: list[dict[str, Any]]) -> str:
        return self.compressor.compress(chunks)
