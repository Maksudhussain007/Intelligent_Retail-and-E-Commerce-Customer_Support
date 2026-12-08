"""Reusable platform component: ocr_parser."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'ocr_parser',"accepted":True,"input":dict(payload)}
