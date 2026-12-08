"""Content-addressed duplicate detection."""
import hashlib
def content_hash(text:str)->str:return hashlib.sha256((text or "").encode("utf-8")).hexdigest()
def is_duplicate(text:str,known_hashes:set[str])->bool:return content_hash(text) in known_hashes
