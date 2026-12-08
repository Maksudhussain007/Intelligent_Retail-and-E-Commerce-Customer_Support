"""Reusable platform component: knowledge_graph_server."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'knowledge_graph_server',"accepted":True,"input":dict(payload)}
