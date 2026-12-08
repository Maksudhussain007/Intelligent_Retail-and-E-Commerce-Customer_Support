"""OpenTelemetry tracer wrapper switchable by config."""

from src.core.settings import get_settings


def is_otel_enabled() -> bool:
    return bool(get_settings().OTEL_EXPORTER_OTLP_ENDPOINT)
