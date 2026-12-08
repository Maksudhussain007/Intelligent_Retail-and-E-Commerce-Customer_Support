"use client";

import { useState } from "react";
import { claimService } from "@/services/claimService";
import type { Policy } from "@/types";

export function ClaimForm({ policies, onCreated }: { policies: Policy[]; onCreated: () => void }) {
  const [policyId, setPolicyId] = useState(policies[0]?.id || "");
  const [claimType, setClaimType] = useState("auto_accident");
  const [incidentDate, setIncidentDate] = useState("2026-06-01");
  const [reportedDate, setReportedDate] = useState("2026-06-02");
  const [amount, setAmount] = useState("4500");
  const [description, setDescription] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setBusy(true);
    try {
      await claimService.create({
        policy_id: policyId || policies[0]?.id,
        claim_type: claimType,
        incident_date: incidentDate,
        reported_date: reportedDate,
        incident_description: description,
        claimed_amount: Number(amount),
      });
      setDescription("");
      onCreated();
    } catch (err: any) {
      setError(err.message || "Failed to submit claim");
    } finally {
      setBusy(false);
    }
  };

  return (
    <form onSubmit={submit} className="bg-white border border-slate-200 rounded-xl p-4 space-y-3">
      <div className="font-semibold text-sm text-slate-900">Submit New Claim</div>
      {error && <div className="text-xs text-red-600">{error}</div>}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-3">
        <select
          value={policyId || policies[0]?.id || ""}
          onChange={(e) => setPolicyId(e.target.value)}
          className="border border-slate-300 rounded-lg p-2 text-sm"
        >
          {policies.map((p) => (
            <option key={p.id} value={p.id}>
              {p.policy_number} ({p.policy_type})
            </option>
          ))}
        </select>
        <select
          value={claimType}
          onChange={(e) => setClaimType(e.target.value)}
          className="border border-slate-300 rounded-lg p-2 text-sm"
        >
          <option value="auto_accident">Auto Accident</option>
          <option value="property_damage">Property Damage</option>
          <option value="health_medical">Health / Medical</option>
          <option value="travel">Travel</option>
          <option value="theft">Theft</option>
        </select>
        <input
          type="date"
          value={incidentDate}
          onChange={(e) => setIncidentDate(e.target.value)}
          className="border border-slate-300 rounded-lg p-2 text-sm"
        />
        <input
          type="number"
          value={amount}
          onChange={(e) => setAmount(e.target.value)}
          placeholder="Claimed amount ($)"
          className="border border-slate-300 rounded-lg p-2 text-sm"
        />
      </div>
      <textarea
        value={description}
        onChange={(e) => setDescription(e.target.value)}
        placeholder="Describe the incident in detail..."
        rows={3}
        required
        className="w-full border border-slate-300 rounded-lg p-2.5 text-sm"
      />
      <button
        type="submit"
        disabled={busy || policies.length === 0}
        className="px-4 py-2 rounded-lg bg-blue-600 text-white text-sm font-medium hover:bg-blue-700 disabled:opacity-50"
      >
        Submit Claim
      </button>
    </form>
  );
}
