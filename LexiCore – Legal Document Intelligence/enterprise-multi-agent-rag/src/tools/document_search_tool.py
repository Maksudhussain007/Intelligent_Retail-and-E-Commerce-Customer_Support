"""Reusable platform component: document_search_tool."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'document_search_tool',"accepted":True,"input":dict(payload)}
