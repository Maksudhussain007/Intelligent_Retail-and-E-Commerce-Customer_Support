"""Reusable platform component: text_cleaning."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'text_cleaning',"accepted":True,"input":dict(payload)}
