"""
User Behavior Analyzer
Dataset Loader
"""

from pathlib import Path

import pandas as pd

from core.config import Config

from core.exceptions import FileLoadException



class DatasetLoader:
    """
    Universal dataset loader.

    Supports:

    CSV
    Excel
    JSON
    """


    def load(
        self,
        file_path
    ):

        path = Path(
            file_path
        )


        if not path.exists():

            raise FileLoadException(
                f"File not found: {path}"
            )


        extension = (
            path.suffix
            .lower()
        )


        try:

            if extension == ".csv":

                return self.load_csv(
                    path
                )


            if extension in [
                ".xlsx",
                ".xls"
            ]:

                return self.load_excel(
                    path
                )


            if extension == ".json":

                return self.load_json(
                    path
                )


        except Exception as error:

            raise FileLoadException(
                str(error)
            )


    def load_csv(
        self,
        path
    ):

        return pd.read_csv(
            path,
            encoding=Config.DEFAULT_ENCODING
        )



    def load_excel(
        self,
        path
    ):

        return pd.read_excel(
            path
        )



    def load_json(
        self,
        path
    ):

        return pd.read_json(
            path
        )