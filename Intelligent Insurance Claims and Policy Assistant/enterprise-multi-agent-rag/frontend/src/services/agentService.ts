import { apiRequest } from "./api";

export const agentService = {
  listExecutions: () => apiRequest<any[]>("/agents/executions"),
  getExecution: (id: string) => apiRequest<any>(`/agents/executions/${id}`),
  analyticsSummary: () => apiRequest<any>("/analytics/summary"),
  auditLogs: () => apiRequest<any[]>("/admin/audit-logs"),
};
