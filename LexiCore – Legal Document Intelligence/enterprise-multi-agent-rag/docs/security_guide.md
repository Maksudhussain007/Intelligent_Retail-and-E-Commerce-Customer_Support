# Security and confidentiality guide

This codebase has not undergone a security audit or compliance assessment. Before real legal material is used, implement and independently test tenant and matter ACLs on every API/tool/vector query; ethical walls; least-privilege roles; MFA and refresh-token rotation; managed secrets; TLS; encrypted database/object/vector storage and backups; malware scanning; upload allowlists and size limits; PII/privilege detection and redaction; immutable audit trails; legal hold and retention schedules; verified deletion from primary stores, vectors, caches and backups; incident response; dependency scanning; penetration testing; and data-processing agreements.

Do not log raw document text, credentials, tokens, privileged content or full prompts. Use synthetic data for demos. Automated privilege flags are not legal determinations. This is not a claim of GDPR or other regulatory compliance.
