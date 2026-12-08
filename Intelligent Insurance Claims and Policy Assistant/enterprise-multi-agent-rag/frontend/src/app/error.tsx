"use client";

export default function GlobalError({ error, reset }: { error: Error; reset: () => void }) {
  return (
    <div className="min-h-screen flex items-center justify-center p-6">
      <div className="bg-white border border-red-200 rounded-xl p-6 max-w-md space-y-3">
        <h2 className="text-lg font-semibold text-red-700">Application Error</h2>
        <p className="text-sm text-slate-600">{error.message}</p>
        <button onClick={reset} className="px-4 py-2 rounded-lg bg-blue-600 text-white text-sm">
          Try again
        </button>
      </div>
    </div>
  );
}
