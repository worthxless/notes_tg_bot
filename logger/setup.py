# logger/setup.py
import logging
import sys
from config.settings import settings

_configured_loggers = set()


def setup_logger(name: str = None) -> logging.Logger:
    if name is None:
        name = "bot_logger"

    logger = logging.getLogger(name)

    if name in _configured_loggers:
        return logger

    log_level = getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)
    logger.setLevel(log_level)

    formatter = logging.Formatter(
        fmt='%(asctime)s | %(levelname)-8s | %(name)s | %(filename)s:%(lineno)d | %(message)s',
        datefmt=settings.LOG_DATE_FORMAT
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    if settings.LOG_FILE:
        file_handler = logging.FileHandler(settings.LOG_FILE, encoding='utf-8')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    _configured_loggers.add(name)

    return logger


def get_logger(name: str = None) -> logging.Logger:
    """Получить logger для модуля"""
    if name is None:
        import inspect
        frame = inspect.currentframe().f_back
        if frame:
            name = frame.f_globals.get('__name__')
        else:
            name = "root"

    return setup_logger(name)