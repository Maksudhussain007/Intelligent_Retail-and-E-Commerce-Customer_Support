"""Retention decisions respect legal holds and configured retention windows."""
from datetime import date, timedelta
def may_delete(*, created_on: date, today: date, retention_days: int, legal_hold: bool) -> bool:
    if legal_hold: return False
    if retention_days < 0: raise ValueError("retention_days must be non-negative")
    return today >= created_on + timedelta(days=retention_days)
