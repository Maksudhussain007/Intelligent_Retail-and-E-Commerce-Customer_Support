"""Reusable platform component: indexing."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'indexing',"accepted":True,"input":dict(payload)}
