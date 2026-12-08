"use client";

import type { ChatMessage, Citation } from "@/types";
import { MessageBubble } from "./MessageBubble";

export function ChatWindow({
  messages,
  onSelectCitation,
  onFeedback,
}: {
  messages: ChatMessage[];
  onSelectCitation: (c: Citation) => void;
  onFeedback?: (msgId: string, rating: number) => void;
}) {
  return (
    <div className="flex-1 overflow-y-auto p-6 space-y-4 bg-slate-50">
      {messages.length === 0 && (
        <div className="text-center text-slate-500 py-16 text-sm">
          Ask any question about your uploaded insurance policies, coverage limits, exclusions, or claim requirements.
        </div>
      )}
      {messages.map((m) => (
        <MessageBubble
          key={m.id}
          message={m}
          onSelectCitation={onSelectCitation}
          onFeedback={onFeedback ? (r) => onFeedback(m.id, r) : undefined}
        />
      ))}
    </div>
  );
}
