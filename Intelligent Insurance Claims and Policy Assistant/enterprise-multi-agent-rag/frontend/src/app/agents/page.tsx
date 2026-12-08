"use client";

import { useEffect } from "react";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { AgentCard } from "@/components/agents/AgentCard";
import { AgentExecutionTrace } from "@/components/agents/AgentExecutionTrace";
import { useAgents } from "@/hooks/useAgents";

const EIGHT_AGENTS = [
  { name: "01 Supervisor Agent", role: "Intent classification, planning, routing & aggregation", status: "active" },
  { name: "02 Document Ingestion Agent", role: "Classification, parsing, validation, PII redaction", status: "active" },
  { name: "03 Indexing Agent", role: "Clause-aware chunking, embeddings & vector/BM25 indexing", status: "active" },
  { name: "04 Query Understanding Agent", role: "Rewriting, glossary expansion, entity extraction", status: "active" },
  { name: "05 Retrieval Agent", role: "Tenant/policy-scoped hybrid & coverage-exclusion pairing", status: "active" },
  { name: "06 Reranking Agent", role: "RRF reranking, compression & endorsement precedence", status: "active" },
  { name: "07 Answer Generation Agent", role: "Grounded synthesis with mandatory clause citations", status: "active" },
  { name: "08 Validation Agent", role: "Faithfulness, hallucination check, confidence & escalation", status: "active" },
];

export default function AgentsPage() {
  const { executions, refresh } = useAgents();
  useEffect(() => {
    refresh().catch(() => {});
  }, [refresh]);

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="Multi-Agent Architecture & Traces" />
        <main className="flex-1 overflow-y-auto p-6 space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            {EIGHT_AGENTS.map((a) => (
              <AgentCard key={a.name} {...a} />
            ))}
          </div>
          <AgentExecutionTrace executions={executions} />
        </main>
      </div>
    </div>
  );
}
