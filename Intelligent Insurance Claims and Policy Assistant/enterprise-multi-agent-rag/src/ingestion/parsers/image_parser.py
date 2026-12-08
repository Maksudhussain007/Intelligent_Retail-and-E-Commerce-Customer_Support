"""Image metadata and OCR delegation parser."""

from pathlib import Path


class ImageParser:
    def parse(self, image_path: str | Path) -> dict:
        path = Path(image_path)
        info = {"filename": path.name, "size_bytes": path.stat().st_size if path.exists() else 0}
        try:
            from PIL import Image

            with Image.open(path) as img:
                info["width"], info["height"] = img.size
                info["format"] = img.format
        except Exception:
            pass
        return info
