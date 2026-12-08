"""API v1 router aggregating all endpoints."""

from fastapi import APIRouter

from src.api.v1.endpoints import (
    adjuster,
    admin,
    agents,
    analytics,
    auth,
    chat,
    claims,
    documents,
    eligibility,
    evaluation,
    feedback,
    health,
    indexing,
    ingestion,
    policies,
    retrieval,
    users,
)

api_v1_router = APIRouter()
api_v1_router.include_router(health.router)
api_v1_router.include_router(auth.router)
api_v1_router.include_router(users.router)
api_v1_router.include_router(policies.router)
api_v1_router.include_router(documents.router)
api_v1_router.include_router(ingestion.router)
api_v1_router.include_router(indexing.router)
api_v1_router.include_router(retrieval.router)
api_v1_router.include_router(chat.router)
api_v1_router.include_router(claims.router)
api_v1_router.include_router(eligibility.router)
api_v1_router.include_router(adjuster.router)
api_v1_router.include_router(agents.router)
api_v1_router.include_router(evaluation.router)
api_v1_router.include_router(feedback.router)
api_v1_router.include_router(analytics.router)
api_v1_router.include_router(admin.router)
