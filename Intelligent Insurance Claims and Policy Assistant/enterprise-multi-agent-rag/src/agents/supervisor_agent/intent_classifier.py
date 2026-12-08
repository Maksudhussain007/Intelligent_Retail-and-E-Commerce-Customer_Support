"""Intent classifier for insurance queries."""

from src.core.constants import IntentType


class IntentClassifier:
    OUT_OF_SCOPE_TERMS = ("recipe", "weather", "stock price", "movie", "sports score", "python code", "joke")

    def classify(self, query: str) -> IntentType:
        q = query.lower().strip()
        if any(t in q for t in self.OUT_OF_SCOPE_TERMS) and not any(
            w in q for w in ("policy", "claim", "coverage", "deductible", "exclusion")
        ):
            return IntentType.OUT_OF_SCOPE
        if any(w in q for w in ("eligible", "eligibility", "qualify", "waiting period", "active on")):
            return IntentType.CLAIM_ELIGIBILITY
        if any(w in q for w in ("missing document", "checklist", "documents needed", "required documents", "upload")):
            return IntentType.CLAIM_DOCUMENT_CHECK
        if any(w in q for w in ("claim status", "my claim", "status of claim")):
            return IntentType.CLAIM_STATUS
        if any(w in q for w in ("coverage analysis", "is it covered", "am i covered", "accident", "incident", "damage", "exclusion")):
            return IntentType.COVERAGE_ANALYSIS
        if any(w in q for w in ("policy", "deductible", "limit", "endorsement", "premium", "copay", "co-pay", "rider", "insured")):
            return IntentType.POLICY_QUESTION
        return IntentType.POLICY_QUESTION
