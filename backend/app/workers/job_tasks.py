import logging
from datetime import datetime

from app.core.constants import (
    JOB_STATUS_PENDING,
    JOB_STATUS_RUNNING,
    JOB_STATUS_COMPLETED,
    JOB_STATUS_FAILED,
    JOB_STATUS_SCHEDULED,
    JOB_STATUS_CANCELLED,
)
from app.core.database import SessionLocal
from app.core.celery_app import celery_app
from app.queue.queue_manager import QueueManager
from app.repositories.job_repository import JobRepository
from app.repositories.retry_log_repository import RetryLogRepository
from app.workers.task_registry import TASK_HANDLER_MAP
from app.repositories.dead_letter_repository import DeadLetterRepository
from app.websocket.publisher import publish_job_update

dead_letter_repository = DeadLetterRepository()


logger = logging.getLogger(__name__)

job_repository = JobRepository()
retry_log_repository = RetryLogRepository()
queue_manager = QueueManager()


@celery_app.task(name="app.workers.job_tasks.process_job")
def process_job(job_id: int):
    db = SessionLocal()
    try:
        job = job_repository.get_job_by_id(db, job_id)

        if job is None:
            logger.error("Job not found in worker | job_id=%s", job_id)
            return {"error": f"Job {job_id} not found"}

        if job.status == JOB_STATUS_CANCELLED:
            publish_job_update(
                job_id=job_id,
                status=JOB_STATUS_CANCELLED,
            )

            logger.info(
                "Job was cancelled before execution | job_id=%s",
                job_id,
            )

            return {"status": "cancelled"}

        logger.info(
            "Job processing started | job_id=%s | type=%s | priority=%s | retry_count=%s",
            job.id,
            job.job_type,
            job.priority,
            job.retry_count,
        )

        job_repository.update_job_status(
            db=db,
            job_id=job_id,
            status=JOB_STATUS_RUNNING,
            started_at=datetime.now(),
            error_message=None,
        )
        
        publish_job_update(
            job_id=job_id,
            status=JOB_STATUS_RUNNING,
        )

        handler = TASK_HANDLER_MAP.get(job.job_type)
        if not handler:
            raise ValueError(f"No handler found for job type: {job.job_type}")

        result = handler(job.payload)

        job_repository.update_job_status(
            db=db,
            job_id=job_id,
            status=JOB_STATUS_COMPLETED,
            completed_at=datetime.now(),
            result=result,
            error_message=None,
        )
        
        publish_job_update(
            job_id=job_id,
            status=JOB_STATUS_COMPLETED,
        )
        
        logger.info("Job completed successfully | job_id=%s", job_id)
        return {"job_id": job_id, "status": "completed"}

    except Exception as exc:
        logger.exception("Job processing failed | job_id=%s | error=%s", job_id, str(exc))

        job = job_repository.get_job_by_id(db, job_id)
        if not job:
            raise exc

        updated_job = job_repository.increment_retry_count(db=db, job_id=job_id)
        if not updated_job:
            raise exc

        retry_log_repository.create_retry_log(
            db=db,
            job_id=job_id,
            retry_attempt=updated_job.retry_count,
            error_message=str(exc),
        )

        if updated_job.retry_count < updated_job.max_retries:
            job_repository.update_job_status(
                db=db,
                job_id=job_id,
                status=JOB_STATUS_PENDING,
                error_message=str(exc),
            )

            logger.warning(
                "Retry scheduled | job_id=%s | retry_count=%s | max_retries=%s",
                job_id,
                updated_job.retry_count,
                updated_job.max_retries,
            )

            queue_manager.retry_job(
                job_id=job_id,
                priority=job.priority,
                countdown=10,
            )

            return {"job_id": job_id, "status": "retry_scheduled"}

        job_repository.update_job_status(
            db=db,
            job_id=job_id,
            status=JOB_STATUS_FAILED,
            completed_at=datetime.now(),
            error_message=str(exc),
        )
        
        publish_job_update(
            job_id=job_id,
            status=JOB_STATUS_FAILED,
        )
        
        dead_letter_repository.create(
            db=db,
            job=updated_job,
            failure_reason=str(exc),
        )

        logger.error("Job permanently failed | job_id=%s", job_id)
        raise exc

    finally:
        db.close()