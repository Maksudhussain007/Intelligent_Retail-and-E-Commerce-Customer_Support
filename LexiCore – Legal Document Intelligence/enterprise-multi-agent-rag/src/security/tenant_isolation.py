"""Reusable platform component: tenant_isolation."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'tenant_isolation',"accepted":True,"input":dict(payload)}
