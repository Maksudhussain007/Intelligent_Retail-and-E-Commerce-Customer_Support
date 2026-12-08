"use client";

import { create } from "zustand";
import type { AuthUser } from "@/types";

interface AuthState {
  user: AuthUser | null;
  setUser: (user: AuthUser | null) => void;
  logout: () => void;
  hydrate: () => void;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  setUser: (user) => {
    if (typeof window !== "undefined") {
      if (user) {
        localStorage.setItem("ins_access_token", user.access_token);
        localStorage.setItem("ins_user", JSON.stringify(user));
        document.cookie = `ins_auth=1; path=/; max-age=86400; SameSite=Lax`;
      } else {
        localStorage.removeItem("ins_access_token");
        localStorage.removeItem("ins_user");
        document.cookie = "ins_auth=; path=/; max-age=0";
      }
    }
    set({ user });
  },
  logout: () => {
    if (typeof window !== "undefined") {
      localStorage.removeItem("ins_access_token");
      localStorage.removeItem("ins_user");
      document.cookie = "ins_auth=; path=/; max-age=0";
    }
    set({ user: null });
  },
  hydrate: () => {
    if (typeof window === "undefined") return;
    const raw = localStorage.getItem("ins_user");
    if (raw) {
      try {
        set({ user: JSON.parse(raw) });
      } catch {
        set({ user: null });
      }
    }
  },
}));
