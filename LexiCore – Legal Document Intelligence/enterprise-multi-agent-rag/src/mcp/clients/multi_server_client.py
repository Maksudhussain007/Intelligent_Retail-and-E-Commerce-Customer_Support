"""Reusable platform component: multi_server_client."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'multi_server_client',"accepted":True,"input":dict(payload)}
