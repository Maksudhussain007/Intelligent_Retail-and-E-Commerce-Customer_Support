"""Structured JSON output parser with Pydantic validation."""

from typing import TypeVar

from pydantic import BaseModel

from src.utils.json_utils import extract_json_from_text

T = TypeVar("T", bound=BaseModel)


def parse_structured_output(text: str, schema: type[T]) -> T | None:
    data = extract_json_from_text(text)
    if not isinstance(data, dict):
        return None
    try:
        return schema.model_validate(data)
    except Exception:
        return None
