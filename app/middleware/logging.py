
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from app.core.exceptions import UserAlreadyExistsException
import logging

logger = logging.getLogger("app")  # uses your setup

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        try:
            response = await call_next(request)
        except UserAlreadyExistsException as e:
            # Only log the relevant info
            logger.warning(f"User registration failed: {e.detail}")
            raise
        except Exception as e:
            # Log full stack trace for unexpected errors
            logger.exception(f"Unexpected error: {str(e)}")
            raise
        else:
            logger.info(f"{request.method} {request.url} - {response.status_code}")
        return response
