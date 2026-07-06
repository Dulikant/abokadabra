from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from collections import defaultdict
import time


class AppBaseMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, limit: int = 5, window: int = 60):
        super().__init__(app)
        self.limit = limit
        self.window = window
        self.history = defaultdict(list)

    async def dispatch(self, request: Request, call_next):
        ip = request.client.host
        now = time.time()

        self.history[ip] = [t for t in self.history[ip] if t > now - self.window]

        if len(self.history[ip]) >= self.limit:
            return JSONResponse(
                status_code=429, content={"detail": f"Лимит: {self.limit} запросов"}
            )

        self.history[ip].append(now)

        start = time.perf_counter()
        response = await call_next(request)
        response.headers["X-Request-Time"] = f"{time.perf_counter() - start:.4f}s"
        return response
