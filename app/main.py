from fastapi import FastAPI
from app.core.logging import setup_logging
from app.core.handlers import app_exception_handler, unhandled_exception_handler
from app.core.exceptions import AppException
from app.api.auth import router as auth_router
from app.middleware.logging import request_logger
from app.db.base import Base
from app.db.session import engine

# Import models BEFORE creating tables
from app.models.user import User

# Setup logging
setup_logging()

# Create all tables (DEV ONLY)
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(title="Reusable Auth Service")

# Add request logging middleware
app.middleware("http")(request_logger)

# Add exception handlers
app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)

# Include API routers
app.include_router(auth_router)
