"""Version 1 API router aggregation."""
from fastapi import APIRouter
from src.api.v1.endpoints import auth,matters,documents,chat,contracts,compliance,risk,legal_review,regulations,ingestion
router=APIRouter()
for endpoint in (auth,matters,documents,chat,contracts,compliance,risk,legal_review,regulations,ingestion):
    router.include_router(endpoint.router)
