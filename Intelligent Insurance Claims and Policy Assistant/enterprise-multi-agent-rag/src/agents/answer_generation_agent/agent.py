"""Agent 07: Answer Generation Agent."""

from typing import Any

from src.agents.answer_generation_agent.answer_generator import AnswerGenerator
from src.agents.answer_generation_agent.schemas import AnswerGenerationOutput
from src.agents.base_agent import BaseAgent
from src.llm.base_llm import BaseLLM
from src.llm.model_factory import ModelFactory


class AnswerGenerationAgent(BaseAgent):
    name = "answer_generation_agent"

    def __init__(self, llm: BaseLLM | None = None) -> None:
        resolved_llm = llm if llm is not None else ModelFactory.create_if_configured()
        self.generator = AnswerGenerator(llm=resolved_llm)

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        question = str(payload.get("query", ""))
        chunks = list(payload.get("reranked_chunks", []))
        compressed = str(payload.get("compressed_context", ""))
        res = self.generator.generate(question, chunks, compressed)
        return AnswerGenerationOutput(**res).model_dump()
