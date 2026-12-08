"""Agent factory instantiating the eight cooperating agents."""

from src.agents.base_agent import BaseAgent


class AgentFactory:
    @staticmethod
    def create(name: str, **kwargs) -> BaseAgent:
        from src.agents.answer_generation_agent.agent import AnswerGenerationAgent
        from src.agents.document_ingestion_agent.agent import DocumentIngestionAgent
        from src.agents.indexing_agent.agent import IndexingAgent
        from src.agents.query_understanding_agent.agent import QueryUnderstandingAgent
        from src.agents.reranking_agent.agent import RerankingAgent
        from src.agents.retrieval_agent.agent import RetrievalAgent
        from src.agents.supervisor_agent.agent import SupervisorAgent
        from src.agents.validation_agent.agent import ValidationAgent

        mapping: dict[str, type[BaseAgent]] = {
            "supervisor_agent": SupervisorAgent,
            "document_ingestion_agent": DocumentIngestionAgent,
            "indexing_agent": IndexingAgent,
            "query_understanding_agent": QueryUnderstandingAgent,
            "retrieval_agent": RetrievalAgent,
            "reranking_agent": RerankingAgent,
            "answer_generation_agent": AnswerGenerationAgent,
            "validation_agent": ValidationAgent,
        }
        cls = mapping.get(name)
        if not cls:
            raise ValueError(f"Unknown agent '{name}'")
        return cls(**kwargs)
