"""Reusable platform component: graph_nodes."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'graph_nodes',"accepted":True,"input":dict(payload)}
