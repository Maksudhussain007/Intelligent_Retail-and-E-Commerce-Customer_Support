"""Endorsement precedence resolver (Section 2B): endorsements/riders override base policy wording."""

from typing import Any


class PrecedenceResolver:
    def apply_precedence(self, chunks: list[dict[str, Any]], boost: float = 1.35) -> tuple[list[dict[str, Any]], bool]:
        endorsements_found = False
        updated: list[dict[str, Any]] = []
        for ch in chunks:
            item = dict(ch)
            role = (item.get("chunk_role") or "").lower()
            dtype = (item.get("document_type") or "").lower()
            if role == "endorsement" or dtype in ("endorsement", "rider"):
                endorsements_found = True
                item["score"] = round(float(item.get("score", 0.0)) * boost, 4)
                item["precedence_note"] = "Endorsement/Rider — overrides conflicting base policy wording."
            updated.append(item)
        updated.sort(key=lambda x: float(x.get("score", 0.0)), reverse=True)
        return updated, endorsements_found
