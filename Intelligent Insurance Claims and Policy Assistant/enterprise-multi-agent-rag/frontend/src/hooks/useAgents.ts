"use client";

import { useCallback, useState } from "react";
import { agentService } from "@/services/agentService";

export function useAgents() {
  const [executions, setExecutions] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const refresh = useCallback(async () => {
    setLoading(true);
    try {
      const data = await agentService.listExecutions();
      setExecutions(data);
    } finally {
      setLoading(false);
    }
  }, []);

  return { executions, loading, refresh };
}
