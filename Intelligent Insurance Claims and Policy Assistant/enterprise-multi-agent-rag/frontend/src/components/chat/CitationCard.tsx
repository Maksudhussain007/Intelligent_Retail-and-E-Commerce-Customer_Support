"use client";

import type { Citation } from "@/types";

export function CitationCard({
  citation,
  onSelect,
}: {
  citation: Citation;
  onSelect: (c: Citation) => void;
}) {
  return (
    <button
      type="button"
      onClick={() => onSelect(citation)}
      className="text-left p-2.5 rounded-lg border border-slate-200 bg-slate-50 hover:bg-blue-50 hover:border-blue-300 transition w-full"
    >
      <div className="flex items-center justify-between text-xs font-medium text-blue-700">
        <span>{citation.document_name}</span>
        <span>Page {citation.page_number}</span>
      </div>
      <div className="text-xs text-slate-600 mt-0.5">
        {citation.section} {citation.clause_number ? `• Clause ${citation.clause_number}` : ""}
      </div>
    </button>
  );
}
