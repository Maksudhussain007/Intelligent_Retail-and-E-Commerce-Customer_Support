"""Reusable platform component: llm_as_judge."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'llm_as_judge',"accepted":True,"input":dict(payload)}
