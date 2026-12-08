"""Start the optional Celery worker; local API workflows have synchronous fallbacks."""
import sys
from src.workers.celery_app import celery_app
if __name__=="__main__":
    if celery_app is None:
        print("Celery is not installed. Install the 'workers' extra to enable distributed workers.")
        raise SystemExit(2)
    celery_app.worker_main(["worker","--loglevel=INFO"])
