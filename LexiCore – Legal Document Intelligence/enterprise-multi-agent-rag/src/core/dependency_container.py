"""Reusable platform component: dependency_container."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'dependency_container',"accepted":True,"input":dict(payload)}
