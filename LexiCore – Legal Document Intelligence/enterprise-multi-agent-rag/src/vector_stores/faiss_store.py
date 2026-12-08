"""Reusable platform component: faiss_store."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'faiss_store',"accepted":True,"input":dict(payload)}
