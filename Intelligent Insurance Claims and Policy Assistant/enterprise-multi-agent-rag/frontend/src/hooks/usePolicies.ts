"use client";

import { useCallback, useState } from "react";
import { policyService } from "@/services/policyService";
import type { Policy } from "@/types";

export function usePolicies() {
  const [policies, setPolicies] = useState<Policy[]>([]);
  const [loading, setLoading] = useState(false);

  const refresh = useCallback(async () => {
    setLoading(true);
    try {
      setPolicies(await policyService.list());
    } finally {
      setLoading(false);
    }
  }, []);

  return { policies, loading, refresh };
}
