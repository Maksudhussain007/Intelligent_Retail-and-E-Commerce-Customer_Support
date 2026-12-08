import { apiRequest } from "./api";

export const evaluationService = {
  run: (datasetPath?: string) =>
    apiRequest<any>("/evaluation/run", {
      method: "POST",
      body: JSON.stringify({ dataset_path: datasetPath || null }),
    }),
  reports: () => apiRequest<any[]>("/evaluation/reports"),
  submitFeedback: (payload: { rating: number; comment?: string; message_id?: string; claim_id?: string }) =>
    apiRequest<any>("/feedback", { method: "POST", body: JSON.stringify(payload) }),
  listFeedback: () => apiRequest<any[]>("/feedback"),
};
