"""Reusable platform component: build_knowledge_graph."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'build_knowledge_graph',"accepted":True,"input":dict(payload)}
