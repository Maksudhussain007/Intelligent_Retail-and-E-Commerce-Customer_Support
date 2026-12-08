"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { claimService } from "@/services/claimService";
import type { Claim } from "@/types";
import { formatCurrency } from "@/utils/format";

export default function AdjusterReviewPage() {
  const [queue, setQueue] = useState<Claim[]>([]);
  useEffect(() => {
    claimService.adjusterQueue().then(setQueue).catch(() => {});
  }, []);

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="Adjuster Human-in-the-Loop Queue" />
        <main className="flex-1 overflow-y-auto p-6 space-y-4">
          {queue.length === 0 ? (
            <div className="bg-white border border-slate-200 rounded-xl p-8 text-center text-sm text-slate-500">
              No escalated claims awaiting adjuster review.
            </div>
          ) : (
            queue.map((c) => (
              <div key={c.id} className="bg-white border border-slate-200 rounded-xl p-4 flex items-center justify-between">
                <div>
                  <div className="font-semibold text-slate-900">{c.claim_number} • {formatCurrency(c.claimed_amount)}</div>
                  <div className="text-xs text-amber-700 mt-1">{c.escalation_reason || "Escalated for review"}</div>
                </div>
                <Link href={`/claims/${c.id}`} className="px-3 py-1.5 rounded-lg bg-slate-900 text-white text-xs font-medium">
                  Review & Decide
                </Link>
              </div>
            ))
          )}
        </main>
      </div>
    </div>
  );
}
