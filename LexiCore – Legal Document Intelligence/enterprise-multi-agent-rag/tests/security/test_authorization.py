"""Reusable platform component: test_authorization."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_authorization',"accepted":True,"input":dict(payload)}
