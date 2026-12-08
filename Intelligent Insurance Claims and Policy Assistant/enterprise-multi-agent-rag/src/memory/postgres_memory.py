"""PostgreSQL-backed conversation memory adapter."""

from sqlalchemy.orm import Session

from src.database.repositories.conversation_repository import ConversationRepository


class PostgresMemory:
    def __init__(self, db: Session) -> None:
        self.repo = ConversationRepository(db)

    def load_messages(self, conversation_id: str, tenant_id: str) -> list[dict[str, str]]:
        msgs = self.repo.get_messages(conversation_id, tenant_id)
        return [{"role": m.role, "content": m.content} for m in msgs]
