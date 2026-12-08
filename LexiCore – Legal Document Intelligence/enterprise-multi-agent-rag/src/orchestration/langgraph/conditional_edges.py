"""Reusable platform component: conditional_edges."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'conditional_edges',"accepted":True,"input":dict(payload)}
