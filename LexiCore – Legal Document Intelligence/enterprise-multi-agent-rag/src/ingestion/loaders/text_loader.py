"""Reusable platform component: text_loader."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'text_loader',"accepted":True,"input":dict(payload)}
