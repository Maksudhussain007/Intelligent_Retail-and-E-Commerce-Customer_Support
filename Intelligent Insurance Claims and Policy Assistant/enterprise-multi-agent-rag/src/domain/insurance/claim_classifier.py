"""Claim type classifier."""


class ClaimClassifier:
    KEYWORDS: dict[str, tuple[str, ...]] = {
        "auto_accident": ("car", "vehicle", "collision", "bumper", "highway", "auto", "crash", "fender"),
        "property_damage": ("roof", "water", "fire", "pipe", "home", "dwelling", "storm", "hail"),
        "health_medical": ("hospital", "surgery", "doctor", "medical", "prescription", "clinic", "er"),
        "travel": ("flight", "baggage", "trip", "airline", "hotel", "travel", "cancellation"),
        "theft": ("stolen", "theft", "burglary", "robbery", "break-in"),
        "life": ("death", "beneficiary", "life insurance", "deceased"),
    }

    def classify(self, description: str, explicit_type: str | None = None) -> str:
        if explicit_type and explicit_type in self.KEYWORDS:
            return explicit_type
        desc = description.lower()
        scores: dict[str, int] = {}
        for ctype, words in self.KEYWORDS.items():
            scores[ctype] = sum(1 for w in words if w in desc)
        best = max(scores, key=lambda k: scores[k])
        return best if scores[best] > 0 else "property_damage"
