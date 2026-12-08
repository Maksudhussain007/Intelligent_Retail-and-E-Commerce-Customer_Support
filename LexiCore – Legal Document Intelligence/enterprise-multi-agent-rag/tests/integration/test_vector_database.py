"""Reusable platform component: test_vector_database."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_vector_database',"accepted":True,"input":dict(payload)}
