"""Layout parser identifying headings, paragraphs, and lists."""

import re


class LayoutParser:
    HEADING_PATTERN = re.compile(r"^(?:#{1,4}\s+|SECTION\s+\d+|ARTICLE\s+\d+|\d+(?:\.\d+)*\s+[A-Z]).*")

    def parse_blocks(self, text: str) -> list[dict[str, str]]:
        blocks: list[dict[str, str]] = []
        for line in text.splitlines():
            s = line.strip()
            if not s:
                continue
            block_type = "heading" if self.HEADING_PATTERN.match(s) else "paragraph"
            blocks.append({"type": block_type, "text": s})
        return blocks
