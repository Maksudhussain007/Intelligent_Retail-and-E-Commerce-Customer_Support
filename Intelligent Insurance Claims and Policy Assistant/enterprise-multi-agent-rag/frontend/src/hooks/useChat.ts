"use client";

import { useState } from "react";
import { chatService } from "@/services/chatService";
import { useChatStore } from "@/store/chatStore";

export function useChat() {
  const store = useChatStore();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const sendMessage = async (query: string, policyId?: string | null) => {
    setError(null);
    setLoading(true);
    store.addMessage({ id: `u-${Date.now()}`, role: "user", content: query });
    store.addMessage({ id: `a-${Date.now()}`, role: "assistant", content: "" });

    let acc = "";
    try {
      await chatService.streamAsk(
        { query, conversation_id: store.conversationId, policy_id: policyId },
        (tok) => {
          acc += tok;
          store.updateLastAssistant(acc);
        },
        (payload) => {
          store.setConversationId(payload.conversation_id);
          store.updateLastAssistant(payload.answer, {
            id: payload.message_id || `a-${Date.now()}`,
            citations: payload.citations || [],
            confidence_score: payload.confidence_score,
            escalation_flag: payload.escalation_flag,
            execution_id: payload.execution_id,
          });
        }
      );
    } catch (err: any) {
      setError(err.message || "Chat failed");
      store.updateLastAssistant("Unable to process request. Please check your connection and try again.");
    } finally {
      setLoading(false);
    }
  };

  return { ...store, loading, error, sendMessage };
}
