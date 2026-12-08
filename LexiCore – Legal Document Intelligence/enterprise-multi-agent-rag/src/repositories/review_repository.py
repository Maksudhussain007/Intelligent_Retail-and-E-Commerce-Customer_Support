"""SQLAlchemy human-review repository with tenant isolation."""
from sqlalchemy.orm import Session
from src.models.legal_entities import AttorneyReview
class ReviewRepository:
    def __init__(self,db:Session):self.db=db
    def get(self,tenant_id:str,review_id:str):return self.db.query(AttorneyReview).filter_by(tenant_id=tenant_id,id=review_id).first()
    def pending_for_matter(self,tenant_id:str,matter_id:str):return self.db.query(AttorneyReview).filter_by(tenant_id=tenant_id,matter_id=matter_id,decision="pending").all()
    def record_decision(self,row:AttorneyReview,reviewer_id:str,decision:str,rationale:str):
        row.reviewer_id=reviewer_id;row.decision=decision;row.rationale=rationale;self.db.commit();self.db.refresh(row);return row
