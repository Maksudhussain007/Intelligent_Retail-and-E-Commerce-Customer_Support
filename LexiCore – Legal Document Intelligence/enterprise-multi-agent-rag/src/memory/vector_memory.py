"""Reusable platform component: vector_memory."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'vector_memory',"accepted":True,"input":dict(payload)}
