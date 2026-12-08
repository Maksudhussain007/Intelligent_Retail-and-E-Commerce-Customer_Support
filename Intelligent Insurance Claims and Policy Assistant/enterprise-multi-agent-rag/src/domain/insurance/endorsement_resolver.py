"""Endorsement precedence resolver: endorsements override base policy wording."""

from typing import Any


class EndorsementResolver:
    def resolve(self, chunks: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
        """Separate endorsements and mark them as overriding base clauses on overlapping topics."""
        endorsements: list[dict[str, Any]] = []
        base_clauses: list[dict[str, Any]] = []
        for ch in chunks:
            role = (ch.get("chunk_role") or "").lower()
            doc_type = (ch.get("document_type") or "").lower()
            if role == "endorsement" or doc_type in ("endorsement", "rider"):
                item = dict(ch)
                item["overrides_base_wording"] = True
                endorsements.append(item)
            else:
                base_clauses.append(dict(ch))
        return endorsements, base_clauses
