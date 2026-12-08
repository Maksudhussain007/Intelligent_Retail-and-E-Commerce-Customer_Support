"""Reusable platform component: database_loader."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'database_loader',"accepted":True,"input":dict(payload)}
