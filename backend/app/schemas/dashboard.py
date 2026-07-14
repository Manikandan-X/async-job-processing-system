from datetime import datetime
from pydantic import BaseModel


class DashboardSummaryResponse(BaseModel):
    total_jobs: int
    pending_jobs: int
    running_jobs: int
    completed_jobs: int
    failed_jobs: int
    average_processing_time_seconds: float


class QueueStatsResponse(BaseModel):
    high_priority_total: int
    medium_priority_total: int
    low_priority_total: int

    high_priority_pending: int
    medium_priority_pending: int
    low_priority_pending: int

    high_priority_running: int
    medium_priority_running: int
    low_priority_running: int


class RecentJobItem(BaseModel):
    id: int
    job_type: str
    priority: str
    status: str
    retry_count: int
    created_at: datetime
    completed_at: datetime | None = None

    model_config = {"from_attributes": True}