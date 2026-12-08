"""LLM factory selecting provider from settings and reporting configuration status."""

from typing import Any

from src.core.settings import get_settings
from src.llm.anthropic_client import AnthropicClient
from src.llm.azure_openai_client import AzureOpenAIClient
from src.llm.base_llm import BaseLLM
from src.llm.gemini_client import GeminiClient
from src.llm.ollama_client import OllamaClient
from src.llm.openai_client import OpenAIClient


class ModelFactory:
    SUPPORTED_PROVIDERS = ("openai", "anthropic", "gemini", "azure_openai", "ollama")

    @classmethod
    def create(cls, provider: str | None = None, model: str | None = None) -> BaseLLM:
        settings = get_settings()
        prov = (provider or settings.LLM_PROVIDER or "openai").lower()
        if prov == "anthropic":
            return AnthropicClient(model=model or "claude-3-5-sonnet-latest")
        if prov == "azure_openai":
            return AzureOpenAIClient(model=model or "gpt-4o-mini")
        if prov == "gemini":
            return GeminiClient(model=model or "gemini-2.0-flash")
        if prov == "ollama":
            return OllamaClient(model=model or "llama3.1:8b")
        if prov == "openai":
            return OpenAIClient(model=model or settings.LLM_MODEL)
        raise ValueError(
            f"Unsupported LLM provider '{prov}'. Supported: {', '.join(cls.SUPPORTED_PROVIDERS)}"
        )

    @classmethod
    def is_provider_configured(cls, provider: str | None = None) -> tuple[bool, str]:
        settings = get_settings()
        prov = (provider or settings.LLM_PROVIDER or "openai").lower()
        if prov == "openai":
            ok = bool(settings.OPENAI_API_KEY)
            return ok, "OpenAI configured." if ok else "OPENAI_API_KEY is not set in environment."
        if prov == "anthropic":
            ok = bool(settings.ANTHROPIC_API_KEY)
            return ok, "Anthropic configured." if ok else "ANTHROPIC_API_KEY is not set in environment."
        if prov == "gemini":
            ok = bool(settings.GEMINI_API_KEY)
            return ok, "Google Gemini configured." if ok else "GEMINI_API_KEY is not set in environment."
        if prov == "azure_openai":
            ok = bool(settings.AZURE_OPENAI_API_KEY and settings.AZURE_OPENAI_ENDPOINT)
            return (
                ok,
                "Azure OpenAI configured."
                if ok
                else "AZURE_OPENAI_API_KEY and AZURE_OPENAI_ENDPOINT must both be set.",
            )
        if prov == "ollama":
            ok = bool(settings.OLLAMA_BASE_URL)
            return (
                ok,
                f"Ollama configured at {settings.OLLAMA_BASE_URL}."
                if ok
                else "OLLAMA_BASE_URL is not set in environment.",
            )
        return False, f"Unsupported LLM provider '{prov}'."

    @classmethod
    def create_if_configured(cls, provider: str | None = None, model: str | None = None) -> BaseLLM | None:
        ok, _ = cls.is_provider_configured(provider)
        if not ok:
            return None
        return cls.create(provider=provider, model=model)

    @classmethod
    def get_all_provider_statuses(cls) -> dict[str, dict[str, Any]]:
        statuses: dict[str, dict[str, Any]] = {}
        for prov in cls.SUPPORTED_PROVIDERS:
            ok, msg = cls.is_provider_configured(prov)
            statuses[prov] = {"configured": ok, "message": msg}
        return statuses
