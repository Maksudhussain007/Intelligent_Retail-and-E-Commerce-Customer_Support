"use client";

import { useEffect, useState } from "react";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { ChatWindow } from "@/components/chat/ChatWindow";
import { ChatInput } from "@/components/chat/ChatInput";
import { SourceViewer } from "@/components/chat/SourceViewer";
import { useChat } from "@/hooks/useChat";
import { usePolicies } from "@/hooks/usePolicies";
import { evaluationService } from "@/services/evaluationService";

export default function ChatPage() {
  const { messages, activeCitation, setActiveCitation, loading, error, sendMessage } = useChat();
  const { policies, refresh } = usePolicies();
  const [selectedPolicy, setSelectedPolicy] = useState<string>("");

  useEffect(() => {
    refresh().catch(() => {});
  }, [refresh]);

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="Policy & Coverage Assistant" />
        <div className="px-6 py-2 bg-white border-b border-slate-200 flex items-center gap-3 text-xs">
          <span className="font-medium text-slate-600">Policy Scope:</span>
          <select
            value={selectedPolicy}
            onChange={(e) => setSelectedPolicy(e.target.value)}
            className="border border-slate-300 rounded px-2 py-1"
          >
            <option value="">All Authorized Policies</option>
            {policies.map((p) => (
              <option key={p.id} value={p.id}>
                {p.policy_number} ({p.policy_type})
              </option>
            ))}
          </select>
          {error && <span className="text-red-600 ml-auto">{error}</span>}
        </div>
        <div className="flex-1 flex min-h-0">
          <div className="flex-1 flex flex-col min-w-0">
            <ChatWindow
              messages={messages}
              onSelectCitation={setActiveCitation}
              onFeedback={(msgId, rating) => evaluationService.submitFeedback({ message_id: msgId, rating }).catch(() => {})}
            />
            <ChatInput onSend={(q) => sendMessage(q, selectedPolicy || null)} disabled={loading} />
          </div>
          <SourceViewer citation={activeCitation} onClose={() => setActiveCitation(null)} />
        </div>
      </div>
    </div>
  );
}
