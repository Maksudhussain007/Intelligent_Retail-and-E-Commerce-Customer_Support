import re
SIGNATURE = re.compile(r"(?is)(?:IN WITNESS WHEREOF|SIGNED for and on behalf of|By:\s*_{2,}).{0,1800}$")
def extract_signature_block(text: str) -> str | None:
    match = SIGNATURE.search(text)
    return match.group(0).strip() if match else None
