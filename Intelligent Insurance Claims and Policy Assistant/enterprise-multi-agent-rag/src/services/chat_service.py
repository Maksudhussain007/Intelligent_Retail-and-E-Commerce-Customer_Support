"""Chat service coordinating conversation history, RAG pipeline, and AgentExecution persistence."""

import time
from typing import Any
from sqlalchemy.orm import Session

from src.cache.response_cache import ResponseCache
from src.core.constants import UserRole
from src.database.repositories.agent_repository import AgentRepository
from src.database.repositories.conversation_repository import ConversationRepository
from src.database.repositories.policy_repository import PolicyRepository
from src.memory.conversation_memory import ConversationMemory
from src.pipelines.end_to_end_rag_pipeline import EndToEndRAGPipeline
from src.security.audit_logger import AuditLogger


class ChatService:
    def __init__(self, store=None, embedder=None, llm=None) -> None:
        self.rag = EndToEndRAGPipeline(store=store, embedder=embedder, llm=llm)
        self.cache = ResponseCache()
        self.memory = ConversationMemory()

    def ask(
        self,
        db: Session,
        tenant_id: str,
        user_id: str,
        role: str,
        query: str,
        conversation_id: str | None = None,
        policy_id: str | None = None,
    ) -> dict[str, Any]:
        start = time.perf_counter()
        conv_repo = ConversationRepository(db)
        agent_repo = AgentRepository(db)
        policy_repo = PolicyRepository(db)

        if conversation_id:
            conv = conv_repo.get_by_id(conversation_id, tenant_id)
            if not conv:
                conv = conv_repo.create_conversation(tenant_id, user_id, title=query[:80], policy_id=policy_id)
        else:
            conv = conv_repo.create_conversation(tenant_id, user_id, title=query[:80], policy_id=policy_id)

        allowed_policy_ids: list[str] | None = None
        if role == UserRole.CUSTOMER.value:
            owned = policy_repo.list_policies(tenant_id=tenant_id, owner_user_id=user_id)
            allowed_policy_ids = [p.id for p in owned]
            if policy_id and policy_id not in allowed_policy_ids:
                from src.core.exceptions import AuthorizationError

                raise AuthorizationError("Access denied to requested policy.")

        conv_repo.add_message(conv.id, tenant_id, "user", query)
        self.memory.add_message(tenant_id, conv.id, "user", query)
        summary = self.memory.get_context(tenant_id, conv.id).get("summary", "")

        perm_scope = f"{role}:{user_id}:{policy_id or 'all'}"
        cached = self.cache.get_response(tenant_id, perm_scope, query)
        if cached and not policy_id:
            result = cached
        else:
            result = self.rag.run(
                tenant_id=tenant_id,
                user_id=user_id,
                role=role,
                query=query,
                policy_id=policy_id,
                allowed_policy_ids=allowed_policy_ids,
                conversation_summary=summary,
            )
            if not result.get("blocked_by_guardrail"):
                self.cache.set_response(tenant_id, perm_scope, query, result)

        latency_ms = round((time.perf_counter() - start) * 1000.0, 2)
        exec_rec = agent_repo.create_execution(
            tenant_id=tenant_id,
            user_id=user_id,
            workflow_name="rag_workflow",
            intent=result.get("intent"),
            status="completed",
            steps_trace=result.get("execution_trace", []),
            citations_json=result.get("citations", []),
            confidence_score=result.get("confidence_score"),
            escalated_to_human=bool(result.get("escalation_flag", False)),
            escalation_reason=result.get("escalation_reason"),
            latency_ms=latency_ms,
        )

        assistant_msg = conv_repo.add_message(
            conversation_id=conv.id,
            tenant_id=tenant_id,
            role="assistant",
            content=result["answer"],
            citations=result.get("citations", []),
            confidence_score=result.get("confidence_score"),
            agent_execution_id=exec_rec.id,
        )
        self.memory.add_message(tenant_id, conv.id, "assistant", result["answer"])
        AuditLogger(db).log(
            tenant_id=tenant_id,
            actor_user_id=user_id,
            action="chat_query",
            resource_type="conversation",
            resource_id=conv.id,
            details={"intent": result.get("intent"), "abstained": result.get("abstained", False)},
        )

        return {
            "conversation_id": conv.id,
            "message_id": assistant_msg.id,
            "execution_id": exec_rec.id,
            **result,
        }
