"use client";

export function AgentCard({ name, role, status }: { name: string; role: string; status: string }) {
  return (
    <div className="bg-white border border-slate-200 rounded-xl p-4 space-y-1">
      <div className="flex items-center justify-between">
        <div className="font-semibold text-sm text-slate-900">{name}</div>
        <span className="text-xs px-2 py-0.5 rounded bg-emerald-100 text-emerald-800">{status}</span>
      </div>
      <div className="text-xs text-slate-600">{role}</div>
    </div>
  );
}
