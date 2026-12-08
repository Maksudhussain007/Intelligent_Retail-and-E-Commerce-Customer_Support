"use client";

export function KPICards({ summary }: { summary: any }) {
  if (!summary) return null;
  const cards = [
    { label: "Total Queries", value: summary.total_queries ?? 0 },
    { label: "Total Claims", value: summary.total_claims ?? 0 },
    { label: "Escalated Claims", value: summary.escalated_claims ?? 0 },
    { label: "Avg Confidence", value: `${Math.round((summary.avg_confidence_score ?? 0) * 100)}%` },
    { label: "Avg Latency", value: `${summary.avg_latency_ms ?? 0} ms` },
    { label: "Indexed Docs", value: summary.total_documents ?? 0 },
  ];
  return (
    <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
      {cards.map((c) => (
        <div key={c.label} className="bg-white border border-slate-200 rounded-xl p-4">
          <div className="text-xs text-slate-500 uppercase">{c.label}</div>
          <div className="text-2xl font-semibold text-slate-900 mt-1">{c.value}</div>
        </div>
      ))}
    </div>
  );
}
