"""Reusable platform component: notification_service."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'notification_service',"accepted":True,"input":dict(payload)}
