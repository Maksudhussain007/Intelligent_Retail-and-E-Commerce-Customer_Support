"""Date and time helpers for policy term and waiting period calculations."""

from datetime import date, datetime, timezone


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def parse_iso_date(value: str | date | datetime) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return datetime.fromisoformat(value.replace("Z", "+00:00")).date()


def days_between(start: date, end: date) -> int:
    return (end - start).days


def is_date_within_range(target: date, start: date, end: date) -> bool:
    return start <= target <= end
