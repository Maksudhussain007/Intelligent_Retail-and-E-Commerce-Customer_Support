export type ComplianceStatus = "Satisfied" | "Partially satisfied" | "Gap" | "Not applicable" | "Needs human review";
export type RiskLevel = "Low" | "Medium" | "High" | "Critical" | "Insufficient information";
export type LegalCitation = { documentId: string; version: string; clauseNumber?: string; page?: number; quote: string };
export type LegalFinding = { id: string; title: string; severity: RiskLevel; rationale: string; citations: LegalCitation[]; requiresReview: boolean };
