"""Reusable platform component: test_jailbreak."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_jailbreak',"accepted":True,"input":dict(payload)}
