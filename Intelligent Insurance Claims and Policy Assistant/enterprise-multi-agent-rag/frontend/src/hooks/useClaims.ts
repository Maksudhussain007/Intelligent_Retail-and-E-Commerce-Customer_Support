"use client";

import { useCallback, useState } from "react";
import { claimService } from "@/services/claimService";
import type { Claim } from "@/types";

export function useClaims() {
  const [claims, setClaims] = useState<Claim[]>([]);
  const [loading, setLoading] = useState(false);

  const refresh = useCallback(async () => {
    setLoading(true);
    try {
      setClaims(await claimService.list());
    } finally {
      setLoading(false);
    }
  }, []);

  return { claims, loading, refresh };
}
