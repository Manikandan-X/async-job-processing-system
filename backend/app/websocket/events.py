import asyncio

from app.websocket.connection_manager import manager


def send_job_update(job_id: int, status: str):
    try:
        asyncio.run(
            manager.broadcast(
                {
                    "job_id": job_id,
                    "status": status,
                }
            )
        )
    except RuntimeError:
        # Ignore if no event loop is available
        pass