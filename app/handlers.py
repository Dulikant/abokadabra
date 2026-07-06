# handlers.py
from fastapi import Request
from fastapi.responses import JSONResponse
from app.exceptions import UserError


async def user_error_handler(request: Request, exc: UserError):
    content = {"message": exc.message, "details": exc.info}
    return JSONResponse(status_code=exc.status_code, content=content)
