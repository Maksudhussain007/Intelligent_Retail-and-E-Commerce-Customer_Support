"""Health check endpoint reporting service and provider configuration status (no secrets)."""

from fastapi import APIRouter

from src.core.settings import get_settings
from src.llm.model_factory import ModelFactory

router = APIRouter(prefix="/health", tags=["health"])


@router.get("")
def health():
    settings = get_settings()
    active_ok, active_msg = ModelFactory.is_provider_configured(settings.LLM_PROVIDER)
    return {
        "status": "healthy",
        "service": "enterprise-multi-agent-rag",
        "active_llm_provider": settings.LLM_PROVIDER,
        "active_llm_configured": active_ok,
        "active_llm_message": active_msg,
        "llm_providers": ModelFactory.get_all_provider_statuses(),
        "embedding_provider": settings.EMBEDDING_PROVIDER,
        "embedding_model": settings.EMBEDDING_MODEL,
    }
