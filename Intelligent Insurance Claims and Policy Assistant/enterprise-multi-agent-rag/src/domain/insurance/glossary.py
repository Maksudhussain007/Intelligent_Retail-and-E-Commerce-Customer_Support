"""Insurance glossary and synonym expansion loaded from configs/insurance_glossary.yaml."""

from src.core.settings import get_settings


class InsuranceGlossary:
    def __init__(self) -> None:
        cfg = get_settings().yaml_config
        self.synonyms: dict[str, list[str]] = cfg.get("synonyms", {})

    def expand_query_terms(self, query: str) -> list[str]:
        q_lower = query.lower()
        expanded: list[str] = []
        for canonical, aliases in self.synonyms.items():
            terms = [canonical.replace("_", " "), *aliases]
            if any(t.lower() in q_lower for t in terms):
                for t in terms:
                    if t.lower() not in q_lower and t not in expanded:
                        expanded.append(t)
        return expanded
