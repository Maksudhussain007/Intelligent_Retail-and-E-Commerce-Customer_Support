"""Reusable platform component: sparse_embeddings."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'sparse_embeddings',"accepted":True,"input":dict(payload)}
