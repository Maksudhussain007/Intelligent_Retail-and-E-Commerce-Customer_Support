"""Reusable platform component: table_parser."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'table_parser',"accepted":True,"input":dict(payload)}
