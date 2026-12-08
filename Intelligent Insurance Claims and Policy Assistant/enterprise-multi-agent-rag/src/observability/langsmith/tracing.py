"""LangSmith tracing wrapper switchable by config."""

from src.core.settings import get_settings


def is_langsmith_enabled() -> bool:
    s = get_settings()
    return bool(s.LANGSMITH_TRACING and s.LANGSMITH_API_KEY)
