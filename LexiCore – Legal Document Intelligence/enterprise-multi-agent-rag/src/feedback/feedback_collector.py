"""Reusable platform component: feedback_collector."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'feedback_collector',"accepted":True,"input":dict(payload)}
