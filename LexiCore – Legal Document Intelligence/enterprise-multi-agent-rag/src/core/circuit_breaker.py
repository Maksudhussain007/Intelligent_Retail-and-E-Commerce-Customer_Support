"""Reusable platform component: circuit_breaker."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'circuit_breaker',"accepted":True,"input":dict(payload)}
