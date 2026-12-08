"""Create database tables for local development; production should use Alembic migrations."""
from src.core.database import Base,engine
from src.models import entities,legal_entities  # noqa: F401

def main():
    Base.metadata.create_all(bind=engine)
    print(f"Initialized {len(Base.metadata.tables)} tables")
if __name__=="__main__":main()
