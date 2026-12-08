"""Reusable platform component: collection_manager."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'collection_manager',"accepted":True,"input":dict(payload)}
