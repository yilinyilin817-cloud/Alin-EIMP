import sys
from loguru import logger as loguru_logger

from app.core.config import settings

loguru_logger.remove()

loguru_logger.add(
    sys.stderr,
    level=settings.LOG_LEVEL,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
)

logger = loguru_logger