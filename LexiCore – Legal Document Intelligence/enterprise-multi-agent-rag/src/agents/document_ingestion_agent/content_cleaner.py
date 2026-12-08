"""Normalize extracted text while preserving paragraph and clause boundaries."""
import re

def clean_text(text:str)->str:
    value=(text or "").replace("\x00","").replace("\r\n","\n").replace("\r","\n")
    value="\n".join(re.sub(r"[\t ]+"," ",line).strip() for line in value.splitlines())
    value=re.sub(r"\n{3,}","\n\n",value)
    return value.strip()
