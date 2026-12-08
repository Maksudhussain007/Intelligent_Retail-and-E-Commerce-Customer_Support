"""Reusable platform component: message_handler."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'message_handler',"accepted":True,"input":dict(payload)}
