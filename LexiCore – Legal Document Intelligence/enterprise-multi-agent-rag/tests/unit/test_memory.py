"""Reusable platform component: test_memory."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_memory',"accepted":True,"input":dict(payload)}
