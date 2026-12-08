"""Reusable platform component: test_tenant_isolation."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_tenant_isolation',"accepted":True,"input":dict(payload)}
