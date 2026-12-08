# Compliance & Data Protection Notes

> **Important:** This document describes technical controls implemented in the codebase aligned with GDPR/HIPAA-style data minimization and auditability practices. It does not constitute formal legal or regulatory certification.

- **Tenant & User Isolation:** All database queries, vector store collections/filters, and caches are scoped by `tenant_id` and user/role permissions.
- **PII & PHI Redaction:** `src/ingestion/preprocessing/pii_redaction.py` and `src/guardrails/phi_detector.py` redact SSNs, emails, phone numbers, credit cards, MRNs, and ICD-10 codes in logs and sanitized outputs.
- **Data Retention:** `src/security/data_retention.py` provides scheduled purge helpers for expired conversation records.
- **Audit Logging:** Sensitive actions (logins, document uploads/deletions, claim submissions, analyses, adjuster decisions/overrides) are recorded in `audit_logs`.
- **Non-Binding AI Positioning:** `InsuranceDisclaimerGuard` and `ClaimDecisionGuard` prevent binding coverage or guaranteed payout statements and route final decisions to licensed human adjusters.
