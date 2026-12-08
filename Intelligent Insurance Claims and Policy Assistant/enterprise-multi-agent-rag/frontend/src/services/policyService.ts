import { apiRequest } from "./api";
import type { Policy } from "@/types";

export const policyService = {
  list: () => apiRequest<Policy[]>("/policies"),
  get: (id: string) => apiRequest<Policy>(`/policies/${id}`),
  create: (payload: Partial<Policy>) =>
    apiRequest<Policy>("/policies", { method: "POST", body: JSON.stringify(payload) }),
};
