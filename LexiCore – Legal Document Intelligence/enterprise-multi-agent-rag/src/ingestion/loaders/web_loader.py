"""Reusable platform component: web_loader."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'web_loader',"accepted":True,"input":dict(payload)}
