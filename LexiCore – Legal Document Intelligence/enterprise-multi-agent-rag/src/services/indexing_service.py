"""Index an extracted legal document into the configured tenant/matter-scoped Chroma collection."""
import uuid
from sqlalchemy.orm import Session
from src.models.entities import Document
from src.security.matter_access import user_can_access_matter
from src.chunking.clause_chunker import chunk_legal_text
from src.embeddings.sentence_transformer import SentenceTransformerEmbeddings
from src.vector_stores.vector_store_factory import get_vector_store

def index_document(db:Session,document:Document,user)->dict:
    if document.tenant_id!=user.tenant_id or not document.matter_id or not user_can_access_matter(db,user,document.matter_id):
        raise PermissionError("Document access denied")
    chunks=chunk_legal_text(document.extracted_text)
    if not chunks:raise ValueError("Document contains no indexable text")
    texts=[c.text for c in chunks]
    embeddings=SentenceTransformerEmbeddings().embed(texts)
    ids=[str(uuid.uuid4()) for _ in chunks]
    metadatas=[]
    for chunk in chunks:
        metadata={"tenant_id":document.tenant_id,"matter_id":document.matter_id,"document_id":document.id,"document_name":document.name,"version":document.version,"clause_number":chunk.clause_number or "unclassified","heading_path":" > ".join(chunk.heading_path)}
        metadatas.append(metadata)
    get_vector_store().upsert(ids=ids,texts=texts,metadatas=metadatas,embeddings=embeddings)
    document.status="indexed";db.add(document);db.commit()
    return {"document_id":document.id,"status":"indexed","chunk_count":len(chunks)}
