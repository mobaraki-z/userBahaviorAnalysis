"""
User Behavior Analyzer
Logging Module
"""

import logging

from core.config import Config


class Logger:
    """
    Application logger manager.
    """

    _logger = None


    @classmethod
    def get_logger(cls):

        if cls._logger:
            return cls._logger


        Config.initialize()


        logger = logging.getLogger(
            "UserBehaviorAnalyzer"
        )

        logger.setLevel(
            getattr(
                logging,
                Config.LOG_LEVEL
            )
        )


        formatter = logging.Formatter(
            Config.LOG_FORMAT
        )


        file_handler = logging.FileHandler(
            Config.LOG_FILE,
            encoding="utf-8"
        )


        file_handler.setFormatter(
            formatter
        )


        console_handler = logging.StreamHandler()

        console_handler.setFormatter(
            formatter
        )


        logger.addHandler(
            file_handler
        )

        logger.addHandler(
            console_handler
        )


        cls._logger = logger


        return logger


    @classmethod
    def info(
        cls,
        message
    ):

        cls.get_logger().info(
            message
        )


    @classmethod
    def warning(
        cls,
        message
    ):

        cls.get_logger().warning(
            message
        )


    @classmethod
    def error(
        cls,
        message
    ):

        cls.get_logger().error(
            message
        )


    @classmethod
    def debug(
        cls,
        message
    ):

        cls.get_logger().debug(
            message
        )