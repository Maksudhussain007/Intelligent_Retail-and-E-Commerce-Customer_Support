"""LLM token cost calculator."""

MODEL_PRICING_PER_1K: dict[str, tuple[float, float]] = {
    "gpt-4o-mini": (0.00015, 0.00060),
    "gpt-4o": (0.00250, 0.01000),
    "claude-3-5-sonnet-latest": (0.00300, 0.01500),
    "gemini-2.0-flash": (0.00010, 0.00040),
    "llama3.1:8b": (0.0, 0.0),
}


def calculate_cost_usd(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    in_rate, out_rate = MODEL_PRICING_PER_1K.get(model, (0.0005, 0.0015))
    return round((prompt_tokens / 1000.0) * in_rate + (completion_tokens / 1000.0) * out_rate, 6)
