"""Insurance policy clause structure parser preserving sections, clauses, and roles."""

import re
from dataclasses import dataclass, field

from src.core.constants import ChunkRole


@dataclass
class ParsedClause:
    section: str
    clause_number: str
    heading_path: str
    chunk_role: str
    text: str
    page_number: int = 1


class ClauseStructureParser:
    SECTION_RE = re.compile(
        r"^(?:SECTION|ARTICLE|PART)\s+([A-Z0-9.]+)\s*[:\-–]?\s*(.*)$",
        re.IGNORECASE,
    )
    CLAUSE_RE = re.compile(r"^(\d+(?:\.\d+)+|[A-Z]\.\d+|\([a-z0-9]+\))\s+(.+)$")

    @staticmethod
    def infer_role(heading: str, body: str) -> str:
        combined = f"{heading} {body}".lower()
        if any(k in combined for k in ("exclusion", "not covered", "we do not cover", "excluded")):
            return ChunkRole.EXCLUSION.value
        if any(k in combined for k in ("endorsement", "rider", "amendment", "modifies the policy")):
            return ChunkRole.ENDORSEMENT.value
        if any(k in combined for k in ("definition", "means:", "as used in this policy")):
            return ChunkRole.DEFINITION.value
        if any(k in combined for k in ("condition", "duties after loss", "notice of claim", "waiting period")):
            return ChunkRole.CONDITION.value
        if any(k in combined for k in ("limit of liability", "sub-limit", "deductible", "excess", "co-pay")):
            return ChunkRole.LIMIT.value
        if any(k in combined for k in ("coverage", "insuring agreement", "we will pay", "covered peril")):
            return ChunkRole.COVERAGE.value
        return ChunkRole.GENERAL.value

    def parse(self, text: str, page_number: int = 1) -> list[ParsedClause]:
        clauses: list[ParsedClause] = []
        current_section = "General"
        current_clause_num = "0"
        current_title = "General"
        buffer: list[str] = []

        def flush() -> None:
            body = "\n".join(buffer).strip()
            if body:
                heading_path = f"{current_section} > {current_clause_num} {current_title}".strip()
                role = self.infer_role(heading_path, body)
                clauses.append(
                    ParsedClause(
                        section=current_section,
                        clause_number=current_clause_num,
                        heading_path=heading_path,
                        chunk_role=role,
                        text=body,
                        page_number=page_number,
                    )
                )
            buffer.clear()

        for raw_line in text.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            sec_match = self.SECTION_RE.match(line)
            if sec_match:
                flush()
                sec_id = sec_match.group(1)
                sec_name = sec_match.group(2).strip()
                current_section = f"Section {sec_id}: {sec_name}" if sec_name else f"Section {sec_id}"
                current_clause_num = sec_id
                current_title = sec_name or current_section
                continue

            cl_match = self.CLAUSE_RE.match(line)
            if cl_match:
                flush()
                current_clause_num = cl_match.group(1)
                current_title = cl_match.group(2)[:80]
                buffer.append(line)
                continue

            buffer.append(line)

        flush()
        return clauses
