"""Score retrieved chunks using exact query-term overlap as a deterministic baseline."""
import re
def score(query:str,text:str)->float:
    q=set(re.findall(r"[a-z0-9]+",(query or "").lower()));t=set(re.findall(r"[a-z0-9]+",(text or "").lower()))
    return len(q&t)/max(1,len(q))
