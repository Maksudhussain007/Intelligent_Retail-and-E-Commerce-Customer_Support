"""Reusable platform component: ingest_documents."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'ingest_documents',"accepted":True,"input":dict(payload)}
