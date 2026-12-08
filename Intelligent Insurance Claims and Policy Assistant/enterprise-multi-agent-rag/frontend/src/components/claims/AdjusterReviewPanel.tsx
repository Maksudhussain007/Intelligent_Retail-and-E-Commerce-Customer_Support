"use client";

import { useState } from "react";
import { claimService } from "@/services/claimService";

export function AdjusterReviewPanel({ claimId, onDecided }: { claimId: string; onDecided: () => void }) {
  const [decision, setDecision] = useState("approve");
  const [amount, setAmount] = useState("");
  const [rationale, setRationale] = useState("");
  const [override, setOverride] = useState(false);
  const [busy, setBusy] = useState(false);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    try {
      await claimService.decide(claimId, {
        decision,
        approved_amount: amount ? Number(amount) : undefined,
        overrode_ai_recommendation: override,
        rationale,
      });
      setRationale("");
      onDecided();
    } finally {
      setBusy(false);
    }
  };

  return (
    <form onSubmit={submit} className="bg-white border border-slate-200 rounded-xl p-4 space-y-3">
      <div className="font-semibold text-sm text-slate-900">Adjuster Final Decision</div>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
        <select value={decision} onChange={(e) => setDecision(e.target.value)} className="border border-slate-300 rounded-lg p-2 text-sm">
          <option value="approve">Approve</option>
          <option value="modify">Modify Payout</option>
          <option value="reject">Reject</option>
          <option value="request_info">Request More Information</option>
        </select>
        <input
          type="number"
          value={amount}
          onChange={(e) => setAmount(e.target.value)}
          placeholder="Approved payout ($)"
          className="border border-slate-300 rounded-lg p-2 text-sm"
        />
        <label className="flex items-center gap-2 text-xs text-slate-700">
          <input type="checkbox" checked={override} onChange={(e) => setOverride(e.target.checked)} />
          Override AI recommendation
        </label>
      </div>
      <textarea
        value={rationale}
        onChange={(e) => setRationale(e.target.value)}
        placeholder="Adjuster rationale (required for audit log)..."
        required
        rows={2}
        className="w-full border border-slate-300 rounded-lg p-2 text-sm"
      />
      <button
        type="submit"
        disabled={busy}
        className="px-4 py-2 rounded-lg bg-slate-900 text-white text-sm font-medium hover:bg-slate-800 disabled:opacity-50"
      >
        Record Decision
      </button>
    </form>
  );
}
