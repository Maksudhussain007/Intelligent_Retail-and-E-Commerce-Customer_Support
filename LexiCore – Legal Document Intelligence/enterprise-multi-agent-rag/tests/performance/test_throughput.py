"""Reusable platform component: test_throughput."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_throughput',"accepted":True,"input":dict(payload)}
