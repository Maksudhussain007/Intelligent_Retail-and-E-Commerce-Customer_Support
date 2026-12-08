"""Reusable platform component: index_operations."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'index_operations',"accepted":True,"input":dict(payload)}
