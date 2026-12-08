"""Reusable platform component: relationship_extraction."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'relationship_extraction',"accepted":True,"input":dict(payload)}
