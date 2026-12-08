import os
os.environ["DATABASE_URL"] = "sqlite+pysqlite:///:memory:"
from sqlalchemy import create_engine
from src.core.database import Base
from src.models import entities, legal_entities

def test_legal_metadata_creates_all_tables_in_test_database():
    engine=create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    names=set(Base.metadata.tables)
    assert {"contracts","clauses","obligations","regulations","compliance_assessments","attorney_reviews"} <= names
