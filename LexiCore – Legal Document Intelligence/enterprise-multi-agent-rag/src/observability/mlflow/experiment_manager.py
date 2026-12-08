"""Reusable platform component: experiment_manager."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'experiment_manager',"accepted":True,"input":dict(payload)}
