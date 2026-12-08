"""Reusable platform component: test_document_to_index."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_document_to_index',"accepted":True,"input":dict(payload)}
