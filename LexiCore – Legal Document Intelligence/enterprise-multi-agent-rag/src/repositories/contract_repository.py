"""SQLAlchemy contract repository with tenant and matter filters."""
from sqlalchemy.orm import Session
from src.models.legal_entities import Contract,Clause,Obligation
class ContractRepository:
    def __init__(self,db:Session):self.db=db
    def get(self,tenant_id:str,contract_id:str):return self.db.query(Contract).filter_by(tenant_id=tenant_id,id=contract_id).first()
    def list_for_matter(self,tenant_id:str,matter_id:str):return self.db.query(Contract).filter_by(tenant_id=tenant_id,matter_id=matter_id).all()
    def clauses(self,tenant_id:str,contract_id:str):return self.db.query(Clause).filter_by(tenant_id=tenant_id,contract_id=contract_id).all()
    def obligations(self,tenant_id:str,contract_id:str):return self.db.query(Obligation).filter_by(tenant_id=tenant_id,contract_id=contract_id).all()
