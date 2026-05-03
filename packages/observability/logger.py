# packages/observability/logger.py

import logging
import sys
from typing import Optional

from packages.config.env import get_settings

_settings = get_settings()


def _build_formatter() -> logging.Formatter:
    """
    Standard log formatter.
    Includes timestamp, level, logger name, and message.
    """
    return logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def _build_handler() -> logging.Handler:
    """
    Stream handler to stdout (container-friendly).
    """
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(_build_formatter())
    return handler


def get_logger(name: Optional[str] = None) -> logging.Logger:
    """
    Get configured logger instance.
    Ensures no duplicate handlers are added.
    """
    logger = logging.getLogger(name if name else "agentic-graph-rag")

    if not logger.handlers:
        handler = _build_handler()
        logger.addHandler(handler)
        logger.setLevel(_settings.LOG_LEVEL.upper())
        logger.propagate = False

    return logger