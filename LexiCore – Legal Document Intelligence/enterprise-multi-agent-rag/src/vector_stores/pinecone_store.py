"""Reusable platform component: pinecone_store."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'pinecone_store',"accepted":True,"input":dict(payload)}
