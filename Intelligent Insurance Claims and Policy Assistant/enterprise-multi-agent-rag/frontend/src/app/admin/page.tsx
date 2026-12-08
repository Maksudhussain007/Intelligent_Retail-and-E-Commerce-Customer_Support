"use client";

import { useEffect, useState } from "react";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { agentService } from "@/services/agentService";

export default function AdminPage() {
  const [logs, setLogs] = useState<any[]>([]);
  useEffect(() => {
    agentService.auditLogs().then(setLogs).catch(() => {});
  }, []);

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="Admin & Security Audit Logs" />
        <main className="flex-1 overflow-y-auto p-6">
          <div className="bg-white border border-slate-200 rounded-xl overflow-hidden">
            <table className="w-full text-xs text-left">
              <thead className="bg-slate-50 border-b border-slate-200">
                <tr>
                  <th className="px-4 py-3">Action</th>
                  <th className="px-4 py-3">Resource</th>
                  <th className="px-4 py-3">Actor</th>
                  <th className="px-4 py-3">Timestamp</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {logs.map((l) => (
                  <tr key={l.id}>
                    <td className="px-4 py-2.5 font-medium">{l.action}</td>
                    <td className="px-4 py-2.5">{l.resource_type}</td>
                    <td className="px-4 py-2.5">{l.actor_user_id || "system"}</td>
                    <td className="px-4 py-2.5">{new Date(l.created_at).toLocaleString()}</td>
                  </tr>
                ))}
                {logs.length === 0 && (
                  <tr>
                    <td colSpan={4} className="px-4 py-8 text-center text-slate-500">No audit logs available (requires Admin role).</td>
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
