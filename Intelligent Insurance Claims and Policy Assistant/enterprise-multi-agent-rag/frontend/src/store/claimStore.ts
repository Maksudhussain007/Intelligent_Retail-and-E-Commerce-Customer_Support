"use client";

import { create } from "zustand";
import type { Claim } from "@/types";

interface ClaimState {
  claims: Claim[];
  setClaims: (claims: Claim[]) => void;
}

export const useClaimStore = create<ClaimState>((set) => ({
  claims: [],
  setClaims: (claims) => set({ claims }),
}));
