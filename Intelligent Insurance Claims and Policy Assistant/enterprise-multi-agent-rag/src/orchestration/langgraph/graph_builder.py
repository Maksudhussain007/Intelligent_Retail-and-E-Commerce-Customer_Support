"""LangGraph StateGraph builder & compiler for the Multi-Agent Insurance RAG pipeline."""

from langgraph.graph import END, StateGraph

from src.orchestration.langgraph.agent_state import AgentState
from src.orchestration.langgraph.checkpoint_manager import checkpoint_manager
from src.orchestration.langgraph.conditional_edges import route_after_supervisor, route_after_validation
from src.orchestration.langgraph.graph_nodes import GraphNodes


def build_rag_graph(store=None, embedder=None, llm=None):
    nodes = GraphNodes(store=store, embedder=embedder, llm=llm)
    graph = StateGraph(AgentState)

    graph.add_node("supervisor", nodes.supervisor_node)
    graph.add_node("query_understanding", nodes.query_understanding_node)
    graph.add_node("retrieval", nodes.retrieval_node)
    graph.add_node("reranking", nodes.reranking_node)
    graph.add_node("generation", nodes.generation_node)
    graph.add_node("validation", nodes.validation_node)

    graph.set_entry_point("supervisor")
    graph.add_conditional_edges(
        "supervisor",
        route_after_supervisor,
        {"query_understanding": "query_understanding", "end": END},
    )
    graph.add_edge("query_understanding", "retrieval")
    graph.add_edge("retrieval", "reranking")
    graph.add_edge("reranking", "generation")
    graph.add_edge("generation", "validation")
    graph.add_conditional_edges(
        "validation",
        route_after_validation,
        {"retry_retrieval": "retrieval", "end": END},
    )
    return graph.compile(checkpointer=checkpoint_manager.saver)
