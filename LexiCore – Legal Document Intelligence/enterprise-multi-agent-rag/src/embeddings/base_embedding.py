"""Reusable platform component: base_embedding."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'base_embedding',"accepted":True,"input":dict(payload)}
