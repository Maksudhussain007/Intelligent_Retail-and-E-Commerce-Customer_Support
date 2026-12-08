"""Reusable platform component: graph_edges."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'graph_edges',"accepted":True,"input":dict(payload)}
