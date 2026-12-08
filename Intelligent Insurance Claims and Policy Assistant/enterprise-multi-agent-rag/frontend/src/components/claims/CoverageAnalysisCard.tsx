"use client";

export function CoverageAnalysisCard({ analysis }: { analysis: any }) {
  if (!analysis) return null;
  return (
    <div className="bg-white border border-slate-200 rounded-xl p-4 space-y-3">
      <div className="flex items-center justify-between">
        <div className="font-semibold text-sm text-slate-900">AI-Assisted Coverage Analysis</div>
        <span className="px-2.5 py-1 rounded text-xs font-semibold bg-blue-100 text-blue-800 uppercase">
          {String(analysis.verdict || "").replace("_", " ")}
        </span>
      </div>
      <p className="text-sm text-slate-700">{analysis.summary}</p>
      {analysis.applicable_exclusions?.length > 0 && (
        <div className="p-3 bg-amber-50 border border-amber-200 rounded-lg text-xs text-amber-900">
          <div className="font-semibold mb-1">Potential Exclusions Flagged:</div>
          {analysis.applicable_exclusions.map((ex: any, i: number) => (
            <div key={i}>• {ex.section} ({ex.clause_number}): {ex.excerpt}</div>
          ))}
        </div>
      )}
      <div className="text-xs text-slate-500">
        Confidence: {Math.round((analysis.confidence_score || 0) * 100)}% • Non-binding AI analysis; final decision by licensed adjuster.
      </div>
    </div>
  );
}
