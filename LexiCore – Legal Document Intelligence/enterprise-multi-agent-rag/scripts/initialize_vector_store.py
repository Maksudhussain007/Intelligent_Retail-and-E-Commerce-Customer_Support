"""Initialize the configured Chroma collection through the vector-store abstraction."""
from src.vector_stores.vector_store_factory import get_vector_store

def main():
    store=get_vector_store()
    print(f"Vector store ready: {type(store).__name__}")
if __name__=="__main__":main()
