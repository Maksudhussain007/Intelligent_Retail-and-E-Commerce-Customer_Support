"""LangGraph orchestration for the eight-agent legal RAG workflow.

Install the declared `langgraph` dependency to compile and execute this graph.
"""
from typing import Any
from src.orchestration.langgraph.agent_state import AgentState
from src.agents.supervisor_agent.agent import SupervisorAgent
from src.agents.document_ingestion_agent.agent import DocumentIngestionAgent
from src.agents.indexing_agent.agent import IndexingAgent
from src.agents.query_understanding_agent.agent import QueryUnderstandingAgent
from src.agents.retrieval_agent.agent import RetrievalAgent
from src.agents.reranking_agent.agent import RerankingAgent
from src.agents.answer_generation_agent.agent import AnswerGenerationAgent
from src.agents.validation_agent.agent import ValidationAgent


def _skip_ingestion(state: AgentState) -> str:
    return "ingestion" if state.get("document_text") else "query_understanding"


def build_graph(checkpointer: Any = None):
    """Build the graph; caller may supply a persistent LangGraph checkpointer."""
    try:
        from langgraph.graph import END, StateGraph
    except ImportError as exc:
        raise RuntimeError("LangGraph is not installed; install the project dependencies") from exc

    graph = StateGraph(AgentState)
    graph.add_node("supervisor", SupervisorAgent().run)
    graph.add_node("document_ingestion", DocumentIngestionAgent().run)
    graph.add_node("indexing", IndexingAgent().run)
    graph.add_node("query_understanding", QueryUnderstandingAgent().run)
    graph.add_node("retrieval", RetrievalAgent().run)
    graph.add_node("reranking", RerankingAgent().run)
    graph.add_node("answer_generation", AnswerGenerationAgent().run)
    graph.add_node("validation", ValidationAgent().run)
    graph.set_entry_point("supervisor")
    graph.add_conditional_edges("supervisor", _skip_ingestion, {"ingestion":"document_ingestion", "query_understanding":"query_understanding"})
    graph.add_edge("document_ingestion", "indexing")
    graph.add_edge("indexing", "query_understanding")
    graph.add_edge("query_understanding", "retrieval")
    graph.add_edge("retrieval", "reranking")
    graph.add_edge("reranking", "answer_generation")
    graph.add_edge("answer_generation", "validation")
    graph.add_edge("validation", END)
    return graph.compile(checkpointer=checkpointer)
