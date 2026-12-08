"""Reusable platform component: token_manager."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'token_manager',"accepted":True,"input":dict(payload)}
