"""Reusable platform component: retrieval_server."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'retrieval_server',"accepted":True,"input":dict(payload)}
