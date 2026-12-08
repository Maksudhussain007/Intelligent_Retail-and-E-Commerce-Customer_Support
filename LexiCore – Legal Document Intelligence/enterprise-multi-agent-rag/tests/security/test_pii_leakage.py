"""Reusable platform component: test_pii_leakage."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_pii_leakage',"accepted":True,"input":dict(payload)}
