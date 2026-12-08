"""Extract conservative metadata candidates from contract text."""
import re
def extract_metadata(text:str)->dict:
    value=text or "";date=re.search(r"(?i)(?:effective date|dated)\s*[:is]*\s*(\d{4}-\d{2}-\d{2})",value)
    law=re.search(r"(?i)governed by the laws of ([A-Za-z ,]+)",value)
    return {"effective_date_candidate":date.group(1) if date else None,"governing_law_candidate":law.group(1).strip() if law else None,"metadata_confidence":"candidate_only"}
