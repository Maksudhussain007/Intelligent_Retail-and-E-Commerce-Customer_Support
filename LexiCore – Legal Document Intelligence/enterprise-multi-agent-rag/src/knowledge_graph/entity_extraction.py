"""Reusable platform component: entity_extraction."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'entity_extraction',"accepted":True,"input":dict(payload)}
