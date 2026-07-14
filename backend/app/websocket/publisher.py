import json
import redis

from app.core.config import settings

redis_client = redis.Redis.from_url(settings.REDIS_URL)


def publish_job_update(job_id: int, status: str):
    print(f"Publishing -> {job_id} {status}")

    redis_client.publish(
        "job_updates",
        json.dumps(
            {
                "job_id": job_id,
                "status": status,
            }
        ),
    )