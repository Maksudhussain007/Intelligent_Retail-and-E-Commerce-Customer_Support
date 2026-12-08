from typing import Any
from pydantic import BaseModel


class DocumentResponse(BaseModel):
    id: str
    filename: str
    document_type: str
    ingestion_status: str
    chunk_count: int
    policy_id: str | None = None
    version: str

    model_config = {"from_attributes": True}


class APIResponse(BaseModel):
    status: str = "ok"
    data: Any = None
