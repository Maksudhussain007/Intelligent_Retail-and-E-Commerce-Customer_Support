"""Reusable platform component: language_detection."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'language_detection',"accepted":True,"input":dict(payload)}
