"""Input validation helpers."""

import re
from uuid import UUID


EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def is_valid_email(email: str) -> bool:
    return bool(EMAIL_REGEX.match(email.strip()))


def is_valid_uuid(value: str) -> bool:
    try:
        UUID(str(value))
        return True
    except ValueError:
        return False


def validate_non_negative_amount(amount: float, field_name: str = "amount") -> float:
    if amount < 0:
        raise ValueError(f"{field_name} must be non-negative, got {amount}")
    return float(amount)
