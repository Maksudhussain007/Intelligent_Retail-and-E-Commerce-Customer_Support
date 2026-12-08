import { apiRequest } from "./api";
import type { Claim } from "@/types";

export const claimService = {
  list: () => apiRequest<Claim[]>("/claims"),
  get: (id: string) => apiRequest<any>(`/claims/${id}`),
  create: (payload: {
    policy_id: string;
    claim_type: string;
    incident_date: string;
    reported_date: string;
    incident_description: string;
    claimed_amount: number;
  }) => apiRequest<Claim>("/claims", { method: "POST", body: JSON.stringify(payload) }),

  attachDocument: (claimId: string, documentId: string, category: string) => {
    const form = new FormData();
    form.append("document_id", documentId);
    form.append("document_category", category);
    return apiRequest<any>(`/claims/${claimId}/documents`, { method: "POST", body: form });
  },

  analyze: (claimId: string) => apiRequest<any>(`/claims/${claimId}/analyze`, { method: "POST" }),

  decide: (
    claimId: string,
    payload: {
      decision: string;
      approved_amount?: number;
      overrode_ai_recommendation?: boolean;
      rationale: string;
    }
  ) => apiRequest<any>(`/claims/${claimId}/decision`, { method: "POST", body: JSON.stringify(payload) }),

  adjusterQueue: () => apiRequest<Claim[]>("/adjuster/queue"),
};
