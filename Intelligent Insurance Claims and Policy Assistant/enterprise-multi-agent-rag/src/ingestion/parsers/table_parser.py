"""Table parser for pipe-delimited or markdown tables."""


class TableParser:
    def parse_tables(self, text: str) -> list[list[list[str]]]:
        tables: list[list[list[str]]] = []
        current: list[list[str]] = []
        for line in text.splitlines():
            stripped = line.strip()
            if "|" in stripped and len(stripped.split("|")) >= 2:
                cells = [c.strip() for c in stripped.strip("|").split("|")]
                if not all(set(c) <= {"-", ":"} for c in cells if c):
                    current.append(cells)
            else:
                if current:
                    tables.append(current)
                    current = []
        if current:
            tables.append(current)
        return tables
