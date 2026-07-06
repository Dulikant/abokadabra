from fastapi import Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession
from redis.asyncio import Redis
from typing import Annotated
from app.db import AsyncSessionLocal
import httpx


async def get_redis_client(request: Request) -> Redis:
    return request.app.state.redis


async def get_http_client(request: Request) -> httpx.AsyncClient:
    return request.app.state.http_client


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

DataBase = Annotated[AsyncSession, Depends(get_db)]
RedisClient = Annotated[Redis, Depends(get_redis_client)]
HttpClient = Annotated[httpx.AsyncClient, Depends(get_http_client)]
