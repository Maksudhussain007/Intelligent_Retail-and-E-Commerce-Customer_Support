"""Centralized settings loader combining environment variables and YAML configs."""

from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]
CONFIGS_DIR = BASE_DIR / "configs"


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    result = dict(base)
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def load_yaml_config(filename: str) -> dict[str, Any]:
    path = CONFIGS_DIR / filename
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def load_all_yaml_configs(environment: str = "development") -> dict[str, Any]:
    merged: dict[str, Any] = {}
    config_files = [
        "application.yaml",
        "agents.yaml",
        "llm.yaml",
        "embeddings.yaml",
        "retrieval.yaml",
        "chunking.yaml",
        "vector_database.yaml",
        "evaluation.yaml",
        "guardrails.yaml",
        "logging.yaml",
        "claims_rules.yaml",
        "claim_types.yaml",
        "coverage_taxonomy.yaml",
        "insurance_glossary.yaml",
        "escalation_policy.yaml",
    ]
    for fname in config_files:
        merged = _deep_merge(merged, load_yaml_config(fname))

    env_path = CONFIGS_DIR / "environments" / f"{environment}.yaml"
    if env_path.exists():
        with env_path.open("r", encoding="utf-8") as fh:
            env_data = yaml.safe_load(fh) or {}
        merged = _deep_merge(merged, env_data)
    return merged


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Application
    APP_NAME: str = "Intelligent Insurance Claims & Policy Assistant"
    APP_ENV: str = "development"
    DEBUG: bool = True
    LOG_LEVEL: str = "INFO"
    API_V1_PREFIX: str = "/api/v1"
    CORS_ORIGINS: str = "http://localhost:3000,http://127.0.0.1:3000"

    # Security & JWT
    JWT_SECRET_KEY: str = "dev-insecure-secret-change-in-production-32bytes"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    ENCRYPTION_KEY: str = ""

    # Database
    DATABASE_URL: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/insurance_rag"

    # ChromaDB
    CHROMA_MODE: str = "persistent"
    CHROMA_HOST: str = "localhost"
    CHROMA_PORT: int = 8001
    CHROMA_PERSIST_DIR: str = str(BASE_DIR / "storage" / "vector_indexes" / "chroma")
    CHROMA_COLLECTION_PREFIX: str = "insurance_policies"

    # Redis & Celery
    REDIS_ENABLED: bool = False
    REDIS_URL: str = "redis://localhost:6379/0"
    CELERY_ENABLED: bool = False
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"

    # LLM & Embeddings
    LLM_PROVIDER: str = "openai"
    LLM_MODEL: str = "gpt-4o-mini"
    LLM_TEMPERATURE: float = 0.1
    LLM_MAX_TOKENS: int = 2048
    OPENAI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""
    GEMINI_API_KEY: str = ""
    AZURE_OPENAI_API_KEY: str = ""
    AZURE_OPENAI_ENDPOINT: str = ""
    OLLAMA_BASE_URL: str = "http://localhost:11434"

    EMBEDDING_PROVIDER: str = "sentence_transformer"
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"

    # Storage
    UPLOAD_DIR: str = str(BASE_DIR / "storage" / "uploaded_documents")

    # Guardrails & Escalation
    HIGH_VALUE_CLAIM_THRESHOLD: float = 25000.0
    MIN_CONFIDENCE_THRESHOLD: float = 0.65
    MAX_AGENT_RETRIES: int = 2

    # Observability
    LANGSMITH_TRACING: bool = False
    LANGSMITH_API_KEY: str = ""
    LANGSMITH_PROJECT: str = "insurance-multi-agent-rag"
    MLFLOW_TRACKING_URI: str = ""
    OTEL_EXPORTER_OTLP_ENDPOINT: str = ""

    yaml_config: dict[str, Any] = Field(default_factory=dict)

    @property
    def cors_origins_list(self) -> list[str]:
        return [o.strip() for o in self.CORS_ORIGINS.split(",") if o.strip()]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    settings = Settings()
    settings.yaml_config = load_all_yaml_configs(settings.APP_ENV)
    return settings
