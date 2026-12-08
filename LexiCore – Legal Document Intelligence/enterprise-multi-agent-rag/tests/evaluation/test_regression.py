"""Reusable platform component: test_regression."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_regression',"accepted":True,"input":dict(payload)}
