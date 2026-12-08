"""Reusable platform component: knowledge_resources."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'knowledge_resources',"accepted":True,"input":dict(payload)}
