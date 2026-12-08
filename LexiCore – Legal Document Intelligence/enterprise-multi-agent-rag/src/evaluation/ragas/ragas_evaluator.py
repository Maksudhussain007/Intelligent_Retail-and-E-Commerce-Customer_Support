"""Reusable platform component: ragas_evaluator."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'ragas_evaluator',"accepted":True,"input":dict(payload)}
