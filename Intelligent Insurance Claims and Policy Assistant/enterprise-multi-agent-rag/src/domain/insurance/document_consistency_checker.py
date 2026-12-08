"""Document consistency checker for cross-checking claim docs vs policy."""

from datetime import date


class DocumentConsistencyChecker:
    def check(
        self,
        policy_number: str,
        insured_names: list[str],
        incident_date: date,
        submitted_docs_metadata: list[dict],
    ) -> list[str]:
        issues: list[str] = []
        norm_names = {n.strip().lower() for n in insured_names if n.strip()}
        for doc in submitted_docs_metadata:
            fname = doc.get("filename", "document")
            doc_pol = doc.get("policy_number")
            if doc_pol and doc_pol.strip().upper() != policy_number.strip().upper():
                issues.append(f"{fname}: policy number '{doc_pol}' does not match '{policy_number}'.")
            doc_name = doc.get("claimant_name")
            if doc_name and norm_names and doc_name.strip().lower() not in norm_names:
                issues.append(f"{fname}: claimant name '{doc_name}' does not match named insureds.")
            doc_date = doc.get("incident_date")
            if doc_date and str(doc_date) != incident_date.isoformat():
                issues.append(f"{fname}: document date '{doc_date}' differs from incident date '{incident_date}'.")
        return issues
