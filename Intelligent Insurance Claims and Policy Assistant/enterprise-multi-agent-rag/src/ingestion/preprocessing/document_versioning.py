"""Document versioning helpers respecting effective dates."""

from datetime import date


def select_active_version(documents: list[dict], reference_date: date) -> list[dict]:
    """Filter documents to those active on reference_date and not superseded."""
    active: list[dict] = []
    for doc in documents:
        if doc.get("is_superseded"):
            continue
        eff = doc.get("effective_date")
        exp = doc.get("expiry_date")
        if eff and reference_date < eff:
            continue
        if exp and reference_date > exp:
            continue
        active.append(doc)
    return active
