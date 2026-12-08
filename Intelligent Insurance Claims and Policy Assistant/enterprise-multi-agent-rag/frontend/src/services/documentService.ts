import { apiRequest } from "./api";
import type { DocumentItem } from "@/types";

export const documentService = {
  list: (policyId?: string) =>
    apiRequest<DocumentItem[]>(policyId ? `/documents?policy_id=${policyId}` : "/documents"),

  upload: async (file: File, policyId?: string, documentType = "policy_wording") => {
    const form = new FormData();
    form.append("file", file);
    if (policyId) form.append("policy_id", policyId);
    form.append("document_type", documentType);
    return apiRequest<DocumentItem>("/documents/upload", { method: "POST", body: form });
  },

  startIngestion: (documentId: string) =>
    apiRequest<any>(`/ingestion/${documentId}/start`, { method: "POST" }),

  getStatus: (documentId: string) => apiRequest<any>(`/ingestion/${documentId}/status`),
  getChunks: (documentId: string) => apiRequest<any[]>(`/documents/${documentId}/chunks`),
};
