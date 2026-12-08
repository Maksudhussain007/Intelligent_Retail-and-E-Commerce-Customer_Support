"""Reusable platform component: qdrant_store."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'qdrant_store',"accepted":True,"input":dict(payload)}
