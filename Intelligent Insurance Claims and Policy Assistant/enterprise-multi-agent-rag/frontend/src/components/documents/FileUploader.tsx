"use client";

import { useState } from "react";
import { Upload } from "lucide-react";
import { documentService } from "@/services/documentService";
import type { Policy } from "@/types";

export function FileUploader({
  policies,
  onUploaded,
}: {
  policies: Policy[];
  onUploaded: () => void;
}) {
  const [file, setFile] = useState<File | null>(null);
  const [policyId, setPolicyId] = useState<string>("");
  const [docType, setDocType] = useState("policy_wording");
  const [status, setStatus] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const handleUpload = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) return;
    setBusy(true);
    setStatus("Uploading...");
    try {
      const doc = await documentService.upload(file, policyId || undefined, docType);
      setStatus("Extracting, chunking & indexing...");
      await documentService.startIngestion(doc.id);
      setStatus("Completed");
      setFile(null);
      onUploaded();
    } catch (err: any) {
      setStatus(`Failed: ${err.message}`);
    } finally {
      setBusy(false);
    }
  };

  return (
    <form onSubmit={handleUpload} className="bg-white border border-slate-200 rounded-xl p-4 space-y-3">
      <div className="font-semibold text-sm text-slate-900">Upload Insurance Document</div>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
        <input
          type="file"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
          className="text-sm border border-slate-300 rounded-lg p-2"
        />
        <select
          value={policyId}
          onChange={(e) => setPolicyId(e.target.value)}
          className="text-sm border border-slate-300 rounded-lg p-2"
        >
          <option value="">No specific policy</option>
          {policies.map((p) => (
            <option key={p.id} value={p.id}>
              {p.policy_number} ({p.policy_type})
            </option>
          ))}
        </select>
        <select
          value={docType}
          onChange={(e) => setDocType(e.target.value)}
          className="text-sm border border-slate-300 rounded-lg p-2"
        >
          <option value="policy_wording">Policy Wording</option>
          <option value="endorsement">Endorsement</option>
          <option value="policy_schedule">Policy Schedule</option>
          <option value="claim_form">Claim Form</option>
          <option value="medical_report">Medical Report</option>
          <option value="police_report">Police Report</option>
          <option value="repair_estimate">Repair Estimate</option>
          <option value="invoice">Invoice</option>
        </select>
      </div>
      <div className="flex items-center gap-3">
        <button
          type="submit"
          disabled={!file || busy}
          className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg bg-blue-600 text-white text-sm font-medium hover:bg-blue-700 disabled:opacity-50"
        >
          <Upload className="w-4 h-4" />
          Upload & Index
        </button>
        {status && <span className="text-xs text-slate-600">{status}</span>}
      </div>
    </form>
  );
}
