"""Prompt versioning tracker."""

from src.utils.hashing_utils import sha256_text


class PromptVersioning:
    def version_hash(self, prompt_text: str) -> str:
        return sha256_text(prompt_text)[:12]
