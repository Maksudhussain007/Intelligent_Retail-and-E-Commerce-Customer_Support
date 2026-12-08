import re
PATTERNS=(r"attorney[- ]client privileged",r"attorney work product",r"confidential legal advice")
def is_potentially_privileged(text:str)->bool:return any(re.search(p,text or "",re.I) for p in PATTERNS)
