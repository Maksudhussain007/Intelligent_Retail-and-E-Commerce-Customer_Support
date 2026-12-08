"use client";

import { useEffect, useState } from "react";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { RAGASDashboard } from "@/components/evaluation/RAGASDashboard";
import { evaluationService } from "@/services/evaluationService";

export default function EvaluationPage() {
  const [reports, setReports] = useState<any[]>([]);
  const [busy, setBusy] = useState(false);

  const load = () => evaluationService.reports().then(setReports).catch(() => {});
  useEffect(() => {
    load();
  }, []);

  const runEval = async () => {
    setBusy(true);
    try {
      await evaluationService.run();
      await load();
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="RAG & Insurance Evaluation" />
        <main className="flex-1 overflow-y-auto p-6 space-y-6">
          <button
            onClick={runEval}
            disabled={busy}
            className="px-4 py-2 rounded-lg bg-blue-600 text-white text-sm font-medium hover:bg-blue-700 disabled:opacity-50"
          >
            {busy ? "Running Evaluation..." : "Run Evaluation Suite"}
          </button>
          <RAGASDashboard reports={reports} />
        </main>
      </div>
    </div>
  );
}
