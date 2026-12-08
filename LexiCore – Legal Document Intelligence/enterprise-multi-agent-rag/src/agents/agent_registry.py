"""Explicit registry of the platform's eight cooperating agents."""
from src.agents.supervisor_agent.agent import SupervisorAgent
from src.agents.document_ingestion_agent.agent import DocumentIngestionAgent
from src.agents.indexing_agent.agent import IndexingAgent
from src.agents.query_understanding_agent.agent import QueryUnderstandingAgent
from src.agents.retrieval_agent.agent import RetrievalAgent
from src.agents.reranking_agent.agent import RerankingAgent
from src.agents.answer_generation_agent.agent import AnswerGenerationAgent
from src.agents.validation_agent.agent import ValidationAgent
AGENT_TYPES={"Supervisor":SupervisorAgent,"Ingestion":DocumentIngestionAgent,"Indexing":IndexingAgent,"Query Understanding":QueryUnderstandingAgent,"Retrieval":RetrievalAgent,"Reranking":RerankingAgent,"Answer Generation":AnswerGenerationAgent,"Validation":ValidationAgent}
class AgentRegistry:
    def __init__(self):self._agents={name:factory() for name,factory in AGENT_TYPES.items()}
    def get(self,name:str):
        if name not in self._agents:raise KeyError(f"Unknown agent: {name}")
        return self._agents[name]
    def names(self)->tuple[str,...]:return tuple(self._agents)
    def all(self)->dict:return dict(self._agents)
