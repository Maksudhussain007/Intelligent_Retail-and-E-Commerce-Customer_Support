"""Reusable platform component: cost_per_query."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'cost_per_query',"accepted":True,"input":dict(payload)}
