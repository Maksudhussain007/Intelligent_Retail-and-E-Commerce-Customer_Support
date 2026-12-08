"""Analytics endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user
from src.database.session import get_db
from src.services.document_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary")
def get_summary(user: CurrentUser = Depends(get_current_user), db: Session = Depends(get_db)):
    return AnalyticsService().summary(db, user.tenant_id)
