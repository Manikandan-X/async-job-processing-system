from celery import Celery
from kombu import Queue

from app.core.config import settings
from app.core.logging_config import setup_logging

setup_logging()

celery_app = Celery(
    "async_job_worker",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=["app.workers.job_tasks"],
)

celery_app.conf.update(
    task_track_started=True,
    timezone="Asia/Kolkata",
    enable_utc=False,
    task_default_queue="medium_priority",
    task_queues=(
        Queue("high_priority"),
        Queue("medium_priority"),
        Queue("low_priority"),
    ),
    task_acks_late=True,
    task_reject_on_worker_lost=True,
    worker_prefetch_multiplier=1,
)