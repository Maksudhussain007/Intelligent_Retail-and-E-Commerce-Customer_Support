from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class VersionedText:
    document_id: str
    version: str
    effective_date: date
    text: str
    supersedes: str | None = None

def version_in_force(versions: list[VersionedText], on_date: date) -> VersionedText | None:
    """Return the latest effective version on a date; never silently choose a future amendment."""
    eligible = [v for v in versions if v.effective_date <= on_date]
    return max(eligible, key=lambda v: (v.effective_date, v.version)) if eligible else None
