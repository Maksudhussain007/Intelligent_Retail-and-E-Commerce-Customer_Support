"""Reusable platform component: chromadb_store."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'chromadb_store',"accepted":True,"input":dict(payload)}
