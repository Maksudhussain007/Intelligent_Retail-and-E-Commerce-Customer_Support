from datetime import date, timedelta

def add_days(start: date, days: int, *, business_days: bool = False, holidays: set[date] | None = None) -> date:
    """Add calendar or business days; business-day mode excludes weekends and supplied holidays."""
    if days < 0:
        raise ValueError("days must be non-negative")
    holidays = holidays or set()
    current, added = start, 0
    while added < days:
        current += timedelta(days=1)
        if not business_days or (current.weekday() < 5 and current not in holidays):
            added += 1
    return current
