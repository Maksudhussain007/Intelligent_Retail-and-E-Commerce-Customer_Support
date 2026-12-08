"""Reusable platform component: base_tool."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'base_tool',"accepted":True,"input":dict(payload)}
