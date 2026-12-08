"""Optional Celery worker application backed by Redis."""
import os
try:
    from celery import Celery
except ImportError:
    celery_app=None
else:
    broker=os.getenv("CELERY_BROKER_URL",os.getenv("REDIS_URL","redis://localhost:6379/1"))
    backend=os.getenv("CELERY_RESULT_BACKEND","redis://localhost:6379/2")
    celery_app=Celery("lexicore",broker=broker,backend=backend,include=["src.workers.ingestion_worker","src.workers.embedding_worker","src.workers.indexing_worker","src.workers.evaluation_worker"])
    celery_app.conf.update(task_serializer="json",result_serializer="json",accept_content=["json"],task_acks_late=True,worker_prefetch_multiplier=1,task_track_started=True)
