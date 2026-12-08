import re
def extract_definitions(text:str)->dict[str,str]:
 return {a.strip():b.strip() for a,b in re.findall(r"[\"“]([^\"”]{2,80})[\"”]\s+means\s+([^.;]+)",text or "",re.I)}
