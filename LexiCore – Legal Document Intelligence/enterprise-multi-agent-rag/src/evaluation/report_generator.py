"""Reusable platform component: report_generator."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'report_generator',"accepted":True,"input":dict(payload)}
