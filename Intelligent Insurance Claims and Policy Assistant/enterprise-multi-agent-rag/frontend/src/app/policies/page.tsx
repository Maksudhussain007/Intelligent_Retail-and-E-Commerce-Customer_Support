"use client";

import { useEffect } from "react";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { PolicyCard } from "@/components/policies/PolicyCard";
import { Loader } from "@/components/common/Loader";
import { usePolicies } from "@/hooks/usePolicies";

export default function PoliciesPage() {
  const { policies, loading, refresh } = usePolicies();
  useEffect(() => {
    refresh().catch(() => {});
  }, [refresh]);

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="Insurance Policies" />
        <main className="flex-1 overflow-y-auto p-6 space-y-4">
          {loading ? (
            <Loader label="Loading policies..." />
          ) : policies.length === 0 ? (
            <div className="bg-white border border-slate-200 rounded-xl p-8 text-center text-sm text-slate-500">
              No policies found for your account.
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {policies.map((p) => (
                <PolicyCard key={p.id} policy={p} />
              ))}
            </div>
          )}
        </main>
      </div>
    </div>
  );
}
