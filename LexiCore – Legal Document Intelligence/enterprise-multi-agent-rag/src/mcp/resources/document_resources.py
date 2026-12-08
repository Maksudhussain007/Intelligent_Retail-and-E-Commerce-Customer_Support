"""Reusable platform component: document_resources."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'document_resources',"accepted":True,"input":dict(payload)}
