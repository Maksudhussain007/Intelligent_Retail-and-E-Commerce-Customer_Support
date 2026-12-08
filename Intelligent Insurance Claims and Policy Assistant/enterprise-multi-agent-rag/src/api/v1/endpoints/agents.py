"""Agent execution trace endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user
from src.api.schemas.agent_schema import AgentExecutionResponse
from src.core.exceptions import ResourceNotFoundError
from src.database.session import get_db
from src.services.document_service import AgentService

router = APIRouter(prefix="/agents", tags=["agents"])


@router.get("/executions", response_model=list[AgentExecutionResponse])
def list_executions(user: CurrentUser = Depends(get_current_user), db: Session = Depends(get_db)):
    return AgentService().list_recent(db, user.tenant_id)


@router.get("/executions/{execution_id}", response_model=AgentExecutionResponse)
def get_execution(execution_id: str, user: CurrentUser = Depends(get_current_user), db: Session = Depends(get_db)):
    ex = AgentService().get_execution(db, user.tenant_id, execution_id)
    if not ex:
        raise ResourceNotFoundError("Agent execution not found.")
    return ex
