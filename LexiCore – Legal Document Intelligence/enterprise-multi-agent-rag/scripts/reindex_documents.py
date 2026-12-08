"""Reusable platform component: reindex_documents."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'reindex_documents',"accepted":True,"input":dict(payload)}
