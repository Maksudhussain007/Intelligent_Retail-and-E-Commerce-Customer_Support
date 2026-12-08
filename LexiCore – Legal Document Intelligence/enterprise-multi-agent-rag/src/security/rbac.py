"""Reusable platform component: rbac."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'rbac',"accepted":True,"input":dict(payload)}
