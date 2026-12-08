"""OCR parser using pytesseract when Tesseract is installed."""

from pathlib import Path


class OCRParser:
    def extract_text(self, image_path: str | Path) -> str:
        try:
            import pytesseract
            from PIL import Image

            with Image.open(image_path) as img:
                return pytesseract.image_to_string(img).strip()
        except Exception:
            return ""
