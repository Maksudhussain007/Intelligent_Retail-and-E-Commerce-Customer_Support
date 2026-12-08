"use client";

import type { Policy } from "@/types";
import { formatCurrency, formatDate } from "@/utils/format";

export function PolicyCard({ policy }: { policy: Policy }) {
  return (
    <div className="bg-white border border-slate-200 rounded-xl p-4 space-y-2">
      <div className="flex items-center justify-between">
        <div className="font-semibold text-slate-900">{policy.policy_number}</div>
        <span className="px-2 py-0.5 rounded text-xs bg-emerald-100 text-emerald-800 uppercase">{policy.status}</span>
      </div>
      <div className="text-xs text-slate-600">{policy.insurer_name} • {policy.policy_type}</div>
      <div className="grid grid-cols-2 gap-2 text-xs pt-2 border-t border-slate-100">
        <div>Limit: {formatCurrency(policy.coverage_limit)}</div>
        <div>Deductible: {formatCurrency(policy.deductible)}</div>
        <div>Effective: {formatDate(policy.effective_date)}</div>
        <div>Expiry: {formatDate(policy.expiry_date)}</div>
      </div>
    </div>
  );
}
