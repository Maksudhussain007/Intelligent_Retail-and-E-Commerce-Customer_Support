"""Conversation and Message repository."""

from sqlalchemy.orm import Session

from src.database.models.conversation import Conversation
from src.database.models.message import Message


class ConversationRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_conversation(
        self, tenant_id: str, user_id: str, title: str = "Policy Conversation", policy_id: str | None = None
    ) -> Conversation:
        conv = Conversation(tenant_id=tenant_id, user_id=user_id, title=title, policy_id=policy_id)
        self.db.add(conv)
        self.db.commit()
        self.db.refresh(conv)
        return conv

    def get_by_id(self, conversation_id: str, tenant_id: str) -> Conversation | None:
        return (
            self.db.query(Conversation)
            .filter(Conversation.id == conversation_id, Conversation.tenant_id == tenant_id)
            .first()
        )

    def list_by_user(self, tenant_id: str, user_id: str, limit: int = 50) -> list[Conversation]:
        return (
            self.db.query(Conversation)
            .filter(Conversation.tenant_id == tenant_id, Conversation.user_id == user_id)
            .order_by(Conversation.updated_at.desc())
            .limit(limit)
            .all()
        )

    def add_message(
        self,
        conversation_id: str,
        tenant_id: str,
        role: str,
        content: str,
        citations: list | None = None,
        confidence_score: float | None = None,
        agent_execution_id: str | None = None,
    ) -> Message:
        msg = Message(
            conversation_id=conversation_id,
            tenant_id=tenant_id,
            role=role,
            content=content,
            citations_json=citations or [],
            confidence_score=confidence_score,
            agent_execution_id=agent_execution_id,
        )
        self.db.add(msg)
        self.db.commit()
        self.db.refresh(msg)
        return msg

    def get_messages(self, conversation_id: str, tenant_id: str) -> list[Message]:
        return (
            self.db.query(Message)
            .filter(Message.conversation_id == conversation_id, Message.tenant_id == tenant_id)
            .order_by(Message.created_at.asc())
            .all()
        )
