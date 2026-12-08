export type UserRole = "customer" | "claims_adjuster" | "underwriter" | "admin";

export interface AuthUser {
  user_id: string;
  tenant_id: string;
  role: UserRole;
  full_name: string;
  email: string;
  access_token: string;
  refresh_token: string;
}

export interface Citation {
  document_name: string;
  section: string;
  clause_number?: string | null;
  page_number: number;
  chunk_role?: string;
  excerpt: string;
}

export interface ChatMessage {
  id: string;
  role: "user" | "assistant";
  content: string;
  citations?: Citation[];
  confidence_score?: number | null;
  escalation_flag?: boolean;
  execution_id?: string;
}

export interface Policy {
  id: string;
  policy_number: string;
  policy_type: string;
  insurer_name: string;
  status: string;
  effective_date: string;
  expiry_date: string;
  coverage_limit: number;
  deductible: number;
  co_pay: number;
}

export interface Claim {
  id: string;
  claim_number: string;
  policy_id: string;
  claim_type: string;
  incident_date: string;
  reported_date: string;
  incident_description: string;
  claimed_amount: number;
  recommended_payout?: number | null;
  status: string;
  requires_human_review: boolean;
  escalation_reason?: string | null;
}

export interface DocumentItem {
  id: string;
  filename: string;
  document_type: string;
  ingestion_status: string;
  chunk_count: number;
  policy_id?: string | null;
  version: string;
}
