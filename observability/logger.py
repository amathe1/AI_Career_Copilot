import logging

from config.settings import settings


def setup_logger(name: str):

    logger = logging.getLogger(name)

    logger.setLevel(settings.LOG_LEVEL)

    if not logger.handlers:

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        handler = logging.StreamHandler()

        handler.setFormatter(formatter)

        logger.addHandler(handler)

    return logger