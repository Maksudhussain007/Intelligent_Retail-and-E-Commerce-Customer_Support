"""Reusable platform component: message_bus."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'message_bus',"accepted":True,"input":dict(payload)}
