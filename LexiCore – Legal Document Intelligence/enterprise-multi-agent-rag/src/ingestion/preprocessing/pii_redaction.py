"""Reusable platform component: pii_redaction."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'pii_redaction',"accepted":True,"input":dict(payload)}
