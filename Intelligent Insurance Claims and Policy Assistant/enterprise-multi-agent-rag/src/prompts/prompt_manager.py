"""Prompt manager rendering Jinja2 templates and system prompts."""

from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape

from src.prompts.prompt_registry import PromptRegistry, TEMPLATES_DIR
from src.prompts.prompt_versioning import PromptVersioning


class PromptManager:
    def __init__(self) -> None:
        self.registry = PromptRegistry()
        self.versioning = PromptVersioning()
        self.env = Environment(
            loader=FileSystemLoader(str(TEMPLATES_DIR)),
            autoescape=select_autoescape(enabled_extensions=("html",)),
        )

    def get_system_prompt(self, name: str) -> str:
        return self.registry.get_system_prompt(name)

    def render_template(self, template_name: str, **context: Any) -> str:
        fname = template_name if template_name.endswith(".jinja2") else f"{template_name}.jinja2"
        template = self.env.get_template(fname)
        return template.render(**context)


prompt_manager = PromptManager()
