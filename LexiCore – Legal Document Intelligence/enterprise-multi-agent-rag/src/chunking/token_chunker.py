"""Structure-aware numbered clause splitting."""
import re
def split_sections(text:str)->list[dict]:
    pat=re.compile(r"(?m)^(?P<label>\d+(?:\.\d+)*(?:\([a-z0-9]+\))?\s+[^\n]*)$")
    ms=list(pat.finditer(text or ""))
    if not ms:return [{"clause":"unclassified","text":text.strip()}] if (text or "").strip() else []
    return [{"clause":m.group('label').strip(),"text":(text or "")[m.start():ms[i+1].start() if i+1<len(ms) else len(text)].strip()} for i,m in enumerate(ms)]
