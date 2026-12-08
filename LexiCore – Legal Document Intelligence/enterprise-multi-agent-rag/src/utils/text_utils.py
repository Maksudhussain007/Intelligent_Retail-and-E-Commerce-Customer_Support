"""Reusable platform component: text_utils."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'text_utils',"accepted":True,"input":dict(payload)}
