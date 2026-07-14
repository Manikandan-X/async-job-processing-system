from datetime import datetime

from app.core.celery_app import celery_app


PRIORITY_QUEUE_MAP = {
    "high": "high_priority",
    "medium": "medium_priority",
    "low": "low_priority",
}


class QueueManager:
    def get_queue_name(self, priority: str) -> str:
        return PRIORITY_QUEUE_MAP.get(priority, "medium_priority")

    def enqueue_job(self, job_id: int, priority: str) -> None:
        queue_name = self.get_queue_name(priority)

        celery_app.send_task(
            "app.workers.job_tasks.process_job",
            args=[job_id],
            queue=queue_name,
        )

    def enqueue_scheduled_job(
        self,
        job_id: int,
        priority: str,
        scheduled_for: datetime,
    ) -> None:
        queue_name = self.get_queue_name(priority)

        celery_app.send_task(
            "app.workers.job_tasks.process_job",
            args=[job_id],
            queue=queue_name,
            expires=None,
            eta=scheduled_for,
        )

    def retry_job(self, job_id: int, priority: str, countdown: int = 10) -> None:
        queue_name = self.get_queue_name(priority)

        celery_app.send_task(
            "app.workers.job_tasks.process_job",
            args=[job_id],
            queue=queue_name,
            countdown=countdown,
        )