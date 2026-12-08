"""Lightweight language detection for multilingual support."""


def detect_language(text: str) -> str:
    if not text.strip():
        return "en"
    sample = text[:1000].lower()
    spanish_markers = (" el ", " la ", " los ", " póliza ", " cobertura ", " exclusión ")
    french_markers = (" le ", " la ", " les ", " police ", " couverture ", " sinistre ")
    if sum(1 for m in spanish_markers if m in sample) >= 2:
        return "es"
    if sum(1 for m in french_markers if m in sample) >= 2:
        return "fr"
    return "en"
