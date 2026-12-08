"use client";

import { ThumbsDown, ThumbsUp } from "lucide-react";
import type { ChatMessage, Citation } from "@/types";
import { CitationCard } from "./CitationCard";

export function MessageBubble({
  message,
  onSelectCitation,
  onFeedback,
}: {
  message: ChatMessage;
  onSelectCitation: (c: Citation) => void;
  onFeedback?: (rating: number) => void;
}) {
  const isUser = message.role === "user";
  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div
        className={`max-w-2xl rounded-xl p-4 shadow-sm ${
          isUser ? "bg-blue-600 text-white" : "bg-white border border-slate-200 text-slate-900"
        }`}
      >
        <div className="text-sm whitespace-pre-wrap leading-relaxed">{message.content || "..."}</div>
        {!isUser && message.confidence_score !== undefined && message.confidence_score !== null && (
          <div className="mt-3 flex items-center gap-3 text-xs text-slate-500">
            <span>Confidence: {Math.round(message.confidence_score * 100)}%</span>
            {message.escalation_flag && (
              <span className="px-2 py-0.5 rounded bg-amber-100 text-amber-800 font-medium">
                Escalated for Human Review
              </span>
            )}
            {onFeedback && (
              <div className="ml-auto flex items-center gap-1">
                <button onClick={() => onFeedback(5)} aria-label="Helpful" className="p-1 hover:text-blue-600">
                  <ThumbsUp className="w-3.5 h-3.5" />
                </button>
                <button onClick={() => onFeedback(1)} aria-label="Not helpful" className="p-1 hover:text-red-600">
                  <ThumbsDown className="w-3.5 h-3.5" />
                </button>
              </div>
            )}
          </div>
        )}
        {!isUser && message.citations && message.citations.length > 0 && (
          <div className="mt-3 grid grid-cols-1 sm:grid-cols-2 gap-2">
            {message.citations.map((cit, idx) => (
              <CitationCard key={idx} citation={cit} onSelect={onSelectCitation} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
