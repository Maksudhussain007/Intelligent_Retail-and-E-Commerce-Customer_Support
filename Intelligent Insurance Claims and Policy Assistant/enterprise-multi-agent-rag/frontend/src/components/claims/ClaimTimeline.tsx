"use client";

export function ClaimTimeline({ decisions }: { decisions: any[] }) {
  return (
    <div className="bg-white border border-slate-200 rounded-xl p-4 space-y-2">
      <div className="font-semibold text-sm text-slate-900">Decision & Audit Timeline</div>
      {decisions.length === 0 ? (
        <div className="text-xs text-slate-500">No adjuster decisions recorded yet.</div>
      ) : (
        <div className="space-y-2 text-xs">
          {decisions.map((d, i) => (
            <div key={i} className="p-2.5 rounded bg-slate-50 border border-slate-200">
              <div className="font-semibold uppercase text-slate-800">{d.decision}</div>
              <div className="text-slate-600 mt-0.5">{d.rationale}</div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
