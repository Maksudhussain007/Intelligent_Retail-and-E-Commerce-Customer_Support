"""Reusable platform component: conversation_summarizer."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'conversation_summarizer',"accepted":True,"input":dict(payload)}
