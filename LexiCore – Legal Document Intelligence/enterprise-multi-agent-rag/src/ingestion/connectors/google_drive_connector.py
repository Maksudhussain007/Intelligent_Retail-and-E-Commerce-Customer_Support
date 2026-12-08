"""Reusable platform component: google_drive_connector."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'google_drive_connector',"accepted":True,"input":dict(payload)}
