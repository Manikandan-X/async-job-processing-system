from sqlalchemy.orm import Session

from app.repositories.job_repository import JobRepository
from app.repositories.retry_log_repository import RetryLogRepository


class RetryLogService:
    def __init__(self):
        self.retry_log_repository = RetryLogRepository()
        self.job_repository = JobRepository()

    def get_retry_logs_for_job(self, db: Session, job_id: int):
        job = self.job_repository.get_job_by_id(db=db, job_id=job_id)
        if not job:
            return None
        return self.retry_log_repository.get_retry_logs_by_job_id(db=db, job_id=job_id)