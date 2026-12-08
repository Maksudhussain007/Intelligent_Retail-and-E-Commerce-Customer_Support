"use client";

import { useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { authService } from "@/services/authService";
import { useAuth } from "@/hooks/useAuth";

export default function RegisterPage() {
  const [fullName, setFullName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [role, setRole] = useState("customer");
  const [tenantSlug, setTenantSlug] = useState("demo-insurer");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const { setUser } = useAuth();
  const router = useRouter();

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setBusy(true);
    try {
      const user = await authService.register({ email, password, full_name: fullName, tenant_slug: tenantSlug, role });
      setUser(user);
      router.push("/chat");
    } catch (err: any) {
      setError(err.message || "Registration failed");
    } finally {
      setBusy(false);
    }
  };

  return (
    <main className="min-h-screen flex items-center justify-center bg-slate-100 p-4">
      <form onSubmit={submit} className="w-full max-w-md bg-white border border-slate-200 rounded-xl p-6 space-y-3 shadow-sm">
        <h1 className="text-xl font-bold text-slate-900">Create Account</h1>
        {error && <div className="p-2.5 rounded bg-red-50 text-red-700 text-xs">{error}</div>}
        <input type="text" value={fullName} onChange={(e) => setFullName(e.target.value)} placeholder="Full name" required className="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
        <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} placeholder="Email" required className="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
        <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="Password (min 8 chars)" required minLength={8} className="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
        <input type="text" value={tenantSlug} onChange={(e) => setTenantSlug(e.target.value)} placeholder="Organization / Tenant slug" className="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm" />
        <select value={role} onChange={(e) => setRole(e.target.value)} className="w-full border border-slate-300 rounded-lg px-3 py-2 text-sm">
          <option value="customer">Customer / Policyholder</option>
          <option value="claims_adjuster">Claims Adjuster</option>
          <option value="underwriter">Underwriter</option>
          <option value="admin">Admin</option>
        </select>
        <button type="submit" disabled={busy} className="w-full py-2.5 rounded-lg bg-blue-600 text-white text-sm font-medium hover:bg-blue-700 disabled:opacity-50">
          {busy ? "Creating account..." : "Register"}
        </button>
        <p className="text-xs text-slate-600 text-center">
          Already registered? <Link href="/login" className="text-blue-600 hover:underline">Sign in</Link>
        </p>
      </form>
    </main>
  );
}
