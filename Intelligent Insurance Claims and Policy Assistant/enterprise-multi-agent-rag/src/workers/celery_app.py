"""Celery application with in-process fallback for local development."""

from src.core.settings import get_settings

settings = get_settings()

try:
    from celery import Celery

    celery_app = Celery(
        "insurance_rag",
        broker=settings.CELERY_BROKER_URL,
        backend=settings.CELERY_RESULT_BACKEND,
    )
    celery_app.conf.task_always_eager = not settings.CELERY_ENABLED
except ImportError:
    celery_app = None
