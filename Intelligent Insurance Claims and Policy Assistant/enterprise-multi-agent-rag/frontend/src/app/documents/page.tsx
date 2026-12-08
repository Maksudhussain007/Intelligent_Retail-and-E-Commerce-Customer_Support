"use client";

import { useEffect, useState } from "react";
import { Sidebar } from "@/components/common/Sidebar";
import { Navbar } from "@/components/common/Navbar";
import { FileUploader } from "@/components/documents/FileUploader";
import { DocumentList } from "@/components/documents/DocumentList";
import { ChunkViewer } from "@/components/documents/ChunkViewer";
import { useDocuments } from "@/hooks/useDocuments";
import { usePolicies } from "@/hooks/usePolicies";
import { documentService } from "@/services/documentService";

export default function DocumentsPage() {
  const { documents, refresh } = useDocuments();
  const { policies, refresh: refreshPolicies } = usePolicies();
  const [chunks, setChunks] = useState<any[]>([]);

  useEffect(() => {
    refresh().catch(() => {});
    refreshPolicies().catch(() => {});
  }, [refresh, refreshPolicies]);

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar />
      <div className="flex-1 flex flex-col min-w-0">
        <Navbar title="Documents & Policy Ingestion" />
        <main className="flex-1 overflow-y-auto p-6 space-y-6">
          <FileUploader policies={policies} onUploaded={() => refresh()} />
          <DocumentList
            documents={documents}
            onSelect={(doc) => documentService.getChunks(doc.id).then(setChunks).catch(() => {})}
          />
          <ChunkViewer chunks={chunks} />
        </main>
      </div>
    </div>
  );
}
