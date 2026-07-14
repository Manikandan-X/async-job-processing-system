from sqlalchemy.orm import Session

from app.models.dead_letter_job import DeadLetterJob


class DeadLetterRepository:

    def create(
        self,
        db: Session,
        job,
        failure_reason: str,
    ):
        dead_job = DeadLetterJob(
            original_job_id=job.id,
            job_type=job.job_type,
            payload=job.payload,
            priority=job.priority,
            failure_reason=failure_reason,
        )

        db.add(dead_job)
        db.commit()
        db.refresh(dead_job)

        return dead_job

    def get_all(self, db: Session):
        return db.query(DeadLetterJob).all()