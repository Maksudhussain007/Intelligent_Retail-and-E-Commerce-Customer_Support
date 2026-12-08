"""Prompt registry loading system prompts and Jinja2 templates."""

from pathlib import Path


PROMPTS_DIR = Path(__file__).resolve().parent
SYSTEM_PROMPTS_DIR = PROMPTS_DIR / "system_prompts"
TEMPLATES_DIR = PROMPTS_DIR / "templates"


class PromptRegistry:
    def get_system_prompt(self, name: str) -> str:
        path = SYSTEM_PROMPTS_DIR / f"{name}.txt"
        if not path.exists():
            raise FileNotFoundError(f"System prompt '{name}' not found at {path}")
        return path.read_text(encoding="utf-8").strip()

    def get_template_source(self, name: str) -> str:
        fname = name if name.endswith(".jinja2") else f"{name}.jinja2"
        path = TEMPLATES_DIR / fname
        if not path.exists():
            raise FileNotFoundError(f"Prompt template '{name}' not found at {path}")
        return path.read_text(encoding="utf-8")
