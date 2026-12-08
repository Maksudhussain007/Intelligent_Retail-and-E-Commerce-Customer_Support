def get_vector_store():
    from src.vector_stores.chroma_store import ChromaStore
    return ChromaStore()
