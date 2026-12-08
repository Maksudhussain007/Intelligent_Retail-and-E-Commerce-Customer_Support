"""Chat endpoints with SSE streaming and conversation history."""

import json
from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user, require_perm
from src.api.schemas.chat_schema import ChatRequest, ChatResponse
from src.core.exceptions import ResourceNotFoundError
from src.database.repositories.conversation_repository import ConversationRepository
from src.database.session import get_db
from src.services.chat_service import ChatService

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("")
def chat(
    body: ChatRequest,
    user: CurrentUser = Depends(require_perm("chat:use")),
    db: Session = Depends(get_db),
):
    service = ChatService()
    result = service.ask(
        db=db,
        tenant_id=user.tenant_id,
        user_id=user.id,
        role=user.role,
        query=body.query,
        conversation_id=body.conversation_id,
        policy_id=body.policy_id,
    )
    if body.stream:
        async def event_stream():
            words = result["answer"].split(" ")
            for w in words:
                yield f"data: {json.dumps({'type': 'token', 'content': w + ' '})}\n\n"
            yield f"data: {json.dumps({'type': 'done', 'payload': result})}\n\n"

        return StreamingResponse(event_stream(), media_type="text/event-stream")

    return ChatResponse(**result)


@router.get("/conversations")
def list_conversations(
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    convs = ConversationRepository(db).list_by_user(user.tenant_id, user.id)
    return [{"id": c.id, "title": c.title, "policy_id": c.policy_id, "updated_at": c.updated_at} for c in convs]


@router.get("/conversations/{conversation_id}")
def get_conversation(
    conversation_id: str,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    repo = ConversationRepository(db)
    conv = repo.get_by_id(conversation_id, user.tenant_id)
    if not conv or (conv.user_id != user.id and user.role == "customer"):
        raise ResourceNotFoundError("Conversation not found.")
    msgs = repo.get_messages(conv.id, user.tenant_id)
    return {
        "id": conv.id,
        "title": conv.title,
        "messages": [
            {
                "id": m.id,
                "role": m.role,
                "content": m.content,
                "citations": m.citations_json,
                "confidence_score": m.confidence_score,
                "agent_execution_id": m.agent_execution_id,
                "created_at": m.created_at,
            }
            for m in msgs
        ],
    }
