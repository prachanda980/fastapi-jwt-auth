import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

# Create logs directory if it doesn't exist
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

def setup_logging():
    """Setup application-wide logging with separate handlers for info and error."""
    
    # Formatter for logs
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # Info logs handler
    app_handler = RotatingFileHandler(
        LOG_DIR / "app.log", maxBytes=5_000_000, backupCount=3
    )
    app_handler.setLevel(logging.INFO)
    app_handler.setFormatter(formatter)

    # Error logs handler
    error_handler = RotatingFileHandler(
        LOG_DIR / "error.log", maxBytes=5_000_000, backupCount=3
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)

    # Configure root logger
    logging.basicConfig(
        level=logging.INFO,
        handlers=[app_handler, error_handler]
    )

    # Optional: get a logger instance for use in the app
    logger = logging.getLogger("app")
    return logger
