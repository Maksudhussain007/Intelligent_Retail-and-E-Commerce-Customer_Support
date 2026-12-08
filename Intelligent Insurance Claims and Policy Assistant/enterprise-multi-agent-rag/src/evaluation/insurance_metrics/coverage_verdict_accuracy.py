"""Insurance domain evaluation metrics (Section 2B)."""


def coverage_verdict_accuracy(predicted: list[str], expected: list[str]) -> float:
    if not expected:
        return 1.0
    matches = sum(1 for p, e in zip(predicted, expected) if p == e)
    return round(matches / len(expected), 4)


def exclusion_recall(detected_clauses: set[str], expected_exclusions: set[str]) -> float:
    if not expected_exclusions:
        return 1.0
    return round(len(detected_clauses & expected_exclusions) / len(expected_exclusions), 4)


def clause_citation_accuracy(cited_clauses: list[str], expected_clauses: list[str]) -> float:
    if not expected_clauses:
        return 1.0
    cited_set = set(cited_clauses)
    hits = sum(1 for c in expected_clauses if c in cited_set)
    return round(hits / len(expected_clauses), 4)


def abstention_rate(abstained_flags: list[bool], expected_abstain: list[bool]) -> float:
    if not expected_abstain:
        return 1.0
    correct = sum(1 for a, e in zip(abstained_flags, expected_abstain) if a == e)
    return round(correct / len(expected_abstain), 4)


def escalation_precision(escalated_flags: list[bool], should_escalate: list[bool]) -> float:
    tp = sum(1 for p, t in zip(escalated_flags, should_escalate) if p and t)
    fp = sum(1 for p, t in zip(escalated_flags, should_escalate) if p and not t)
    return round(tp / (tp + fp), 4) if (tp + fp) > 0 else 1.0
