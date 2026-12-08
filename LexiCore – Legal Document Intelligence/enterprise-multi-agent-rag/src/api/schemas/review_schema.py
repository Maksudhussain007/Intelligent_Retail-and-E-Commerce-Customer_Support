"""Reusable platform component: review_schema."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'review_schema',"accepted":True,"input":dict(payload)}
