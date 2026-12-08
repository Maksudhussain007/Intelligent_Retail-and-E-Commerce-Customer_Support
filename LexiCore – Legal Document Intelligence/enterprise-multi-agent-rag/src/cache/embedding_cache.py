"""Reusable platform component: embedding_cache."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'embedding_cache',"accepted":True,"input":dict(payload)}
