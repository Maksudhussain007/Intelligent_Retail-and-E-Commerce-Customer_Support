"""Reusable platform component: graph_builder."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'graph_builder',"accepted":True,"input":dict(payload)}
