"use client";

export function AgentExecutionTrace({ executions }: { executions: any[] }) {
  return (
    <div className="bg-white border border-slate-200 rounded-xl p-4 space-y-3">
      <div className="font-semibold text-sm text-slate-900">Recent Multi-Agent Executions</div>
      {executions.length === 0 ? (
        <div className="text-xs text-slate-500">No executions recorded yet.</div>
      ) : (
        <div className="space-y-2">
          {executions.map((ex) => (
            <div key={ex.id} className="p-3 rounded-lg bg-slate-50 border border-slate-200 text-xs space-y-1">
              <div className="flex items-center justify-between font-medium">
                <span>{ex.workflow_name} • {ex.intent || "general"}</span>
                <span>{ex.latency_ms} ms • Conf: {Math.round((ex.confidence_score || 0) * 100)}%</span>
              </div>
              <div className="text-slate-600">
                Steps: {(ex.steps_trace || []).map((s: any) => s.agent).join(" → ")}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
