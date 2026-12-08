"""Reusable platform component: graph_search."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'graph_search',"accepted":True,"input":dict(payload)}
