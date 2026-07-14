import asyncio
import json

import redis.asyncio as redis

from app.core.config import settings
from app.websocket.connection_manager import manager


async def start_redis_subscriber():
    redis_client = redis.from_url(settings.REDIS_URL)

    pubsub = redis_client.pubsub()

    await pubsub.subscribe("job_updates")

    print("✅ Redis subscriber started...")

    while True:
        message = await pubsub.get_message(
            ignore_subscribe_messages=True,
            timeout=1.0,
        )

        if message:
            data = json.loads(message["data"])

            print(f"Received from Redis: {data}")

            await manager.broadcast(data)

        await asyncio.sleep(0.01)