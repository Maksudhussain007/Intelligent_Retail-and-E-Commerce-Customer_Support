"""Reusable platform component: test_prompt_injection."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_prompt_injection',"accepted":True,"input":dict(payload)}
