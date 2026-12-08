"use client";

import { useRouter } from "next/navigation";
import { LogOut } from "lucide-react";
import { useAuth } from "@/hooks/useAuth";

export function Navbar({ title }: { title: string }) {
  const { user, logout } = useAuth();
  const router = useRouter();

  return (
    <header className="h-14 border-b border-slate-200 bg-white px-6 flex items-center justify-between">
      <h1 className="text-lg font-semibold text-slate-900">{title}</h1>
      <div className="flex items-center gap-4">
        {user && (
          <div className="text-right">
            <div className="text-sm font-medium text-slate-800">{user.full_name}</div>
            <div className="text-xs text-slate-500 uppercase tracking-wide">{user.role.replace("_", " ")}</div>
          </div>
        )}
        <button
          onClick={() => {
            logout();
            router.push("/login");
          }}
          className="inline-flex items-center gap-1.5 text-sm text-slate-600 hover:text-slate-900 px-3 py-1.5 rounded-md border border-slate-200"
        >
          <LogOut className="w-4 h-4" />
          Sign out
        </button>
      </div>
    </header>
  );
}
