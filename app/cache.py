import json

from redis import asyncio as aioredis
from typing import Optional, Any

REDIS_URL = "redis://redis:6379"

class RedisClient:
    def __init__(self, url: str = REDIS_URL):
        self.url = url
        self.client: Optional[aioredis.Redis] = None

    async def connect(self):
        self.client = aioredis.from_url(self.url, decode_responses=True)

    async def close(self):
        if self.client:
            await self.client.close()

    async def get(self, key: str) -> Optional[Any]:
        if self.client is None:
            raise RuntimeError("Redis client not initialized")
        val = await self.client.get(key)
        if val is None:
            return None
        try:
            return json.loads(val)
        except json.JSONDecodeError:
            return val

    async def set(self, key: str, value: Any, expire: int = 60):
        if self.client is None:
            raise RuntimeError("Redis client not initialized")
        to_store = value if isinstance(value, str) else json.dumps(value)
        await self.client.set(key, to_store, ex=expire)

# Global Redis client instance
redis_client = RedisClient()