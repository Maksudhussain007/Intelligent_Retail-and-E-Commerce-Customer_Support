"""Reusable platform component: test_human_in_loop."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_human_in_loop',"accepted":True,"input":dict(payload)}
