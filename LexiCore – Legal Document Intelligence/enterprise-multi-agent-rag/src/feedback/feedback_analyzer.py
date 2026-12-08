"""Reusable platform component: feedback_analyzer."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'feedback_analyzer',"accepted":True,"input":dict(payload)}
