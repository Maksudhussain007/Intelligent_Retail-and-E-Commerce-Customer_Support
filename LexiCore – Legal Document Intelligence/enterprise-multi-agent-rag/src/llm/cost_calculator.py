"""Reusable platform component: cost_calculator."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'cost_calculator',"accepted":True,"input":dict(payload)}
