"""Reusable platform component: text_parser."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'text_parser',"accepted":True,"input":dict(payload)}
