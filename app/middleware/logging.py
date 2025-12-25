import time
import logging
from fastapi import Request

logger = logging.getLogger(__name__)

async def request_logger(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    duration = round(time.time() - start, 3)

    logger.info(
        f"{request.method} {request.url.path} {response.status_code} {duration}s"
    )
    return response
