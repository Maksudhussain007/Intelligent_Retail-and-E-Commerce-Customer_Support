import Link from "next/link";

export default function HomePage() {
  return (
    <main className="min-h-screen bg-slate-950 text-white flex flex-col items-center justify-center px-6">
      <div className="max-w-2xl text-center space-y-6">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-950 border border-blue-800 text-blue-300 text-xs font-medium">
          Multi-Agent Insurance RAG Platform
        </div>
        <h1 className="text-4xl font-bold tracking-tight">
          Intelligent Insurance Claims & Policy Assistant
        </h1>
        <p className="text-slate-300 text-base">
          Clause-cited policy Q&A, coverage & exclusion analysis, deterministic eligibility verification,
          and human-in-the-loop claims adjuster review.
        </p>
        <div className="flex items-center justify-center gap-4 pt-2">
          <Link href="/login" className="px-5 py-2.5 rounded-lg bg-blue-600 hover:bg-blue-700 font-medium text-sm">
            Sign In
          </Link>
          <Link href="/register" className="px-5 py-2.5 rounded-lg border border-slate-700 hover:bg-slate-900 font-medium text-sm">
            Create Account
          </Link>
        </div>
      </div>
    </main>
  );
}
