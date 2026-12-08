"use client";

export function Loader({ label = "Loading..." }: { label?: string }) {
  return (
    <div className="flex items-center gap-2 text-sm text-slate-500 py-4">
      <div className="w-4 h-4 rounded-full border-2 border-blue-600 border-t-transparent animate-spin" />
      <span>{label}</span>
    </div>
  );
}
