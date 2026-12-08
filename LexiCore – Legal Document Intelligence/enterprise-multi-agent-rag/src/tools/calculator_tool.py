"""Reusable platform component: calculator_tool."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'calculator_tool',"accepted":True,"input":dict(payload)}
