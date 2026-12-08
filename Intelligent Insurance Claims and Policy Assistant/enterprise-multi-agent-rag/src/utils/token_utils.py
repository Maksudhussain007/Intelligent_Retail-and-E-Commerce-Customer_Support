"""Token estimation and counting utilities."""


def estimate_tokens(text: str, model: str = "gpt-4o-mini") -> int:
    """Count tokens using tiktoken when available, falling back to heuristic."""
    if not text:
        return 0
    try:
        import tiktoken

        try:
            enc = tiktoken.encoding_for_model(model)
        except KeyError:
            enc = tiktoken.get_encoding("cl100k_base")
        return len(enc.encode(text))
    except Exception:
        return max(1, len(text) // 4)
