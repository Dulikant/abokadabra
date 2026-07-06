from fastapi import APIRouter, Path
from typing import Annotated
from app.exceptions import UserError
from app.dependency import RedisClient, HttpClient
import json

# Создаем роутер вместо app
router = APIRouter(prefix='/user')

UserPath = Annotated[int, Path(ge=1, le=100)]

@router.get("/{user_id}")
async def get_user(user_id: UserPath, redis: RedisClient, client: HttpClient):
    value = await redis.get(f"user:{user_id}")
    if value:
        return json.loads(value)
    response = await client.get(f"https://jsonplaceholder.typicode.com/posts/{user_id}")
    data = response.json()
    await redis.set(f"user:{user_id}", json.dumps(data), ex=60)
    return data 
