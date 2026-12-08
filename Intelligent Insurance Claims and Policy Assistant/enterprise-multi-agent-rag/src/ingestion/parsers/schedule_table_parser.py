"""Schedule table parser extracting policy limits, deductibles, and dates."""

import re
from typing import Any


class ScheduleTableParser:
    KEY_VALUE_RE = re.compile(r"^([A-Za-z0-9 /()-]{3,50})\s*[:|]\s*(.+)$")

    def parse(self, text: str) -> dict[str, Any]:
        extracted: dict[str, Any] = {"fields": {}, "line_items": []}
        for line in text.splitlines():
            s = line.strip()
            if not s:
                continue
            m = self.KEY_VALUE_RE.match(s)
            if m:
                key = m.group(1).strip().lower().replace(" ", "_")
                val = m.group(2).strip()
                extracted["fields"][key] = val
            elif "|" in s:
                cells = [c.strip() for c in s.strip("|").split("|")]
                if len(cells) >= 2:
                    extracted["line_items"].append(cells)
        return extracted
