"""Reusable platform component: model_fallback."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'model_fallback',"accepted":True,"input":dict(payload)}
