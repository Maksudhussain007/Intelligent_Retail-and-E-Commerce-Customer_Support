"""Reusable platform component: feedback."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'feedback',"accepted":True,"input":dict(payload)}
