"""Reusable platform component: document_service."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'document_service',"accepted":True,"input":dict(payload)}
