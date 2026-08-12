"""
============================================================
User Behavior Analyzer
Configuration Module
============================================================

This module contains all application level configuration.

Responsibilities
----------------
- Project paths
- Supported file formats
- Standard column names
- Session settings
- Export settings
- Default values

Author:
University Project
"""

from pathlib import Path


class Config:
    """
    Central configuration class.
    """

    # ======================================================
    # Project Paths
    # ======================================================

    ROOT_DIR = Path(__file__).resolve().parent.parent

    DATA_DIR = ROOT_DIR / "data"

    RAW_DATA_DIR = DATA_DIR / "raw"

    PROCESSED_DATA_DIR = DATA_DIR / "processed"

    REPORT_DIR = DATA_DIR / "reports"

    EXPORT_DIR = DATA_DIR / "exports"

    LOG_DIR = ROOT_DIR / "logs"

    LOG_FILE = LOG_DIR / "application.log"

    MAPPING_FILE = ROOT_DIR / "mappings" / "aliases.json"

    # ======================================================
    # Loader Settings
    # ======================================================

    SUPPORTED_EXTENSIONS = {
        ".csv",
        ".xlsx",
        ".xls",
        ".json"
    }

    DEFAULT_ENCODING = "utf-8"

    CSV_SEPARATOR = ","

    # ======================================================
    # Dataset
    # ======================================================

    DEFAULT_PREVIEW_ROWS = 5

    MAX_PREVIEW_ROWS = 20

    # ======================================================
    # Standard Columns
    # ======================================================

    STANDARD_COLUMNS = {
        "user": "user_id",
        "userid": "user_id",
        "visitorid": "user_id",
        "visitor": "user_id",

        "item": "item_id",
        "itemid": "item_id",

        "event": "event",

        "timestamp": "timestamp",
        "time": "timestamp",

        "transaction": "transaction_id",
        "transactionid": "transaction_id"
    }

    # ======================================================
    # Session Analysis
    # ======================================================

    SESSION_TIMEOUT_MINUTES = 30

    # ======================================================
    # Event Types
    # ======================================================

    PURCHASE_EVENTS = {
        "purchase",
        "transaction"
    }

    CART_EVENTS = {
        "cart",
        "addtocart"
    }

    VIEW_EVENTS = {
        "view"
    }

    # ======================================================
    # Export
    # ======================================================

    EXPORT_JSON = True

    EXPORT_CSV = True

    EXPORT_EXCEL = True

    EXCEL_SHEET_NAME = "Analysis"

    # ======================================================
    # Logging
    # ======================================================

    LOG_LEVEL = "INFO"

    LOG_FORMAT = (
        "%(asctime)s | "
        "%(levelname)s | "
        "%(message)s"
    )

    # ======================================================
    # Helpers
    # ======================================================

    @classmethod
    def initialize(cls):
        """
        Create required directories.
        """

        directories = [

            cls.DATA_DIR,

            cls.RAW_DATA_DIR,

            cls.PROCESSED_DATA_DIR,

            cls.REPORT_DIR,

            cls.EXPORT_DIR,

            cls.LOG_DIR

        ]

        for directory in directories:

            directory.mkdir(
                parents=True,
                exist_ok=True
            )

    @classmethod
    def is_supported_file(
        cls,
        extension: str
    ) -> bool:

        return (
            extension.lower()
            in cls.SUPPORTED_EXTENSIONS
        )

    @classmethod
    def normalize_column(
        cls,
        column: str
    ) -> str:

        return cls.STANDARD_COLUMNS.get(
            column.lower(),
            column.lower()
        )