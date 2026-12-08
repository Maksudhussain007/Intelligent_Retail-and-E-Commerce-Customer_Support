"""SQLAlchemy matter repository with tenant scoping."""
from sqlalchemy.orm import Session
from src.models.entities import Matter
class MatterRepository:
    def __init__(self,db:Session):self.db=db
    def get(self,tenant_id:str,matter_id:str):return self.db.query(Matter).filter_by(tenant_id=tenant_id,id=matter_id).first()
    def list(self,tenant_id:str):return self.db.query(Matter).filter_by(tenant_id=tenant_id).order_by(Matter.created_at.desc()).all()
    def create(self,tenant_id:str,created_by:str,name:str,description:str=""):
        row=Matter(tenant_id=tenant_id,created_by=created_by,name=name,description=description);self.db.add(row);self.db.commit();self.db.refresh(row);return row
