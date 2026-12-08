"""Reusable platform component: sql_query_tool."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'sql_query_tool',"accepted":True,"input":dict(payload)}
