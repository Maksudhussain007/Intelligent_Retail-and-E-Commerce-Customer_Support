"""Policy terms extractor from parsed schedule/wording text."""

import re
from typing import Any


class PolicyTermsExtractor:
    MONEY_RE = re.compile(r"\$\s*([0-9,]+(?:\.[0-9]{2})?)")

    def extract(self, text: str) -> dict[str, Any]:
        terms: dict[str, Any] = {}
        for line in text.splitlines():
            low = line.lower()
            m = self.MONEY_RE.search(line)
            if not m:
                continue
            val = float(m.group(1).replace(",", ""))
            if "deductible" in low or "excess" in low:
                terms["deductible"] = val
            elif "coverage limit" in low or "limit of liability" in low or "annual limit" in low:
                terms["coverage_limit"] = val
            elif "co-pay" in low or "copay" in low:
                terms["co_pay"] = val
            elif "premium" in low:
                terms["premium_amount"] = val
        return terms
