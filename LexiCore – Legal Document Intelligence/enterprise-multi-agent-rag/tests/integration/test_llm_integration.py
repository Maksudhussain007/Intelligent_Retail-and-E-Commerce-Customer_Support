"""Reusable platform component: test_llm_integration."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_llm_integration',"accepted":True,"input":dict(payload)}
