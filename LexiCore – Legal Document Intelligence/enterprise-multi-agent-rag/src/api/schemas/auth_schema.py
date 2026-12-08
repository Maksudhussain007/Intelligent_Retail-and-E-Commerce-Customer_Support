"""Reusable platform component: auth_schema."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'auth_schema',"accepted":True,"input":dict(payload)}
