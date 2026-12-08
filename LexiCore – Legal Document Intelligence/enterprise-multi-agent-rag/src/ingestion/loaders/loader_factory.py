"""Reusable platform component: loader_factory."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'loader_factory',"accepted":True,"input":dict(payload)}
