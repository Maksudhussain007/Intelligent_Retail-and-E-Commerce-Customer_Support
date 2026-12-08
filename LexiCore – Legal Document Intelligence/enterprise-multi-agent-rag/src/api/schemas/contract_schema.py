"""Reusable platform component: contract_schema."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'contract_schema',"accepted":True,"input":dict(payload)}
