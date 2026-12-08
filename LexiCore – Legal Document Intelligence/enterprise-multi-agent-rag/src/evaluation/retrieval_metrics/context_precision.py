"""Deterministic evaluation metric."""
def score(expected, predicted):
    expected, predicted = list(expected), list(predicted)
    if not expected: return 0.0
    return min(1.0, sum(x in set(expected) for x in predicted)/len(expected))
