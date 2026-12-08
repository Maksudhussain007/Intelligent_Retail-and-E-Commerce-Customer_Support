"use client";

import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { useAuth } from "@/hooks/useAuth";

export default function SettingsPage() {
  const { user } = useAuth();
  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="Account & Platform Settings" />
        <main className="flex-1 overflow-y-auto p-6">
          <div className="bg-white border border-slate-200 rounded-xl p-6 max-w-lg space-y-2 text-sm">
            <div><span className="font-medium text-slate-500">Name:</span> {user?.full_name || "—"}</div>
            <div><span className="font-medium text-slate-500">Email:</span> {user?.email || "—"}</div>
            <div><span className="font-medium text-slate-500">Role:</span> {user?.role || "—"}</div>
            <div><span className="font-medium text-slate-500">Tenant ID:</span> {user?.tenant_id || "—"}</div>
          </div>
        </main>
      </div>
    </div>
  );
}
