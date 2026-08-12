"""
User Behavior Analyzer
Dataset Model
"""

import pandas as pd



class Dataset:
    """
    Internal dataset representation.
    """


    def __init__(
        self,
        dataframe: pd.DataFrame,
        source
    ):

        self.dataframe = dataframe

        self.source = source

        self.metadata = {}



    def columns(self):

        return list(
            self.dataframe.columns
        )



    def row_count(self):

        return len(
            self.dataframe
        )



    def add_metadata(
        self,
        key,
        value
    ):

        self.metadata[key] = value



    def get_metadata(
        self,
        key
    ):

        return self.metadata.get(
            key
        )



    def preview(
        self,
        rows=5
    ):

        return (
            self.dataframe
            .head(rows)
        )



    def copy(self):

        return Dataset(
            self.dataframe.copy(),
            self.source
        )



    def replace_dataframe(
        self,
        dataframe
    ):

        self.dataframe = dataframe