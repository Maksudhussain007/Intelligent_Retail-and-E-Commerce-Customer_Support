"""Reusable platform component: test_vector_store."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_vector_store',"accepted":True,"input":dict(payload)}
