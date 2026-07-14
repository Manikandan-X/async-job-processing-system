import logging
from datetime import datetime, timezone

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.constants import JOB_STATUS_PENDING, JOB_STATUS_SCHEDULED
from app.queue.queue_manager import QueueManager
from app.repositories.job_repository import JobRepository
from app.schemas.job import JobCreate
from app.core.constants import (
    JOB_STATUS_PENDING,
    JOB_STATUS_RUNNING,
    JOB_STATUS_COMPLETED,
    JOB_STATUS_FAILED,
    JOB_STATUS_CANCELLED,
    JOB_STATUS_SCHEDULED,
)


logger = logging.getLogger(__name__)


class JobService:
    def __init__(self):
        self.job_repository = JobRepository()
        self.queue_manager = QueueManager()

    def create_job(self, db: Session, job_data: JobCreate):
        now = datetime.now(timezone.utc)

        scheduled_for = job_data.scheduled_for

        if scheduled_for is not None:
            scheduled_for = scheduled_for.astimezone(timezone.utc)

            if scheduled_for <= now:
                raise HTTPException(
                    status_code=400,
                    detail="scheduled_for must be a future datetime",
                )

        is_scheduled = scheduled_for is not None
        status = JOB_STATUS_SCHEDULED if is_scheduled else JOB_STATUS_PENDING

        job = self.job_repository.create_job(
            db=db,
            job_type=job_data.job_type,
            payload=job_data.payload,
            priority=job_data.priority,
            max_retries=settings.DEFAULT_MAX_RETRIES,
            status=status,
            scheduled_for=job_data.scheduled_for,
        )

        queue_name = self.queue_manager.get_queue_name(job.priority)

        if is_scheduled:
            scheduled_for = job_data.scheduled_for
            if scheduled_for is None:
                raise HTTPException(
                    status_code=400,
                    detail="scheduled_for is required for scheduled jobs",
                )
                
            logger.info(
                "Scheduling job %s for %s (type=%s)",
                job.id,
                scheduled_for,
                type(scheduled_for),
            )

            self.queue_manager.enqueue_scheduled_job(
                job_id=job.id,
                priority=job.priority,
                scheduled_for=scheduled_for,
            )

            logger.info(
                "Scheduled job created | job_id=%s | priority=%s | queue=%s | scheduled_for=%s",
                job.id,
                job.priority,
                queue_name,
                scheduled_for,
            )
        else:
            self.queue_manager.enqueue_job(
                job_id=job.id,
                priority=job.priority,
            )

            logger.info(
                "Immediate job created and queued | job_id=%s | priority=%s | queue=%s",
                job.id,
                job.priority,
                queue_name,
            )

        return job

    def get_job_by_id(self, db: Session, job_id: int):
        job = self.job_repository.get_job_by_id(db=db, job_id=job_id)
        if not job:
            logger.warning("Job not found | job_id=%s", job_id)
            raise HTTPException(status_code=404, detail="Job not found")
        return job

    def get_all_jobs(self, db: Session):
        return self.job_repository.get_all_jobs(db=db)
    
    def cancel_job(self, db: Session, job_id: int):
        job = self.job_repository.get_job_by_id(db, job_id)

        if not job:
            raise HTTPException(status_code=404, detail="Job not found")

        if job.status in [
            JOB_STATUS_RUNNING,
            JOB_STATUS_COMPLETED,
            JOB_STATUS_FAILED,
            JOB_STATUS_CANCELLED,
        ]:
            raise HTTPException(
                status_code=400,
                detail=f"Cannot cancel job with status '{job.status}'",
            )

        return self.job_repository.cancel_job(db, job_id)