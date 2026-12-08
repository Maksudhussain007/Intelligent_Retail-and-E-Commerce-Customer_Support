"""Retrieval endpoint."""

from fastapi import APIRouter, Depends

from src.api.dependencies import CurrentUser, get_current_user
from src.services.document_service import RetrievalService

router = APIRouter(prefix="/retrieval", tags=["retrieval"])


@router.get("/search")
def search(query: str, policy_id: str | None = None, top_k: int = 8, user: CurrentUser = Depends(get_current_user)):
    return RetrievalService().search(user.tenant_id, query, policy_id=policy_id, top_k=top_k)
