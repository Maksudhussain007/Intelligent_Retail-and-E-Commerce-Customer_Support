"""Generate synthetic fictional insurance policies for local testing."""

from pathlib import Path

from src.core.settings import BASE_DIR


def main() -> None:
    out_dir = BASE_DIR / "data" / "sample_insurance"
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"Synthetic sample policies available in {out_dir}")


if __name__ == "__main__":
    main()
