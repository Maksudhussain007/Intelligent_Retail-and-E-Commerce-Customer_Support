"""Adjuster review queue endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, require_perm
from src.api.schemas.claim_schema import ClaimResponse
from src.database.session import get_db
from src.feedback.human_review_queue import HumanReviewQueue

router = APIRouter(prefix="/adjuster", tags=["adjuster"])


@router.get("/queue", response_model=list[ClaimResponse])
def review_queue(
    user: CurrentUser = Depends(require_perm("claim:decide")),
    db: Session = Depends(get_db),
):
    return HumanReviewQueue().list_pending(db, user.tenant_id)
