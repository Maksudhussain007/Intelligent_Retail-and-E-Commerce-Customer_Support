"""Reusable platform component: graph_indexer."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'graph_indexer',"accepted":True,"input":dict(payload)}
