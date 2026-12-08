"""Input, output, and unified GuardrailManager."""

from dataclasses import dataclass, field

from src.guardrails.claim_decision_guard import ClaimDecisionGuard
from src.guardrails.content_moderation import ContentModeration
from src.guardrails.insurance_disclaimer_guard import InsuranceDisclaimerGuard
from src.guardrails.jailbreak_detector import JailbreakDetector
from src.guardrails.pii_detector import SensitiveDataFilter
from src.guardrails.prompt_injection_detector import PromptInjectionDetector


@dataclass
class GuardrailCheckResult:
    allowed: bool
    sanitized_text: str
    blocked_reason: str | None = None
    redacted_types: list[str] = field(default_factory=list)


class InputGuardrails:
    def __init__(self) -> None:
        self.injection = PromptInjectionDetector()
        self.jailbreak = JailbreakDetector()
        self.moderation = ContentModeration()
        self.sensitive = SensitiveDataFilter()

    def check(self, text: str) -> GuardrailCheckResult:
        if len(text or "") > 4000:
            return GuardrailCheckResult(allowed=False, sanitized_text="", blocked_reason="Query exceeds 4000 character limit.")
        inj, _ = self.injection.detect(text)
        if inj or self.jailbreak.detect(text):
            return GuardrailCheckResult(
                allowed=False,
                sanitized_text="",
                blocked_reason="Blocked: prompt injection or jailbreak pattern detected.",
            )
        if not self.moderation.is_safe(text):
            return GuardrailCheckResult(allowed=False, sanitized_text="", blocked_reason="Blocked by content moderation.")
        sanitized, redacted = self.sensitive.sanitize(text)
        return GuardrailCheckResult(allowed=True, sanitized_text=sanitized, redacted_types=redacted)


class OutputGuardrails:
    def __init__(self) -> None:
        self.decision_guard = ClaimDecisionGuard()
        self.disclaimer_guard = InsuranceDisclaimerGuard()
        self.sensitive = SensitiveDataFilter()

    def enforce(self, text: str) -> str:
        t = self.decision_guard.sanitize(text)
        t, _ = self.sensitive.sanitize(t)
        return self.disclaimer_guard.enforce(t)


class GuardrailManager:
    def __init__(self) -> None:
        self.input_guard = InputGuardrails()
        self.output_guard = OutputGuardrails()

    def validate_input(self, text: str) -> GuardrailCheckResult:
        return self.input_guard.check(text)

    def validate_document_text(self, text: str) -> GuardrailCheckResult:
        inj, _ = self.input_guard.injection.detect(text)
        if inj:
            return GuardrailCheckResult(
                allowed=False,
                sanitized_text="",
                blocked_reason="Uploaded document contains suspected prompt injection instructions.",
            )
        return GuardrailCheckResult(allowed=True, sanitized_text=text)

    def sanitize_output(self, text: str) -> str:
        return self.output_guard.enforce(text)


guardrail_manager = GuardrailManager()
