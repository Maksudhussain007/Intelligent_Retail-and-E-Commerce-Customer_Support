"use client";

import { useEffect } from "react";
import Link from "next/link";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { ClaimForm } from "@/components/claims/ClaimForm";
import { useClaims } from "@/hooks/useClaims";
import { usePolicies } from "@/hooks/usePolicies";
import { formatCurrency } from "@/utils/format";

export default function ClaimsPage() {
  const { claims, refresh: refreshClaims } = useClaims();
  const { policies, refresh: refreshPolicies } = usePolicies();

  useEffect(() => {
    refreshClaims().catch(() => {});
    refreshPolicies().catch(() => {});
  }, [refreshClaims, refreshPolicies]);

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="Insurance Claims" />
        <main className="flex-1 overflow-y-auto p-6 space-y-6">
          <ClaimForm policies={policies} onCreated={() => refreshClaims()} />
          <div className="bg-white border border-slate-200 rounded-xl overflow-hidden">
            <table className="w-full text-sm text-left">
              <thead className="bg-slate-50 border-b border-slate-200 text-slate-600">
                <tr>
                  <th className="px-4 py-3 font-medium">Claim #</th>
                  <th className="px-4 py-3 font-medium">Type</th>
                  <th className="px-4 py-3 font-medium">Amount</th>
                  <th className="px-4 py-3 font-medium">Recommended</th>
                  <th className="px-4 py-3 font-medium">Status</th>
                  <th className="px-4 py-3 font-medium">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {claims.map((c) => (
                  <tr key={c.id} className="hover:bg-slate-50">
                    <td className="px-4 py-3 font-medium">{c.claim_number}</td>
                    <td className="px-4 py-3">{c.claim_type.replace("_", " ")}</td>
                    <td className="px-4 py-3">{formatCurrency(c.claimed_amount)}</td>
                    <td className="px-4 py-3">{formatCurrency(c.recommended_payout)}</td>
                    <td className="px-4 py-3">
                      <span className="px-2 py-0.5 rounded text-xs bg-slate-100 text-slate-800 uppercase">{c.status}</span>
                    </td>
                    <td className="px-4 py-3">
                      <Link href={`/claims/${c.id}`} className="text-blue-600 hover:underline text-xs font-medium">
                        Inspect / Analyze
                      </Link>
                    </td>
                  </tr>
                ))}
                {claims.length === 0 && (
                  <tr>
                    <td colSpan={6} className="px-4 py-8 text-center text-slate-500">No claims submitted yet.</td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </main>
      </div>
    </div>
  );
}
