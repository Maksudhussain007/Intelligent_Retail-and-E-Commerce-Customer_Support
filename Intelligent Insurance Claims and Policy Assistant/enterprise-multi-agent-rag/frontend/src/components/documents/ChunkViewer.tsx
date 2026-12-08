"use client";

export function ChunkViewer({ chunks }: { chunks: any[] }) {
  return (
    <div className="bg-white border border-slate-200 rounded-xl p-4 space-y-3">
      <div className="font-semibold text-sm text-slate-900">Indexed Clauses & Chunks ({chunks.length})</div>
      {chunks.length === 0 ? (
        <div className="text-xs text-slate-500">Select a document to inspect its chunks and metadata.</div>
      ) : (
        <div className="space-y-2 max-h-96 overflow-y-auto">
          {chunks.map((c) => (
            <div key={c.id} className="p-3 rounded-lg border border-slate-200 bg-slate-50 text-xs space-y-1">
              <div className="flex items-center justify-between font-medium text-slate-700">
                <span>
                  #{c.chunk_index} • {c.section || "General"} ({c.clause_number || "N/A"})
                </span>
                <span className="px-2 py-0.5 rounded bg-blue-100 text-blue-800">{c.chunk_role}</span>
              </div>
              <div className="text-slate-700 whitespace-pre-wrap">{c.content}</div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
