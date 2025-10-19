# logger.py
import logging
from logging.handlers import RotatingFileHandler
import os

def create_logger(app=None):
    """
    Create and configure a logger for a Flask application.
    """

    # Create logs directory if it doesn't exist
    log_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
    os.makedirs(log_dir, exist_ok=True)

    # Log format
    log_format = "[%(asctime)s] %(levelname)s in %(module)s: %(message)s"
    formatter = logging.Formatter(log_format)

    # Root logger setup
    logger = logging.getLogger("flask_app")
    logger.setLevel(logging.DEBUG)  # Capture all logs; handlers control output level

    # --- Console Handler (for development) ---
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # --- File Handler (for production logs) ---
    file_handler = RotatingFileHandler(
        os.path.join(log_dir, "app.log"), maxBytes=5_000_000, backupCount=5
    )
    file_handler.setLevel(logging.WARNING)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    if app:
        # Integrate with Flask’s built-in logger
        app.logger.handlers = logger.handlers
        app.logger.setLevel(logger.level)

    return logger
