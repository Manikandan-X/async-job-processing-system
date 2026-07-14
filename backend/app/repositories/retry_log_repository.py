from sqlalchemy.orm import Session

from app.models.job_retry_log import JobRetryLog
from app.repositories.base_repository import BaseRepository


class RetryLogRepository(BaseRepository):
    def __init__(self):
        super().__init__(JobRetryLog)

    def create_retry_log(
        self,
        db: Session,
        job_id: int,
        retry_attempt: int,
        error_message: str,
    ) -> JobRetryLog:
        retry_log = JobRetryLog(
            job_id=job_id,
            retry_attempt=retry_attempt,
            error_message=error_message,
        )
        return self.create(db, retry_log)

    def get_retry_logs_by_job_id(self, db: Session, job_id: int) -> list[JobRetryLog]:
        return (
            db.query(JobRetryLog)
            .filter(JobRetryLog.job_id == job_id)
            .order_by(JobRetryLog.created_at.asc())
            .all()
        )