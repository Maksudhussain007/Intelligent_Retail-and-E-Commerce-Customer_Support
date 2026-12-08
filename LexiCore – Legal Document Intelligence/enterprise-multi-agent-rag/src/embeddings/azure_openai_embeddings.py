"""Reusable platform component: azure_openai_embeddings."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'azure_openai_embeddings',"accepted":True,"input":dict(payload)}
