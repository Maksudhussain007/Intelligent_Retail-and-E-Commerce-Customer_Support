"use client";

import { X } from "lucide-react";
import type { Citation } from "@/types";

export function SourceViewer({
  citation,
  onClose,
}: {
  citation: Citation | null;
  onClose: () => void;
}) {
  if (!citation) return null;
  return (
    <aside className="w-80 shrink-0 border-l border-slate-200 bg-white p-4 overflow-y-auto">
      <div className="flex items-center justify-between border-b border-slate-200 pb-2 mb-3">
        <h3 className="font-semibold text-sm text-slate-900">Source Clause</h3>
        <button onClick={onClose} aria-label="Close source viewer" className="text-slate-500 hover:text-slate-800">
          <X className="w-4 h-4" />
        </button>
      </div>
      <div className="space-y-2 text-xs">
        <div>
          <span className="font-medium text-slate-500">Document:</span>{" "}
          <span className="text-slate-900">{citation.document_name}</span>
        </div>
        <div>
          <span className="font-medium text-slate-500">Section:</span>{" "}
          <span className="text-slate-900">{citation.section}</span>
        </div>
        <div>
          <span className="font-medium text-slate-500">Clause / Page:</span>{" "}
          <span className="text-slate-900">
            {citation.clause_number || "N/A"} • Page {citation.page_number}
          </span>
        </div>
        <div className="p-3 bg-slate-50 rounded-lg border border-slate-200 text-slate-800 whitespace-pre-wrap leading-relaxed mt-2">
          {citation.excerpt}
        </div>
      </div>
    </aside>
  );
}
