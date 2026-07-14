from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field, field_validator

from app.core.constants import JOB_TYPES, JOB_PRIORITIES


class JobCreate(BaseModel):
    job_type: str = Field(..., description="Type of job")
    payload: dict[str, Any] = Field(..., description="Input data for the job")
    priority: str = Field(default="medium", description="Job priority")
    scheduled_for: Optional[datetime] = None

    @field_validator("job_type")
    @classmethod
    def validate_job_type(cls, value: str) -> str:
        if value not in JOB_TYPES:
            raise ValueError(f"Invalid job_type. Allowed values: {JOB_TYPES}")
        return value

    @field_validator("priority")
    @classmethod
    def validate_priority(cls, value: str) -> str:
        if value not in JOB_PRIORITIES:
            raise ValueError(f"Invalid priority. Allowed values: {JOB_PRIORITIES}")
        return value


class JobResponse(BaseModel):
    id: int
    job_type: str
    payload: dict[str, Any]
    priority: str
    status: str
    retry_count: int
    max_retries: int
    error_message: Optional[str] = None
    result: Optional[dict[str, Any]] = None
    scheduled_for: datetime | None
    created_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

    model_config = {"from_attributes": True}