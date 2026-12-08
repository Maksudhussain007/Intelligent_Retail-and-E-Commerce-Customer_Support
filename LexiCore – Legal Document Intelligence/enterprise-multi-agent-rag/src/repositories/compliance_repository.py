"""SQLAlchemy compliance assessment repository with tenant isolation."""
from sqlalchemy.orm import Session
from src.models.legal_entities import ComplianceAssessment,ComplianceFinding
class ComplianceRepository:
    def __init__(self,db:Session):self.db=db
    def get(self,tenant_id:str,assessment_id:str):return self.db.query(ComplianceAssessment).filter_by(tenant_id=tenant_id,id=assessment_id).first()
    def findings(self,tenant_id:str,assessment_id:str):return self.db.query(ComplianceFinding).filter_by(tenant_id=tenant_id,assessment_id=assessment_id).all()
