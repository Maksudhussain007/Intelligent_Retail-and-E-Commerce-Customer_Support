"""Reusable platform component: token_consumption."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'token_consumption',"accepted":True,"input":dict(payload)}
