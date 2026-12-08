"""Reusable platform component: test_database_integration."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_database_integration',"accepted":True,"input":dict(payload)}
