"use client";

import { useEffect } from "react";
import { useAuthStore } from "@/store/authStore";

export function useAuth() {
  const { user, setUser, logout, hydrate } = useAuthStore();
  useEffect(() => {
    if (!user) hydrate();
  }, [user, hydrate]);
  return { user, setUser, logout, isAuthenticated: Boolean(user) };
}
