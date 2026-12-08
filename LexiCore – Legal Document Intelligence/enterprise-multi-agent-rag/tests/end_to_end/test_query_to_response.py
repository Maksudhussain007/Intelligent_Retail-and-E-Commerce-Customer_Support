"""Reusable platform component: test_query_to_response."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_query_to_response',"accepted":True,"input":dict(payload)}
