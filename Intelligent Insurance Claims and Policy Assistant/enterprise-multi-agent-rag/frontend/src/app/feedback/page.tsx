"use client";

import { useEffect, useState } from "react";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { evaluationService } from "@/services/evaluationService";

export default function FeedbackPage() {
  const [items, setItems] = useState<any[]>([]);
  useEffect(() => {
    evaluationService.listFeedback().then(setItems).catch(() => {});
  }, []);

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="User & Adjuster Feedback" />
        <main className="flex-1 overflow-y-auto p-6 space-y-3">
          {items.map((f) => (
            <div key={f.id} className="bg-white border border-slate-200 rounded-xl p-4 text-sm">
              <div className="font-semibold">Rating: {f.rating} / 5</div>
              {f.comment && <p className="text-slate-600 mt-1">{f.comment}</p>}
            </div>
          ))}
          {items.length === 0 && <div className="text-sm text-slate-500">No feedback submitted yet.</div>}
        </main>
      </div>
    </div>
  );
}
