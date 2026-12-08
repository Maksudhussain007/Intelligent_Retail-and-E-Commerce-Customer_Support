"""Reusable platform component: encryption."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'encryption',"accepted":True,"input":dict(payload)}
