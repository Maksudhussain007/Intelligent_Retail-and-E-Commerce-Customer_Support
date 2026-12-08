"""Background ingestion task for an already-authorized local file path."""
from pathlib import Path
from src.agents.document_ingestion_agent.agent import DocumentIngestionAgent
try:
    from src.workers.celery_app import celery_app
except ImportError: celery_app=None

def ingest_text(text:str,filename:str,tenant_id:str,matter_id:str)->dict:
    if not tenant_id or not matter_id:raise ValueError("tenant and matter scope required")
    return DocumentIngestionAgent().run({"document_text":text,"filename":filename,"tenant_id":tenant_id,"matter_id":matter_id})
if celery_app:
    @celery_app.task(name="lexicore.ingest_text")
    def ingest_text_task(text,filename,tenant_id,matter_id):return ingest_text(text,filename,tenant_id,matter_id)
