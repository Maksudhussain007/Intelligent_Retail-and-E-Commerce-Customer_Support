from src.domain.legal.privilege_detector import is_potentially_privileged

def test_privileged_material_is_flagged():
    assert is_potentially_privileged("Attorney-client privileged communication")
    assert not is_potentially_privileged("Ordinary supplier invoice")
