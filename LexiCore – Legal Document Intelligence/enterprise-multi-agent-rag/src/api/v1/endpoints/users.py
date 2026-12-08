"""Reusable platform component: users."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'users',"accepted":True,"input":dict(payload)}
