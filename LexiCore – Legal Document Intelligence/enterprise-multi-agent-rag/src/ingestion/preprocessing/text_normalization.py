"""Reusable platform component: text_normalization."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'text_normalization',"accepted":True,"input":dict(payload)}
