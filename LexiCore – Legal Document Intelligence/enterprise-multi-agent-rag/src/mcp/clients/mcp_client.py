"""Reusable platform component: mcp_client."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'mcp_client',"accepted":True,"input":dict(payload)}
