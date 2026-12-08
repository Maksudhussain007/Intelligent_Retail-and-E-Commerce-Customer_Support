"""Background clause-aware indexing preparation task."""
from src.agents.indexing_agent.agent import IndexingAgent
try:
    from src.workers.celery_app import celery_app
except ImportError: celery_app=None

def prepare_index(state:dict)->dict:return IndexingAgent().run(state)
if celery_app:
    @celery_app.task(name="lexicore.prepare_index")
    def prepare_index_task(state):return prepare_index(state)
