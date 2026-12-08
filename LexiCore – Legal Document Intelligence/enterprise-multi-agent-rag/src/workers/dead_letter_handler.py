"""Reusable platform component: dead_letter_handler."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'dead_letter_handler',"accepted":True,"input":dict(payload)}
