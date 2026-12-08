"""Reusable platform component: sharepoint_connector."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'sharepoint_connector',"accepted":True,"input":dict(payload)}
