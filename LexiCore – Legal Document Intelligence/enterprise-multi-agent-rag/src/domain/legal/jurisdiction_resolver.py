import re
def detect_jurisdiction(text:str,known:list[str])->str|None:
 return next((j for j in known if re.search(r"\b"+re.escape(j)+r"\b",text or "",re.I)),None)
