"""Alias wrappers for earlier domain tool filenames."""

from src.tools.claim_checklist_tool import ClaimChecklistTool
from src.tools.coverage_lookup_tool import CoverageLookupTool
from src.tools.eligibility_check_tool import EligibilityCheckTool
from src.tools.payout_calculator_tool import PayoutCalculatorTool

ClaimsChecklistTool = ClaimChecklistTool
CoverageCalculatorTool = PayoutCalculatorTool
EligibilityVerifierTool = EligibilityCheckTool

__all__ = [
    "ClaimChecklistTool",
    "ClaimsChecklistTool",
    "CoverageCalculatorTool",
    "CoverageLookupTool",
    "EligibilityCheckTool",
    "EligibilityVerifierTool",
    "PayoutCalculatorTool",
]
