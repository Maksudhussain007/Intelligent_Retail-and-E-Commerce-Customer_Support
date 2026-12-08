from datetime import date
from src.domain.legal.amendment_resolver import VersionedText,version_in_force

def test_amendment_precedence_by_effective_date():
    a=VersionedText("c","1",date(2024,1,1),"base")
    b=VersionedText("c","2",date(2025,1,1),"amended","1")
    assert version_in_force([a,b],date(2024,6,1))==a
    assert version_in_force([a,b],date(2025,6,1))==b
