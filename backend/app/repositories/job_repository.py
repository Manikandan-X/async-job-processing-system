from datetime import datetime
from sqlalchemy import func
from sqlalchemy.orm import Session
from typing import Any

from app.models.job import Job
from app.repositories.base_repository import BaseRepository
from app.core.constants import JOB_STATUS_CANCELLED



class JobRepository(BaseRepository):
    def __init__(self):
        super().__init__(Job)

    def create_job(
        self,
        db: Session,
        job_type: str,
        payload: dict[str, Any],
        priority: str,
        max_retries: int,
        status: str,
        scheduled_for: datetime | None = None,
    ) -> Job:
        job = Job(
            job_type=job_type,
            payload=payload,
            priority=priority,
            status=status,
            retry_count=0,
            max_retries=max_retries,
            scheduled_for=scheduled_for,
        )
        db.add(job)
        db.commit()
        db.refresh(job)
        return job

    def get_job_by_id(self, db: Session, job_id: int) -> Job | None:
        return db.query(Job).filter(Job.id == job_id).first()

    def get_all_jobs(self, db: Session) -> list[Job]:
        return db.query(Job).order_by(Job.created_at.desc()).all()

    def update_job_status(
        self,
        db: Session,
        job_id: int,
        status: str,
        started_at: datetime | None = None,
        completed_at: datetime | None = None,
        error_message: str | None = None,
        result: dict | None = None,
        retry_count: int | None = None,
    ) -> Job | None:
        job = self.get_job_by_id(db, job_id)
        if not job:
            return None

        job.status = status

        if started_at is not None:
            job.started_at = started_at

        if completed_at is not None:
            job.completed_at = completed_at

        if error_message is not None:
            job.error_message = error_message

        if result is not None:
            job.result = result

        if retry_count is not None:
            job.retry_count = retry_count

        db.commit()
        db.refresh(job)
        return job

    def increment_retry_count(self, db: Session, job_id: int) -> Job | None:
        job = self.get_job_by_id(db, job_id)
        if not job:
            return None

        job.retry_count += 1
        db.commit()
        db.refresh(job)
        return job

    # ---------------------------
    # Dashboard / monitoring methods
    # ---------------------------

    def count_all_jobs(self, db: Session) -> int:
        return db.query(func.count(Job.id)).scalar() or 0

    def count_jobs_by_status(self, db: Session, status: str) -> int:
        return db.query(func.count(Job.id)).filter(Job.status == status).scalar() or 0

    def count_jobs_by_priority(self, db: Session, priority: str) -> int:
        return db.query(func.count(Job.id)).filter(Job.priority == priority).scalar() or 0

    def count_jobs_by_priority_and_status(
        self,
        db: Session,
        priority: str,
        status: str,
    ) -> int:
        return (
            db.query(func.count(Job.id))
            .filter(Job.priority == priority, Job.status == status)
            .scalar()
            or 0
        )

    def get_recent_jobs(self, db: Session, limit: int = 10) -> list[Job]:
        return (
            db.query(Job)
            .order_by(Job.created_at.desc())
            .limit(limit)
            .all()
        )

    def get_average_processing_time_seconds(self, db: Session) -> float:
        completed_jobs = (
            db.query(Job)
            .filter(
                Job.started_at.isnot(None),
                Job.completed_at.isnot(None),
            )
            .all()
        )

        if not completed_jobs:
            return 0.0

        total_seconds = 0.0
        valid_jobs_count = 0

        for job in completed_jobs:
            if job.started_at is not None and job.completed_at is not None:
                total_seconds += (job.completed_at - job.started_at).total_seconds()
                valid_jobs_count += 1

        if valid_jobs_count == 0:
            return 0.0

        return round(total_seconds / valid_jobs_count, 2)
    
    def cancel_job(self, db: Session, job_id: int):
        job = self.get_job_by_id(db, job_id)

        if not job:
            return None

        job.status = JOB_STATUS_CANCELLED

        db.commit()
        db.refresh(job)

        return job