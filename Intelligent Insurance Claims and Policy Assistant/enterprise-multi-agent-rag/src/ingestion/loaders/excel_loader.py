"""Excel (.xlsx/.xls) loader."""

from pathlib import Path

from src.core.exceptions import DocumentIngestionError
from src.ingestion.loaders.pdf_loader import LoadedDocument


class ExcelLoader:
    def load(self, file_path: str | Path) -> LoadedDocument:
        path = Path(file_path)
        if not path.exists():
            raise DocumentIngestionError(f"Excel file not found: {path}")
        try:
            import openpyxl

            wb = openpyxl.load_workbook(str(path), data_only=True)
            sections: list[str] = []
            for sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
                sections.append(f"[Sheet: {sheet_name}]")
                for row in ws.iter_rows(values_only=True):
                    vals = [str(v) if v is not None else "" for v in row]
                    if any(vals):
                        sections.append(" | ".join(vals))
            text = "\n".join(sections)
            return LoadedDocument(
                content=text,
                pages=[{"page_number": 1, "text": text}],
                metadata={"source": str(path), "filename": path.name, "page_count": 1},
            )
        except Exception as exc:
            raise DocumentIngestionError(f"Failed to read Excel '{path.name}': {exc}") from exc
