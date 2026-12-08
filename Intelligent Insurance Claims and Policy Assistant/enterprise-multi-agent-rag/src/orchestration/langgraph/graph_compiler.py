from src.orchestration.langgraph.graph_builder import build_rag_graph

def compile_graph(store=None, embedder=None, llm=None):
    return build_rag_graph(store=store, embedder=embedder, llm=llm)
