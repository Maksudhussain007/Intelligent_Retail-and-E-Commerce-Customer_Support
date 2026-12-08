"use client";

export function RAGASDashboard({ reports }: { reports: any[] }) {
  const latest = reports[0];
  return (
    <div className="bg-white border border-slate-200 rounded-xl p-4 space-y-3">
      <div className="font-semibold text-sm text-slate-900">Evaluation Metrics (Latest Run)</div>
      {!latest ? (
        <div className="text-xs text-slate-500">No evaluation reports yet. Run evaluation to generate metrics.</div>
      ) : (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3 text-xs">
          {Object.entries(latest.metrics || {}).map(([k, v]) => (
            <div key={k} className="p-3 rounded-lg bg-slate-50 border border-slate-200">
              <div className="text-slate-500 uppercase">{k.replace(/_/g, " ")}</div>
              <div className="text-lg font-semibold text-slate-900 mt-1">{String(v)}</div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
