"""Reusable platform component: interrupt_handler."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'interrupt_handler',"accepted":True,"input":dict(payload)}
