"""Exclusion detector matching incident facts against exclusion clauses."""

import re
from typing import Any


class ExclusionDetector:
    COMMON_EXCLUSION_TRIGGERS = {
        "racing": ("racing", "speed contest", "track day"),
        "intentional_act": ("intentional", "deliberate", "arson", "self-inflicted"),
        "dui_intoxication": ("intoxicated", "dui", "alcohol", "blood alcohol"),
        "gradual_wear": ("wear and tear", "gradual", "continuous seepage", "rust", "rot"),
        "pre_existing": ("pre-existing", "prior condition", "diagnosed before"),
        "commercial_use": ("rideshare", "uber", "lyft", "commercial delivery", "for hire"),
        "war_nuclear": ("war", "nuclear", "terrorism"),
    }

    def detect(
        self,
        incident_description: str,
        exclusion_chunks: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        desc = incident_description.lower()
        triggered: list[dict[str, Any]] = []
        for chunk in exclusion_chunks:
            text = (chunk.get("content") or "").lower()
            matched_reasons: list[str] = []
            for label, keywords in self.COMMON_EXCLUSION_TRIGGERS.items():
                if any(k in desc for k in keywords) and any(k in text for k in keywords):
                    matched_reasons.append(label)
            # Also check significant shared content words
            desc_words = set(re.findall(r"[a-z]{5,}", desc))
            clause_words = set(re.findall(r"[a-z]{5,}", text))
            overlap = desc_words & clause_words
            if matched_reasons or len(overlap) >= 3:
                triggered.append(
                    {
                        "clause_number": chunk.get("clause_number"),
                        "section": chunk.get("section"),
                        "document_name": chunk.get("document_name", "Policy Wording"),
                        "page_number": chunk.get("page_number", 1),
                        "matched_triggers": matched_reasons or sorted(list(overlap))[:5],
                        "excerpt": chunk.get("content", "")[:240],
                    }
                )
        return triggered
