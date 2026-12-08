"""Reusable platform component: huggingface_embeddings."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'huggingface_embeddings',"accepted":True,"input":dict(payload)}
