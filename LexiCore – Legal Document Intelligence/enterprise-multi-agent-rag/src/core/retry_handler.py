"""Reusable platform component: retry_handler."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'retry_handler',"accepted":True,"input":dict(payload)}
