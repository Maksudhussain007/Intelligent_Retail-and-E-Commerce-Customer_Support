"use client";

export function ClaimChecklist({ items }: { items: any[] }) {
  return (
    <div className="bg-white border border-slate-200 rounded-xl p-4 space-y-2">
      <div className="font-semibold text-sm text-slate-900">Required Document Checklist</div>
      {items.length === 0 ? (
        <div className="text-xs text-slate-500">Run claim analysis to evaluate document checklist.</div>
      ) : (
        <ul className="space-y-1.5 text-sm">
          {items.map((it, idx) => (
            <li key={idx} className="flex items-center justify-between border-b border-slate-100 pb-1.5">
              <span className="capitalize">{it.document_category.replace("_", " ")}</span>
              <span
                className={`text-xs px-2 py-0.5 rounded font-medium ${
                  it.status === "present"
                    ? "bg-emerald-100 text-emerald-800"
                    : it.is_required
                    ? "bg-red-100 text-red-800"
                    : "bg-slate-100 text-slate-600"
                }`}
              >
                {it.status}
              </span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
