import { apiRequest } from "./api";
import type { AuthUser } from "@/types";

export const authService = {
  login: (email: string, password: string) =>
    apiRequest<AuthUser>("/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),

  register: (payload: {
    email: string;
    password: string;
    full_name: string;
    tenant_slug?: string;
    role?: string;
  }) =>
    apiRequest<AuthUser>("/auth/register", {
      method: "POST",
      body: JSON.stringify(payload),
    }),
};
