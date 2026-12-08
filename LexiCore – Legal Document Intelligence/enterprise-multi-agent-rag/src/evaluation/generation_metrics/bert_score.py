"""Reusable platform component: bert_score."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'bert_score',"accepted":True,"input":dict(payload)}
