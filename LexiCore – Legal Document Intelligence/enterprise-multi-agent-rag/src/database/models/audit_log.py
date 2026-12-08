"""Reusable platform component: audit_log."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'audit_log',"accepted":True,"input":dict(payload)}
