"""Reusable platform component: test_retrieval_quality."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_retrieval_quality',"accepted":True,"input":dict(payload)}
