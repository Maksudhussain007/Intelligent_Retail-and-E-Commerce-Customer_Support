"use client";

import { create } from "zustand";
import type { ChatMessage, Citation } from "@/types";

interface ChatState {
  messages: ChatMessage[];
  conversationId: string | null;
  activeCitation: Citation | null;
  addMessage: (msg: ChatMessage) => void;
  updateLastAssistant: (content: string, extra?: Partial<ChatMessage>) => void;
  setConversationId: (id: string | null) => void;
  setActiveCitation: (cit: Citation | null) => void;
  clear: () => void;
}

export const useChatStore = create<ChatState>((set) => ({
  messages: [],
  conversationId: null,
  activeCitation: null,
  addMessage: (msg) => set((s) => ({ messages: [...s.messages, msg] })),
  updateLastAssistant: (content, extra) =>
    set((s) => {
      const msgs = [...s.messages];
      const idx = msgs.length - 1;
      if (idx >= 0 && msgs[idx].role === "assistant") {
        msgs[idx] = { ...msgs[idx], content, ...extra };
      }
      return { messages: msgs };
    }),
  setConversationId: (conversationId) => set({ conversationId }),
  setActiveCitation: (activeCitation) => set({ activeCitation }),
  clear: () => set({ messages: [], conversationId: null, activeCitation: null }),
}));
