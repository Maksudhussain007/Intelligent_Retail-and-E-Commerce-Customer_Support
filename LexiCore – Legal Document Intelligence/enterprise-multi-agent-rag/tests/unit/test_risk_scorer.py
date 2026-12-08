from src.domain.legal.risk_scorer import aggregate_risk
from src.domain.legal.schemas import RiskLevel

def test_empty_findings_are_insufficient_information():
    level,score=aggregate_risk([])
    assert level==RiskLevel.INSUFFICIENT and score==0
