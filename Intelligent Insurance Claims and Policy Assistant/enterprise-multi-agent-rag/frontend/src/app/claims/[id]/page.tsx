"use client";

import { useCallback, useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { ClaimChecklist } from "@/components/claims/ClaimChecklist";
import { CoverageAnalysisCard } from "@/components/claims/CoverageAnalysisCard";
import { EligibilityResult } from "@/components/claims/EligibilityResult";
import { AdjusterReviewPanel } from "@/components/claims/AdjusterReviewPanel";
import { ClaimTimeline } from "@/components/claims/ClaimTimeline";
import { Loader } from "@/components/common/Loader";
import { claimService } from "@/services/claimService";
import { useAuth } from "@/hooks/useAuth";
import { formatCurrency } from "@/utils/format";

export default function ClaimDetailPage() {
  const params = useParams<{ id: string }>();
  const { user } = useAuth();
  const [detail, setDetail] = useState<any>(null);
  const [busy, setBusy] = useState(false);

  const load = useCallback(async () => {
    if (!params?.id) return;
    setDetail(await claimService.get(params.id));
  }, [params?.id]);

  useEffect(() => {
    load().catch(() => {});
  }, [load]);

  const runAnalysis = async () => {
    if (!params?.id) return;
    setBusy(true);
    try {
      await claimService.analyze(params.id);
      await load();
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="Claim Analysis & Review" />
        <main className="flex-1 overflow-y-auto p-6 space-y-6">
          {!detail ? (
            <Loader label="Loading claim..." />
          ) : (
            <>
              <div className="bg-white border border-slate-200 rounded-xl p-4 flex items-center justify-between">
                <div>
                  <div className="text-lg font-bold text-slate-900">{detail.claim.claim_number}</div>
                  <div className="text-xs text-slate-600 mt-0.5">
                    {detail.claim.claim_type} • Claimed: {formatCurrency(detail.claim.claimed_amount)} • Status: {detail.claim.status}
                  </div>
                  <p className="text-sm text-slate-700 mt-2">{detail.claim.incident_description}</p>
                </div>
                <button
                  onClick={runAnalysis}
                  disabled={busy}
                  className="px-4 py-2 rounded-lg bg-blue-600 text-white text-sm font-medium hover:bg-blue-700 disabled:opacity-50"
                >
                  {busy ? "Analyzing..." : "Run Multi-Agent Analysis"}
                </button>
              </div>
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <ClaimChecklist items={detail.checklist || []} />
                <EligibilityResult eligibility={(detail.eligibility_checks || []).at(-1)} />
              </div>
              <CoverageAnalysisCard analysis={(detail.coverage_analyses || []).at(-1)} />
              {(user?.role === "claims_adjuster" || user?.role === "admin") && (
                <AdjusterReviewPanel claimId={detail.claim.id} onDecided={load} />
              )}
              <ClaimTimeline decisions={detail.adjuster_decisions || []} />
            </>
          )}
        </main>
      </div>
    </div>
  );
}
