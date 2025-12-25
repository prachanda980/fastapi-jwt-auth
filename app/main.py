from fastapi import FastAPI
from app.core.handlers import app_exception_handler, unhandled_exception_handler
from app.core.exceptions import AppException
from app.api.auth import router as auth_router
from app.db.base import Base
from app.db.session import engine
from app.core.logging_config import setup_logging
from app.middleware.logging import LoggingMiddleware
import logging
from app.models.user import User

# Setup logging
logger = setup_logging()

# Create all tables (DEV ONLY)
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Reusable Auth Service")

# Add request logging middleware
app.add_middleware(LoggingMiddleware)
# Get uvicorn loggers
for name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
    uv_logger = logging.getLogger(name)
    uv_logger.handlers = logger.handlers  # attach the same handlers
    uv_logger.setLevel(logging.INFO)

# Add exception handlers
app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)


# Include API routers
app.include_router(auth_router)
@app.get("/")
async def root():
    logger.info("Root endpoint accessed")
    return {"message": "Hello World"}

