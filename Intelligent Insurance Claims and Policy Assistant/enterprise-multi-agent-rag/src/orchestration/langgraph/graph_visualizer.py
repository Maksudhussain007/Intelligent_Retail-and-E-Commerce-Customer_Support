"""Graph Mermaid visualizer."""

from src.orchestration.langgraph.graph_builder import build_rag_graph


def export_mermaid() -> str:
    graph = build_rag_graph()
    return graph.get_graph().draw_mermaid()
