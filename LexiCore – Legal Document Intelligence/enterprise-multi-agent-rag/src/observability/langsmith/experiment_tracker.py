"""Reusable platform component: experiment_tracker."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'experiment_tracker',"accepted":True,"input":dict(payload)}
