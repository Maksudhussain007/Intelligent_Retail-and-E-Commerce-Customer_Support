"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  Bot,
  CheckSquare,
  FileText,
  Gauge,
  LayoutDashboard,
  MessageSquare,
  ShieldAlert,
  ShieldCheck,
  Sliders,
  ThumbsUp,
  UserCog,
  Workflow,
} from "lucide-react";

const NAV_ITEMS = [
  { href: "/chat", label: "Policy Chat", icon: MessageSquare },
  { href: "/policies", label: "Policies", icon: ShieldCheck },
  { href: "/claims", label: "Claims", icon: CheckSquare },
  { href: "/adjuster-review", label: "Adjuster Review", icon: ShieldAlert },
  { href: "/documents", label: "Documents", icon: FileText },
  { href: "/knowledge-base", label: "Knowledge Base", icon: FileText },
  { href: "/agents", label: "Agents", icon: Bot },
  { href: "/workflows", label: "Workflows", icon: Workflow },
  { href: "/evaluation", label: "Evaluation", icon: Gauge },
  { href: "/observability", label: "Observability", icon: LayoutDashboard },
  { href: "/analytics", label: "Analytics", icon: LayoutDashboard },
  { href: "/feedback", label: "Feedback", icon: ThumbsUp },
  { href: "/admin", label: "Admin", icon: UserCog },
  { href: "/settings", label: "Settings", icon: Sliders },
];

export function Sidebar() {
  const pathname = usePathname();
  return (
    <aside className="w-64 shrink-0 border-r border-slate-200 bg-slate-900 text-slate-100 flex flex-col">
      <div className="p-4 border-b border-slate-800 flex items-center gap-3">
        <img src="/logo.svg" alt="ClaimGuard AI" className="w-8 h-8" />
        <div>
          <div className="font-semibold text-sm leading-tight">ClaimGuard AI</div>
          <div className="text-xs text-slate-400">Multi-Agent Insurance RAG</div>
        </div>
      </div>
      <nav className="flex-1 overflow-y-auto p-3 space-y-1" aria-label="Primary Navigation">
        {NAV_ITEMS.map((item) => {
          const Icon = item.icon;
          const active = pathname === item.href || pathname.startsWith(item.href + "/");
          return (
            <Link
              key={item.href}
              href={item.href}
              className={`flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm transition ${
                active
                  ? "bg-blue-600 text-white font-medium"
                  : "text-slate-300 hover:bg-slate-800 hover:text-white"
              }`}
            >
              <Icon className="w-4 h-4 shrink-0" />
              <span>{item.label}</span>
            </Link>
          );
        })}
      </nav>
    </aside>
  );
}
