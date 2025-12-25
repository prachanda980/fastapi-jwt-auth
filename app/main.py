from fastapi import FastAPI
from core.logging import setup_logging
from core.handlers import app_exception_handler, unhandled_exception_handler
from core.exceptions import AppException
from api.auth import router as auth_router
from middleware.logging import request_logger

setup_logging()

app = FastAPI()

app.middleware("http")(request_logger)

app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)

app.include_router(auth_router)
