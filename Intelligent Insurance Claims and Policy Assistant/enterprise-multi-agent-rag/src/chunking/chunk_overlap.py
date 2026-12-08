"""Overlap utilities for text chunkers."""


def apply_overlap(chunks: list[str], overlap_chars: int = 100) -> list[str]:
    if overlap_chars <= 0 or len(chunks) <= 1:
        return chunks
    overlapped = [chunks[0]]
    for i in range(1, len(chunks)):
        prev_tail = chunks[i - 1][-overlap_chars:]
        overlapped.append(f"{prev_tail} {chunks[i]}".strip())
    return overlapped
