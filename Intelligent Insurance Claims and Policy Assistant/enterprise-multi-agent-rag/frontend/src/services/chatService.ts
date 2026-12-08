import { apiRequest, API_BASE, getAuthToken } from "./api";

export const chatService = {
  ask: (payload: { query: string; conversation_id?: string | null; policy_id?: string | null }) =>
    apiRequest<any>("/chat", {
      method: "POST",
      body: JSON.stringify({ ...payload, stream: false }),
    }),

  async streamAsk(
    payload: { query: string; conversation_id?: string | null; policy_id?: string | null },
    onToken: (tok: string) => void,
    onDone: (finalPayload: any) => void
  ) {
    const token = getAuthToken();
    const res = await fetch(`${API_BASE}/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
      body: JSON.stringify({ ...payload, stream: true }),
    });
    if (!res.ok || !res.body) throw new Error("Streaming chat request failed.");
    const reader = res.body.getReader();
    const decoder = new TextDecoder();
    let buffer = "";
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const lines = buffer.split("\n\n");
      buffer = lines.pop() || "";
      for (const line of lines) {
        if (!line.startsWith("data: ")) continue;
        const parsed = JSON.parse(line.slice(6));
        if (parsed.type === "token") onToken(parsed.content);
        if (parsed.type === "done") onDone(parsed.payload);
      }
    }
  },

  listConversations: () => apiRequest<any[]>("/chat/conversations"),
  getConversation: (id: string) => apiRequest<any>(`/chat/conversations/${id}`),
};
