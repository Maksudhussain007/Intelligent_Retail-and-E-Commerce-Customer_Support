"""Reusable platform component: tool_execution_success."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'tool_execution_success',"accepted":True,"input":dict(payload)}
