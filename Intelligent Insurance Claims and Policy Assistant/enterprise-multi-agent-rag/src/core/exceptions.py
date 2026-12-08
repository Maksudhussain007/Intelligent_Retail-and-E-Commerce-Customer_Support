"""Domain and infrastructure exception hierarchy."""

from typing import Any


class AppBaseException(Exception):
    """Base exception for the application."""

    status_code: int = 500
    error_code: str = "INTERNAL_ERROR"

    def __init__(self, message: str, details: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.details = details or {}


class AuthenticationError(AppBaseException):
    status_code = 401
    error_code = "AUTHENTICATION_ERROR"


class AuthorizationError(AppBaseException):
    status_code = 403
    error_code = "AUTHORIZATION_ERROR"


class TenantIsolationError(AppBaseException):
    status_code = 403
    error_code = "TENANT_ISOLATION_VIOLATION"


class ResourceNotFoundError(AppBaseException):
    status_code = 404
    error_code = "RESOURCE_NOT_FOUND"


class ValidationError(AppBaseException):
    status_code = 422
    error_code = "VALIDATION_ERROR"


class GuardrailViolationError(AppBaseException):
    status_code = 400
    error_code = "GUARDRAIL_VIOLATION"


class DocumentIngestionError(AppBaseException):
    status_code = 422
    error_code = "DOCUMENT_INGESTION_ERROR"


class VectorStoreError(AppBaseException):
    status_code = 503
    error_code = "VECTOR_STORE_ERROR"


class LLMProviderError(AppBaseException):
    status_code = 502
    error_code = "LLM_PROVIDER_ERROR"


class RateLimitExceededError(AppBaseException):
    status_code = 429
    error_code = "RATE_LIMIT_EXCEEDED"


class CircuitBreakerOpenError(AppBaseException):
    status_code = 503
    error_code = "CIRCUIT_BREAKER_OPEN"


class ExecutionTimeoutError(AppBaseException):
    status_code = 504
    error_code = "EXECUTION_TIMEOUT"
