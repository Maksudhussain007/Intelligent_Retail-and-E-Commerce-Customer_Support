"""Create legal contract and compliance tables from declarative metadata."""
from alembic import op
from src.core.database import Base
from src.models import entities, legal_entities  # noqa: F401

revision = "20261207_0001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    Base.metadata.create_all(bind=op.get_bind())

def downgrade():
    Base.metadata.drop_all(bind=op.get_bind())
