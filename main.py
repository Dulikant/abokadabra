# main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI,Request
from app.exceptions import UserError
from app.handlers import user_error_handler
from app.middleware import AppBaseMiddleware
from app.routes import router as user_router
from app.crud import crud_router
from app.db import init_models, engine
from redis.asyncio import Redis
import httpx
import time

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.redis = Redis(host="localhost", port=6379, decode_responses=True)
    app.state.http_client = httpx.AsyncClient()
    await init_models()
    yield
    await engine.dispose()
    await app.state.redis.aclose()
    await app.state.http_client.aclose()


app = FastAPI(lifespan=lifespan)

# --- Подключение Middleware ---
# ВАЖНО: FastAPI выполняет их снизу вверх.
# Сначала сработает логгер времени, потом лимитер.
# app.add_middleware(AppBaseMiddleware, limit=10, window=60)
app.add_middleware(AppBaseMiddleware, limit=10, window=60)
# --- Подключение Обработчиков ошибок ---
app.add_exception_handler(UserError, user_error_handler)

# --- Подключение Роутов ---
app.include_router(user_router)
app.include_router(crud_router)
