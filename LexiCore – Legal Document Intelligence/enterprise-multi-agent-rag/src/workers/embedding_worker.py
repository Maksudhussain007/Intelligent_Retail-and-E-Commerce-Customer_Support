"""Background embedding generation task."""
from src.embeddings.sentence_transformer import SentenceTransformerEmbeddings

def embed_texts(texts:list[str])->list[list[float]]:
    if not texts:return []
    return SentenceTransformerEmbeddings().embed(texts)
try:
    from src.workers.celery_app import celery_app
except ImportError: celery_app=None
if celery_app:
    @celery_app.task(name="lexicore.embed_texts")
    def embed_texts_task(texts):return embed_texts(texts)
