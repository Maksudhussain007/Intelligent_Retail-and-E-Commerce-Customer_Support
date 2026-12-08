from pathlib import Path
import yaml
from src.domain.legal.schemas import RiskLevel

DEFAULT_WEIGHTS = {"low": 1, "medium": 2, "high": 4, "critical": 7}

def aggregate_risk(findings: list[dict], config_path: str | Path | None = None) -> tuple[RiskLevel, int]:
    """Deterministic weighted aggregation. Findings must carry an explicit risk label."""
    weights = DEFAULT_WEIGHTS
    thresholds = {"low": 0, "medium": 4, "high": 10, "critical": 18}
    if config_path and Path(config_path).exists():
        config = yaml.safe_load(Path(config_path).read_text()) or {}
        weights = config.get("weights", weights)
        thresholds = config.get("thresholds", thresholds)
    score = sum(int(weights.get(str(f.get("risk", "")).lower(), 0)) for f in findings)
    if not findings:
        return RiskLevel.INSUFFICIENT, score
    if score >= thresholds["critical"]: level = RiskLevel.CRITICAL
    elif score >= thresholds["high"]: level = RiskLevel.HIGH
    elif score >= thresholds["medium"]: level = RiskLevel.MEDIUM
    else: level = RiskLevel.LOW
    return level, score
