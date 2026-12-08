from datetime import date
from src.domain.legal.deadline_calculator import add_days

def test_business_days_skip_weekends():
    assert add_days(date(2026,12,4),1,business_days=True)==date(2026,12,7)
