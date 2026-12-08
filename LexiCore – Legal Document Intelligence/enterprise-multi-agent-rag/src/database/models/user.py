"""Reusable platform component: user."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'user',"accepted":True,"input":dict(payload)}
