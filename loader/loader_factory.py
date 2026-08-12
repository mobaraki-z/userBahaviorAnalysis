"""
User Behavior Analyzer
Loader Factory
"""

from pathlib import Path

from loader.loader import DatasetLoader

from core.exceptions import UnsupportedFormatException



class LoaderFactory:
    """
    Creates proper dataset loader.
    """


    @staticmethod
    def create(
        file_path
    ):

        extension = (
            Path(file_path)
            .suffix
            .lower()
        )


        supported = [
            ".csv",
            ".xlsx",
            ".xls",
            ".json"
        ]


        if extension not in supported:

            raise UnsupportedFormatException(
                f"Unsupported file: {extension}"
            )


        return DatasetLoader()