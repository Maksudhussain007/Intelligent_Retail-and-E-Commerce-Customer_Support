"""Reusable platform component: api_key_manager."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'api_key_manager',"accepted":True,"input":dict(payload)}
