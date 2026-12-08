"""Feedback endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user
from src.api.schemas.evaluation_schema import FeedbackCreateRequest
from src.database.repositories.feedback_repository import FeedbackRepository
from src.database.session import get_db
from src.services.document_service import FeedbackService

router = APIRouter(prefix="/feedback", tags=["feedback"])


@router.post("")
def submit_feedback(
    body: FeedbackCreateRequest,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    fb = FeedbackService().submit(
        db=db,
        tenant_id=user.tenant_id,
        user_id=user.id,
        rating=body.rating,
        comment=body.comment,
        message_id=body.message_id,
        claim_id=body.claim_id,
    )
    return {"id": fb.id, "rating": fb.rating, "created_at": fb.created_at}


@router.get("")
def list_feedback(user: CurrentUser = Depends(get_current_user), db: Session = Depends(get_db)):
    items = FeedbackRepository(db).list_by_tenant(user.tenant_id)
    return [{"id": f.id, "rating": f.rating, "comment": f.comment, "created_at": f.created_at} for f in items]
