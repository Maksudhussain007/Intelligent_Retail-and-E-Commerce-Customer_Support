"use client";

import { useCallback, useState } from "react";
import { documentService } from "@/services/documentService";
import type { DocumentItem } from "@/types";

export function useDocuments() {
  const [documents, setDocuments] = useState<DocumentItem[]>([]);
  const [loading, setLoading] = useState(false);

  const refresh = useCallback(async (policyId?: string) => {
    setLoading(true);
    try {
      const data = await documentService.list(policyId);
      setDocuments(data);
    } finally {
      setLoading(false);
    }
  }, []);

  return { documents, loading, refresh };
}
