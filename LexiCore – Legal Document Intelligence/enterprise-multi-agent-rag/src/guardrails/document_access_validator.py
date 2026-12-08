"""Document access guard; verifies matter membership before retrieval or display."""
from sqlalchemy.orm import Session
from src.models.entities import User
from src.security.matter_access import user_can_access_matter

def can_read_document(db:Session,user:User,matter_id:str|None)->bool:
    return bool(matter_id and user_can_access_matter(db,user,matter_id))
