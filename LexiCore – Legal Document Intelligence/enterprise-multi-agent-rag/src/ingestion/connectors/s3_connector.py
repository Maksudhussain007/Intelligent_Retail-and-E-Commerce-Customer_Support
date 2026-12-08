"""Reusable platform component: s3_connector."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'s3_connector',"accepted":True,"input":dict(payload)}
