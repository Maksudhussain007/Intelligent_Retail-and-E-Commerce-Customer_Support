"""Structured logging, LangSmith, MLflow, OpenTelemetry, Prometheus, and monitoring."""

import json
import logging
from typing import Any

from src.core.settings import get_settings
from src.ingestion.preprocessing.pii_redaction import redact_pii


def get_structured_logger(name: str = "insurance_rag") -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
        logger.addHandler(handler)
        logger.setLevel(get_settings().LOG_LEVEL.upper())
    return logger


def log_json_event(logger: logging.Logger, event: str, **fields: Any) -> None:
    safe_fields = {}
    for k, v in fields.items():
        if isinstance(v, str):
            redacted, _ = redact_pii(v)
            safe_fields[k] = redacted
        else:
            safe_fields[k] = v
    logger.info(json.dumps({"event": event, **safe_fields}))
