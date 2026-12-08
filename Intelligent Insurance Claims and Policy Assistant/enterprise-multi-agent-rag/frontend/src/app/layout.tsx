import type { Metadata } from "next";
import "./globals.css";
import { ErrorBoundary } from "@/components/common/ErrorBoundary";

export const metadata: Metadata = {
  title: "ClaimGuard AI | Intelligent Insurance Claims & Policy Assistant",
  description: "Enterprise Multi-Agent RAG platform for insurance policy Q&A, coverage analysis, and claims review.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="antialiased">
        <ErrorBoundary>{children}</ErrorBoundary>
      </body>
    </html>
  );
}
