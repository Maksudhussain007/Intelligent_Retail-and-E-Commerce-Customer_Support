"""Reusable platform component: event_dispatcher."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'event_dispatcher',"accepted":True,"input":dict(payload)}
