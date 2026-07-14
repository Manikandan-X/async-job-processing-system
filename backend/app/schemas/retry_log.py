from datetime import datetime

from pydantic import BaseModel


class RetryLogResponse(BaseModel):
    id: int
    job_id: int
    retry_attempt: int
    error_message: str
    created_at: datetime

    model_config = {"from_attributes": True}