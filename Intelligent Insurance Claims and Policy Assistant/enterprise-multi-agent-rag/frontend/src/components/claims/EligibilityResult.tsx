"use client";

import { formatCurrency } from "@/utils/format";

export function EligibilityResult({ eligibility }: { eligibility: any }) {
  if (!eligibility) return null;
  return (
    <div className="bg-white border border-slate-200 rounded-xl p-4 space-y-2">
      <div className="flex items-center justify-between">
        <div className="font-semibold text-sm text-slate-900">Deterministic Eligibility & Payout</div>
        <span
          className={`px-2 py-0.5 rounded text-xs font-semibold ${
            eligibility.is_eligible ? "bg-emerald-100 text-emerald-800" : "bg-red-100 text-red-800"
          }`}
        >
          {eligibility.is_eligible ? "ELIGIBLE" : "INELIGIBLE / INCOMPLETE"}
        </span>
      </div>
      <div className="grid grid-cols-2 gap-2 text-xs text-slate-700">
        <div>Active on Loss Date: {eligibility.policy_active_on_loss_date ? "Yes" : "No"}</div>
        <div>Waiting Period Blocked: {eligibility.within_waiting_period ? "Yes" : "No"}</div>
        <div>Reporting Deadline OK: {eligibility.within_reporting_deadline ? "Yes" : "No"}</div>
        <div>Estimated Payout: {formatCurrency(eligibility.estimated_payout)}</div>
      </div>
      {eligibility.reasons?.length > 0 && (
        <ul className="text-xs text-red-700 list-disc pl-4">
          {eligibility.reasons.map((r: string, i: number) => (
            <li key={i}>{r}</li>
          ))}
        </ul>
      )}
    </div>
  );
}
