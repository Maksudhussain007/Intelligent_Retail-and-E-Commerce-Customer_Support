from pydantic import BaseModel


class EvaluationRunRequest(BaseModel):
    dataset_path: str | None = None


class FeedbackCreateRequest(BaseModel):
    rating: int
    category: str | None = None
    comment: str | None = None
    message_id: str | None = None
    claim_id: str | None = None
