"use client";

import type { DocumentItem } from "@/types";

export function DocumentList({
  documents,
  onSelect,
}: {
  documents: DocumentItem[];
  onSelect: (doc: DocumentItem) => void;
}) {
  return (
    <div className="bg-white border border-slate-200 rounded-xl overflow-hidden">
      <table className="w-full text-sm text-left">
        <thead className="bg-slate-50 border-b border-slate-200 text-slate-600">
          <tr>
            <th className="px-4 py-3 font-medium">Filename</th>
            <th className="px-4 py-3 font-medium">Type</th>
            <th className="px-4 py-3 font-medium">Status</th>
            <th className="px-4 py-3 font-medium">Chunks</th>
            <th className="px-4 py-3 font-medium">Version</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-100">
          {documents.map((d) => (
            <tr key={d.id} onClick={() => onSelect(d)} className="hover:bg-slate-50 cursor-pointer">
              <td className="px-4 py-3 font-medium text-blue-700">{d.filename}</td>
              <td className="px-4 py-3 text-slate-600">{d.document_type}</td>
              <td className="px-4 py-3">
                <span className="px-2 py-0.5 rounded text-xs bg-slate-100 text-slate-800">
                  {d.ingestion_status}
                </span>
              </td>
              <td className="px-4 py-3">{d.chunk_count}</td>
              <td className="px-4 py-3">{d.version}</td>
            </tr>
          ))}
          {documents.length === 0 && (
            <tr>
              <td colSpan={5} className="px-4 py-8 text-center text-slate-500">
                No documents uploaded yet.
              </td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  );
}
