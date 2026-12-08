"use client";

import { create } from "zustand";

interface AgentState {
  executions: any[];
  setExecutions: (executions: any[]) => void;
}

export const useAgentStore = create<AgentState>((set) => ({
  executions: [],
  setExecutions: (executions) => set({ executions }),
}));
