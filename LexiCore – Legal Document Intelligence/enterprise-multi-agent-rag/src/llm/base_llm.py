"""Reusable platform component: base_llm."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'base_llm',"accepted":True,"input":dict(payload)}
