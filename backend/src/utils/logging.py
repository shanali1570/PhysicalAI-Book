import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logging():
    # Create a logger
    logger = logging.getLogger("fastapi_app")
    logger.setLevel(logging.INFO)

    # Create formatters and add it to handlers
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler (for rotating logs)
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    file_handler = RotatingFileHandler(
        os.path.join(log_dir, "app.log"),
        maxBytes=1024 * 1024 * 5,  # 5 MB
        backupCount=5
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # Example of how to use:
    # from backend.src.utils.logging import setup_logging
    # setup_logging()
    # logger = logging.getLogger("fastapi_app")
    # logger.info("Application started")
    # logger.error("An error occurred")

# Call setup_logging when this module is imported
setup_logging()
