"""Reusable platform component: exception_handlers."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'exception_handlers',"accepted":True,"input":dict(payload)}
