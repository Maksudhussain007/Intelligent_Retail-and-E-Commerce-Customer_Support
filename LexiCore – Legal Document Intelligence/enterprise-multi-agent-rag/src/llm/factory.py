from src.core.config import get_settings
from src.llm.openai_provider import OpenAIProvider
from src.llm.ollama_provider import OllamaProvider

def get_llm():
    settings = get_settings()
    if settings.openai_api_key:
        return OpenAIProvider(settings.openai_api_key, settings.openai_model)
    return OllamaProvider(settings.ollama_base_url)
