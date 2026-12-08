"""General text parser."""

from src.utils.text_utils import normalize_whitespace


class TextParser:
    def parse(self, raw_text: str) -> str:
        return normalize_whitespace(raw_text)
