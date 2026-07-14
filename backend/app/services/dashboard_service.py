from sqlalchemy.orm import Session

from app.core.constants import (
    JOB_STATUS_PENDING,
    JOB_STATUS_RUNNING,
    JOB_STATUS_COMPLETED,
    JOB_STATUS_FAILED,
    JOB_PRIORITY_HIGH,
    JOB_PRIORITY_MEDIUM,
    JOB_PRIORITY_LOW,
)
from app.repositories.job_repository import JobRepository


class DashboardService:
    def __init__(self):
        self.job_repository = JobRepository()

    def get_summary(self, db: Session) -> dict:
        return {
            "total_jobs": self.job_repository.count_all_jobs(db),
            "pending_jobs": self.job_repository.count_jobs_by_status(db, JOB_STATUS_PENDING),
            "running_jobs": self.job_repository.count_jobs_by_status(db, JOB_STATUS_RUNNING),
            "completed_jobs": self.job_repository.count_jobs_by_status(db, JOB_STATUS_COMPLETED),
            "failed_jobs": self.job_repository.count_jobs_by_status(db, JOB_STATUS_FAILED),
            "average_processing_time_seconds": self.job_repository.get_average_processing_time_seconds(db),
        }

    def get_queue_stats(self, db: Session) -> dict:
        return {
            "high_priority_total": self.job_repository.count_jobs_by_priority(db, JOB_PRIORITY_HIGH),
            "medium_priority_total": self.job_repository.count_jobs_by_priority(db, JOB_PRIORITY_MEDIUM),
            "low_priority_total": self.job_repository.count_jobs_by_priority(db, JOB_PRIORITY_LOW),

            "high_priority_pending": self.job_repository.count_jobs_by_priority_and_status(
                db, JOB_PRIORITY_HIGH, JOB_STATUS_PENDING
            ),
            "medium_priority_pending": self.job_repository.count_jobs_by_priority_and_status(
                db, JOB_PRIORITY_MEDIUM, JOB_STATUS_PENDING
            ),
            "low_priority_pending": self.job_repository.count_jobs_by_priority_and_status(
                db, JOB_PRIORITY_LOW, JOB_STATUS_PENDING
            ),

            "high_priority_running": self.job_repository.count_jobs_by_priority_and_status(
                db, JOB_PRIORITY_HIGH, JOB_STATUS_RUNNING
            ),
            "medium_priority_running": self.job_repository.count_jobs_by_priority_and_status(
                db, JOB_PRIORITY_MEDIUM, JOB_STATUS_RUNNING
            ),
            "low_priority_running": self.job_repository.count_jobs_by_priority_and_status(
                db, JOB_PRIORITY_LOW, JOB_STATUS_RUNNING
            ),
        }

    def get_recent_jobs(self, db: Session, limit: int = 10):
        return self.job_repository.get_recent_jobs(db=db, limit=limit)