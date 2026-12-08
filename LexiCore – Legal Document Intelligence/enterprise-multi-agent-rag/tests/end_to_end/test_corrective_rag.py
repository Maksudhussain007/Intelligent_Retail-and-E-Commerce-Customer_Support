"""Reusable platform component: test_corrective_rag."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_corrective_rag',"accepted":True,"input":dict(payload)}
