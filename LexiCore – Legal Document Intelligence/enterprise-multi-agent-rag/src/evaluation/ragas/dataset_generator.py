"""Reusable platform component: dataset_generator."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'dataset_generator',"accepted":True,"input":dict(payload)}
