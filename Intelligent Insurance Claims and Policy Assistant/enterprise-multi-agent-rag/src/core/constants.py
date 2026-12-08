"""Application-wide constants and enumerations."""

from enum import Enum


class UserRole(str, Enum):
    CUSTOMER = "customer"
    CLAIMS_ADJUSTER = "claims_adjuster"
    UNDERWRITER = "underwriter"
    ADMIN = "admin"


class DocumentType(str, Enum):
    POLICY_SCHEDULE = "policy_schedule"
    POLICY_WORDING = "policy_wording"
    ENDORSEMENT = "endorsement"
    RIDER = "rider"
    CLAIM_FORM = "claim_form"
    MEDICAL_REPORT = "medical_report"
    INVOICE = "invoice"
    POLICE_REPORT = "police_report"
    REPAIR_ESTIMATE = "repair_estimate"
    ID_DOCUMENT = "id_document"
    CORRESPONDENCE = "correspondence"
    UNKNOWN = "unknown"


class ChunkRole(str, Enum):
    COVERAGE = "coverage"
    EXCLUSION = "exclusion"
    CONDITION = "condition"
    DEFINITION = "definition"
    LIMIT = "limit"
    ENDORSEMENT = "endorsement"
    GENERAL = "general"


class ClaimStatus(str, Enum):
    DRAFT = "draft"
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under_review"
    NEEDS_INFO = "needs_info"
    ESCALATED = "escalated"
    APPROVED = "approved"
    PARTIALLY_APPROVED = "partially_approved"
    REJECTED = "rejected"


class CoverageVerdict(str, Enum):
    LIKELY_COVERED = "likely_covered"
    LIKELY_EXCLUDED = "likely_excluded"
    PARTIALLY_COVERED = "partially_covered"
    NEEDS_HUMAN_REVIEW = "needs_human_review"
    INSUFFICIENT_INFORMATION = "insufficient_information"


class IngestionStage(str, Enum):
    UPLOADING = "uploading"
    EXTRACTING = "extracting"
    VALIDATING = "validating"
    CLASSIFYING = "classifying"
    CHUNKING = "chunking"
    EMBEDDING = "embedding"
    INDEXING = "indexing"
    COMPLETED = "completed"
    FAILED = "failed"


class IntentType(str, Enum):
    POLICY_QUESTION = "policy_question"
    COVERAGE_ANALYSIS = "coverage_analysis"
    CLAIM_ELIGIBILITY = "claim_eligibility"
    CLAIM_DOCUMENT_CHECK = "claim_document_check"
    CLAIM_STATUS = "claim_status"
    OUT_OF_SCOPE = "out_of_scope"


INSURANCE_DISCLAIMER = (
    "Disclaimer: This analysis is AI-assisted and is provided for informational purposes only. "
    "It does not constitute a binding coverage determination, claim decision, or legal or financial advice. "
    "All final coverage and claim decisions must be made by a licensed human claims adjuster."
)
