"""Tests for LLM provider selection, missing credentials, fallback generation, and citation preservation."""

import pytest

from src.agents.answer_generation_agent.answer_generator import AnswerGenerator
from src.core.exceptions import LLMProviderError
from src.core.settings import get_settings
from src.llm.base_llm import BaseLLM, LLMMessage, LLMResponse
from src.llm.model_factory import ModelFactory


def _sample_chunks():
    return [
        {
            "document_name": "AutoPolicy.txt",
            "section": "Section 1: Coverage",
            "clause_number": "1.1",
            "page_number": 1,
            "chunk_role": "coverage",
            "content": "1.1 Collision Coverage: Covers collision damage up to $50,000 minus $500 deductible.",
        }
    ]


def test_all_five_providers_can_be_selected_and_initialized():
    for prov in ("openai", "anthropic", "gemini", "azure_openai", "ollama"):
        client = ModelFactory.create(provider=prov)
        assert isinstance(client, BaseLLM)
        assert client.provider == prov


def test_unsupported_provider_raises_clear_error():
    with pytest.raises(ValueError, match="Unsupported LLM provider"):
        ModelFactory.create(provider="nonexistent_llm")


def test_missing_credentials_reported_without_crashing(monkeypatch):
    get_settings.cache_clear()
    monkeypatch.setenv("OPENAI_API_KEY", "")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "")
    monkeypatch.setenv("GEMINI_API_KEY", "")
    monkeypatch.setenv("AZURE_OPENAI_API_KEY", "")
    monkeypatch.setenv("AZURE_OPENAI_ENDPOINT", "")
    get_settings.cache_clear()

    statuses = ModelFactory.get_all_provider_statuses()
    assert statuses["openai"]["configured"] is False
    assert "OPENAI_API_KEY" in statuses["openai"]["message"]
    assert statuses["anthropic"]["configured"] is False
    assert statuses["gemini"]["configured"] is False
    assert statuses["azure_openai"]["configured"] is False

    # Calling generate on unconfigured OpenAI raises clear LLMProviderError
    client = ModelFactory.create(provider="openai")
    with pytest.raises(LLMProviderError, match="OPENAI_API_KEY"):
        client.generate([LLMMessage(role="user", content="Hello")])
    get_settings.cache_clear()


def test_fallback_generation_clearly_labeled_and_preserves_citations():
    gen = AnswerGenerator(llm=None)
    res = gen.generate(
        question="What is the collision deductible?",
        chunks=_sample_chunks(),
        compressed_context="1.1 Collision Coverage: Covers collision damage up to $50,000 minus $500 deductible.",
    )
    assert res["abstained"] is False
    assert res["generation_mode"] == "extractive_fallback"
    assert "Extractive Fallback Mode" in res["answer"]
    assert len(res["citations"]) == 1
    assert res["citations"][0]["clause_number"] == "1.1"


def test_configured_llm_used_when_provided():
    class StubLLM(BaseLLM):
        provider = "stub"
        model = "stub-1"

        def generate(self, messages, temperature=0.1, max_tokens=2048):
            return LLMResponse(
                content="The collision deductible is $500 [AutoPolicy.txt | Section 1 | Clause 1.1 | Page 1].",
                model=self.model,
                provider=self.provider,
                prompt_tokens=20,
                completion_tokens=15,
                total_tokens=35,
            )

    gen = AnswerGenerator(llm=StubLLM())
    res = gen.generate("What is the deductible?", _sample_chunks(), "context")
    assert res["generation_mode"] == "llm:stub:stub-1"
    assert "Extractive Fallback Mode" not in res["answer"]
    assert len(res["citations"]) == 1
