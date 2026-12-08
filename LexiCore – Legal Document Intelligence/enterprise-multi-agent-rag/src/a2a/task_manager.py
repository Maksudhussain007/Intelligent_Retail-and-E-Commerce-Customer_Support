"""Reusable platform component: task_manager."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'task_manager',"accepted":True,"input":dict(payload)}
