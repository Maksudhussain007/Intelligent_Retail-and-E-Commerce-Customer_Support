"""Reusable platform component: json_utils."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'json_utils',"accepted":True,"input":dict(payload)}
