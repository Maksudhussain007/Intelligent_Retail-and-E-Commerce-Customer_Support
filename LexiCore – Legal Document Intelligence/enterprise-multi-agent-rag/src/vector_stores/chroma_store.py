import chromadb
from src.core.config import get_settings
class ChromaStore:
    def __init__(self):
        s = get_settings()
        self.client = chromadb.HttpClient(host=s.chroma_url.split("//")[-1].split(":")[0], port=int(s.chroma_url.rsplit(":",1)[-1]))
        self.collection = self.client.get_or_create_collection(s.chroma_collection, metadata={"hnsw:space":"cosine"})
    def upsert(self, ids, texts, metadatas, embeddings):
        self.collection.upsert(ids=ids, documents=texts, metadatas=metadatas, embeddings=embeddings)
    def query(self, embedding, *, tenant_id, matter_id, n_results=6):
        if not tenant_id or not matter_id: raise ValueError("tenant_id and matter_id are required for isolated retrieval")
        where = {"$and":[{"tenant_id":tenant_id},{"matter_id":matter_id}]}
        result = self.collection.query(query_embeddings=[embedding], n_results=n_results, where=where)
        return [{"id":i,"text":d,"metadata":m,"distance":dist} for i,d,m,dist in zip(result["ids"][0], result["documents"][0], result["metadatas"][0], result["distances"][0])]
