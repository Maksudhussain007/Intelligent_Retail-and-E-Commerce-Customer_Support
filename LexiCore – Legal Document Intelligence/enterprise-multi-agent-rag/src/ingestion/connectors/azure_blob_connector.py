"""Reusable platform component: azure_blob_connector."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'azure_blob_connector',"accepted":True,"input":dict(payload)}
