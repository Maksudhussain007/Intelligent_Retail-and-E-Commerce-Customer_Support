"""Reusable platform component: build_vector_index."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'build_vector_index',"accepted":True,"input":dict(payload)}
