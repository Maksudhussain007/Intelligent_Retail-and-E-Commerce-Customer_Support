"use client";

import { useEffect, useState } from "react";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { KPICards } from "@/components/dashboard/KPICards";
import { agentService } from "@/services/agentService";

export default function AnalyticsPage() {
  const [summary, setSummary] = useState<any>(null);
  useEffect(() => {
    agentService.analyticsSummary().then(setSummary).catch(() => {});
  }, []);

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="Analytics & Observability" />
        <main className="flex-1 overflow-y-auto p-6 space-y-6">
          <KPICards summary={summary} />
        </main>
      </div>
    </div>
  );
}
