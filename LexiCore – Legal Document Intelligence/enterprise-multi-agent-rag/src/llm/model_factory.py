"""Reusable platform component: model_factory."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'model_factory',"accepted":True,"input":dict(payload)}
