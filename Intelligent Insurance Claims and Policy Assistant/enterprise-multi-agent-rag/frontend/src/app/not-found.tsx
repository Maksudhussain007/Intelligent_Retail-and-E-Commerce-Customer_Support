import Link from "next/link";

export default function NotFound() {
  return (
    <div className="min-h-screen flex flex-col items-center justify-center p-6 text-center space-y-3">
      <h1 className="text-3xl font-bold text-slate-900">404 — Page Not Found</h1>
      <p className="text-sm text-slate-600">The requested page does not exist.</p>
      <Link href="/chat" className="px-4 py-2 rounded-lg bg-blue-600 text-white text-sm">
        Go to Policy Chat
      </Link>
    </div>
  );
}
